from __future__ import annotations

import sys
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).parent))
import append_weekly_review_log as weekly_ledger
import build_weekly_review as weekly


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def test_weekly_review_prefers_prediction_log_over_stale_latest(monkeypatch, tmp_path: Path):
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("GOOGLE_SERVICE_ACCOUNT_JSON", raising=False)
    monkeypatch.delenv("GOOGLE_SHEET_ID", raising=False)

    write(
        tmp_path / "results" / "signals.csv",
        "date,signal_id,asset,side,rank\n"
        "2026-07-08,STALE-SIGNAL,BTC,NONE,NO_TRADE\n",
    )
    write(
        tmp_path / "results" / "evaluations.csv",
        "signal_id,signal_date,evaluation_status,r_result,asset,side,rank\n"
        "STALE-SIGNAL,2026-07-08,skipped,0,BTC,NONE,NO_TRADE\n",
    )
    write(
        tmp_path / "results" / "latest_evaluations.csv",
        "signal_id,signal_date,evaluation_status,r_result,asset,side,rank\n"
        "STALE-SIGNAL,2026-07-08,skipped,0,BTC,NONE,NO_TRADE\n",
    )
    write(tmp_path / "results" / "market_snapshot.csv", "date,asset,close\n2026-08-28,BTC,100\n")
    write(
        tmp_path / "data" / "signal_log.csv",
        "date,signal_id,asset,side,rank,origin\n"
        "2026-08-28,LOG-BTC,BTC,BUY,B,chatgpt_app\n"
        "2026-08-28,LOG-DXY,DXY,NONE,NO_TRADE,chatgpt_app\n"
        "2026-08-28,LOG-WTI,WTI,NONE,NO_TRADE,chatgpt_app\n",
    )
    write(
        tmp_path / "data" / "prediction_log_scores.csv",
        "date,signal_id,asset,side,rank,status,result_5d,result_10d,r_close_5d\n"
        "2026-08-28,LOG-BTC,BTC,LONG,B,awaiting_horizon,awaiting,awaiting,\n"
        "2026-08-28,LOG-DXY,DXY,NONE,NO_TRADE,awaiting_horizon,not_applicable,not_applicable,\n"
        "2026-08-28,LOG-WTI,WTI,NONE,NO_TRADE,awaiting_horizon,not_applicable,not_applicable,\n",
    )

    review, report_path = weekly.build_review(pd.Timestamp("2026-08-24"), pd.Timestamp("2026-08-30"))

    row = review.iloc[0]
    assert int(row["total_signals"]) == 3
    assert int(row["b_signals"]) == 1
    assert int(row["no_trade_signals"]) == 2
    # 監査F6 (2026-09-06) で期待値を変更。NO_TRADE の2行は result_5d=not_applicable、
    # つまり**方向Rを持ちようがない**行であり、「これから決着する(pending)」ではない。
    # 旧実装は status=awaiting_horizon(=10日未確定)だけを見ていたため3件とも pending
    # にしていた。実データでは pending 116件のうち104件がこの型だった。
    assert int(row["pending_signals"]) == 1
    assert int(row["not_applicable_signals"]) == 2
    assert row["signal_source"] == "prediction_log"
    assert row["evaluation_source"] == "prediction_log_scores"
    assert not bool(row["latest_evaluations_available"])
    assert int(row["prediction_awaiting_rows"]) == 3
    # 監査F6以降、pending は1件（NO_TRADE 2件は not_applicable）。
    # 「評価期間中」の注記は pending>=3 のときだけ出るため、ここでは出ない。
    # 決着0件なので mode_notes 側の「データ不足」が先頭に来る、が正しい挙動。
    assert row["rule_change_1"] == "データ不足"
    assert row["best_asset"] == ""
    assert row["worst_asset"] == ""
    assert "シグナル集計ソース: prediction_log" in Path(report_path).read_text(encoding="utf-8")


