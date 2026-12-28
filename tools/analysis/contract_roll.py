# -*- coding: utf-8 -*-
"""限月の切替をまたいだ判断を、段差をならした足で測り直して、記録と並べる（観測だけ）。

なぜ要るか（2026-12-01）
------------------------
採点と執行シミュレーションが使う先物の系列（GOLD・WTI・SPX・NASDAQ）は限月をつないだ足で、継ぎ目の段差を調整していない
（tools/futures_contracts.py）。判断の水準（帯・SL・TP）は、判断した時の限月の値段で書かれている。指す限月が替わると、
水準はそのままで足だけが段差のぶん動くので、届いていない水準に「届いた」と記録されたり、その逆が起きる。
2026-12-01 の採点では、金の 11/27 の買い（TP1 3720・台帳は12月限）が、2月限に替わった 11/30 の足（高値 3731.3）で
TP1 +1.20R と記録された。12月限そのものの足の高値は 3690.2 で、届いていない。

    python src/fetch_market.py                                   # 価格（data/raw は git 管理外）を先に取る
    python tools/analysis/contract_roll.py                       # 記録にある切替（資産ごとに最後の1つ）
    python tools/analysis/contract_roll.py --roll GOLD:2026-11-30   # 記録の first_bar がまだ空欄の晩（段差は記録の値）
    python tools/analysis/contract_roll.py --roll WTI:2026-11-23    # 記録にある前の切替を測り直す（限月と段差は記録のその行）
    python tools/analysis/contract_roll.py --roll GOLD:2026-11-30:28.9 --weeks 4

数え方（言葉と計算を一致させるための定義）
------------------------------------------
* 切替 = data/futures_contracts.csv の、資産ごとに最後の行。first_bar（系列がその限月の足になった最初の日）と
  gap（段差。first_bar の1本前の足の終値での「新しい限月 − 前の限月」）が埋まっている行だけを使う。
* 前の限月の値段にそろえた足 = つなぎ足の、first_bar 以降の四本値から gap を引いた足。
  新しい限月の値段にそろえた足 = つなぎ足の、first_bar より前の四本値に gap を足した足。
  満期で次の限月へ持ち替え、帯・SL・TP までの距離を保ったのと同じ。**限月どうしの差は日ごとに動くので、近似**
  （金の 12月限と2月限の差は 11/17〜11/30 に 28.1〜31.8、原油の 12月限と1月限の差は 11/6〜11/20 に −0.57〜−1.36）。
* 判断がどちらの限月の値段で書かれたか（そろえ先）:
  1. 台帳の verification_target に限月が書いてあれば、それ（GCZ26・GCZ6・GOLD_DEC26・WTI_Jan27 など）。
     切替の新しい限月と同じなら「新しい限月」、違えば「前の限月」。
  2. 書いていなければ、判断時に閉まっていた最後の足（score_prediction_log.decision_time_anchor）が first_bar より前なら
     「前の限月」、そうでなければ「新しい限月」。
* 対象の行 = その資産の注文（rank A/B・向きあり・risk_pct > 0。執行シミュレーションと同じ）で、判断日が
  first_bar の window 日前から window 日後まで（既定 14 日）。前の限月を書いている行は、window 日後を過ぎても対象。
* 測り直し = src/simulate_execution.py の simulate_row（本体だけ。併走の chase・half_exit・atr_floor は測らない）を、
  そろえた足で回す。**水準は動かさない。**
* 「変わる」= 同じ手元の足で、そろえる前とそろえた後で status・約定の日と値・決着の日と値・R のどれかが違う行。
  記録（data/execution_simulation.csv）と手元の足の結果が違う行は「再現できない」と印を付ける（足が古い・取り直しで
  値が変わった、など。その行の「変わる」は、切替のせいとは言い切れない）。
* 週の「確定＋含み」= src/open_book.py の定義。測り直した行は、そろえた足の終値で含みを測る。

読むときの注意
--------------
* 記録を直す道具ではない。切替をまたいだ行を記録からどう読むか（測り直した値を採点に使うか）は人間が決める。
* 資産ごとに最後の切替しか見ない。その前の切替は、前の限月の足が満期のあと取れなくなるので、記録が始まった
  2026-12-01 より前のぶんは段差が分からない。
* 台帳に書かれた限月が、新しい限月よりさらに先の限月でも「前の限月」として扱う（限月の暦は持っていない）。
  行ごとに、台帳の限月をそのまま出すので、目で確かめる。

観測だけ。採点・執行シミュレーションの記録・提案・配分・朝の判断が読む表に入る数は変えない。試験は src/test_contract_roll.py。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))
import futures_contracts as fc  # noqa: E402
import open_book as ob  # noqa: E402
import simulate_execution as se  # noqa: E402
from score_prediction_log import decision_time_anchor, load_ohlcv_frame, normalize_side  # noqa: E402
from time_utils import format_utc, now_utc  # noqa: E402

DEFAULT_CONTEXT = ("DXY", "US10Y")
WINDOW_DAYS = 14
OHLC = ["open", "high", "low", "close"]
KEY = ["status", "fill_date", "fill_price", "exit_date", "exit_price", "r_result"]
STATUS_JA = {"filled_sl": "SL", "filled_tp1": "TP1", "filled_time_exit": "時間決済", "open": "進行中",
             "no_fill": "未約定(確定)", "excluded_scale": "除外(水準が系列と合わない)", "excluded_bad_levels": "除外(水準)",
             "invalid_data": "測れない", "data_window_expired": "測れない(価格の窓の外)"}
BASIS_JA = {"old": "前の限月", "new": "新しい限月"}

_LETTERS = "".join(code for code, _m in fc.MONTH_CODES.values())
_BY_NAME = {name.upper(): code for name, (code, _m) in fc.MONTH_CODES.items()}
_MONTH_NAME = re.compile(
    r"(?<![A-Za-z])(JAN(?:UARY)?|FEB(?:RUARY)?|MAR(?:CH)?|APR(?:IL)?|MAY|JUN(?:E)?|JUL(?:Y)?|AUG(?:UST)?|"
    r"SEP(?:T(?:EMBER)?)?|OCT(?:OBER)?|NOV(?:EMBER)?|DEC(?:EMBER)?)[ _-]?(\d{2})(?!\d)", re.IGNORECASE)


def _norm(v) -> str:
    """欄の値を比べられる形に（空欄・欠損は ""、数は小数4桁、日付は先頭10文字）。"""
    if v is None:
        return ""
    t = str(v).strip()
    if t in ("", "nan", "NaN", "NaT", "None"):
        return ""
    try:
        return "%.4f" % float(t)
    except ValueError:
        return t[:10]


def _r(v) -> str:
    """R の表示。丸めて 0 になる値は +0.00R（−0.00R と書かない）。"""
    x = round(float(v), 2)
    return "%+.2fR" % (0.0 if x == 0 else x)


def _same(a: dict, b: dict) -> bool:
    return all(_norm(a.get(c)) == _norm(b.get(c)) for c in KEY)


# --------------------------------------------------------------------------- 限月
def stated_contract(text, root: str, year: int) -> str | None:
    """台帳の verification_target に書かれた限月を「GCZ26」の形で返す。書いていなければ None。

    読める形: 銘柄の頭＋月の符号＋年（GCZ26・GCZ6・COMEX_GCZ26）と、月の名前＋年2桁（GOLD_DEC26・WTI_Jan27）。
    年が1桁のときは、判断した年と同じ10年の中で、判断した年以降でいちばん近い年。
    """
    t = str(text or "")
    m = re.search(r"(?<![A-Za-z])%s([%s])(\d{1,2})(?!\d)" % (re.escape(root), _LETTERS), t)
    if m:
        yy = m.group(2)
        if len(yy) == 1:
            y = (int(year) // 10) * 10 + int(yy)
            if y < int(year):
                y += 10
            yy = "%02d" % (y % 100)
        return root + m.group(1) + yy
    m = _MONTH_NAME.search(t)
    if m:
        return root + _BY_NAME[m.group(1).upper()[:3]] + m.group(2)
    return None


def _code_rank(code) -> tuple | None:
    """限月の名前（例 CLF27）を、並べられる (年, 月の順) にする。読めなければ None。"""
    m = re.fullmatch(r"[A-Za-z]+?([%s])(\d{2})" % _LETTERS, str(code or ""))
    return (int(m.group(2)), _LETTERS.index(m.group(1))) if m else None


def stated_is_old(stated, code) -> bool:
    """台帳に書かれた限月が、切替の先の限月より前の限月か。

    切替の先より後の限月（その次の切替のあとに書かれた行）は、前の限月ではない。2026-12-28 までは名前が違えば前とみなしていて、
    11/23 の原油の切替（先は CLF27）を測り直すと、CLG27 と書かれた 12 月下旬の行まで前の限月の値段として動かしていた。
    どちらかの名前を並べられないときは、名前が違えば前とみなす。
    """
    if stated is None or not code:
        return False
    a, b = _code_rank(stated), _code_rank(code)
    if a is None or b is None:
        return stated != code
    return a < b


def rolls_from_record(rows: list, overrides: list | None = None) -> tuple[list, list]:
    """記録の行（資産ごとに最後の行）から、測れる切替の一覧と、測れなかった理由の一覧を作る。

    overrides は "ASSET:FIRST_BAR[:GAP]" の並び。使い道は 2 つ。
    (1) 記録の first_bar（と gap）がまだ空欄の晩に、手で渡す。
    (2) 記録にある前の切替を測り直す。日付が記録のどれかの行の first_bar と同じなら、その行（限月の名前と段差）を使う。
    日付が記録に無く、最後の行が別の切替を持っているときは、その行の限月の名前と段差を借りない（GAP を渡さなければ測らない）。
    2026-12-28 までは借りていて、前の切替を渡すと、いちばん新しい切替の限月と段差で測っていた。
    """
    last, history = {}, {}
    for r in rows:
        if r.get("asset") in fc.FUTURES:
            last[r["asset"]] = dict(r)
            history.setdefault(r["asset"], []).append(dict(r))
    notes = []
    for text in overrides or []:
        parts = str(text).split(":")
        if len(parts) not in (2, 3) or parts[0].upper() not in fc.FUTURES:
            raise ValueError("--roll は ASSET:YYYY-MM-DD[:GAP]（ASSET は %s のどれか）: %r" % ("・".join(fc.FUTURES), text))
        asset = parts[0].upper()
        day = pd.to_datetime(parts[1], errors="coerce")
        if pd.isna(day):
            raise ValueError("--roll の日付が読めない: %r" % text)
        known = [r for r in history.get(asset, [])
                 if pd.to_datetime(r.get("first_bar") or None, errors="coerce") == day]
        if known:                                           # 記録にある切替を日付で選ぶ（最後の 1 つでなくてよい）
            row = dict(known[-1])
        else:
            row = dict(last.get(asset) or {"asset": asset, "contract": "", "first_bar": "", "gap": ""})
            if str(row.get("first_bar") or "").strip():     # 最後の行は別の切替のもの。限月の名前と段差を借りない
                row["contract"], row["gap"] = "", ""
            row["first_bar"] = parts[1]
        if len(parts) == 3:
            row["gap"] = parts[2]
        row["source"] = "--roll"
        last[asset] = row
    rolls = []
    for asset in fc.FUTURES:
        row = last.get(asset)
        if row is None:
            notes.append("%s: 記録に行が無い" % asset)
            continue
        first_bar = pd.to_datetime(row.get("first_bar") or None, errors="coerce")
        gap = pd.to_numeric(row.get("gap") or None, errors="coerce")
        if pd.isna(first_bar) or pd.isna(gap):
            notes.append("%s: 記録の %s がまだ空欄（分かっていれば --roll %s:YYYY-MM-DD[:GAP] で渡す）"
                         % (asset, "first_bar" if pd.isna(first_bar) else "gap", asset))
            continue
        rolls.append({"asset": asset, "root": fc.FUTURES[asset][1], "code": str(row.get("contract") or "").split(".")[0],
                      "first_bar": pd.Timestamp(first_bar).normalize(), "gap": float(gap),
                      "source": row.get("source") or "記録"})
    return rolls, notes


# --------------------------------------------------------------------------- 足
def to_old_terms(frame: pd.DataFrame, first_bar, gap: float) -> pd.DataFrame:
    """前の限月の値段にそろえた足（first_bar 以降から gap を引く）。"""
    out = frame.copy()
    m = out["date"] >= pd.Timestamp(first_bar)
    for c in OHLC:
        out.loc[m, c] = out.loc[m, c] - gap
    return out


def to_new_terms(frame: pd.DataFrame, first_bar, gap: float) -> pd.DataFrame:
    """新しい限月の値段にそろえた足（first_bar より前に gap を足す）。"""
    out = frame.copy()
    m = out["date"] < pd.Timestamp(first_bar)
    for c in OHLC:
        out.loc[m, c] = out.loc[m, c] + gap
    return out


def basis_of(row, frame: pd.DataFrame, roll: dict) -> tuple[str, str | None]:
    """この判断のそろえ先（"old" / "new"）と、台帳に書かれていた限月（無ければ None）。"""
    day = pd.to_datetime(row.get("date"), errors="coerce")
    stated = stated_contract(row.get("verification_target"), roll["root"], day.year if pd.notna(day) else 0)
    if stated is not None and roll["code"]:
        return ("old" if stated_is_old(stated, roll["code"]) else "new"), stated
    if pd.isna(day) or frame.empty:
        return "new", stated
    _k, anchor = decision_time_anchor(frame, day)
    if anchor < 0:
        return "old", stated
    return ("old" if pd.Timestamp(frame["date"].iloc[min(anchor, len(frame) - 1)]) < roll["first_bar"] else "new"), stated


def target_rows(ledger: pd.DataFrame, roll: dict, window_days: int) -> pd.DataFrame:
    """対象の行（その資産の注文で、判断日が切替の前後 window 日。前の限月を書いている行は、それより後でも）。"""
    if ledger is None or ledger.empty:
        return pd.DataFrame()
    d = ledger[ledger["asset"].astype(str).str.strip().str.upper() == roll["asset"]].copy()
    if d.empty:
        return d
    side = d["side"].map(normalize_side)
    rank = d["rank"].astype(str).str.strip().str.upper()
    rp = pd.to_numeric(d["risk_pct"], errors="coerce")
    d = d[side.isin(["LONG", "SHORT"]) & rank.isin(["A", "B"]) & (rp > 0)]
    day = pd.to_datetime(d["date"], errors="coerce")
    lo, hi = roll["first_bar"] - pd.Timedelta(days=window_days), roll["first_bar"] + pd.Timedelta(days=window_days)
    codes = [stated_contract(t, roll["root"], y.year if pd.notna(y) else 0)
             for t, y in zip(d.get("verification_target", pd.Series("", index=d.index)), day)]
    says_old = pd.Series([stated_is_old(c, roll["code"]) for c in codes], index=d.index)
    return d[day.notna() & (day >= lo) & ((day <= hi) | says_old)]


# --------------------------------------------------------------------------- 測り直し
def remeasure(ledger: pd.DataFrame, record: pd.DataFrame, frame: pd.DataFrame, roll: dict,
              window_days: int = WINDOW_DAYS, simulated_at: str = "") -> list:
    """対象の行を、そろえた足で測り直す。行ごとに、記録・手元の足・そろえた足の結果を返す。"""
    targets = target_rows(ledger, roll, window_days)
    if targets.empty or frame is None or frame.empty:
        return []
    frames = {"old": to_old_terms(frame, roll["first_bar"], roll["gap"]),
              "new": to_new_terms(frame, roll["first_bar"], roll["gap"])}
    rec = {} if record is None or record.empty else {
        str(r["signal_id"]): r for _, r in record.drop_duplicates("signal_id", keep="last").iterrows()}
    out = []
    for _, row in targets.iterrows():
        basis, stated = basis_of(row, frame, roll)
        plain = se.simulate_row(row, frame, simulated_at)
        aligned = se.simulate_row(row, frames[basis], simulated_at)
        recorded = rec.get(str(row.get("signal_id")))
        aligned["asset"] = "%s#%s" % (roll["asset"], basis.upper())
        out.append({"signal_id": str(row.get("signal_id")), "date": str(row.get("date")), "side": plain["side"],
                    "stated": stated, "basis": basis, "plain": plain, "aligned": aligned,
                    "recorded": None if recorded is None else {c: recorded.get(c) for c in recorded.index},
                    "changes": not _same(plain, aligned),
                    "reproduces": recorded is None or _same({c: recorded.get(c) for c in KEY}, plain)})
    return out


def _mark(res: dict, closes: pd.Series):
    """進行中の行の含みR（その足の系列の、最も新しい終値で）。測れなければ None。"""
    fill, risk = pd.to_numeric(res.get("fill_price"), errors="coerce"), pd.to_numeric(res.get("risk_unit"), errors="coerce")
    sign = {"LONG": 1.0, "SHORT": -1.0}.get(str(res.get("side") or "").upper())
    if sign is None or pd.isna(fill) or pd.isna(risk) or risk <= 0 or closes is None or closes.empty:
        return None
    return float(sign * (float(closes.iloc[-1]) - float(fill)) / float(risk))


def _mmdd(v) -> str:
    return _norm(v)[5:10].replace("-", "/")


def describe(res: dict, closes: pd.Series) -> str:
    """1行の結果を1つの文に。"""
    st = str(res.get("status") or "")
    name = STATUS_JA.get(st, st)
    fill = pd.to_numeric(res.get("fill_price"), errors="coerce")
    if pd.isna(fill) or _norm(res.get("fill_date")) == "":
        return name + ("（まだ約定していない）" if st == "open" else "")
    text = "%s 約定 %s @%g" % (name, _mmdd(res.get("fill_date")), float(fill))
    if st in ob.SETTLED and _norm(res.get("exit_date")) != "":
        return text + " → %s @%g %s" % (_mmdd(res.get("exit_date")), round(float(res["exit_price"]), 2), _r(res["r_result"]))
    m = _mark(res, closes)
    return text + ("" if m is None else "（含み %s）" % _r(m))


def roll_section(roll: dict, items: list, frame: pd.DataFrame) -> list:
    """切替1つぶんの本文。"""
    out = ["\n## %s: %s の足から %s（段差 %+g = その1本前の終値での「新しい限月 − 前の限月」。%s）" % (
        roll["asset"], roll["first_bar"].strftime("%Y-%m-%d"), roll["code"] or "限月は記録に無い", roll["gap"], roll["source"])]
    if not items:
        out.append("対象の行なし")
        return out
    closes = {"plain": ob.closes_of(frame),
              "old": ob.closes_of(to_old_terms(frame, roll["first_bar"], roll["gap"])),
              "new": ob.closes_of(to_new_terms(frame, roll["first_bar"], roll["gap"]))}
    n_old = sum(1 for it in items if it["basis"] == "old")
    changed = [it for it in items if it["changes"]]
    out.append("対象 %d 行（判断日 %s〜%s）: 前の限月の値段 %d 行・新しい限月の値段 %d 行 / そろえると結果が変わる行 %d / 記録を再現できない行 %d" % (
        len(items), min(it["date"] for it in items)[5:].replace("-", "/"), max(it["date"] for it in items)[5:].replace("-", "/"),
        n_old, len(items) - n_old, len(changed), sum(1 for it in items if not it["reproduces"])))
    shown = 0
    for it in items:
        m_plain, m_al = _mark(it["plain"], closes["plain"]), _mark(it["aligned"], closes[it["basis"]])
        open_both = it["plain"]["status"] == "open" and it["aligned"]["status"] == "open"
        moved = open_both and m_plain is not None and m_al is not None and abs(m_plain - m_al) >= 0.005
        if not (it["changes"] or moved or not it["reproduces"]):
            continue
        shown += 1
        tag = "変わる" if it["changes"] else ("含みだけ違う" if moved else "同じ")
        out.append("  判断 %s %s｜台帳の限月 %s → %sの値段｜%s%s" % (
            it["date"][5:].replace("-", "/"), it["side"], it["stated"] or "書いていない", BASIS_JA[it["basis"]], tag,
            "" if it["reproduces"] else "｜＊手元の足では記録と同じにならない"))
        if not it["reproduces"] and it["recorded"] is not None:
            out.append("      記録        : %s" % describe(dict(it["recorded"], side=it["side"]), closes["plain"]))
        out.append("      つなぎ足    : %s" % describe(it["plain"], closes["plain"]))
        out.append("      そろえた足  : %s" % describe(it["aligned"], closes[it["basis"]]))
    if shown < len(items):
        out.append("  ほかの %d 行は、そろえても同じ" % (len(items) - shown))
    return out


def aligned_sim(record: pd.DataFrame, items: list) -> pd.DataFrame:
    """記録の表の、測り直した行だけを差し替えた表（週の「確定＋含み」を数えるため）。"""
    if not items:
        return record
    ids = {it["signal_id"] for it in items}
    keep = record[~record["signal_id"].astype(str).isin(ids)]
    repl = pd.DataFrame([it["aligned"] for it in items]).reindex(columns=record.columns)
    return pd.concat([keep.astype(object), repl.astype(object)], ignore_index=True)


def weekly_section(record: pd.DataFrame, alt: pd.DataFrame, frames: dict, alt_frames: dict, weeks: int, context: set) -> list:
    last_bars = [ob.closes_of(f).index[-1] for f in frames.values() if not ob.closes_of(f).empty]
    if not last_bars:
        return ["\n## 週の「確定＋含み」: 価格（data/raw）を読めなかった"]
    as_of = max(last_bars)
    start = as_of.to_period("W-SUN").start_time.normalize() - pd.Timedelta(days=7 * weeks)
    out = ["\n## 週（月曜〜日曜）の「確定＋含み」の変化（定義は src/open_book.py。%s までの値。進行中の週は途中の値）" % as_of.strftime("%Y-%m-%d")]

    def part(sim, group):
        # 測り直した行の asset は「GOLD#OLD」の形。取引しない資産かどうかは、元の資産の名前で決める
        # （そのまま比べると、記録の GOLD は外れて、測り直した GOLD だけが残る。#257 Codex P2）。
        asset = sim["asset"].astype(str).str.strip().str.upper().str.split("#").str[0]
        return sim if group == "全資産" else sim[~asset.isin(context)]

    for group in (("全資産", "取引する資産") if context else ("全資産",)):
        out.append("\n" + group)
        a = ob.weekly_changes(ob.equity_curve(part(record, group), frames, start, as_of)).tail(weeks)
        b = ob.weekly_changes(ob.equity_curve(part(alt, group), alt_frames, start, as_of)).tail(weeks)
        if a.empty or b.empty or len(a) != len(b):
            out.append("  該当なし")
            continue
        for (_, x), (_, y) in zip(a.iterrows(), b.iterrows()):
            def num(v):
                return "出せない" if v != v else _r(v)
            diff = "" if (x["change_r"] != x["change_r"] or y["change_r"] != y["change_r"]) else "（差 %s）" % _r(y["change_r"] - x["change_r"])
            out.append("  %s の週（%s まで）: 記録 %s（うち確定 %s）→ そろえると %s（うち確定 %s）%s" % (
                x["week_start"].strftime("%m/%d"), pd.Timestamp(x["last_day"]).strftime("%m/%d"),
                num(x["change_r"]), num(x["realized_change_r"]), num(y["change_r"]), num(y["realized_change_r"]), diff))
    return out


def report(ledger: pd.DataFrame, record: pd.DataFrame, frames: dict, rolls: list, notes: list,
           weeks: int = 3, window_days: int = WINDOW_DAYS, context=frozenset(DEFAULT_CONTEXT), simulated_at: str = "") -> str:
    out = ["# 限月の切替をまたいだ判断を、そろえた足で測り直す（観測だけ。記録は変えない）"]
    for n in notes:
        out.append("測っていない切替 — " + n)
    all_items, alt_frames = [], dict(frames)
    for roll in rolls:
        frame = frames.get(roll["asset"])
        if frame is None or frame.empty:
            out.append("\n## %s: 価格（data/raw）を読めなかった" % roll["asset"])
            continue
        items = remeasure(ledger, record, frame, roll, window_days, simulated_at)
        out.extend(roll_section(roll, items, frame))
        all_items.extend(items)
        alt_frames["%s#OLD" % roll["asset"]] = to_old_terms(frame, roll["first_bar"], roll["gap"])
        alt_frames["%s#NEW" % roll["asset"]] = to_new_terms(frame, roll["first_bar"], roll["gap"])
    if record is not None and not record.empty:
        out.extend(weekly_section(record, aligned_sim(record, all_items), frames, alt_frames, weeks, set(context)))
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--weeks", type=int, default=3, help="週の「確定＋含み」をさかのぼる週の数（既定 3）")
    ap.add_argument("--window-days", type=int, default=WINDOW_DAYS, help="切替の前後、何日ぶんの判断を対象にするか（既定 14）")
    ap.add_argument("--roll", action="append", default=[], metavar="ASSET:YYYY-MM-DD[:GAP]",
                    help="記録の first_bar（と gap）がまだ空欄の切替を手で渡す。何回でも書ける")
    ap.add_argument("--context-assets", default=",".join(DEFAULT_CONTEXT), help="取引しない資産（カンマ区切り。空なら分けない）")
    ap.add_argument("--ledger", default="data/signal_log.csv", help="判断の台帳")
    ap.add_argument("--sim", default="data/execution_simulation.csv", help="執行シミュレーションの記録")
    ap.add_argument("--contracts", default=str(fc.OUT_CSV), help="限月の記録")
    ap.add_argument("--raw-dir", default="data/raw", help="日足の置き場")
    args = ap.parse_args(argv)
    if args.weeks < 1 or args.window_days < 1:
        ap.error("--weeks と --window-days は 1 以上")
    for p in (args.ledger, args.sim):
        if not Path(p).exists():
            print("読めなかった: %s が無い" % p)
            return 1
    try:
        rolls, notes = rolls_from_record(fc.read_rows(Path(args.contracts)), args.roll)
    except ValueError as e:
        print("読めなかった: %s" % e)
        return 1
    ledger = pd.read_csv(args.ledger, dtype=str, keep_default_na=False)
    record = pd.read_csv(args.sim)
    frames = ob.load_frames(record["asset"].unique(), Path(args.raw_dir)) if "asset" in record.columns else {}
    for roll in rolls:                                      # 記録に行が無い資産の足も読む
        if roll["asset"] not in frames:
            f = load_ohlcv_frame(roll["asset"], Path(args.raw_dir))
            if not f.empty:
                frames[roll["asset"]] = f
    if not frames:
        print("読めなかった: 価格（%s）が無い（先に python src/fetch_market.py）" % args.raw_dir)
        return 1
    context = {a.strip().upper() for a in args.context_assets.split(",") if a.strip()}
    print(report(ledger, record, frames, rolls, notes, args.weeks, args.window_days, context, format_utc(now_utc())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
