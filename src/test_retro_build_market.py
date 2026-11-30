"""遡及コーパスの価格層を作る・延ばす（tools/retro_build_market.py）。

2026-11-30、月初の延長（--extend）を1日早く試したら、主役を決める1行で落ちた。pandas 3 は、全部が NA の行に
idxmax を掛けると ValueError を出す（pandas 2 は NaN を返していた）。系列の最初の数十日は、相関と活発度の窓が
埋まらないので必ず全部 NA になる。CI は pandas 3 なので、直す前は延長が必ず落ち、月次の草稿は古いコーパスのまま
出ていた。月次の試験（src/test_monthly_calib.py）は延長を偽の呼び出しに差し替えていて、本体を一度も動かしていなかった。
"""
from __future__ import annotations

import importlib.util
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]


def _mod():
    spec = importlib.util.spec_from_file_location("retro_build_market", ROOT / "tools" / "retro_build_market.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


rb = _mod()


def _asset_frame(asset: str, dates: pd.DatetimeIndex, seed: int, scale: float = 0.01, start: float = 100.0) -> pd.DataFrame:
    """fetch_asset と同じ列の、作り物の日足（リターンは乱数。seed で決まる）。"""
    rng = np.random.RandomState(seed)
    ret = rng.normal(0.0, scale, len(dates))
    close = start * np.cumprod(1.0 + ret)
    out = pd.DataFrame({"asset": asset, "date": dates, "close": close, "high": close * 1.01, "low": close * 0.99})
    out["ret_cc"] = out["close"].pct_change(fill_method=None)
    out["vol20"] = out["ret_cc"].rolling(20, min_periods=10).std() * np.sqrt(252)
    return out


def _prices(assets, dates) -> pd.DataFrame:
    return pd.concat([_asset_frame(a, dates, seed=i + 1) for i, a in enumerate(assets)], ignore_index=True)


# ---- 主役の決め方 --------------------------------------------------------------------------------------------

def test_leader_is_the_asset_with_the_largest_dominance_and_none_when_too_few_are_measured():
    nan = np.nan
    dominance = pd.DataFrame(
        [[nan, nan, nan, nan],      # 1資産も測れない日（pandas 3 では、ここに idxmax を掛けると落ちる）
         [0.5, nan, nan, nan],      # 1資産
         [0.5, 0.7, nan, nan],      # 2資産
         [0.5, 0.7, 0.6, nan],      # 3資産 → 名乗る
         [0.9, 0.7, 0.6, 0.1]],
        columns=["SPX", "VIX", "BTC", "GOLD"])
    valid = dominance.notna().sum(axis=1)
    assert list(rb.pick_leader(dominance, valid)) == ["none", "none", "none", "VIX", "SPX"]


def test_leader_minimum_is_three_measured_assets():
    """主役を名乗るのに要る資産の数は 3（LEADER_V1 と同じく事前に決めた値。変えるなら、過去の表も作り直す）。"""
    assert rb.LEADER_MIN_VALID == 3


def test_build_daily_does_not_crash_on_the_first_days_where_nothing_is_measurable():
    """系列の最初（活発度の平常値を出すのに 40 本要る）は、全資産の dominance が空。そこで落ちず、"none" になる。"""
    assets = ["SPX", "VIX", "BTC", "GOLD"]
    dates = pd.bdate_range("2026-01-05", periods=70)
    daily = rb.build_daily(_prices(assets, dates))
    assert len(daily) == 70
    warmup = rb.LEADER_V1["window"] * 2          # 活発度の分母（平常値）の min_periods。リターンは2本目からなので +1 本目から埋まる
    assert (daily["leader_asset"].iloc[:warmup] == "none").all()
    assert daily["leader_score"].iloc[:warmup].isna().all()
    assert set(daily["leader_asset"].iloc[warmup + 1:]) <= set(assets)       # 窓が埋まった後は、どれかの資産を名乗る
    assert daily["leader_score"].iloc[-1] == daily["leader_score"].iloc[-1]   # NaN でない
    assert daily["leader_margin"].iloc[-1] >= 0


def test_committed_daily_table_is_what_the_builder_makes_from_the_committed_prices():
    """追跡している2つの表は組になっている: market_daily.csv = build_daily(prices_long.csv)。

    片方だけが新しい組（価格は延びたのに、派生は古いまま）を PR に入れたら、ここで落ちる。
    数は丸めの桁ぶんの差を許す（環境が違うと、相関の末尾の桁が変わりうる）。ラベルは完全に一致すること。
    """
    prices = rb.read_prices_exact(ROOT / "data/retro/prices_long.csv")
    want = pd.read_csv(ROOT / "data/retro/market_daily.csv", parse_dates=["date"])
    got = rb.build_daily(prices)

    assert list(got["date"]) == list(want["date"])
    assert set(want.columns) - {"fetched_at"} == set(got.columns)
    assert prices.groupby("asset")["date"].max().max() == want["date"].max()   # 価格の最後の日 = 派生の最後の日

    for col in ["risk_state", "vol_state", "yield_move", "usd_move", "crypto_move", "provenance"]:
        assert (got[col].values == want[col].values).all(), col
    for col in [c for c in want.columns if c.startswith("bar_date_")]:
        assert (got[col].fillna("").astype(str).values == want[col].fillna("").astype(str).values).all(), col
    for col in want.columns:
        if col.startswith("close_"):
            tol = 1e-9
        elif col.startswith("ret_") or col.startswith("prev_us_ret"):
            tol = 2e-6          # 小数6桁に丸めた列
        elif col in ("chg_US10Y_pt", "leader_score", "leader_margin"):
            tol = 2e-4          # 小数4桁に丸めた列
        else:
            continue
        np.testing.assert_allclose(got[col].astype(float).values, want[col].astype(float).values,
                                   rtol=1e-12, atol=tol, equal_nan=True, err_msg=col)
    differ = got["leader_asset"].values != want["leader_asset"].values
    clear = want["leader_margin"].fillna(1.0).values > 2e-4      # 2位との差が丸めの桁より大きい日は、主役も一致すること
    assert not (differ & clear).any(), want.loc[differ & clear, "date"].astype(str).tolist()[:5]


# ---- 価格の表の読み方 ----------------------------------------------------------------------------------------

def test_prices_are_read_without_losing_a_digit_and_without_deprecated_arguments(tmp_path, recwarn):
    """読んで書き戻すと、1文字も変わらない（pandas 3.0 までの既定の読み方は、17桁の値の末尾を落とす）。

    read_csv の float_precision は pandas 3.1 で廃止予定（4 で消える）。警告を1つも出さない読み方であること。
    """
    text = ("asset,date,close,high,low,ret_cc,vol20,fetched_at,provenance\n"
            "BTC,2026-09-02,77300.4765625,77737.546875,76248.3046875,-0.0013326047391191143,0.43295913363652333,"
            "2026-11-03T10:46:18Z,retrospective_derived\n"
            "BTC,2026-09-03,81271.7421875,82262.2109375,76940.8828125,0.051374400283148214,,"
            "2026-11-03T10:46:18Z,retrospective_derived\n"
            "SPX,2026-09-02,6500.25,6510.0,6480.5,,,2026-11-03T10:46:18Z,retrospective_derived\n")
    path = tmp_path / "prices_long.csv"
    path.write_text(text, encoding="utf-8")
    df = rb.read_prices_exact(path)
    assert not [w for w in recwarn.list], [str(w.message) for w in recwarn.list]
    assert df["ret_cc"].iloc[0] == -0.0013326047391191143 and df["vol20"].iloc[0] == 0.43295913363652333
    assert np.isnan(df["vol20"].iloc[1]) and np.isnan(df["ret_cc"].iloc[2])
    assert df["date"].iloc[0] == pd.Timestamp("2026-09-02") and df["close"].dtype == float
    assert df.to_csv(index=False) == text


def test_committed_prices_survive_a_read_and_write_unchanged():
    """追跡している価格の表は、読んで書き戻しても1文字も変わらない（延長の差分が新しい足だけになる前提）。"""
    path = ROOT / "data/retro/prices_long.csv"
    assert rb.read_prices_exact(path).to_csv(index=False) == path.read_text(encoding="utf-8")


# ---- 延長（--extend） ----------------------------------------------------------------------------------------

ASSETS = {"SPX": "x", "VIX": "y", "BTC": "z"}
NOW = datetime(2026, 12, 1, 3, 30)                       # 12/1 12:30 JST（月初の実行の予定時刻）
ALL_DATES = pd.date_range(end="2026-12-01", periods=75, freq="D")   # 最後の足のラベルは「今日（UTC）」
OLD_END = pd.Timestamp("2026-11-20")


class _FixedNow(datetime):
    @classmethod
    def now(cls, tz=None):
        return NOW.replace(tzinfo=tz)


@pytest.fixture
def corpus(tmp_path, monkeypatch):
    """11/20 までの価格の表（と、派生の表の印）を置き、取得は 12/1 のラベルまで返す作り物に差し替える。"""
    full = {a: _asset_frame(a, ALL_DATES, seed=i + 11) for i, a in enumerate(ASSETS)}
    old = pd.concat([f[f["date"] <= OLD_END] for f in full.values()], ignore_index=True)
    old["fetched_at"] = "2026-11-21T00:00:00Z"
    old["provenance"] = "retrospective_derived"
    old = old.sort_values(["asset", "date"])
    old.to_csv(tmp_path / "prices_long.csv", index=False)
    (tmp_path / "market_daily.csv").write_text("前回の派生の表\n", encoding="utf-8")

    monkeypatch.setattr(rb, "OUT_DIR", tmp_path)
    monkeypatch.setattr(rb, "TICKERS", ASSETS)
    monkeypatch.setattr(rb, "fetch_asset", lambda asset, ticker: full[asset].copy())
    monkeypatch.setattr(rb, "datetime", _FixedNow)
    monkeypatch.setattr(rb.sys, "argv", ["retro_build_market.py", "--extend"])
    return tmp_path


def test_extend_adds_only_new_final_bars_and_leaves_existing_rows_as_written(corpus):
    before = (corpus / "prices_long.csv").read_text(encoding="utf-8").splitlines()
    assert any(len(cell.split(".")[-1]) >= 17 for cell in before[5].split(",")[2:7])   # 桁を全部書いた値が入っている

    assert rb.main() == 0

    after = (corpus / "prices_long.csv").read_text(encoding="utf-8").splitlines()
    assert after[0] == before[0]
    assert set(before) <= set(after)                      # 既存の行は1文字も変わらない（読んで書き戻すだけで桁が落ちない）
    added = [line.split(",") for line in after if line not in set(before)]
    assert len(added) == len(ASSETS) * 10                 # 11/21〜11/30 の 10 本 × 3 資産
    assert {row[1] for row in added} == {d.strftime("%Y-%m-%d") for d in pd.date_range("2026-11-21", "2026-11-30")}
    assert "2026-12-01" not in {line.split(",")[1] for line in after}    # 今日（UTC）のラベルの足は形成途中。保存しない
    assert {row[7] for row in added} == {"2026-12-01T03:30:00Z"}

    daily = pd.read_csv(corpus / "market_daily.csv")
    assert daily["date"].iloc[-1] == "2026-11-30" and len(daily) == 74
    assert set(daily["fetched_at"]) == {"2026-12-01T03:30:00Z"}
    assert daily["leader_asset"].iloc[-1] in set(ASSETS)


def test_extend_writes_neither_table_when_the_derived_table_cannot_be_built(corpus, monkeypatch):
    """派生の表を作れなかった回は、価格の表も書かない（価格だけ新しい組を残さない）。"""
    before = (corpus / "prices_long.csv").read_bytes()

    def boom(prices):
        raise RuntimeError("派生の計算が落ちた")

    monkeypatch.setattr(rb, "build_daily", boom)
    with pytest.raises(RuntimeError):
        rb.main()
    assert (corpus / "prices_long.csv").read_bytes() == before
    assert (corpus / "market_daily.csv").read_text(encoding="utf-8") == "前回の派生の表\n"


def test_extend_twice_changes_nothing_the_second_time(corpus):
    """同じ時刻にもう一度回しても、価格の表は変わらない（新しい足が無ければ、足さない）。"""
    assert rb.main() == 0
    first = (corpus / "prices_long.csv").read_bytes()
    assert rb.main() == 0
    assert (corpus / "prices_long.csv").read_bytes() == first