def test_weekly_review_uses_live_signals_when_prediction_log_missing(monkeypatch, tmp_path: Path):
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("GOOGLE_SERVICE_ACCOUNT_JSON", raising=False)
    monkeypatch.delenv("GOOGLE_SHEET_ID", raising=False)

    write(
        tmp_path / "results" / "signals.csv",
        "date,signal_id,asset,side,rank\n"
        "2026-08-28,LIVE-GOLD,GOLD,LONG,A\n",
    )
    write(
        tmp_path / "results" / "evaluations.csv",
        "signal_id,signal_date,evaluation_status,r_result,asset,side,rank\n"
        "LIVE-GOLD,2026-08-28,closed,1.2,GOLD,LONG,A\n",
    )
    write(tmp_path / "results" / "market_snapshot.csv", "date,asset,close\n2026-08-28,GOLD,100\n")

    review, _ = weekly.build_review(pd.Timestamp("2026-08-24"), pd.Timestamp("2026-08-30"))

    row = review.iloc[0]
    assert int(row["total_signals"]) == 1
    assert int(row["a_signals"]) == 1
    assert int(row["closed_signals"]) == 1
    assert row["signal_source"] == "signals"
    assert row["evaluation_source"] == "evaluations"
    assert float(row["total_r"]) == 1.2


def test_best_worst_asset_ignores_assets_without_closed_results():
    table = pd.DataFrame(
        [
            {"asset": "BTC", "closed": 0, "total_r": 0.0},
            {"asset": "GOLD", "closed": 0, "total_r": 0.0},
        ]
    )

    assert weekly.best_worst_asset(table) == ("", "")


def test_prediction_scores_non_actionable_rows_do_not_enter_closed_metrics():
    # #125 Codex P2: NO_TRADE等もstatus=scoredになるため、空白Rのままclosedに写すと
    # 勝率の分母が薄まる。closed=scoredかつ数値Rの行のみ。
    scores = pd.DataFrame([
        {"signal_id": "A", "status": "scored", "r_close_5d": 0.5},
        {"signal_id": "B", "status": "scored", "r_close_5d": ""},        # NO_TRADE行
        {"signal_id": "C", "status": "awaiting_horizon", "r_close_5d": ""},
        {"signal_id": "D", "status": "invalid_data", "r_close_5d": ""},
    ])
    ev = weekly.prediction_scores_to_evaluations(scores)
    m = weekly.r_metrics(ev)
    assert m["closed_count"] == 1
    assert m["win_rate"] == 1.0
    by_id = ev.set_index("signal_id")["evaluation_status"]
    assert by_id["B"] == "not_applicable"
    assert by_id["C"] == "pending"
    assert by_id["D"] == "skipped"
    # 除外分は不可視にしない: total = closed+pending+skipped+not_applicable が照合できる
    assert weekly.count_status(ev, "not_applicable") == 1
    assert "not_applicable_signals" in weekly.REVIEW_COLUMNS


def test_ledger_sides_normalized_before_side_table():
    # #125 Codex P2: 台帳はBUY/SELL表記、集計表はLONG/SHORT/NONEを要求。
    # 正規化せずに渡すとactionableな判断がside別集計で全て0件になる。
    ledger = pd.DataFrame([
        {"signal_id": "A", "side": "BUY"},
        {"signal_id": "B", "side": "SELL"},
        {"signal_id": "C", "side": "NONE"},
    ])
    out_sig, _, meta = weekly.select_weekly_inputs(
        pd.DataFrame(), pd.DataFrame(), ledger, pd.DataFrame())
    assert meta["signal_source"] == "prediction_log"
    assert list(out_sig["side"]) == ["LONG", "SHORT", "NONE"]


