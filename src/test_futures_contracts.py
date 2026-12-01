"""先物の系列がいま指している限月の記録（tools/futures_contracts.py。2026-12-01）。

採点に使う先物の系列（GC=F・CL=F・ES=F・NQ=F）は限月をつないだ足で、継ぎ目の段差を調整していない。2026-11-30 の足から金は
12月限 → 2月限に替わり、日次の本文の水準（12月限）と採点の足（2月限）が 28.9 ずれた。替わった晩に記録が残るようにする。
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]


def _mod():
    spec = importlib.util.spec_from_file_location("futures_contracts", ROOT / "tools" / "futures_contracts.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


fc = _mod()

# 2026-11-27 の終値は、12月限 3639.6・2月限 3668.5（差 28.9）。11/30 の足から系列は2月限
DEC = {"2026-11-24": (3636.4, 3676.7, 3545.4, 3561.9), "2026-11-25": (3559.3, 3588.9, 3425.2, 3535.8),
       "2026-11-27": (3590.3, 3683.5, 3549.9, 3639.6)}
FEB = {"2026-11-24": (3666.7, 3707.0, 3574.0, 3591.1), "2026-11-25": (3586.9, 3617.8, 3453.8, 3564.6),
       "2026-11-27": (3619.8, 3712.8, 3578.8, 3668.5), "2026-11-30": (3684.1, 3731.3, 3634.6, 3654.2),
       "2026-12-01": (3653.0, 3660.0, 3640.0, 3650.0)}


def _fetcher(series: dict):
    def fetch(ticker):
        if ticker not in series:
            raise RuntimeError(f"no data for {ticker}")
        return series[ticker]
    return fetch


def test_futures_are_the_four_futures_series_the_scoring_uses():
    sys.path.insert(0, str(ROOT / "src"))
    import fetch_market

    assert {v[0] for v in fc.FUTURES.values()} == {t for t in fetch_market.ASSETS if t.endswith("=F")}
    assert {a: fetch_market.ASSETS[v[0]] for a, v in fc.FUTURES.items()} == {a: a for a in fc.FUTURES}


@pytest.mark.parametrize("name, expected", [
    ("Gold Feb 27", ("G27", "2027-02")), ("Crude Oil Jan 27", ("F27", "2027-01")),
    ("E-Mini S&P 500 Dec 26", ("Z26", "2026-12")), ("Nasdaq 100 Dec 26 ", ("Z26", "2026-12")),
    ("Gold", None), ("", None), (None, None), ("Gold Feb 2027", None),
])
def test_contract_month_is_read_from_the_end_of_the_series_name(name, expected):
    assert fc.parse_short_name(name) == expected


def test_only_final_bars_are_compared():
    # 系列の最後の足は、ラベルの日から2日たつまで確定と認めない（採点と同じ決まり）
    days = ["2026-11-25", "2026-11-27", "2026-11-30"]
    assert fc.final_dates(days, pd.Timestamp("2026-11-30")) == ["2026-11-25", "2026-11-27"]
    assert fc.final_dates(days, pd.Timestamp("2026-12-01")) == ["2026-11-25", "2026-11-27"]
    assert fc.final_dates(days + ["2026-12-01"], pd.Timestamp("2026-12-01")) == days


def test_the_night_the_pointer_has_moved_but_no_final_bar_of_the_new_contract_exists_yet():
    # 12/01 02時（JST）の状態: 系列の名前は2月限。確定した最後の足（11/27）は12月限の値
    cont = dict(DEC, **{"2026-11-30": FEB["2026-11-30"]})
    ob = fc.observe("GOLD", pd.Timestamp("2026-11-30"), _fetcher({"GC=F": (cont, "Gold Feb 27"), "GCG27.CMX": (FEB, "Gold Feb 27")}))
    assert (ob["contract"], ob["contract_month"], ob["last_final"]) == ("GCG27.CMX", "2027-02", "2026-11-27")
    assert ob["first_bar"] == ""                       # まだ分からない
    assert (ob["gap"], ob["gap_pct"]) == ("28.9", "0.79")
    assert "まだこの限月の足と一致しない" in fc.describe(ob)


def test_the_next_night_the_first_bar_of_the_new_contract_is_known():
    cont = dict(DEC, **{"2026-11-30": FEB["2026-11-30"], "2026-12-01": FEB["2026-12-01"]})
    ob = fc.observe("GOLD", pd.Timestamp("2026-12-01"), _fetcher({"GC=F": (cont, "Gold Feb 27"), "GCG27.CMX": (FEB, "Gold Feb 27")}))
    assert ob["first_bar"] == "2026-11-30"
    assert (ob["gap"], ob["gap_pct"]) == ("28.9", "0.79")            # 段差は、その1本前の足（11/27）で測る
    assert ob["matched"] == {"2026-11-24": False, "2026-11-25": False, "2026-11-27": False, "2026-11-30": True}
    assert "一致するのは 2026-11-30 から" in fc.describe(ob)


def test_no_step_inside_the_window_leaves_first_bar_and_gap_blank():
    ob = fc.observe("GOLD", pd.Timestamp("2026-12-03"), _fetcher({"GC=F": (FEB, "Gold Feb 27"), "GCG27.CMX": (FEB, "Gold Feb 27")}))
    assert (ob["first_bar"], ob["gap"], ob["gap_pct"]) == ("", "", "")
    assert "替わったのは窓より前" in fc.describe(ob)


def test_a_day_without_a_contract_bar_stops_the_walk_instead_of_guessing():
    own = {d: v for d, v in FEB.items() if d != "2026-11-27"}          # 限月別の足が1日ぶん無い
    cont = dict(DEC, **{"2026-11-30": FEB["2026-11-30"], "2026-12-01": FEB["2026-12-01"]})
    ob = fc.observe("GOLD", pd.Timestamp("2026-12-01"), _fetcher({"GC=F": (cont, "Gold Feb 27"), "GCG27.CMX": (own, "")}))
    assert (ob["first_bar"], ob["gap"]) == ("", "")                   # 11/30 は一致するが、その前が比べられないので、境目とは言わない
    assert ob["run_start"] == "2026-11-30"
    assert "限月別の足が無くて比べられない" in fc.describe(ob)


def test_the_pointer_is_recorded_even_when_the_contract_bars_cannot_be_fetched():
    cont = dict(DEC, **{"2026-11-30": FEB["2026-11-30"]})
    ob = fc.observe("GOLD", pd.Timestamp("2026-11-30"), _fetcher({"GC=F": (cont, "Gold Feb 27")}))
    assert ob["contract"] == "GCG27.CMX" and ob["own_error"]
    assert (ob["first_bar"], ob["gap"]) == ("", "")
    assert "限月別の足を取れない" in fc.describe(ob)


def test_a_series_whose_name_has_no_month_is_an_error_not_a_guess():
    with pytest.raises(ValueError, match="限月を読めない"):
        fc.observe("GOLD", pd.Timestamp("2026-11-30"), _fetcher({"GC=F": (DEC, "Gold")}))


def _ob(asset="GOLD", contract="GCG27.CMX", month="2027-02", first_bar="", gap="", gap_pct=""):
    return {"asset": asset, "ticker": fc.FUTURES[asset][0], "contract": contract, "contract_month": month,
            "first_bar": first_bar, "gap": gap, "gap_pct": gap_pct}


def test_record_adds_a_row_when_first_seen_and_when_the_pointer_moves_and_nothing_otherwise():
    rows, notes = fc.update_record([], [_ob(contract="GCZ26.CMX", month="2026-12")], "2026-11-20T14:30:00Z")
    assert [r["contract"] for r in rows] == ["GCZ26.CMX"] and "初めて記録した" in notes[0]
    same, notes = fc.update_record(rows, [_ob(contract="GCZ26.CMX", month="2026-12")], "2026-11-21T14:30:00Z")
    assert same == rows and notes == []
    moved, notes = fc.update_record(rows, [_ob(gap="28.9", gap_pct="0.79")], "2026-11-30T17:23:00Z")
    assert [r["contract"] for r in moved] == ["GCZ26.CMX", "GCG27.CMX"]
    assert moved[1]["observed_at_utc"] == "2026-11-30T17:23:00Z" and moved[1]["first_bar"] == ""
    assert notes == ["GOLD: 指す限月が替わった（GCZ26.CMX → GCG27.CMX）"]
    assert rows == [dict(rows[0])] and len(rows) == 1                 # 渡した行は書き換えない


def test_record_fills_blanks_later_but_never_rewrites_what_was_written():
    rows, _ = fc.update_record([], [_ob(gap="28.9", gap_pct="0.79")], "2026-11-30T17:23:00Z")
    filled, notes = fc.update_record(rows, [_ob(first_bar="2026-11-30", gap="29.4", gap_pct="0.8")], "2026-12-01T14:30:00Z")
    assert filled[0]["first_bar"] == "2026-11-30"
    assert (filled[0]["gap"], filled[0]["gap_pct"]) == ("28.9", "0.79")      # 先に書いた段差は残す
    assert filled[0]["observed_at_utc"] == "2026-11-30T17:23:00Z"           # 気付いた時刻のまま
    assert notes == ["GOLD: GCG27.CMX の行を埋めた（first_bar=2026-11-30）"]
    again, notes = fc.update_record(filled, [_ob(first_bar="2026-12-01", gap="1.0", gap_pct="0.03")], "2026-12-02T14:30:00Z")
    assert again == filled and notes == []


def _all_series(today_cont):
    flat = {"2026-11-25": (10.0, 11.0, 9.0, 10.0), "2026-11-27": (10.0, 11.0, 9.0, 10.5), "2026-11-30": (10.5, 11.0, 10.0, 10.8)}
    return {"GC=F": (today_cont, "Gold Feb 27"), "GCG27.CMX": (FEB, ""),
            "CL=F": (flat, "Crude Oil Jan 27"), "CLF27.NYM": (flat, ""),
            "ES=F": (flat, "E-Mini S&P 500 Dec 26"), "ESZ26.CME": (flat, ""),
            "NQ=F": (flat, "Nasdaq 100 Dec 26"), "NQZ26.CME": (flat, "")}


def test_main_writes_the_record_once_and_leaves_it_alone_when_nothing_changed(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(fc, "_current_utc_date", lambda: pd.Timestamp("2026-11-30"))
    series = _all_series(dict(DEC, **{"2026-11-30": FEB["2026-11-30"]}))
    assert fc.main([], fetch_fn=_fetcher(series)) == 0
    out = capsys.readouterr().out
    assert "wrote data/futures_contracts.csv（4 行）" in out
    text = (tmp_path / "data" / "futures_contracts.csv").read_text(encoding="utf-8")
    lines = text.splitlines()
    assert lines[0] == "asset,ticker,contract,contract_month,first_bar,gap,gap_pct,observed_at_utc"
    assert lines[1].startswith("GOLD,GC=F,GCG27.CMX,2027-02,,28.9,0.79,")
    assert lines[2].startswith("WTI,CL=F,CLF27.NYM,2027-01,,,,")
    assert fc.main([], fetch_fn=_fetcher(series)) == 0
    assert "記録は変わらない" in capsys.readouterr().out
    assert (tmp_path / "data" / "futures_contracts.csv").read_text(encoding="utf-8") == text


def test_main_show_prints_without_writing(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(fc, "_current_utc_date", lambda: pd.Timestamp("2026-11-30"))
    assert fc.main(["--show"], fetch_fn=_fetcher(_all_series(dict(DEC, **{"2026-11-30": FEB["2026-11-30"]})))) == 0
    out = capsys.readouterr().out
    assert "11-25× 11-27×" in out and "11-25○ 11-27○" in out
    assert not (tmp_path / "data" / "futures_contracts.csv").exists()


def test_one_failing_asset_is_a_warning_and_all_failing_is_an_error_that_leaves_the_record_alone(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(fc, "_current_utc_date", lambda: pd.Timestamp("2026-11-30"))
    series = _all_series(dict(DEC, **{"2026-11-30": FEB["2026-11-30"]}))
    del series["CL=F"]
    assert fc.main([], fetch_fn=_fetcher(series)) == 0
    out = capsys.readouterr().out
    assert "WARN: WTI を確かめられない" in out and "wrote data/futures_contracts.csv（3 行）" in out
    before = (tmp_path / "data" / "futures_contracts.csv").read_text(encoding="utf-8")
    assert fc.main([], fetch_fn=_fetcher({})) == 1
    assert "どの先物も確かめられなかった。記録には触らない" in capsys.readouterr().out
    assert (tmp_path / "data" / "futures_contracts.csv").read_text(encoding="utf-8") == before


# --------------------------------------------------------------------------- 今夜の観測の写し（ATR10 の表が読む。2026-12-01）
def test_observe_returns_the_contracts_own_closes_for_final_bars_only():
    # 11/30 の晩: 確定した足は 11/24・11/25・11/27。2月限そのものの足の終値を返す（系列の 11/27 は12月限の 3639.6）
    cont = dict(DEC, **{"2026-11-30": FEB["2026-11-30"]})
    ob = fc.observe("GOLD", pd.Timestamp("2026-11-30"), _fetcher({"GC=F": (cont, "Gold Feb 27"), "GCG27.CMX": (FEB, "Gold Feb 27")}))
    assert ob["own_close"] == {"2026-11-24": 3591.1, "2026-11-25": 3564.6, "2026-11-27": 3668.5}
    # 限月別の足を取れなかった晩は空
    ob = fc.observe("GOLD", pd.Timestamp("2026-11-30"), _fetcher({"GC=F": (cont, "Gold Feb 27")}))
    assert ob["own_close"] == {} and ob["own_error"]


def test_main_writes_tonights_observation_next_to_the_record(tmp_path, monkeypatch, capsys):
    import json
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(fc, "_current_utc_date", lambda: pd.Timestamp("2026-11-30"))
    series = _all_series(dict(DEC, **{"2026-11-30": FEB["2026-11-30"]}))
    side = tmp_path / "results" / "futures_contracts_observed.json"
    assert fc.main(["--show"], fetch_fn=_fetcher(series)) == 0 and not side.exists()       # --show は書かない
    assert fc.main([], fetch_fn=_fetcher(series)) == 0
    data = json.loads(side.read_text(encoding="utf-8"))
    assert set(data["assets"]) == set(fc.FUTURES) and data["observed_at_utc"].endswith("Z")
    gold = data["assets"]["GOLD"]
    assert (gold["contract"], gold["code"], gold["contract_month"], gold["last_final"]) == ("GCG27.CMX", "GCG27", "2027-02", "2026-11-27")
    assert gold["own_close"]["2026-11-27"] == 3668.5
    first = side.read_text(encoding="utf-8")
    assert fc.main([], fetch_fn=_fetcher(series)) == 0                                      # 記録が変わらない晩も、写しは書く
    assert "記録は変わらない" in capsys.readouterr().out and side.exists()
    assert json.loads(side.read_text(encoding="utf-8"))["assets"] == json.loads(first)["assets"]
    assert fc.main([], fetch_fn=_fetcher({})) == 1 and not side.exists()                   # 確かめられなかった晩は、前の写しを残さない


def test_main_can_skip_the_observation_file(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(fc, "_current_utc_date", lambda: pd.Timestamp("2026-11-30"))
    series = _all_series(dict(DEC, **{"2026-11-30": FEB["2026-11-30"]}))
    assert fc.main(["--observed-out", ""], fetch_fn=_fetcher(series)) == 0
    assert not (tmp_path / "results").exists() and (tmp_path / "data" / "futures_contracts.csv").exists()
