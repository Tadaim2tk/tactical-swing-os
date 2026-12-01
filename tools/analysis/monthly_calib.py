#!/usr/bin/env python3
"""月次較正の実測パート（毎月同じ物差しで出す。2026-10 の手書き版 monthly_calib_2026_10.py を一般化）。

    python tools/analysis/monthly_calib.py --month 2026-10                     # 標準出力
    python tools/analysis/monthly_calib.py --month 2026-10 --write docs/x.md   # 草稿を書く

出すもの（節番号は 2026-10 の文書と同じ並び）:
  0 売買頻度（月別の注文・見立て、ALERT 区間）
  1 SL: 月別の SL率と合計R、申告SL幅÷ATR10 の月別中央値、併走 atr_floor の差
    （ATR10 は執行シミュレーションと同じ関数で、判断時に閉まっていた足までの10本）
  2 regime 6語の遵守率と月別分布
  3 主役の申告 vs 機械判定 LEADER_V1、申告主役への判断の成績
  4 週次 crypto 予測の検算（期日終値、予測時の価格は実行前に閉じた土曜終値）
  5 invalidation fired の時系列（手遅れ / 降りられた / 未約定 / 発動日が幅でしか分からない）
  6 併走観測 chase / half_exit / forgone（2026-09-09 以降）
  7 win_prob の較正（月別）
  8 対象月の介入の前後14日
数値の採否・ルール変更は書かない。それは人間の仕事（文書末尾の「決定待ち」）。
価格系列(data/raw)が無い環境では ATR を使う節を「計算できず」と書いて続行する。そのときは草稿の先頭に、欠けている資産と、
空になる節を書く（2026-12-01 の月次は、価格系列の無い環境で作られた草稿が、先頭に何の印も無いまま PR された）。
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[2] / "src"))
import throughput_metrics as tm  # noqa: E402
from score_prediction_log import decision_time_anchor, load_ohlcv_frame  # noqa: E402
from simulate_execution import atr_at_decision  # noqa: E402

ASSETS = ["GOLD", "BTC", "ETH", "WTI", "USDJPY", "SPX", "NASDAQ", "DXY", "US10Y", "VIX"]
FINAL = {"filled_sl", "filled_tp1", "filled_time_exit"}
VOC = {"RISK_ON", "RISK_OFF", "NEUTRAL", "MIXED", "EVENT", "UNKNOWN"}
TRACK_START = pd.Timestamp("2026-09-09")


def _read(root: Path, rel: str, parse_dates=None) -> pd.DataFrame:
    p = root / rel
    if not p.exists() or p.stat().st_size == 0:
        return pd.DataFrame()
    try:
        return pd.read_csv(p, parse_dates=parse_dates)
    except Exception:
        return pd.DataFrame()


def _num(df: pd.DataFrame, cols) -> pd.DataFrame:
    for c in cols:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")
    return df


def _md(df: pd.DataFrame, empty: str = "_該当なし_") -> str:
    if df is None or len(df) == 0:
        return empty
    df = df.copy()
    if isinstance(df.index, pd.MultiIndex) or df.index.name is not None or not isinstance(df.index, pd.RangeIndex):
        df = df.reset_index()
    cols = [str(c) for c in df.columns]
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        cells = []
        for v in r.tolist():
            if isinstance(v, float):
                cells.append("" if np.isnan(v) else f"{v:.3g}" if abs(v) < 1 and v != 0 else f"{v:.2f}".rstrip("0").rstrip("."))
            else:
                cells.append(str(v))
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


class Prices:
    def __init__(self, root: Path):
        self.root = root
        self.cache: dict[str, pd.DataFrame | None] = {}
        self.ohlcv: dict[str, pd.DataFrame] = {}

    def get(self, asset: str) -> pd.DataFrame | None:
        if asset in self.cache:
            return self.cache[asset]
        p = self.root / "data" / "raw" / f"{asset}.csv"
        if not p.exists():
            self.cache[asset] = None
            return None
        df = pd.read_csv(p)
        df.columns = [c.lower() for c in df.columns]
        dc = [c for c in df.columns if "date" in c or "time" in c]
        if not dc or not {"open", "high", "low", "close"}.issubset(df.columns):
            self.cache[asset] = None
            return None
        df["date"] = pd.to_datetime(df[dc[0]], errors="coerce").dt.tz_localize(None).dt.normalize()
        df = df.dropna(subset=["date"]).sort_values("date").drop_duplicates("date")
        if asset not in ("BTC", "ETH"):
            df = df[df["date"].dt.day_of_week < 5]
        self.cache[asset] = df.set_index("date")[["open", "high", "low", "close"]]
        return self.cache[asset]

    def atr10_at_decision(self, asset: str, day: pd.Timestamp) -> float:
        """判断時(07:00 JST)に閉まっていた足までの10本の ATR。執行シミュレーションの atr_floor と同じ関数で出す。

        初版(atr10_before)は「日付が判断日より前の足」で切っていた。週5日の資産はそれで判断時に閉まっている足と一致するが、
        暗号資産の UTC 日足は、前日のラベルの足が 09:00 JST に閉じるので、判断の2時間後までの値動きを含む。
        執行シミュレーション・採点・sl_width_vs_atr.py は decision_time_anchor(暗号資産は1本手前)で切っており、
        月次だけが別の10本を見ていた(2026-11-25。暗号資産の 54 注文で ATR が −22%〜+19% 違った)。
        写しを持つと片方だけずれるので、ここでは測り方を持たず、同じ関数を呼ぶ。
        """
        if asset not in self.ohlcv:
            self.ohlcv[asset] = load_ohlcv_frame(asset, raw_dir=self.root / "data" / "raw")
        o = self.ohlcv[asset]
        if o.empty or pd.isna(day):
            return np.nan
        _k, anchor_idx = decision_time_anchor(o, day)
        return atr_at_decision(o, anchor_idx)


# 価格系列の最後の足が、対象月の最後の注文日よりこれ以上前なら「古い」と数える。
# 休場をはさんでも、隣り合う足は 4 日までしか空かない（木曜が祝日で金曜から月曜、など）。5 日以上は休場では説明できない。
PRICE_STALE_DAYS = 5


def price_gaps(prices: Prices, led: pd.DataFrame, target: pd.Period, crypto_predictions: bool, refetch_failed=None) -> dict:
    """価格系列(data/raw)の欠けを数える。草稿の先頭の注意書きと、呼んだ側の警告に使う。

    needed         = 価格を使う資産。§1（SL幅÷ATR10）と §5（invalidation の分類）は台帳で注文になった資産、§4 は BTC。
                     価格を取っている資産（ASSETS = src/fetch_market.py が取る10資産）の中だけで数える。台帳には、いまは
                     取っていない資産の注文が残っている（2026-06 の QQQ が1行）。その行は前から測れておらず、今回の欠けではない。
    missing        = ファイルが無い・読めない資産（0 バイトや壊れたファイルを含む）。その資産のぶんは節が空になる。
    stale          = 最後の足が、対象月の最後の注文日（注文が無い月は月末）より PRICE_STALE_DAYS 日以上前の資産と、その最後の足の日付。
                     その資産の月末の ATR10 は、古い足の10本で出てしまう（空にはならないので、数字を見ても気付けない）。
    refetch_failed = 呼んだ側が今回の実行で取り直せなかったと言った資産のうち、needed に入るもの（前に取った写しを使った）。
    """
    orders = led[led["order"]]
    needed = sorted((set(orders["asset"].dropna().astype(str)) & set(ASSETS)) | ({"BTC"} if crypto_predictions else set()))
    in_month = orders[orders["month"] == target]["date"]
    ref = in_month.max() if len(in_month) else target.end_time.normalize()
    missing, stale = [], {}
    for a in needed:
        try:
            p = prices.get(a)
        except Exception:  # 0 バイトのファイル・壊れたファイル。ここは節の外なので、例外を出すと草稿そのものが出なくなる
            p = None       # 読めないものは「無い」と数える（節の中では、これまでどおり節ごとに「計算できず」になる）
        if p is None or p.empty:
            missing.append(a)
        elif p.index.max() <= ref - pd.Timedelta(days=PRICE_STALE_DAYS):
            stale[a] = p.index.max().date().isoformat()
    return {"needed": needed, "missing": missing, "stale": stale, "ref": pd.Timestamp(ref).date().isoformat(),
            "refetch_failed": sorted((set(refetch_failed or []) & set(needed)) - set(missing))}


def price_gap_lines(gaps: dict, month: str) -> list:
    """price_gaps の結果を、草稿の先頭に置く注意書きにする。欠けが無ければ空のリスト。"""
    if not (gaps["missing"] or gaps["stale"] or gaps["refetch_failed"]):
        return []
    lines = ["**注意: この草稿は、価格系列（data/raw）が欠けたまま作られた。下の資産のぶんは、数字が空か、古い足で計算されている。**", ""]
    if gaps["missing"]:
        lines.append(f"- 価格系列が無い資産: {', '.join(gaps['missing'])}")
    if gaps["stale"]:
        lines.append("- 価格系列が古い資産（最後の足の日付）: " + ", ".join(f"{a}（{d}）" for a, d in gaps["stale"].items())
                     + f"。対象月の最後の注文日は {gaps['ref']}")
    if gaps["refetch_failed"]:
        lines.append(f"- 今回の実行で取り直せなかった資産（前に取った写しを使った）: {', '.join(gaps['refetch_failed'])}")
    lines += ["- 影響を受ける節: §1 の「申告SL幅÷ATR10」、§4 の機械判定、§5 の分類",
              f"- 直し方: 価格を取れる環境で `python tools/monthly_calibration_run.py --month {month} --no-extend --docs` を回し直す"
              "（この道具は、数字を出す前に `src/fetch_market.py` で価格系列を取り直す）", ""]
    return lines


def fire_window_start(checks: pd.DataFrame, signal_id: str, check_date: pd.Timestamp, signal_date: pd.Timestamp) -> pd.Timestamp:
    """fired と答えた確認について、「これより後に発動した」と言える日を返す。

    同じ判断への、これより前の確認のうち、最後に not_fired と答えた日。無ければ判断日。
    unknown は「まだ発動していない」の証拠にならないので、幅を縮めない。
    """
    prior = checks[(checks["signal_id"] == signal_id) & (checks["check_date"] < check_date)
                   & (checks["invalidation_fired"] == "not_fired")]
    return prior["check_date"].max() if len(prior) else signal_date


def build(root: Path, month: str, refetch_failed=None) -> tuple[str, dict]:
    """対象月 (YYYY-MM) の草稿 markdown と、節ごとの数値 dict を返す。

    refetch_failed は、呼んだ側が今回の実行で取り直せなかった価格系列の資産名（tools/monthly_calibration_run.py が渡す。
    直接呼ぶときは None）。草稿の先頭の注意書きに出すだけで、数字の出し方は変えない。
    """
    target = pd.Period(month, freq="M")
    led = _read(root, "data/signal_log.csv")
    sim = _read(root, "data/execution_simulation.csv")
    sc = _read(root, "data/prediction_log_scores.csv")
    R: dict = {"month": month}
    out: list[str] = [f"# 月次較正 {month}（草稿・機械生成 {date.today().isoformat()}）", "",
                      "数値は `tools/analysis/monthly_calib.py` が台帳・サイドカー・執行シミュレーション・遡及コーパスから出したもの。",
                      "**採否と結論は人間が書く**（末尾「決定待ち」）。節の並びは docs/monthly_calibration_2026-10.md と同じ。", ""]

    def section(title: str, fn):
        out.append(f"## {title}")
        out.append("")
        try:
            fn()
        except Exception as e:  # 節ごとに隔離。草稿は必ず出す
            out.append(f"_計算できず: {type(e).__name__}: {e}_")
            R.setdefault("errors", []).append(f"{title}: {e}")
        out.append("")

    if led.empty:
        out.append("_台帳 data/signal_log.csv が空。何も計算できない。_")
        return "\n".join(out), R
    led["date"] = pd.to_datetime(led["date"], errors="coerce")
    led = led.dropna(subset=["date"])
    _num(led, ["entry_low", "entry_high", "sl", "tp1", "rr", "win_prob", "expected_r", "risk_pct"])
    led["side_n"] = led["side"].astype(str).replace({"LONG": "BUY", "SHORT": "SELL"})
    led["order"] = led["rank"].isin(["A", "B"]) & led["side_n"].isin(["BUY", "SELL"])
    led["month"] = led["date"].dt.to_period("M")
    if not sim.empty:
        sim["date"] = pd.to_datetime(sim["date"], errors="coerce")
        sim["month"] = sim["date"].dt.to_period("M")
    if not sc.empty:
        sc["date"] = pd.to_datetime(sc["date"], errors="coerce")
    prices = Prices(root)
    # 価格系列が欠けたまま作った草稿は、先頭でそう言う（節の中の「計算できず」は、読み飛ばされた）。
    gaps = price_gaps(prices, led, target, crypto_predictions=not _read(root, "data/crypto_predictions_weekly.csv").empty,
                      refetch_failed=refetch_failed)
    R["prices"] = gaps
    out.extend(price_gap_lines(gaps, month))

    # ---------------------------------------------------------------- 0
    def s0():
        lg = tm.ledger_frame(led.astype(str))
        orders = tm.mark_runs(lg)
        lg["month"] = lg["date"].dt.to_period("M")
        orders["month"] = orders["date"].dt.to_period("M")
        t = pd.DataFrame({"ledger_days": lg.groupby("month")["date"].nunique(),
                          "orders": orders.groupby("month").size(),
                          "ideas": orders[orders["run_start"]].groupby("month").size()}).fillna(0).astype(int)
        t["ideas_per_week"] = (t["ideas"] / t["ledger_days"].replace(0, np.nan) * 7).round(2)
        t.index = t.index.astype(str)
        t.index.name = "month"
        out.append(_md(t))
        eps = tm.alert_episodes(tm.history(lg))
        out.append("")
        out.append("ALERT 区間: " + ("、".join(f"{a}〜{b}" for a, b in eps) if eps else "なし"))
        R["throughput"] = t.reset_index().astype(str).to_dict("records")
        R["alert_episodes"] = eps
    section("0. 売買頻度（注文 = rank A/B 行、見立て = 資産×方向の並びの始まり）", s0)

    # ---------------------------------------------------------------- 1
    def s1():
        if sim.empty:
            out.append("_執行シミュレーションが無い（SL率・併走は出せない）_")
        else:
            f = sim[sim["status"].isin(FINAL)]
            t = f.groupby("month").agg(n=("r_result", "size"), sl=("status", lambda s: (s == "filled_sl").sum()),
                                       tp1=("status", lambda s: (s == "filled_tp1").sum()),
                                       time=("status", lambda s: (s == "filled_time_exit").sum()),
                                       r_sum=("r_result", "sum"))
            t["sl_rate"] = (t["sl"] / t["n"]).round(2)
            t["no_fill"] = sim[sim["status"] == "no_fill"].groupby("month").size()
            t = t.fillna(0)
            t.index = t.index.astype(str)
            out.append("月別（確定行のみ）:")
            out.append("")
            out.append(_md(t.round(2)))
            R["sl_by_month"] = t.round(3).reset_index().astype(str).to_dict("records")
        b = led[led["order"] & (led["risk_pct"] > 0)].copy()
        b["mid"] = (b["entry_low"] + b["entry_high"]) / 2
        b["sl_w"] = (b["mid"] - b["sl"]).abs()
        b["atr10"] = [prices.atr10_at_decision(a, d) for a, d in zip(b["asset"], b["date"])]
        b["sl_atr"] = b["sl_w"] / b["atr10"]
        if b["atr10"].notna().any():
            # rows = 注文の行数、measured = SL幅と ATR10 の両方が取れて、中央値と below_1atr に入った行数。
            # 初版は rows を n と書いていた。水準の欠けた行や価格系列の無い資産があると、n は中央値の母数より大きい
            # (2026-06 は n=29、中央値に入っていたのは 23)。
            t2 = b.groupby("month").agg(rows=("sl_atr", "size"), measured=("sl_atr", "count"), sl_atr_med=("sl_atr", "median"),
                                        below_1atr=("sl_atr", lambda s: int((s < 1.0).sum()))).round(2)
            t2.index = t2.index.astype(str)
            out.append("")
            out.append("申告SL幅÷ATR10 の月別中央値と、1.0 未満の件数。ATR10 は判断時に閉まっていた足までの10本"
                       "（週5日の資産は前日まで、暗号資産は前々日まで。執行シミュレーションの atr_floor と同じ切り方）。"
                       "rows は注文の行数、measured はそのうち比率を測れた行数（中央値と 1.0 未満の件数は measured の中で数える）:")
            out.append("")
            out.append(_md(t2))
            R["sl_atr_by_month"] = t2.reset_index().astype(str).to_dict("records")
        else:
            out.append("")
            out.append("_価格系列(data/raw)が無いので SL幅÷ATR10 は計算できず_")
        if not sim.empty and "atr_floor_r" in sim.columns:
            a = sim[sim["atr_floor_r"].notna()]
            tgt = a[a["month"] == target]
            out.append("")
            out.append(f"併走 atr_floor（SL幅 = max(申告, 1×ATR10)）: 全期間 n={len(a)} atr_floor={a['atr_floor_r'].sum():.2f}R / 既定={a['r_result'].sum():.2f}R / 差={a['atr_floor_r'].sum() - a['r_result'].sum():+.2f}R"
                       f"；対象月 n={len(tgt)} 差={tgt['atr_floor_r'].sum() - tgt['r_result'].sum():+.2f}R")
            if "atr_floor_widened" in sim.columns:
                w = sim[(sim["month"] == target) & sim["atr_floor_widened"].notna()]
                if len(w):
                    out.append(f"対象月に SL を広げる必要があった行（atr_floor_widened=True）: {int(w['atr_floor_widened'].astype(str).eq('True').sum())}/{len(w)}")
    section("1. SL — SL率・実損・申告SL幅÷ATR10・併走 atr_floor", s1)

    # ---------------------------------------------------------------- 2
    def s2():
        r = led[led["date"] >= "2026-09-01"]
        comp = float(r["regime"].isin(VOC).mean()) if len(r) else float("nan")
        out.append(f"6語の遵守率（2026-09-01 以降、n={len(r)}）: {comp:.3f}")
        ct = pd.crosstab(r["month"].astype(str), r["regime"], normalize="index").round(2)
        out.append("")
        out.append(_md(ct))
        R["regime_compliance"] = comp
    section("2. regime 6語の遵守率と月別分布", s2)

    # ---------------------------------------------------------------- 3
    def s3():
        lo = _read(root, "data/leader_observations.csv")
        mk = _read(root, "data/retro/market_daily.csv", parse_dates=["date"])
        if lo.empty:
            out.append("_主役の申告が無い_")
            return
        lo["date"] = pd.to_datetime(lo["date"])
        if not mk.empty and "leader_asset" in mk.columns:
            ctx = mk[["date", "leader_asset"]].sort_values("date")
            j = pd.merge_asof(lo.sort_values("date"), ctx, on="date", direction="backward", allow_exact_matches=False)
            m1 = float((j["leader_claimed"] == j["leader_asset"]).mean())
            out.append(f"申告 n={len(lo)}、機械判定 LEADER_V1 との一致率（as-of D−1）: {m1:.3f}。コーパス最終日 {mk['date'].max().date()}"
                       + ("（**対象月の末まで延長されていない。`tools/retro_build_market.py --extend` を回すこと**）" if mk["date"].max() < target.end_time.normalize() - pd.Timedelta(days=3) else ""))
            out.append("")
            out.append(_md(pd.crosstab(j["leader_claimed"], j["leader_asset"])))
            R["leader_match_asof"] = m1
        else:
            out.append("_遡及コーパス data/retro/market_daily.csv が無い_")
        if not sc.empty:
            act = sc[(sc["actionable"] == True) & sc["result_5d"].isin(["success", "failure"])].copy()  # noqa: E712
            act = act.merge(lo[["date", "leader_claimed"]], on="date", how="left")
            sub = act[act["leader_claimed"].notna()].copy()
            if len(sub):
                sub["on_claimed_leader"] = sub["asset"] == sub["leader_claimed"]
                g = sub.groupby("on_claimed_leader").agg(n=("signal_id", "size"), win=("result_5d", lambda s: (s == "success").mean()), r5=("r_close_5d", "mean")).round(3)
                out.append("")
                out.append("申告主役と同じ資産への判断（5日決着、累積）:")
                out.append("")
                out.append(_md(g))
                R["on_claimed_leader"] = g.reset_index().astype(str).to_dict("records")
    section("3. 主役の申告 vs 機械判定、申告主役への判断の成績", s3)

    # ---------------------------------------------------------------- 4
    def s4():
        cp = _read(root, "data/crypto_predictions_weekly.csv")
        cc = _read(root, "data/crypto_context_weekly.csv")
        if cp.empty:
            out.append("_週次 crypto 予測が記録されていない（日曜20:30 の出力を tools/record_crypto_context.py で記録する）_")
            return
        btc = prices.get("BTC")
        rows = []
        for _, p in cp.iterrows():
            ws = pd.Timestamp(p["week_start"])
            pred_day = ws + pd.Timedelta(days=6)
            deadline = pd.Timestamp(p["deadline"])
            level = float(p["level"])
            direction = str(p["direction"]).upper()
            at_pred = dl_close = np.nan
            hit = "価格なし"
            if btc is not None:
                ap = btc[btc.index < pred_day]["close"]
                at_pred = float(ap.iloc[-1]) if len(ap) else np.nan
                upto = btc[(btc.index > pred_day) & (btc.index <= deadline)]["close"]
                if len(upto) and deadline <= btc.index.max():
                    dl_close = float(upto.iloc[-1])
                    hit = ("HIT" if dl_close >= level else "MISS") if direction == "ABOVE" else ("HIT" if dl_close <= level else "MISS")
                else:
                    hit = "pending"
            nxt = cc[cc["week_start"] == (ws + pd.Timedelta(days=7)).strftime("%Y-%m-%d")] if not cc.empty else pd.DataFrame()
            rows.append({"week_start": p["week_start"], "pred": f"{p['asset']} {direction} {level:.0f} by {p['deadline']}",
                         "px_at_pred(土曜終値)": round(at_pred) if not np.isnan(at_pred) else "",
                         "level_vs_px_%": round((level / at_pred - 1) * 100, 1) if at_pred and not np.isnan(at_pred) else "",
                         "deadline_close": round(dl_close) if not np.isnan(dl_close) else "", "machine": hit,
                         "gpt_prev_result": str(nxt["prev_result"].iloc[0]) if len(nxt) else ""})
        t = pd.DataFrame(rows)
        out.append(_md(t))
        dec = t[t["machine"].isin(["HIT", "MISS"])]
        if len(dec):
            out.append("")
            out.append(f"決着 {len(dec)} 件: 機械 HIT {int((dec['machine'] == 'HIT').sum())} / GPT自己採点 HIT {int((dec['gpt_prev_result'] == 'HIT').sum())} / 一致 {int((dec['machine'] == dec['gpt_prev_result']).sum())}")
        R["crypto_pred"] = t.astype(str).to_dict("records")
    section("4. 週次 crypto 予測の検算（期日終値で判定。予測時の価格は実行前に閉じた土曜終値）", s4)

    # ---------------------------------------------------------------- 5
    def s5():
        ic = _read(root, "data/invalidation_checks.csv")
        if ic.empty:
            out.append("_invalidation_check が記録されていない_")
            return
        ic["check_date"] = pd.to_datetime(ic["check_date"], errors="coerce")
        ic = ic.dropna(subset=["check_date"]).sort_values("check_date", kind="stable")
        out.append(f"verdicts: {ic['invalidation_fired'].value_counts().to_dict()}")
        fired_all = ic[ic["invalidation_fired"] == "fired"]
        # 同じ判断が翌日も fired と答えるのは、同じ1回の発動の再確認。「報告」は最初の1行だけ。
        fired = fired_all.drop_duplicates("signal_id", keep="first")
        rows = []
        for _, fr in fired.iterrows():
            sid, check = fr["signal_id"], fr["check_date"]
            L = led[led["signal_id"] == sid]
            S = sim[sim["signal_id"] == sid] if not sim.empty else pd.DataFrame()
            if L.empty:
                rows.append({"signal_id": sid, "check": check.date(), "kind": "台帳に無い"})
                continue
            L = L.iloc[0]
            S = S.iloc[0] if len(S) else None
            p = prices.get(L["asset"])
            if p is None or S is None:
                rows.append({"signal_id": sid, "check": check.date(), "kind": "価格かsimが無い"})
                continue
            sign = 1 if L["side_n"] == "BUY" else -1
            fill_date = pd.to_datetime(S["fill_date"]) if isinstance(S["fill_date"], str) and S["fill_date"] else pd.NaT
            exit_date = pd.to_datetime(S["exit_date"]) if isinstance(S["exit_date"], str) and S["exit_date"] else pd.NaT
            sim_r = float(S["r_result"]) if pd.notna(S["r_result"]) else np.nan

            def judge(report_day, S=S, p=p, sign=sign, fill_date=fill_date, exit_date=exit_date, sim_r=sim_r):
                """report_day の朝に発動を知らされたとして、そのときこの注文がどうなっていたか。"""
                before = p[p.index < report_day]
                after = p[p.index >= report_day]
                obs_bar = before.index[-1] if len(before) else pd.NaT
                exit_px = float(after["open"].iloc[0]) if len(after) else np.nan
                if S["status"] == "no_fill" or pd.isna(fill_date) or (pd.notna(obs_bar) and fill_date > obs_bar):
                    return "未約定(注文取消で済む)", 0.0
                if pd.notna(exit_date) and pd.notna(obs_bar) and exit_date <= obs_bar:
                    return f"手遅れ(既に {S['status']})", sim_r
                return "降りられた", (sign * (exit_px - float(S["fill_price"])) / float(S["risk_unit"]) if not np.isnan(exit_px) else np.nan)

            kind, r_on = judge(check)
            # この fired が起きえた取引の幅: 前の確認(not_fired)か判断日から、fired の確認の前日まで。
            # check_date は「聞いた日」であって「発動した日」ではない(2026-09-09 は5営業日ぶんをまとめて聞き直した)。
            start = fire_window_start(ic, sid, check, L["date"])
            window = p.index[(p.index >= start) & (p.index < check)]
            width: object = len(window)
            if len(p) == 0 or start < p.index[0]:
                # 価格の窓(直近240日ぶん)が幅の始まりに届かない。窓の先頭の足で降りたことにしない。
                kind, r_on, width = "価格の窓の外(測り直せない)", np.nan, ""
            elif len(window) > 1:
                # 幅が2本以上。最も早い報告(幅の最初の取引で発動し、次の朝に知らされた)でも結論が同じなら、そのまま数える。
                earliest, _ = judge(window[1])
                same = kind.startswith("未約定") or (kind.startswith("手遅れ") and earliest.startswith("手遅れ"))
                if not same:
                    kind = f"発動日が幅でしか分からない({len(window)}本。最も早い報告なら{earliest.split('(')[0]})"
                    r_on = np.nan
            rows.append({"signal_id": sid, "check": check.date(), "window_bars": width, "sim_status": S["status"],
                         "sim_r": round(sim_r, 2) if not np.isnan(sim_r) else "", "kind": kind,
                         "r_if_exit_on_fired": round(r_on, 2) if not (isinstance(r_on, float) and np.isnan(r_on)) else ""})
        t = pd.DataFrame(rows)
        out.append("")
        out.append(_md(t))
        out.append("")
        out.append("window_bars は、前の確認(not_fired。無ければ判断日)から fired の確認までにあった取引の本数。"
                   "1本なら、発動はその1本の中で起き、翌朝に知らされている。")
        if len(fired_all) > len(fired):
            out.append(f"同じ判断への fired の再確認 {len(fired_all) - len(fired)} 行は数えていない（最初の報告だけを数える）。")
        if len(t) and "kind" in t:
            kinds = t["kind"].str.split("(").str[0].value_counts().to_dict()
            out.append("")
            out.append(f"内訳: {kinds}")
            ok = t[t["kind"] == "降りられた"]
            if len(ok):
                out.append(f"降りられた {len(ok)} 件: 既定 {pd.to_numeric(ok['sim_r'], errors='coerce').sum():.2f}R vs 発動で降りる {pd.to_numeric(ok['r_if_exit_on_fired'], errors='coerce').sum():.2f}R")
            wide = t[t["kind"].str.startswith("発動日が幅でしか分からない")]
            if len(wide):
                out.append(f"発動日が幅でしか分からない {len(wide)} 件は、降りられた・手遅れ・未約定のどれにも数えていない。"
                           "確認と確認の間に取引が2本以上あり、最も早く知らされた場合と、実際に知らされた日とで結論が変わる。")
            R["fired_kinds"] = kinds
            R["fired"] = t.astype(str).to_dict("records")
    section("5. invalidation が fired になった判断 — 報告は決着の前か後か", s5)

    # ---------------------------------------------------------------- 6
    def s6():
        if sim.empty:
            out.append("_執行シミュレーションが無い_")
            return
        s9 = sim[sim["date"] >= TRACK_START]
        rows = []
        for c in ["chase_r", "half_exit_r", "half_exit_be_r", "atr_floor_r", "forgone_r"]:
            if c in s9.columns:
                sub = s9[s9[c].notna()]
                rows.append({"track": c, "n": len(sub), "track_sum": round(float(sub[c].sum()), 2), "baseline_same_rows": round(float(sub["r_result"].sum()), 2)})
        out.append(_md(pd.DataFrame(rows)))
        R["tracks"] = rows
    section("6. 併走観測（2026-09-09 以降の確定行。同じ行の既定 r_result と並べる）", s6)

    # ---------------------------------------------------------------- 7
    def s7():
        if sc.empty:
            out.append("_採点が無い_")
            return
        act = sc[(sc["actionable"] == True) & sc["result_5d"].isin(["success", "failure"])].merge(  # noqa: E712
            led[["signal_id", "win_prob"]], on="signal_id", how="left")
        if act.empty:
            out.append("_5日決着の判断が無い_")
            return
        act["month"] = act["date"].dt.to_period("M").astype(str)
        g = act.groupby("month").agg(n=("signal_id", "size"), wp=("win_prob", "mean"),
                                     realized=("result_5d", lambda s: (s == "success").mean()), r5=("r_close_5d", "mean"))
        g["err"] = g["realized"] - g["wp"]
        out.append(_md(g.round(3)))
        R["calibration"] = g.round(3).reset_index().astype(str).to_dict("records")
    section("7. win_prob の較正（actionable・5日決着、月別）", s7)

    # ---------------------------------------------------------------- 8
    def s8():
        path = root / "config" / "interventions.json"
        lg = tm.ledger_frame(led.astype(str))
        t = tm.intervention_table(lg, path)
        if len(t):
            t["date"] = pd.to_datetime(t["date"])
            # 対象月の14日前から対象月の末まで。上限を切らないと過去月の草稿に後の月の介入が混ざる(#206 Codex P2)
            lo, hi = target.start_time - pd.Timedelta(days=14), target.end_time.normalize()
            t = t[(t["date"] >= lo) & (t["date"] <= hi)]
            t["date"] = t["date"].dt.date
        # 行を絞ったあとの行番号を表に出さない(pandas 2 は「index | 13」の列が付き、pandas 3 は付かなかった)
        out.append(_md(t.reset_index(drop=True), "_対象月に介入なし（config/interventions.json）_"))
    section("8. 対象月とその直前の介入の前後14日（注文・見立ての実数）", s8)

    out += ["## 決定待ち（人間が書く）", "", "- （数値の採否・プロンプト変更・観察継続の判断をここに。空のまま提出してよい）", "",
            f"*機械生成 {date.today().isoformat()}。再現: `python tools/analysis/monthly_calib.py --month {month}`*"]
    return "\n".join(out), R


def default_month() -> str:
    today = date.today()
    y, m = (today.year, today.month - 1) if today.month > 1 else (today.year - 1, 12)
    return f"{y:04d}-{m:02d}"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--month", default=default_month(), help="対象月 YYYY-MM（既定: 先月）")
    ap.add_argument("--root", type=Path, default=HERE.parents[2])
    ap.add_argument("--write", type=Path, help="草稿 markdown の出力先")
    ap.add_argument("--json", type=Path)
    args = ap.parse_args(argv)
    md, R = build(args.root, args.month)
    if args.write:
        args.write.parent.mkdir(parents=True, exist_ok=True)
        args.write.write_text(md + "\n", encoding="utf-8")
        print(f"wrote {args.write}")
    else:
        print(md)
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(R, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
