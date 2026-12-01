# -*- coding: utf-8 -*-
"""先物の系列が「いま指している限月」を毎晩記録する（観測だけ）。

なぜ要るか（2026-12-01）
------------------------
採点・執行シミュレーション・ATR10 の表が使う先物の系列（Yahoo の GC=F・CL=F・ES=F・NQ=F）は、限月をつないだ足で、
継ぎ目の段差を調整していない。指す限月が替わった日をまたぐ判断は、帯・SL・TP の水準が段差のぶんずれる。
2026-11-30 の足から金は 12月限 → 2月限に替わり、11/27 の終値で 28.9（0.79%）の段差が入った。日次の本文は「12月限を基準」の
ままで、気付いたのは、ATR10 の表の値が版ごとに違うのを人が見比べたときだった（docs/gpt_prompt_changelog.md (23) の
2026-12-01 の記録）。替わった晩に、記録が残るようにする。

出すもの
--------
data/futures_contracts.csv（追跡する）。資産ごとに、指す限月が替わるたびに1行足す。列は
asset, ticker, contract, contract_month, first_bar, gap, gap_pct, observed_at_utc。

    python tools/futures_contracts.py           # 記録する（替わっていなければ、何も書かない）
    python tools/futures_contracts.py --show    # 記録せずに、いまの状態と、直近の足がその限月の足と一致するかを出す

数え方（言葉と計算を一致させるための定義）
------------------------------------------
* contract = 系列がいま指している限月の、限月別の銘柄コード（例: GCG27.CMX）。Yahoo が系列に付けている名前（"Gold Feb 27"）の
  末尾の月と年から組み立てる。contract_month はその月（2027-02）。
* 「足が一致する」= 同じ日付の、系列の足と限月別の足で、四本値が全部同じ（相対差 1e-6 以内）。**確定した足だけ**を比べる
  （src/score_prediction_log.py の bar_is_final。系列の最後の足は、ラベルの日から2日たつまで使わない）。
* first_bar = 系列の足が、その限月の足と一致しはじめた最初の日付。確定した最後の足から、一致が続くかぎりさかのぼって決める。
  次のときは空欄: (a) 取った窓（約3か月）の端まで一致が続いた（それより前から。いつからかは、この窓からは分からない）。
  (b) 確定した最後の足がまだ一致しない（指す限月は替わったが、その限月の確定した足がまだ系列に入っていない）。
  (c) 限月別の足を取れなかった。(b)(c) は、分かった晩に同じ行を埋める。
* gap = first_bar の1本前の足での（その限月の終値 − 系列の終値）。系列に入った段差の大きさで、相場の動きではない。
  gap_pct は、系列の終値に対する％。(b) のときは、確定した最後の足で測る。段差が窓の中に見つからないときは空欄。
* observed_at_utc = その行を書いた時刻（替わったことに気付いた時刻。替わった時刻ではない）。
* 週末をまたいだ足は、取るたびに値が違うことがある（2026-11-27 の金の足は、土曜と日曜の取得で12月限の値と2月限の値が
  入れ替わった）。ここに書くのは、その晩に取った足で見えたこと。

観測だけ。採点・執行シミュレーション・提案・配分・朝の判断が読む表に入る数は変えない。試験は src/test_futures_contracts.py。
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from score_prediction_log import _current_utc_date, bar_is_final  # noqa: E402

# 資産: (系列の銘柄, 限月別の銘柄の頭, 取引所の接尾辞)。src/fetch_market.py の ASSETS のうち先物の4つ（試験で確かめる）
FUTURES = {
    "GOLD": ("GC=F", "GC", "CMX"),
    "WTI": ("CL=F", "CL", "NYM"),
    "SPX": ("ES=F", "ES", "CME"),
    "NASDAQ": ("NQ=F", "NQ", "CME"),
}
# 限月の月の符号（取引所の決まり）
MONTH_CODES = {"Jan": ("F", 1), "Feb": ("G", 2), "Mar": ("H", 3), "Apr": ("J", 4), "May": ("K", 5), "Jun": ("M", 6),
               "Jul": ("N", 7), "Aug": ("Q", 8), "Sep": ("U", 9), "Oct": ("V", 10), "Nov": ("X", 11), "Dec": ("Z", 12)}
COLUMNS = ["asset", "ticker", "contract", "contract_month", "first_bar", "gap", "gap_pct", "observed_at_utc"]
OUT_CSV = Path("data/futures_contracts.csv")
# 今夜の観測の写し（追跡しない。results/*.json は .gitignore）。同じ晩に ATR10 の表（tools/atr_reference.py）が読む
OBSERVED_JSON = Path("results/futures_contracts_observed.json")
OWN_CLOSE_DAYS = 15     # 写しに入れる、限月別の足の終値の本数（確定した足の新しいほうから）
PERIOD = "3mo"
REL_TOL = 1e-6
_NAME = re.compile(r"\b(" + "|".join(MONTH_CODES) + r")\s+(\d{2})\s*$")


def parse_short_name(name) -> tuple | None:
    """系列の名前（"Gold Feb 27"）の末尾から (符号と年 "G27", 月 "2027-02") を返す。読めなければ None。"""
    m = _NAME.search(str(name or ""))
    if not m:
        return None
    code, month = MONTH_CODES[m.group(1)]
    return f"{code}{m.group(2)}", f"20{m.group(2)}-{month:02d}"


def fetch(ticker: str) -> tuple:
    """(足, 名前)。足は {日付 "YYYY-MM-DD": (始値, 高値, 安値, 終値)}。四本値のどれかが欠けた日は入れない。"""
    import yfinance as yf     # 試験は網を使わない（fetch を差し替える）。ここでだけ読み込む

    tk = yf.Ticker(ticker)
    frame = tk.history(period=PERIOD, interval="1d", auto_adjust=False)
    bars = {}
    for idx, row in frame.iterrows():
        vals = [row.get("Open"), row.get("High"), row.get("Low"), row.get("Close")]
        if any(pd.isna(v) for v in vals):
            continue
        bars[pd.Timestamp(idx).strftime("%Y-%m-%d")] = tuple(float(v) for v in vals)
    meta = tk.history_metadata or {}
    return bars, str(meta.get("shortName") or "")


def final_dates(dates, today: pd.Timestamp) -> list:
    """確定した足の日付（古い順）。決め方は採点と同じ bar_is_final。"""
    frame = pd.DataFrame({"date": pd.to_datetime(sorted(dates))})
    return [d.strftime("%Y-%m-%d") for i, d in enumerate(frame["date"]) if bar_is_final(frame, i, today)]


def _same(cont: dict, own: dict, day: str):
    """その日の系列の足と限月別の足が一致するか。限月別の足が無い日は None（比べられない）。"""
    if day not in own:
        return None
    return all(abs(a - b) <= REL_TOL * max(1.0, abs(b)) for a, b in zip(cont[day], own[day]))


def compare(cont: dict, own: dict, finals: list) -> dict:
    """系列の確定した足を、限月別の足と比べる。返すのは first_bar・gap・gap_pct（どれも文字。分からなければ空）と、
    matched（日付 → True/False/None。--show 用）。"""
    matched = {d: _same(cont, own, d) for d in finals}
    run, boundary = [], None
    for day in reversed(finals):
        if matched[day] is True:
            run.append(day)
            continue
        if matched[day] is False:
            boundary = day          # 一致しない最後の足 = 段差の直前の足
        break                        # None（比べられない日）に当たったら、そこから先は決めない
    first_bar = run[-1] if (run and boundary is not None) else ""
    gap = gap_pct = ""
    if boundary is not None:
        diff = own[boundary][3] - cont[boundary][3]
        gap = repr(float(f"{diff:.5g}"))      # 有効数字5桁（配られる終値は単精度で、3639.6 が 3639.6001 になっている）
        gap_pct = repr(round(diff / cont[boundary][3] * 100, 2)) if cont[boundary][3] else ""
    # run_start = 一致が続いている並びの最初の日付（段差が見つからなくても入る。first_bar は段差が見つかったときだけ）
    return {"first_bar": first_bar, "gap": gap, "gap_pct": gap_pct, "matched": matched, "run_start": run[-1] if run else ""}


def observe(asset: str, today: pd.Timestamp, fetch_fn=fetch) -> dict:
    """1資産ぶん。系列の名前から限月を決め、限月別の足と比べる。系列を読めない・名前から限月を読めないときは例外。"""
    ticker, root, exch = FUTURES[asset]
    cont, name = fetch_fn(ticker)
    parsed = parse_short_name(name)
    if parsed is None:
        raise ValueError(f"系列の名前から限月を読めない: {name!r}")
    code, month = parsed
    symbol = f"{root}{code}.{exch}"
    finals = final_dates(list(cont), today)
    if not finals:
        raise ValueError("確定した足が無い")
    try:
        own, _ = fetch_fn(symbol)
        own_error = "" if own else "足が0本"
    except Exception as exc:  # noqa: BLE001 - 指す限月は名前から分かっている。足が取れなくても、替わったことは記録する
        own, own_error = {}, str(exc)
    out = {"asset": asset, "ticker": ticker, "contract": symbol, "contract_month": month, "last_final": finals[-1],
           "own_error": own_error,
           # 限月別の足の終値（確定した足の日付だけ。新しいほうから OWN_CLOSE_DAYS 本）。ATR10 の表が、限月の列と同じ限月の
           # 終値を出すのに使う（替わった直後は、系列の確定した最後の足がまだ前の限月の値）
           "own_close": {d: own[d][3] for d in finals[-OWN_CLOSE_DAYS:] if d in own}}
    out.update(compare(cont, own, finals))
    return out


def describe(ob: dict) -> str:
    head = f"{ob['asset']}: {ob['ticker']} は {ob['contract']}（{ob['contract_month']}）を指している。"
    if ob["own_error"]:
        return head + f"限月別の足を取れない（{ob['own_error']}）ので、いつからかは分からない"
    if ob["first_bar"]:
        return head + f"系列の足がこの限月と一致するのは {ob['first_bar']} から。その1本前の足での段差は {ob['gap']}（{ob['gap_pct']}%）"
    if ob["gap"]:
        return head + (f"確定した最後の足（{ob['last_final']}）は、まだこの限月の足と一致しない。"
                       f"その足での段差は {ob['gap']}（{ob['gap_pct']}%）")
    if ob["run_start"] and all(m is True for m in ob["matched"].values()):
        return head + "取った窓の端まで、系列の足はこの限月と一致している（替わったのは窓より前）"
    if ob["run_start"]:
        return head + f"系列の足は {ob['run_start']} からこの限月と一致している。その前の足は、限月別の足が無くて比べられない"
    return head + f"確定した最後の足（{ob['last_final']}）に、限月別の足が無い。比べられない"


def read_rows(path: Path) -> list:
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as fh:
        return [{c: (r.get(c) or "") for c in COLUMNS} for r in csv.DictReader(fh)]


def to_csv(rows: list) -> str:
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue()


def observed_payload(observations: list, now_utc: str) -> dict:
    """今夜の観測の写し（ATR10 の表が読む形）。code は限月別の銘柄の、取引所の接尾辞を除いた部分（GCG27）。"""
    return {"observed_at_utc": now_utc,
            "assets": {ob["asset"]: {"contract": ob["contract"], "code": ob["contract"].split(".")[0],
                                     "contract_month": ob["contract_month"], "last_final": ob["last_final"],
                                     "own_error": ob["own_error"], "own_close": dict(ob.get("own_close") or {})}
                       for ob in observations}}


def update_record(rows: list, observations: list, now_utc: str) -> tuple:
    """前の記録に今夜の観測を重ねる。返すのは (新しい行, 知らせ)。行は書いた順（古い → 新しい）。

    * その資産の記録が無い → 1行足す（初めて見た）。
    * 最後に書いた限月と違う → 1行足す（替わった）。
    * 同じ限月で、前は空欄だった first_bar・gap が今夜は分かる → その行を埋める（observed_at_utc は気付いた時刻のまま）。
    * それ以外は触らない。一度書いた first_bar・gap は書き換えない。
    """
    out, notes = [dict(r) for r in rows], []
    for ob in observations:
        last = next((r for r in reversed(out) if r["asset"] == ob["asset"]), None)
        if last is None or last["contract"] != ob["contract"]:
            out.append({"asset": ob["asset"], "ticker": ob["ticker"], "contract": ob["contract"],
                        "contract_month": ob["contract_month"], "first_bar": ob["first_bar"], "gap": ob["gap"],
                        "gap_pct": ob["gap_pct"], "observed_at_utc": now_utc})
            notes.append(f"{ob['asset']}: 初めて記録した（{ob['contract']}）" if last is None else
                         f"{ob['asset']}: 指す限月が替わった（{last['contract']} → {ob['contract']}）")
            continue
        filled = []
        if not last["first_bar"] and ob["first_bar"]:
            last["first_bar"] = ob["first_bar"]
            filled.append(f"first_bar={ob['first_bar']}")
        if not last["gap"] and ob["gap"]:
            last["gap"], last["gap_pct"] = ob["gap"], ob["gap_pct"]
            filled.append(f"gap={ob['gap']}")
        if filled:
            notes.append(f"{ob['asset']}: {ob['contract']} の行を埋めた（{'・'.join(filled)}）")
    return out, notes


def main(argv=None, fetch_fn=None) -> int:
    ap = argparse.ArgumentParser(description="先物の系列がいま指している限月を記録する（観測だけ）")
    ap.add_argument("--show", action="store_true", help="記録せずに、いまの状態と直近の足の一致を出す")
    ap.add_argument("--observed-out", default=str(OBSERVED_JSON),
                    help="今夜の観測の写しの書き先（ATR10 の表が読む。追跡しない。空文字なら書かない）")
    args = ap.parse_args(argv)
    today = _current_utc_date()
    fetch_fn = fetch_fn or fetch
    observations = []
    for asset in FUTURES:
        try:
            ob = observe(asset, today, fetch_fn)
        except Exception as exc:  # noqa: BLE001 - 1資産の失敗で残りを止めない
            print(f"WARN: {asset} を確かめられない: {exc}")
            continue
        observations.append(ob)
        print(describe(ob))
        if args.show:
            marks = {True: "○", False: "×", None: "－"}
            tail = list(ob["matched"].items())[-10:]
            print("   直近の確定した足（○ 一致／× 一致しない／－ 限月別の足が無い）: "
                  + " ".join(f"{d[5:]}{marks[m]}" for d, m in tail))
    observed_out = Path(args.observed_out) if args.observed_out else None
    if not observations:
        print("どの先物も確かめられなかった。記録には触らない")
        if observed_out is not None and not args.show and observed_out.exists():
            observed_out.unlink()          # 前の晩の写しを、今夜のものとして読ませない
        return 1
    if args.show:
        return 0
    rows = read_rows(OUT_CSV)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if observed_out is not None:
        observed_out.parent.mkdir(parents=True, exist_ok=True)
        observed_out.write_text(json.dumps(observed_payload(observations, now), ensure_ascii=False, indent=1) + "\n",
                                encoding="utf-8")
    new_rows, notes = update_record(rows, observations, now)
    for line in notes:
        print("記録: " + line)
    if to_csv(new_rows) == to_csv(rows) and OUT_CSV.exists():
        print("記録は変わらない")
        return 0
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    OUT_CSV.write_text(to_csv(new_rows), encoding="utf-8")
    print(f"wrote {OUT_CSV}（{len(new_rows)} 行）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
