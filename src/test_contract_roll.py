"""限月の切替をまたいだ判断の測り直し（tools/analysis/contract_roll.py。2026-12-01）。

先物の系列は限月をつないだ足で、継ぎ目の段差を調整していない。水準はそのままで足だけが段差のぶん動くので、届いていない
TP1 に「届いた」と記録されたり、届いていた SL が届かなかったことになる。2026-12-01 の採点で、金の 11/27 の買いが 2月限の足で
TP1 と記録され（12月限の足では届いていない）、原油の 11/20 の売りは時間決済と記録された（12月限の値段にそろえると SL）。
"""
from __future__ import annotations

import importlib.util
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]


def _mod():
    spec = importlib.util.spec_from_file_location("contract_roll", ROOT / "tools" / "analysis" / "contract_roll.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


cr = _mod()

FIRST_BAR = pd.Timestamp("2026-01-26")          # 月曜。1/23（金）までが前の限月の足
DAYS = [d.strftime("%Y-%m-%d") for d in pd.bdate_range("2026-01-05", "2026-01-30")]


def frame(bars: dict, flat: float) -> pd.DataFrame:
    """1/5〜1/30 の営業日の足。bars に無い日は flat の近くで動かない足。"""
    rows = []
    for d in DAYS:
        o, h, l, c = bars.get(d, (flat, flat + 0.5, flat - 0.5, flat))
        rows.append({"date": pd.Timestamp(d), "open": o, "high": h, "low": l, "close": c})
    return pd.DataFrame(rows)


def roll(asset="GOLD", root="GC", code="GCG26", gap=30.0) -> dict:
    return {"asset": asset, "root": root, "code": code, "first_bar": FIRST_BAR, "gap": gap, "source": "記録"}


def order(date, side, lo, hi, sl, tp1, target="", asset="GOLD", rank="B", risk_pct="0.25") -> dict:
    return {"date": date, "signal_id": "%s_%s_%s" % (date.replace("-", ""), asset, side), "asset": asset, "side": side,
            "rank": rank, "risk_pct": risk_pct, "entry_low": str(lo), "entry_high": str(hi), "sl": str(sl), "tp1": str(tp1),
            "verification_target": target}


def ledger(*rows) -> pd.DataFrame:
    return pd.DataFrame(list(rows)).astype(str)


# 金の形: 前の限月は 1000 近辺。1/26 から新しい限月（30 高い）。1/26 の高値 1045 は、前の限月の値段では 1015
GOLD = frame({"2026-01-23": (1002, 1005, 996, 1000),
              "2026-01-26": (1035, 1045, 1028, 1032), "2026-01-27": (1032, 1038, 1026, 1030),
              "2026-01-28": (1032, 1038, 1026, 1030), "2026-01-29": (1032, 1038, 1026, 1030),
              "2026-01-30": (1032, 1038, 1026, 1030)}, flat=1000.0)
# 原油の形: 段差は −0.6（新しい限月のほうが安い）。1/29 の高値 86.6 は、前の限月の値段では 87.2
OIL = frame({"2026-01-23": (83.5, 84.3, 81.6, 84.0), "2026-01-26": (83.6, 83.9, 79.9, 80.2),
             "2026-01-27": (80.4, 82.1, 79.1, 82.0), "2026-01-28": (81.7, 84.3, 80.1, 83.7),
             "2026-01-29": (84.1, 86.6, 82.6, 83.1), "2026-01-30": (83.4, 84.8, 82.3, 82.4)}, flat=83.0)


# --------------------------------------------------------------------------- 限月の読み取り
@pytest.mark.parametrize("text, root, want", [
    ("GCZ26_5D", "GC", "GCZ26"), ("GCZ6", "GC", "GCZ26"), ("COMEX_GCZ26", "GC", "GCZ26"), ("GCZ26_Dec_futures", "GC", "GCZ26"),
    ("GOLD_DEC26_ATR10", "GC", "GCZ26"), ("WTI_Jan27_futures", "CL", "CLF27"), ("WTI_CLF27", "CL", "CLF27"),
    ("CLF27_OHLC", "CL", "CLF27"), ("NQZ26_30500_30750_30900", "NQ", "NQZ26"), ("ESZ6_OHLC", "ES", "ESZ26"),
    ("December 26 contract", "GC", "GCZ26"), ("GCG7", "GC", "GCG27"),
])
def test_stated_contract_reads_the_forms_the_ledger_uses(text, root, want):
    assert cr.stated_contract(text, root, 2026) == want


@pytest.mark.parametrize("text, root", [
    ("CL_contract_ATR10", "CL"), ("WTI_futures_contract", "CL"), ("CL_5D", "CL"), ("ES_5day_R", "ES"), ("NQ_futures", "NQ"),
    ("GOLD_entry_24h_3d_5d_MFE_MAE", "GC"), ("decision_26", "GC"), ("", "GC"), (None, "GC"), ("4200突破", "GC"),
    ("ESZ26_5D", "GC"),          # ほかの資産の限月は、この資産の限月ではない
])
def test_stated_contract_is_none_when_no_month_is_written(text, root):
    assert cr.stated_contract(text, root, 2026) is None


# --------------------------------------------------------------------------- 記録から切替の一覧
def _rec(asset, contract, first_bar, gap):
    return {"asset": asset, "ticker": "", "contract": contract, "contract_month": "", "first_bar": first_bar,
            "gap": gap, "gap_pct": "", "observed_at_utc": ""}


def test_rolls_use_the_last_row_per_asset_and_skip_blank_fields():
    rows = [_rec("WTI", "CLZ26.NYM", "2026-10-21", "-0.9"), _rec("WTI", "CLF27.NYM", "2026-11-23", "-0.57"),
            _rec("GOLD", "GCG27.CMX", "", "28.9"), _rec("SPX", "ESZ26.CME", "2026-09-21", ""), _rec("BTC", "X", "2026-01-01", "1")]
    rolls, notes = cr.rolls_from_record(rows)
    assert [(r["asset"], r["code"], str(r["first_bar"].date()), r["gap"]) for r in rolls] == [("WTI", "CLF27", "2026-11-23", -0.57)]
    assert any(n.startswith("GOLD") and "first_bar" in n for n in notes)
    assert any(n.startswith("SPX") and "gap" in n for n in notes)
    assert any(n.startswith("NASDAQ") and "行が無い" in n for n in notes)


def test_roll_override_fills_the_blank_first_bar_and_keeps_the_recorded_gap():
    rows = [_rec("GOLD", "GCG27.CMX", "", "28.9")]
    rolls, _notes = cr.rolls_from_record(rows, ["GOLD:2026-11-30"])
    assert (rolls[0]["code"], str(rolls[0]["first_bar"].date()), rolls[0]["gap"], rolls[0]["source"]) == ("GCG27", "2026-11-30", 28.9, "--roll")
    rolls, _notes = cr.rolls_from_record(rows, ["gold:2026-11-30:30"])
    assert rolls[0]["gap"] == 30.0
    assert rows[0]["first_bar"] == ""                       # 渡した行は書き換えない


def test_roll_override_picks_an_earlier_recorded_roll_by_its_date():
    rows = [_rec("WTI", "CLF27.NYM", "2026-11-23", "-0.57"), _rec("WTI", "CLG27.NYM", "2026-12-18", "-0.6")]
    rolls, _notes = cr.rolls_from_record(rows)              # 既定は最後の切替
    assert (rolls[0]["code"], str(rolls[0]["first_bar"].date()), rolls[0]["gap"]) == ("CLG27", "2026-12-18", -0.6)
    rolls, _notes = cr.rolls_from_record(rows, ["WTI:2026-11-23"])
    assert (rolls[0]["code"], str(rolls[0]["first_bar"].date()), rolls[0]["gap"], rolls[0]["source"]) == ("CLF27", "2026-11-23", -0.57, "--roll")
    rolls, _notes = cr.rolls_from_record(rows, ["WTI:2026-11-23:-0.7"])
    assert (rolls[0]["code"], rolls[0]["gap"]) == ("CLF27", -0.7)          # 段差だけ手で渡してもよい
    assert [r["first_bar"] for r in rows] == ["2026-11-23", "2026-12-18"]  # 渡した行は書き換えない


def test_roll_override_does_not_borrow_another_rolls_contract_and_gap():
    # 2026-12-28: 記録に無い日付を渡すと、最後の行（別の切替）の限月の名前と段差で測っていた。
    rows = [_rec("WTI", "CLG27.NYM", "2026-12-18", "-0.6")]
    rolls, notes = cr.rolls_from_record(rows, ["WTI:2026-11-23"])
    assert rolls == [] and any(n.startswith("WTI") and "gap" in n for n in notes)       # 段差が分からないので測らない
    rolls, _notes = cr.rolls_from_record(rows, ["WTI:2026-11-23:-0.57"])
    assert (rolls[0]["code"], str(rolls[0]["first_bar"].date()), rolls[0]["gap"]) == ("", "2026-11-23", -0.57)
    assert rows[0]["first_bar"] == "2026-12-18"             # 渡した行は書き換えない


@pytest.mark.parametrize("bad", ["GOLD", "GOLD:not-a-date", "BTC:2026-11-30", "GOLD:2026-11-30:1:2"])
def test_roll_override_rejects_what_it_cannot_read(bad):
    with pytest.raises(ValueError):
        cr.rolls_from_record([], [bad])


def test_the_real_record_parses():
    import futures_contracts as fc
    rolls, _notes = cr.rolls_from_record(fc.read_rows(ROOT / "data" / "futures_contracts.csv"))
    for r in rolls:
        assert r["root"] == fc.FUTURES[r["asset"]][1] and isinstance(r["first_bar"], pd.Timestamp) and r["gap"] == r["gap"]


# --------------------------------------------------------------------------- 足をそろえる
def test_old_terms_shifts_only_bars_from_the_first_bar_and_leaves_the_input_alone():
    before = GOLD.copy()
    out = cr.to_old_terms(GOLD, FIRST_BAR, 30.0)
    pd.testing.assert_frame_equal(GOLD, before)
    pre, post = out[out["date"] < FIRST_BAR], out[out["date"] >= FIRST_BAR]
    pd.testing.assert_frame_equal(pre, GOLD[GOLD["date"] < FIRST_BAR])
    assert post.iloc[0][["open", "high", "low", "close"]].tolist() == [1005, 1015, 998, 1002]


def test_new_terms_shifts_only_bars_before_the_first_bar():
    out = cr.to_new_terms(GOLD, FIRST_BAR, 30.0)
    assert out[out["date"] == "2026-01-23"].iloc[0][["open", "high", "low", "close"]].tolist() == [1032, 1035, 1026, 1030]
    pd.testing.assert_frame_equal(out[out["date"] >= FIRST_BAR], GOLD[GOLD["date"] >= FIRST_BAR])


# --------------------------------------------------------------------------- そろえ先
def test_basis_follows_the_contract_written_in_the_ledger():
    r = roll()
    assert cr.basis_of(order("2026-01-27", "BUY", 1, 2, 0, 3, "GCF26_5D"), GOLD, r) == ("old", "GCF26")   # 切替の後でも、書いてあれば前の限月
    assert cr.basis_of(order("2026-01-21", "BUY", 1, 2, 0, 3, "COMEX_GCG26"), GOLD, r) == ("new", "GCG26")  # 切替の前でも、新しい限月


def test_a_later_contract_written_in_the_ledger_is_not_the_old_one():
    # 2026-12-28: 前の切替を測り直すと、その次の限月で書かれた行まで「前の限月の値段」として動かしていた。
    r = roll()                                                                                          # 切替の先は GCG26
    assert cr.basis_of(order("2026-01-27", "BUY", 1, 2, 0, 3, "GCJ26_5D"), GOLD, r) == ("new", "GCJ26")   # その次の限月
    assert cr.basis_of(order("2026-01-27", "BUY", 1, 2, 0, 3, "GCZ25_5D"), GOLD, r) == ("old", "GCZ25")   # 年をまたいで前の限月
    assert cr.stated_is_old("GCZ25", "GCG26") and cr.stated_is_old("GCF26", "GCG26")
    assert not cr.stated_is_old("GCG26", "GCG26") and not cr.stated_is_old("GCJ26", "GCG26") and not cr.stated_is_old("NQH27", "NQZ26")
    assert cr.stated_is_old("XX", "GCG26")                                  # 並べられない名前は、違えば前とみなす
    assert not cr.stated_is_old(None, "GCG26") and not cr.stated_is_old("GCF26", "")
    led = ledger(order("2026-02-10", "SELL", 1, 2, 3, 0, "GCJ26_5D"))       # 15日後・その次の限月を書いている: 対象外
    assert cr.target_rows(led, r, 14).empty


def test_basis_without_a_written_contract_follows_the_last_closed_bar():
    r = roll()
    assert cr.basis_of(order("2026-01-23", "BUY", 1, 2, 0, 3), GOLD, r) == ("old", None)      # 金曜の朝。閉まっていた足は 1/22
    assert cr.basis_of(order("2026-01-24", "BUY", 1, 2, 0, 3), GOLD, r) == ("old", None)      # 土曜。閉まっていた足は 1/23
    assert cr.basis_of(order("2026-01-26", "BUY", 1, 2, 0, 3), GOLD, r) == ("old", None)      # 月曜の朝。1/26 の足はまだ始まっていない
    assert cr.basis_of(order("2026-01-27", "BUY", 1, 2, 0, 3), GOLD, r) == ("new", None)      # 火曜の朝。閉まっていた足は 1/26


def test_basis_ignores_the_written_contract_when_the_roll_has_no_code():
    r = dict(roll(), code="")
    assert cr.basis_of(order("2026-01-27", "BUY", 1, 2, 0, 3, "GCF26"), GOLD, r) == ("new", "GCF26")


# --------------------------------------------------------------------------- 対象の行
def test_targets_are_orders_around_the_roll_plus_later_rows_that_still_name_another_contract():
    led = ledger(
        order("2026-01-09", "BUY", 1, 2, 0, 3),                           # 17日前: 対象外
        order("2026-01-12", "BUY", 1, 2, 0, 3),                           # 14日前: 対象
        order("2026-01-23", "SELL", 1, 2, 3, 0),
        order("2026-01-23", "NONE", 1, 2, 0, 3, rank="N"),                # 見送り
        order("2026-01-22", "BUY", 1, 2, 0, 3, risk_pct="0"),             # 注文ではない
        order("2026-01-22", "BUY", 1, 2, 0, 3, asset="WTI"),              # ほかの資産
        order("2026-02-09", "BUY", 1, 2, 0, 3),                           # 14日後: 対象
        order("2026-02-10", "BUY", 1, 2, 0, 3),                           # 15日後・限月を書いていない: 対象外
        order("2026-02-10", "SELL", 1, 2, 3, 0, "GCF26_5D"),              # 15日後・前の限月を書いている: 対象
        order("2026-02-11", "SELL", 1, 2, 3, 0, "GCG26_5D"),              # 15日後・新しい限月を書いている: 対象外
    )
    got = cr.target_rows(led, roll(), 14)
    assert sorted(zip(got["date"], got["side"])) == [("2026-01-12", "BUY"), ("2026-01-23", "SELL"), ("2026-02-09", "BUY"), ("2026-02-10", "SELL")]


# --------------------------------------------------------------------------- 測り直し
def test_tp1_reached_only_through_the_step_is_not_reached_on_aligned_bars():
    led = ledger(order("2026-01-23", "BUY", 995, 1000, 950, 1040, "GCF26_5D"))
    (it,) = cr.remeasure(led, pd.DataFrame(), GOLD, roll())
    assert it["basis"] == "old" and it["changes"] and it["reproduces"]
    assert (it["plain"]["status"], it["plain"]["exit_date"], it["plain"]["r_result"]) == ("filled_tp1", "2026-01-26", 0.8)
    assert (it["aligned"]["status"], it["aligned"]["exit_date"], it["aligned"]["exit_price"], it["aligned"]["r_result"]) == (
        "filled_time_exit", "2026-01-30", 1000.0, 0.0)
    assert it["aligned"]["asset"] == "GOLD#OLD"
    assert it["aligned"]["fill_price"] == it["plain"]["fill_price"] == 1000.0       # 水準は動かさない


def test_sl_missed_through_the_step_is_hit_on_aligned_bars():
    led = ledger(order("2026-01-23", "SELL", 82, 84, 87, 76, asset="WTI"))
    (it,) = cr.remeasure(led, pd.DataFrame(), OIL, roll("WTI", "CL", "CLG26", -0.6))
    assert it["basis"] == "old" and it["stated"] is None and it["changes"]
    assert (it["plain"]["status"], it["plain"]["exit_date"], it["plain"]["r_result"]) == ("filled_time_exit", "2026-01-30", -0.08)
    assert (it["aligned"]["status"], it["aligned"]["exit_date"], it["aligned"]["r_result"]) == ("filled_sl", "2026-01-29", -1.0)


def test_a_row_written_in_new_contract_prices_before_the_roll_uses_new_terms():
    # 1/21 に、新しい限月の値段（前の限月 +30）で帯を書いた買い。つなぎ足の 1/21〜1/23 は前の限月なので、帯に届かない
    led = ledger(order("2026-01-21", "BUY", 1028, 1032, 980, 1070, "GCG26"))
    (it,) = cr.remeasure(led, pd.DataFrame(), GOLD, roll())
    assert it["basis"] == "new" and it["changes"]
    assert it["plain"]["fill_date"] == "2026-01-26" and it["aligned"]["fill_date"] == "2026-01-21"
    assert it["aligned"]["asset"] == "GOLD#NEW"


def test_a_row_settled_before_the_roll_does_not_change():
    led = ledger(order("2026-01-12", "BUY", 999, 1000, 990, 1000.4, "GCF26"))
    (it,) = cr.remeasure(led, pd.DataFrame(), GOLD, roll())
    assert it["plain"]["status"] == "filled_tp1" and not it["changes"]


def test_reproduces_is_false_when_the_record_disagrees_with_the_local_bars():
    led = ledger(order("2026-01-23", "BUY", 995, 1000, 950, 1040, "GCF26_5D"))
    (it,) = cr.remeasure(led, pd.DataFrame(), GOLD, roll())
    same = pd.DataFrame([it["plain"]])
    other = same.assign(status="open", exit_date="", exit_price=float("nan"), r_result=float("nan"))
    assert cr.remeasure(led, same, GOLD, roll())[0]["reproduces"]
    assert not cr.remeasure(led, other, GOLD, roll())[0]["reproduces"]


# --------------------------------------------------------------------------- 本文と週の数字
def _record(led, frames) -> pd.DataFrame:
    import simulate_execution as se
    rows = [se.simulate_row(r, frames[r["asset"]], "t") for _, r in led.iterrows()]
    return pd.DataFrame(rows, columns=se.COLUMNS)


def test_report_shows_the_changed_row_and_the_weekly_difference():
    led = ledger(order("2026-01-23", "BUY", 995, 1000, 950, 1040, "GCF26_5D"))
    frames = {"GOLD": GOLD}
    text = cr.report(led, _record(led, frames), frames, [roll()], ["WTI: 記録に行が無い"], weeks=2, context=frozenset())
    assert "測っていない切替 — WTI: 記録に行が無い" in text
    assert "そろえると結果が変わる行 1 / 記録を再現できない行 0" in text
    assert "台帳の限月 GCF26 → 前の限月の値段｜変わる" in text
    assert "つなぎ足    : TP1 約定 01/23 @1000 → 01/26 @1040 +0.80R" in text
    assert "そろえた足  : 時間決済 約定 01/23 @1000 → 01/30 @1000 +0.00R" in text
    # 1/26 の週: 記録は TP1 の +0.80R、そろえると時間決済の 0。前の週の終わり（1/23 の終値 1000）の含みはどちらも 0
    assert "01/26 の週（01/30 まで）: 記録 +0.80R（うち確定 +0.80R）→ そろえると +0.00R（うち確定 +0.00R）（差 -0.80R）" in text


def test_open_rows_are_marked_on_their_own_bars():
    # 1/23 に約定した売りが、帳面の最後（1/30）まで進行中になるよう、期限の足を落とした足で測る
    short = GOLD[GOLD["date"] <= "2026-01-29"].reset_index(drop=True)
    led = ledger(order("2026-01-23", "SELL", 1000, 1004, 1100, 900, "GCF26_5D"))
    frames = {"GOLD": short}
    text = cr.report(led, _record(led, frames), frames, [roll()], [], weeks=2, context=frozenset())
    assert "含みだけ違う" in text
    assert "つなぎ足    : 進行中 約定 01/23 @1000（含み -0.30R）" in text           # (1000 − 1030) ÷ 100
    assert "そろえた足  : 進行中 約定 01/23 @1000（含み +0.00R）" in text           # (1000 − 1000) ÷ 100
    assert "記録 -0.30R（うち確定 +0.00R）→ そろえると +0.00R（うち確定 +0.00R）（差 +0.30R）" in text


def test_context_filter_uses_the_original_asset_of_remeasured_rows():
    # 取引しない資産に GOLD を入れたら、記録の GOLD も、測り直した GOLD（asset は GOLD#OLD）も、取引する資産から外れる。
    # 金は、そろえた足の時間決済が 0 でない形にする（1/30 の終値 1040 → 前の限月の値段で 1010 → +0.20R）
    gold_bars = GOLD.copy()
    gold_bars.loc[gold_bars["date"] == "2026-01-30", ["high", "close"]] = [1041.0, 1040.0]
    led = ledger(order("2026-01-23", "BUY", 995, 1000, 950, 1040, "GCF26_5D"), order("2026-01-23", "SELL", 82, 84, 87, 76, asset="WTI"))
    frames = {"GOLD": gold_bars, "WTI": OIL}
    text = cr.report(led, _record(led, frames), frames, [roll()], [], weeks=1, context=frozenset({"GOLD"}))
    everything, traded = text.split("\n取引する資産\n")
    # 金: 記録 TP1 +0.80R・そろえると +0.20R。原油（測り直さない）: 時間決済 −0.08R、前の週の終わりの含みは −0.40R なので週の変化は +0.32R
    assert "記録 +1.12R（うち確定 +0.72R）→ そろえると +0.52R（うち確定 +0.12R）（差 -0.60R）" in everything
    assert "記録 +0.32R（うち確定 -0.08R）→ そろえると +0.32R（うち確定 -0.08R）（差 +0.00R）" in traded


def test_report_without_target_rows_says_so():
    frames = {"GOLD": GOLD}
    led = ledger(order("2025-11-03", "BUY", 1, 2, 0, 3))
    text = cr.report(led, _record(led, frames), frames, [roll()], [], weeks=2, context=frozenset())
    assert "対象の行なし" in text


def test_main_runs_end_to_end_and_reports_unreadable_inputs(tmp_path, capsys):
    led = ledger(order("2026-01-23", "BUY", 995, 1000, 950, 1040, "GCF26_5D"))
    raw = tmp_path / "raw"
    raw.mkdir()
    GOLD.assign(date=GOLD["date"].dt.strftime("%Y-%m-%d")).to_csv(raw / "GOLD.csv", index=False)
    led.to_csv(tmp_path / "ledger.csv", index=False)
    _record(led, {"GOLD": GOLD}).to_csv(tmp_path / "sim.csv", index=False)
    (tmp_path / "contracts.csv").write_text(
        "asset,ticker,contract,contract_month,first_bar,gap,gap_pct,observed_at_utc\nGOLD,GC=F,GCG26.CMX,2026-02,,30,3.0,x\n", encoding="utf-8")
    base = ["--ledger", str(tmp_path / "ledger.csv"), "--sim", str(tmp_path / "sim.csv"),
            "--contracts", str(tmp_path / "contracts.csv"), "--raw-dir", str(raw), "--weeks", "2", "--context-assets", ""]

    assert cr.main(base) == 0
    out = capsys.readouterr().out
    assert "GOLD: 記録の first_bar がまだ空欄" in out and "変わる" not in out

    assert cr.main(base + ["--roll", "GOLD:2026-01-26"]) == 0
    out = capsys.readouterr().out
    assert "そろえると結果が変わる行 1" in out and "（差 -0.80R）" in out

    assert cr.main(base + ["--roll", "GOLD:someday"]) == 1
    assert "読めなかった" in capsys.readouterr().out
    assert cr.main(["--ledger", str(tmp_path / "missing.csv")] + base[2:]) == 1
    assert "読めなかった" in capsys.readouterr().out
    assert cr.main(base[:6] + ["--raw-dir", str(tmp_path / "empty")] + base[8:]) == 1
    assert "価格" in capsys.readouterr().out