# --- 週は「予定の土曜」で決める（2026-12-03。runbook §1c・§1m） ---
#
# 定期実行は土曜 03:10 UTC。GitHub の遅れが 19 時間まで伸び（2026-12-02）、あと2時間弱で
# 始まる日が日曜（UTC）になるところまで来た。始まった日を終わりにする従来の窓は、その回で
# 月〜日の週になり、追記型の台帳に、ずれた週の行が残る。


def test_scheduled_period_on_a_saturday_is_the_same_seven_days_as_the_rolling_window():
    for saturday in ["2026-08-29", "2026-11-28", "2026-12-05", "2027-01-02"]:
        end = pd.Timestamp(saturday)
        assert end.weekday() == weekly.SCHEDULED_WEEK_END_WEEKDAY
        assert weekly.scheduled_period(end) == (end - pd.Timedelta(days=6), end)


def test_scheduled_period_does_not_move_when_the_run_starts_late():
    week = (pd.Timestamp("2026-11-29"), pd.Timestamp("2026-12-05"))
    # 12/05（土）の回が、土曜〜次の金曜のどの日に始まっても同じ週
    for day in pd.date_range("2026-12-05", "2026-12-11"):
        assert weekly.scheduled_period(day) == week, day
    # 次の土曜からは次の週
    assert weekly.scheduled_period(pd.Timestamp("2026-12-12")) == (
        pd.Timestamp("2026-12-06"),
        pd.Timestamp("2026-12-12"),
    )


def test_scheduled_period_reads_today_in_utc(monkeypatch):
    week = (pd.Timestamp("2026-11-29"), pd.Timestamp("2026-12-05"))
    # 土曜 23:30 UTC（日本時間では日曜 08:30）: まだ土曜
    monkeypatch.setattr(weekly, "now_utc", lambda: datetime(2026, 12, 5, 23, 30, tzinfo=timezone.utc))
    assert weekly.scheduled_period() == week
    # 日曜 00:10 UTC（予定の 03:10 UTC から 21 時間遅れ）: 週は動かない
    monkeypatch.setattr(weekly, "now_utc", lambda: datetime(2026, 12, 6, 0, 10, tzinfo=timezone.utc))
    assert weekly.scheduled_period() == week
    # 時刻つきの値を渡しても、日付にそろえる
    assert weekly.scheduled_period(pd.Timestamp("2026-12-06 00:10")) == week


def test_default_period_still_ends_on_the_day_the_run_starts(monkeypatch):
    # フラグなしの窓（validation suite が使う）は変えていない。日曜に始まれば月〜日になる。
    class SundayMorning(datetime):
        @classmethod
        def now(cls, tz=None):
            return cls(2026, 12, 6, 9, 5)

    monkeypatch.setattr(weekly, "datetime", SundayMorning)
    assert weekly.default_period() == (pd.Timestamp("2026-11-30"), pd.Timestamp("2026-12-06"))


def run_main(monkeypatch, argv: list[str]) -> list[tuple[pd.Timestamp, pd.Timestamp]]:
    calls: list[tuple[pd.Timestamp, pd.Timestamp]] = []

    def fake_build_review(start: pd.Timestamp, end: pd.Timestamp):
        calls.append((start, end))
        return pd.DataFrame(), ""

    monkeypatch.setattr(weekly, "build_review", fake_build_review)
    monkeypatch.setattr(sys, "argv", ["build_weekly_review.py", *argv])
    assert weekly.main() == 0
    return calls


def test_main_scheduled_week_flag_reviews_the_scheduled_week_and_says_how_late(monkeypatch, capsys):
    monkeypatch.setattr(weekly, "now_utc", lambda: datetime(2026, 12, 6, 0, 10, tzinfo=timezone.utc))
    assert run_main(monkeypatch, ["--scheduled-week"]) == [(pd.Timestamp("2026-11-29"), pd.Timestamp("2026-12-05"))]
    out = capsys.readouterr().out
    assert "scheduled week: 2026-11-29..2026-12-05" in out
    assert "started 1 day(s) after that Saturday" in out

    monkeypatch.setattr(weekly, "now_utc", lambda: datetime(2026, 12, 5, 11, 37, tzinfo=timezone.utc))
    assert run_main(monkeypatch, ["--scheduled-week"]) == [(pd.Timestamp("2026-11-29"), pd.Timestamp("2026-12-05"))]
    assert "started 0 day(s) after that Saturday" in capsys.readouterr().out


