"""ニュースの点数を市場の点数の表に重ねる（build_ai_feedback.apply_news_overlay）: 無い列に書くときに警告を出さず、表はこれまでと同じ。

2026-12-01、ダッシュボードと先読み監査の定期実行のログに Pandas4Warning（pandas 4 で例外になる、という予告）が残っていた。
`.at` で、まだ無い列に書いていた（ニュースの点数 13 列と、その後ろの 3 列。毎回 16 個）。pandas 4 では KeyError になる。
この関数を呼ぶ試験が1本も無かったので、試験の警告は 0 のままだった。ここで呼ぶ。

- ここの試験は、直した形の警告（無い列に `.at` で書く）が出たら失敗する。入っている pandas の版に依らない。
  ほかの警告では落とさない: pandas の小さな版が別の予告を足しただけで、PR の試験が赤になるのを避けるため（手順書 §1k）。
  別の予告は、週次の見張り（validation suite の pandas4-warnings ジョブ）が、この試験も含めて誤りとして回して拾う。
- 「直す前の書き方」（無い列にも `.at` で書く）とも毎回突き合わせる。pandas 4 でそれが例外になったら、その突き合わせだけ飛ばす。

経緯は docs/operations_runbook.md §1k。
"""
from __future__ import annotations

import math
import warnings

import numpy as np
import pandas as pd
import pytest

import build_ai_feedback
import score_market_context as narratives

# 直した形の警告が出たら失敗にする（警告の文の先頭に当てる正規表現。警告の型の名前は使わない: 古い pandas には無い）
pytestmark = pytest.mark.filterwarnings("error:Setting a value on a DataFrame via .at with a key that does not exist")

PANDAS_VERSION = tuple(int(part) for part in pd.__version__.split(".")[:2])
warns_on_this_pandas = pytest.mark.skipif(
    not ((3, 1) <= PANDAS_VERSION < (4, 0)),
    reason="この予告の警告を出すのは pandas 3.1〜3.x だけ（それより前は黙って通し、4 は例外にする）")

MARKET = [
    {"asset": "BTC", "open": 100, "close": 110},
    {"asset": "NASDAQ", "open": 100, "close": 104},
    {"asset": "DXY", "open": 100, "close": 96},
    {"asset": "VIX", "open": 20, "close": 17},
    {"asset": "SPX", "open": 100, "close": 103},
    {"asset": "GOLD", "open": 100, "close": 99},
    {"asset": "USDJPY", "open": 100, "close": 99},
    {"asset": "US10Y", "open": 4, "close": 3.9},
    {"asset": "WTI", "open": 70, "close": 71},
]

# 本番の results/news_narrative_scores.json と同じ形（表に足されるのは *_news_score・news_confidence・headline_count の 13 個）
NEWS = {
    "generated_at_utc": "2026-12-01 13:48:17 UTC",
    "headline_count": 30,
    "risk_on_news_score": 19.17,
    "risk_off_news_score": 60.0,
    "dollar_strength_news_score": 0.0,
    "rate_pressure_news_score": 19.17,
    "gold_safe_haven_news_score": 57.5,
    "oil_supply_risk_news_score": 19.17,
    "crypto_liquidity_news_score": 0.0,
    "equity_momentum_news_score": 0.0,
    "geopolitical_risk_news_score": 95.83,
    "inflation_pressure_news_score": 57.5,
    "recession_risk_news_score": 0.0,
    "central_bank_hawkish_score": 19.17,
    "news_confidence": 100.0,
    "news_market_bias": "risk_off",
    "news_conflict_score": 19.17,
    "dominant_news_themes": ["geopolitics"],
    "news_summary_ja": "地政学リスクが意識されています。",
    "news_mode_summary": "ニュースはリスクオフ寄り / 地政学リスク材料あり",
    "top_news_drivers": [],
}
ADDED_FROM_NEWS = [key for key in NEWS if key.endswith("_news_score") or key in {"news_confidence", "headline_count"}]
ADDED_AFTER = ["news_narrative_available", "news_mode_summary", "narrative_source_mix"]


def scores_frame() -> pd.DataFrame:
    """本番と同じ作り方の表: 1行目が GLOBAL、その下に銘柄ごとの行。"""
    return narratives.score_market_narratives(pd.DataFrame(MARKET))


def old_set_cell(frame, idx, column, value) -> None:
    """直す前の書き方（無い列にも `.at` で書く）。pandas 3.1 からは警告を出すので、ここでだけ無視する。"""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        try:
            frame.at[idx, column] = value
        except KeyError:
            pytest.skip("この pandas では、直す前の書き方（無い列に .at で書く）が例外になる")


def cells(df: pd.DataFrame):
    """列の名前・型と、1つ1つの値（値の型の名前つき）。"""
    return (
        [repr(c) for c in df.columns],
        [str(t) for t in df.dtypes],
        [repr(i) for i in df.index],
        [[(type(v).__name__, repr(v)) for v in df.iloc[:, pos].tolist()] for pos in range(df.shape[1])],
    )


