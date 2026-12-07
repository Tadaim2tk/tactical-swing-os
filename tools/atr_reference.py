# -*- coding: utf-8 -*-
"""資産ごとの ATR10 を、朝の判断（ChatGPT の日次タスク）が読める表にする。

なぜ要るか（2026-11-27）
------------------------
日次の本文は 2026-11-04 から「SL幅は 1×ATR10 以上」を求めている。ところが 11月の本文は、27 日のうち 20 日で
「ATR10 を計算できない（10日ぶんの四本値を取れない）ので SL は暫定」と書き、10 日はそれを A級にしない理由に挙げていた
（docs/weekly_readout_2026-11-27.md §7.3）。規則だけがあって、計算の材料が渡っていなかった。
2026-11-27 に所有者が「渡す」と決めた（docs/gpt_prompt_changelog.md (23)）。

出すもの
--------
data/atr10_reference.csv（追跡する。朝の判断が読むのは
https://raw.githubusercontent.com/Tadaim2tk/tactical-swing-os/main/data/atr10_reference.csv ）。
1資産1行で、列は asset, as_of, close, atr10, atr10_pct, updated_at_utc, contract, contract_month。

    python src/fetch_market.py        # 価格(data/raw は git 管理外)を先に取る
    python tools/atr_reference.py

数え方（言葉と計算を一致させるための定義）
------------------------------------------
* atr10 = 執行シミュレーションと同じ（src/simulate_execution.py の atr_at_decision）。ある足までの10本の、真の値幅の平均。
  値幅の単位はその資産の価格と同じ（US10Y は利回りの％ポイント）。
* as_of = その計算に使った最後の足の日付。**確定した足だけ**を使う（src/score_prediction_log.py の bar_is_final。
  系列の最後の足は、ラベルの日から2日たつまで確定と認めない。形成途中の足で値幅を名乗らない）。
* close = as_of の足の終値。atr10_pct = atr10 ÷ close × 100。
* contract・contract_month = 先物の4資産（GOLD・WTI・SPX・NASDAQ）だけ。採点に使う系列が**いま指している限月**の符号（GCG27）と
  その月（2027-02）。同じ晩に tools/futures_contracts.py が系列の名前から決めたもの（その写し results/futures_contracts_observed.json を読む）。
  ほかの資産は空欄。**今夜確かめられなかった先物は、前回の行を丸ごと残す**（限月・close・atr10・as_of・updated_at_utc とも前回のまま）。
  計算し直した系列の終値に、前回の限月の名前だけを付けることはしない（限月が替わる前後では、その終値が前回の限月の値とは限らない。
  名前と値段が別の限月になると、読む側の帯・SL・TP が段差のぶんずれる）。前回の行に限月が無ければ、限月の列は空欄で、close は系列の値。
* 先物の close は、**contract の限月の終値**。ふだんは系列の足の終値と同じ。限月が替わった直後の晩だけ、系列の確定した最後の足
  （as_of）がまだ前の限月の値なので、限月別の足の同じ日の終値に置き換える（2026-11-30 の晩の金なら、系列の 11/27 の足は
  12月限の 3639.6、表に出すのは2月限の 3668.5）。限月別の足にその日が無いときは、今夜確かめられなかったときと同じ扱い
  （前回の行を丸ごと残す。前回の行に限月が無ければ限月の列は空欄）にして、警告を出す。
  atr10 は系列の足のまま（値幅は限月が違ってもほぼ同じ。替わった足の真の値幅には段差が1回ぶん入る）。
* updated_at_utc = **その行を最後に計算し直した時刻**。中身（as_of・close・atr10・contract）が前回と同じ行は、前回の時刻のまま残す。
* この表は夜間に作るので、朝の判断の時点では古い。判断時に閉まっていた足と比べて、週5日の資産は1〜2本前、
  暗号資産は0〜1本前で止まっている。読む側は as_of を見ること。
* ある資産の価格を取れなかった・確定した足が 11 本に満たなかった日は、**その資産の行を前回のまま残す**
  （as_of と updated_at_utc が古いままなので、古いことは読めば分かる）。前回の行も無ければ、その資産の行は出さない。
  0 や空欄の行は書かない。
* 1資産も計算できなければ、表に触らずに 1 で終わる。1行も変わらなければ、表を書き換えない。

材料を渡すだけ。採点・執行シミュレーション・提案・配分に入る数は変えない。試験は src/test_atr_reference.py。
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))
from futures_contracts import FUTURES, OBSERVED_JSON  # noqa: E402
from score_prediction_log import _current_utc_date, bar_is_final, load_ohlcv_frame  # noqa: E402
from simulate_execution import ATR_FLOOR_BARS, atr_at_decision  # noqa: E402

# 日次の本文（prompts/tso_daily_signal_log.md）が資産を挙げる順。src/fetch_market.py の ASSETS と同じ集合（試験で確かめる）
ASSET_ORDER = ["GOLD", "BTC", "ETH", "WTI", "USDJPY", "SPX", "NASDAQ", "DXY", "US10Y", "VIX"]
COLUMNS = ["asset", "as_of", "close", "atr10", "atr10_pct", "updated_at_utc", "contract", "contract_month"]
BASE_COLUMNS = COLUMNS[:6]     # 2026-11-27 からの表の列。前回の表がこの形でも読む（限月の列は空欄として）
OUT_CSV = Path("data/atr10_reference.csv")
RAW_DIR = Path("data/raw")


def _sig(value: float, digits: int) -> float:
    """有効数字で丸める（資産ごとに桁が違う。NASDAQ は 1000 台、US10Y は 0.06 台）。"""
    return float(f"{value:.{digits}g}")


def last_final_index(frame: pd.DataFrame, today: pd.Timestamp) -> int:
    """確定した最後の足の位置。無ければ -1。確定していないのは系列の末尾だけなので、後ろから探す。"""
    for i in range(len(frame) - 1, -1, -1):
        if bar_is_final(frame, i, today):
            return i
    return -1


def compute_row(asset: str, frame: pd.DataFrame, today: pd.Timestamp):
    """1資産の行（as_of・close・atr10・atr10_pct）。計算できなければ None。"""
    if frame is None or frame.empty:
        return None
    i = last_final_index(frame, today)
    if i < ATR_FLOOR_BARS:          # 10本の真の値幅には、その前の足の終値を入れて 11 本要る
        return None
    atr = atr_at_decision(frame, i)
    close = float(frame.iloc[i]["close"])
    if not (atr == atr and atr > 0 and close == close and close > 0):
        return None
    return {"asset": asset, "as_of": pd.Timestamp(frame.iloc[i]["date"]).strftime("%Y-%m-%d"),
            "close": _sig(close, 6), "atr10": _sig(atr, 5), "atr10_pct": round(atr / close * 100, 2),
            "contract": "", "contract_month": ""}


def read_observed(path: Path, today: pd.Timestamp) -> dict:
    """同じ晩に tools/futures_contracts.py が書いた観測の写し（資産 → 限月と、限月別の足の終値）。読めなければ空。

    写しの日付（observed_at_utc の日）が今日（UTC）でなければ使わない（前の晩の写しで、今夜の限月を名乗らない）。
    """
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        when = pd.Timestamp(str(data["observed_at_utc"]))
        if when.tzinfo is not None:
            when = when.tz_convert("UTC").tz_localize(None)
        assets = data["assets"]
    except (OSError, ValueError, KeyError, TypeError):
        return {}
    if not isinstance(assets, dict) or when.normalize() != pd.Timestamp(today).normalize():
        return {}
    return {str(a).strip().upper(): v for a, v in assets.items() if isinstance(v, dict)}


def with_contract(row: dict, obs, old, notes=None):
    """先物の行に、限月の列と、その限月の終値を入れる。obs は今夜の観測（無ければ None）、old は前回の表の行（無ければ None）。

    限月の名前と close が同じ限月のものだと確かめられたときだけ、両方を入れた行を返す。確かめられないとき
    （今夜の観測が無い／限月別の足に as_of の日の終値が無い）は、名前と値段を組にして出さない:
    前回の行に限月があれば None を返し（呼ぶ側が前回の行を丸ごと残す）、無ければ限月の列を空欄にした行を返す。
    """
    notes = notes if notes is not None else []
    asset = row["asset"]
    if obs is None:
        why = "今夜は限月を確かめられなかった"
    else:
        own = (obs.get("own_close") or {}).get(row["as_of"])
        try:
            own = float(own)
        except (TypeError, ValueError):
            own = float("nan")
        if own == own and own > 0:
            row["contract"], row["contract_month"] = str(obs.get("code") or ""), str(obs.get("contract_month") or "")
            row["close"] = _sig(own, 6)
            row["atr10_pct"] = round(row["atr10"] / row["close"] * 100, 2)
            return row
        why = f"限月別の足（{obs.get('code') or '?'}）に {row['as_of']} の終値が無い"
    kept = str((old or {}).get("contract") or "")
    if kept:
        # 限月の名前を、どの限月の値か確かめていない系列の終値に付けない。前回の行（名前と値段がそろっている）を丸ごと残す。
        notes.append(f"{asset}: {why}。前回の行を丸ごと残す（{kept}・as_of={old.get('as_of')}。atr10 と close も前回のまま）")
        return None
    notes.append(f"{asset}: {why}。限月の列は空欄（close は系列の値。どの限月の値かは書いていない）")
    return row


def read_previous(path: Path) -> dict:
    """前回の表を、資産 → 行（文字列のまま）で返す。読めなければ空。"""
    if not path.exists():
        return {}
    try:
        df = pd.read_csv(path, dtype=str, keep_default_na=False)
    except (pd.errors.EmptyDataError, OSError):
        return {}
    if not set(BASE_COLUMNS).issubset(df.columns):
        return {}
    for c in COLUMNS:
        if c not in df.columns:
            df[c] = ""          # 限月の列が無かった頃の表
    return {str(r["asset"]).strip().upper(): {c: str(r[c]) for c in COLUMNS} for _, r in df.iterrows()}


def _same(new: dict, old: dict) -> bool:
    try:
        return (new["as_of"] == old["as_of"] and float(new["close"]) == float(old["close"])
                and float(new["atr10"]) == float(old["atr10"])
                and str(new.get("contract") or "") == str(old.get("contract") or "")
                and str(new.get("contract_month") or "") == str(old.get("contract_month") or ""))
    except (KeyError, TypeError, ValueError):
        return False


def build(frames: dict, previous: dict, today: pd.Timestamp, now_utc: str, observed: dict | None = None, notes=None):
    """表の行と、資産ごとの扱い（computed / unchanged / kept_previous / kept_unverified / missing）を返す。

    observed は今夜の限月の観測（read_observed の結果）。先物で今夜の観測が無く、前回の行に限月があるときは、前回の行を丸ごと残す
    （kept_unverified）。notes に、限月まわりの知らせを足す。
    """
    rows, state = [], {}
    observed = observed or {}
    for asset in ASSET_ORDER:
        new = compute_row(asset, frames.get(asset), today)
        old = previous.get(asset)
        if new is not None and asset in FUTURES:
            new = with_contract(new, observed.get(asset), old, notes)
            if new is None:
                rows.append(dict(old))
                state[asset] = "kept_unverified"
                continue
        if new is None:
            if old is not None:
                rows.append(dict(old))
                state[asset] = "kept_previous"
            else:
                state[asset] = "missing"
            continue
        if old is not None and _same(new, old):
            rows.append(dict(old))
            state[asset] = "unchanged"
            continue
        rows.append({"asset": asset, "as_of": new["as_of"], "close": repr(new["close"]), "atr10": repr(new["atr10"]),
                     "atr10_pct": f"{new['atr10_pct']:.2f}", "updated_at_utc": now_utc,
                     "contract": new["contract"], "contract_month": new["contract_month"]})
        state[asset] = "computed"
    return pd.DataFrame(rows, columns=COLUMNS), state


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raw-dir", default=str(RAW_DIR), help="日足の置き場")
    ap.add_argument("--out", default=str(OUT_CSV), help="表の書き先")
    ap.add_argument("--observed", default=str(OBSERVED_JSON),
                    help="今夜の限月の観測の写し（tools/futures_contracts.py が書く。無ければ、限月のある先物の行は前回のまま残す）")
    args = ap.parse_args(argv)
    raw_dir, out = Path(args.raw_dir), Path(args.out)

    frames = {a: load_ohlcv_frame(a, raw_dir) for a in ASSET_ORDER}
    previous = read_previous(out)
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    today = _current_utc_date()
    notes = []
    table, state = build(frames, previous, today, now_utc, read_observed(Path(args.observed), today), notes)

    fresh = [a for a, s in state.items() if s in ("computed", "unchanged")]
    for asset in ASSET_ORDER:
        row = table[table["asset"] == asset]
        detail = "" if row.empty else f" as_of={row.iloc[0]['as_of']} atr10={row.iloc[0]['atr10']} ({row.iloc[0]['atr10_pct']}%)"
        if not row.empty and row.iloc[0]["contract"]:
            detail += f" close={row.iloc[0]['close']} contract={row.iloc[0]['contract']}"
        print(f"{asset}: {state[asset]}{detail}")
    for line in notes:
        print(f"::warning::{line}")
    if not fresh:
        print("::error::ATR10 を1資産も計算できなかった（価格が無いか、確定した足が足りない）。表は書き換えていない。")
        return 1
    stale = [a for a, s in state.items() if s == "kept_previous"]
    missing = [a for a, s in state.items() if s == "missing"]
    if stale:
        print(f"::warning::計算できず、前回の行を残した資産: {', '.join(stale)}（as_of が古い）")
    if missing:
        print(f"::warning::計算できず、前回の行も無いので表に無い資産: {', '.join(missing)}")
    if not any(s == "computed" for s in state.values()) and out.exists():
        print("変わった行は無い。表は書き換えていない。")
        return 0
    out.parent.mkdir(parents=True, exist_ok=True)
    table.to_csv(out, index=False, lineterminator="\n")
    print(f"wrote {out}（{len(table)} 行。計算し直した {sum(s == 'computed' for s in state.values())} 行）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