def test_main_without_the_flag_keeps_the_old_choices(monkeypatch):
    monkeypatch.setattr(weekly, "default_period", lambda: (pd.Timestamp("2026-11-30"), pd.Timestamp("2026-12-06")))
    assert run_main(monkeypatch, []) == [(pd.Timestamp("2026-11-30"), pd.Timestamp("2026-12-06"))]
    assert run_main(monkeypatch, ["--start", "2026-11-01", "--end", "2026-11-07"]) == [
        (pd.Timestamp("2026-11-01"), pd.Timestamp("2026-11-07"))
    ]


@pytest.mark.parametrize(
    "dates",
    [["--start", "2026-11-29"], ["--end", "2026-12-05"], ["--start", "2026-11-29", "--end", "2026-12-05"]],
)
def test_main_rejects_scheduled_week_together_with_explicit_dates(monkeypatch, dates):
    monkeypatch.setattr(weekly, "build_review", lambda start, end: pytest.fail("build_review must not run"))
    monkeypatch.setattr(sys, "argv", ["build_weekly_review.py", "--scheduled-week", *dates])
    with pytest.raises(ValueError, match="--scheduled-week"):
        weekly.main()


def test_late_run_does_not_add_a_shifted_week_to_the_ledger(monkeypatch, tmp_path: Path):
    monkeypatch.chdir(tmp_path)
    write(tmp_path / "data" / "weekly_review_log.csv", "week_start,week_end,total_signals\n2026-11-22,2026-11-28,70\n")

    def append(period: tuple[pd.Timestamp, pd.Timestamp]) -> list[str]:
        start, end = period
        write(
            tmp_path / "results" / "weekly_review.csv",
            f"week_start,week_end,total_signals\n{start:%Y-%m-%d},{end:%Y-%m-%d},70\n",
        )
        monkeypatch.setattr(sys, "argv", ["append_weekly_review_log.py", "--apply"])
        assert weekly_ledger.main() == 0
        return pd.read_csv(tmp_path / "data" / "weekly_review_log.csv", dtype=str)["week_start"].tolist()

    saturday, sunday = pd.Timestamp("2026-12-05"), pd.Timestamp("2026-12-06")
    # 土曜に始まった回（定期実行でも、手で起動した回でも同じ）
    assert append(weekly.scheduled_period(saturday)) == ["2026-11-22", "2026-11-29"]
    # 同じ週の回が日曜（UTC）に来ても、鍵が同じなので行は増えない
    assert append(weekly.scheduled_period(sunday)) == ["2026-11-22", "2026-11-29"]
    # 始まった日で決める窓のままだと、月〜日の週が別の行として残る（この直しが防ぐ形）
    assert append((sunday - pd.Timedelta(days=6), sunday)) == ["2026-11-22", "2026-11-29", "2026-11-30"]


def test_weekly_workflow_reviews_the_scheduled_week():
    workflow = (Path(__file__).resolve().parent.parent / ".github" / "workflows" / "weekly_review.yml").read_text(
        encoding="utf-8"
    )
    runs = [
        line.strip()
        for line in workflow.splitlines()
        if "build_weekly_review.py" in line and line.strip().startswith("run:")
    ]
    assert runs == ["run: python src/build_weekly_review.py --scheduled-week"]
    # 定期実行は土曜（cron の曜日 6）。scheduled_period の「土曜」（月曜=0 で 5）と同じ前提。
    assert 'cron: "10 3 * * 6"' in workflow
    assert weekly.SCHEDULED_WEEK_END_WEEKDAY == 5