def variants():
    scores = scores_frame()
    labelled = scores.copy()
    labelled.index = [f"row{i}" for i in range(len(labelled))]
    overlaid = scores.copy()
    for key in ADDED_FROM_NEWS:                           # ニュースの列がすでにある表（ある列に書く側の道）
        overlaid[key] = 1.0
    return {
        "as in production": (scores, NEWS),
        "mixed bias": (scores, dict(NEWS, news_market_bias="mixed")),
        "one row": (scores.iloc[[0]].copy(), NEWS),
        "labelled rows": (labelled, NEWS),
        "few score columns": (scores[["asset", "risk_on_score", "narrative_confidence"]].copy(), NEWS),
        "news columns already there": (overlaid, NEWS),
        "other kinds of values": (scores, dict(NEWS, headline_count=None, risk_on_news_score="12.5",
                                               geopolitical_risk_news_score=np.float64(88.0),
                                               recession_risk_news_score=np.int64(3), flag_news_score=True,
                                               text_news_score="n/a")),
        "low proxy confidence": (scores.assign(narrative_confidence=30.0), NEWS),
        "no confidence in the news": (scores, dict(NEWS, news_confidence=0)),
        "no news": (scores, {}),
        "no scores": (pd.DataFrame(), NEWS),
    }


@pytest.mark.parametrize("name", sorted(variants()))
def test_same_table_as_the_old_form(name, monkeypatch):
    scores, news = variants()[name]
    before = cells(scores)
    new = build_ai_feedback.apply_news_overlay(scores, news)
    assert cells(scores) == before                      # 渡された表は書き換えない
    monkeypatch.setattr(build_ai_feedback, "set_cell", old_set_cell)
    assert cells(new) == cells(build_ai_feedback.apply_news_overlay(scores, news))


def test_news_columns_are_added_to_the_first_row_only():
    scores = scores_frame()
    out = build_ai_feedback.apply_news_overlay(scores, NEWS)
    assert len(ADDED_FROM_NEWS) == 13
    assert list(out.columns) == list(scores.columns) + ADDED_FROM_NEWS + ADDED_AFTER       # 足す順も変えない
    first = out.iloc[0]
    assert first["asset"] == "GLOBAL"
    for key in ADDED_FROM_NEWS:
        assert first[key] == NEWS[key]
        assert out[key].iloc[1:].isna().all()           # 銘柄ごとの行には入れない
    assert first["news_narrative_available"] == True  # noqa: E712  （型まで含めた比較は、上の「直す前の書き方」との突き合わせが見る）
    assert out["news_narrative_available"].iloc[1:].isna().all()
    assert first["news_mode_summary"] == "ニュースはリスクオフ寄り / 地政学リスク材料あり"
    assert first["narrative_source_mix"] == "market_proxy_plus_news"


def test_scores_are_blended_as_before():
    scores = scores_frame()
    out = build_ai_feedback.apply_news_overlay(scores, NEWS)
    before, after = scores.iloc[0], out.iloc[0]
    assert after["risk_off_score"] == round(before["risk_off_score"] * 0.7 + 60.0 * 0.3, 2)
    assert after["dollar_strength_score"] == round(before["dollar_strength_score"] * 0.7, 2)
    news_gold = max(57.5, 95.83 * 0.8)
    assert after["gold_safe_haven_score"] == round(before["gold_safe_haven_score"] * 0.7 + news_gold * 0.3, 2)
    assert after["volatility_stress_score"] == before["volatility_stress_score"]           # ニュースで動かさない列
    pd.testing.assert_frame_equal(out.iloc[1:][scores.columns], scores.iloc[1:])          # 2行目から下の元の列は、そのまま


def test_set_cell_adds_a_missing_column_and_leaves_the_other_rows_blank():
    frame = pd.DataFrame({"asset": ["GLOBAL", "BTC"], "score": [50.0, 60.0]})
    build_ai_feedback.set_cell(frame, frame.index[0], "news_confidence", 100.0)
    build_ai_feedback.set_cell(frame, frame.index[0], "news_mode_summary", "中立")
    assert list(frame.columns) == ["asset", "score", "news_confidence", "news_mode_summary"]
    assert frame["news_confidence"].iloc[0] == 100.0 and math.isnan(frame["news_confidence"].iloc[1])
    assert frame["news_mode_summary"].iloc[0] == "中立" and pd.isna(frame["news_mode_summary"].iloc[1])
    assert frame["score"].tolist() == [50.0, 60.0]


def test_set_cell_overwrites_one_cell_of_an_existing_column():
    frame = pd.DataFrame({"asset": ["GLOBAL", "BTC"], "score": [50.0, 60.0]})
    build_ai_feedback.set_cell(frame, frame.index[1], "score", 61.5)
    assert frame["score"].tolist() == [50.0, 61.5]
    assert frame["score"].dtype == "float64"
    assert list(frame.columns) == ["asset", "score"]


@warns_on_this_pandas
def test_writing_a_missing_column_with_at_is_the_form_that_warned():
    """この試験の入力（本番と同じ作り方の表）で、直す前の書き方が実際に警告を出すこと。"""
    frame = scores_frame()
    with pytest.warns(pd.errors.Pandas4Warning, match="via .at with a key that does not exist"):
        frame.at[frame.index[0], "news_confidence"] = 100.0
