"""定期実行のログから Pandas4Warning を数える道具（tools/pandas4_log_census.py）。

2026-12-01、本番でしか通らない形の警告を、ログを手で数えて見つけた（PR #261）。そのとき踏んだものを試験にしてある:
- 語だけで探すと、コマンドの表示やステップ名まで当たる（#262）。警告の行の形だけを数える。
- import された側の行は、`PYTHONWARNINGS` が付いた実行でしかログに出ない。見えていない実行の 0 行を「無い」と読まない。
- 数えた結果そのものが次の回のログに残る。自分の出力を数え直さない。

網には出ない（gh を呼ぶ部分は差し替える）。経緯は docs/operations_runbook.md §1k。
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import pandas4_log_census as census  # noqa: E402

WORK = "/home/runner/work/tactical-swing-os/tactical-swing-os"
SITE = "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages"
FILL = "'str' is not supported as a fill value for float64 dtype. In a future version, calling fillna with an incompatible value will raise."


def log(*lines, job="daily-cycle", step="Build report") -> str:
    """`gh run view --log` の形（ジョブ・ステップ・時刻つきの本文をタブで区切る）にする。"""
    return "".join(f"{job}\t{step}\t2026-12-07T07:23:{i % 60:02d}.1234567Z {line}\n" for i, line in enumerate(lines))


ENV_BLOCK = ["##[group]Run python src/build_report.py", "shell: /usr/bin/bash -e {0}", "env:",
             "  PYTHONWARNINGS: default::DeprecationWarning", "  pythonLocation: /opt/hostedtoolcache/Python/3.11.18/x64", "##[endgroup]"]

DAILY_LOG = (
    log("Successfully installed PyYAML-6.0.4 numpy-2.4.6 pandas-3.1.2 yfinance-1.8.0", step="Install dependencies")
    + log(*ENV_BLOCK,
          f"{WORK}/src/build_report.py:38: Pandas4Warning: {FILL}",
          '  formatted = view.fillna("").astype(str)',
          f"{WORK}/src/build_report.py:38: Pandas4Warning: {FILL}",
          '  formatted = view.fillna("").astype(str)',
          "report generated: reports/2026-12-07.md")
    + log(f"{WORK}/src/sync_to_sheets.py:85: Pandas4Warning: {FILL}",                 # import された側の行
          f"{WORK}/tools/analysis/monthly_calib.py:102: Pandas4Warning: Series.dt.weekday is deprecated",
          f"{SITE}/yfinance/scrapers/history.py:321: Pandas4Warning: Timestamp.utcnow is deprecated",
          f"{SITE}/somepkg/tools/helper.py:7: Pandas4Warning: inside a library that has a tools/ folder",
          "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/importlib/_bootstrap.py:241: DeprecationWarning: stdlib",
          f"{WORK}/src/repair_evaluations_tab.py:96: DeprecationWarning: The order of arguments in worksheet.update() has changed.",
          f"{WORK}/src/score_market_context.py:50: RuntimeWarning: invalid value encountered in divide",
          step="Sync to Google Sheets")
)

# 数えてはいけない行（どれも「Pandas4Warning」の語を含むが、警告の行ではない）
TRAPS = (
    log("##[group]Run python -m pytest -q -W error::pandas.errors.Pandas4Warning",
        "\x1b[36;1mpython -m pytest -q -W error::pandas.errors.Pandas4Warning\x1b[0m",
        "........................................................................ [ 59%]",
        "1208 passed, 1 skipped in 46.98s",
        job="pandas4-warnings", step="Run pytest with Pandas4Warning as an error")        # ステップ名に語がある（#262）
    + log("src/build_report.py:40: in markdown_table",
          f"E           pandas.errors.Pandas4Warning: {FILL}",
          "FAILED src/test_blank_fill.py::test_report_table_text_for_blank_numeric_cells - pandas.errors.Pandas4Warning: 'str' is…",
          "(node:2885) [DEP0040] DeprecationWarning: The `punycode` module is deprecated. Please use a userland alternative instead.",
          "| `src/build_report.py:38` | Pandas4Warning | 2 | daily_cycle.yml（Build report） | 'str' is not supported… |",
          "結果: 読めたログ 22/24 本。このリポジトリの Pandas4Warning は 2 行（1 か所）。",
          job="pandas4-warnings", step="Run pytest, pandas 4 deprecations as errors")
    # ほかの道具が警告を引用した行（月次の道具の記録の行）。警告そのものは別の行に出るので、ここは数えない
    + log(f"price fetch の警告 2 行（先頭: {WORK}/src/fetch_market.py:55: Pandas4Warning: short message）",
          f"warning - see {WORK}/src/fetch_market.py:55: Pandas4Warning: quoted in the middle of a line",
          job="monthly-calibration", step="Monthly calibration draft")
)


def ours(parsed, category="Pandas4Warning"):
    return [(w["file"], w["line"]) for w in parsed["warnings"] if w["ours"] and w["category"] == category]


# ------------------------------------------------------------------------------------------------ ログを読む

def test_counts_warning_lines_from_this_repository_with_their_place_and_step():
    parsed = census.parse_log(DAILY_LOG)
    assert ours(parsed) == [("src/build_report.py", 38), ("src/build_report.py", 38), ("src/sync_to_sheets.py", 85),
                            ("tools/analysis/monthly_calib.py", 102)]
    first = parsed["warnings"][0]
    assert (first["job"], first["step"], first["message"]) == ("daily-cycle", "Build report", FILL)
    assert parsed["pandas"] == ["3.1.2"]
    assert parsed["env"] == ["default::DeprecationWarning"]


def test_library_and_stdlib_lines_are_not_ours():
    parsed = census.parse_log(DAILY_LOG)
    theirs = [w["file"] for w in parsed["warnings"] if not w["ours"]]
    assert theirs == [f"{SITE}/yfinance/scrapers/history.py", f"{SITE}/somepkg/tools/helper.py",
                      "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/importlib/_bootstrap.py"]


def test_lines_that_only_mention_the_word_are_not_counted():
    assert census.parse_log(TRAPS)["warnings"] == []


@pytest.mark.parametrize("path, expected", [
    (f"{WORK}/src/build_report.py", "src/build_report.py"),
    (f"{WORK}/tools/analysis/contract_roll.py", "tools/analysis/contract_roll.py"),
    ("/private/tmp/copy/src/sync_to_sheets.py", "src/sync_to_sheets.py"),
    (f"{SITE}/pandas/core/frame.py", None),
    (f"{SITE}/somepkg/src/x.py", None),
    ("/usr/lib/python3/dist-packages/tools/x.py", None),
    ("/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/tools/x.py", None),
    (f"{WORK}/conftest.py", None),
])
def test_which_paths_belong_to_this_repository(path, expected):
    assert census.repo_relative(path) == expected


def test_the_indented_lines_of_a_pytest_warnings_summary_are_counted():
    """pytest は、末尾の一覧で警告の行を字下げして出す（週次の validation suite は pytest も回す）。"""
    summary = log("=============================== warnings summary ===============================",
                  "src/test_blank_fill.py: 24 warnings",
                  f"  {WORK}/src/build_report.py:40: Pandas4Warning: {FILL}",
                  '    formatted = view.fillna("").astype(str)',
                  "-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html",
                  job="validation-suite", step="Run pytest")
    assert ours(census.parse_log(summary)) == [("src/build_report.py", 40)]


def test_a_log_without_job_and_step_columns_is_still_read():
    parsed = census.parse_log(f"2026-12-07T07:23:01.1Z {WORK}/src/build_report.py:38: Pandas4Warning: {FILL}\n"
                              f"{WORK}/src/sync_to_sheets.py:85: Pandas4Warning: {FILL}\n")
    assert ours(parsed) == [("src/build_report.py", 38), ("src/sync_to_sheets.py", 85)]
    assert parsed["warnings"][0]["job"] == ""


def test_the_first_line_of_a_step_starts_with_a_byte_order_mark():
    line = f"daily-cycle\tBuild report\t\ufeff2026-12-07T07:23:01.1Z {WORK}/src/build_report.py:38: Pandas4Warning: {FILL}\n"
    assert ours(census.parse_log(line)) == [("src/build_report.py", 38)]


@pytest.mark.parametrize("values, seen", [
    (["default::DeprecationWarning"], True),
    (["always::DeprecationWarning"], True),
    (["error::DeprecationWarning", "ignore"], True),
    ([], False),
    (["ignore::DeprecationWarning"], False),
    (["default::FutureWarning"], False),
])
def test_whether_a_run_shows_warnings_from_imported_modules(values, seen):
    assert census.sees_imported_modules(values) is seen


# ------------------------------------------------------------------------------------------------ 実行を選ぶ

def run(run_id, event="schedule", status="completed", conclusion="success", created="2026-12-07T07:23:10Z"):
    return {"databaseId": run_id, "event": event, "status": status, "conclusion": conclusion, "createdAt": created}


def test_picks_the_latest_finished_scheduled_or_manual_run():
    runs = [run(5, status="in_progress", conclusion=""), run(4, conclusion="cancelled"), run(3, event="pull_request"),
            run(2, event="workflow_dispatch", conclusion="failure"), run(1)]
    assert census.pick_run(runs)["databaseId"] == 2          # 失敗で終わった実行のログも数える（警告は出ている）
    assert census.pick_run([run(5, status="queued", conclusion="")]) is None
    assert census.pick_run([]) is None


def fake_sources(logs: dict, list_errors=(), log_errors=()):
    def list_fn(workflow):
        if workflow in list_errors:
            return None, "HTTP 502"
        return ([run(100 + len(workflow))] if workflow in logs or workflow in log_errors else []), ""

    def fetch_fn(workflow, chosen):
        if workflow in log_errors:
            return None, "failed to get run log: HTTP 410"
        return logs[workflow], ""

    return list_fn, fetch_fn


BLIND_LOG = log("Successfully installed pandas-3.1.2", "shell: /usr/bin/bash -e {0}", "dashboard generated", job="dashboard", step="Build dashboard")


def all_rows():
    workflows = ["daily_cycle.yml", "dashboard.yml", "datetime_audit.yml", "embedding_comparison.yml", "weekly_review.yml"]
    list_fn, fetch_fn = fake_sources({"daily_cycle.yml": DAILY_LOG, "dashboard.yml": BLIND_LOG},
                                     list_errors=["weekly_review.yml"], log_errors=["embedding_comparison.yml"])
    return census.census(workflows, list_fn, fetch_fn)


def test_each_workflow_gets_a_row_even_when_it_could_not_be_counted():
    rows = {row["workflow"]: row for row in all_rows()}
    assert rows["daily_cycle.yml"]["read"] and len(rows["daily_cycle.yml"]["warnings"]) == 9
    assert rows["dashboard.yml"]["read"] and rows["dashboard.yml"]["warnings"] == [] and rows["dashboard.yml"]["env"] == []
    assert not rows["datetime_audit.yml"]["read"] and "数えられる実行が無い" in rows["datetime_audit.yml"]["error"]
    assert not rows["embedding_comparison.yml"]["read"] and "HTTP 410" in rows["embedding_comparison.yml"]["error"]
    assert not rows["weekly_review.yml"]["read"] and "実行の一覧を取れなかった（HTTP 502）" in rows["weekly_review.yml"]["error"]


# ------------------------------------------------------------------------------------------------ 表と終了コード

def test_report_lists_the_places_and_says_which_runs_were_blind():
    report = census.render(all_rows())
    assert "| daily_cycle.yml | 2026-12-07 07:23Z schedule・success（115） | 3.1.2 | 見える | 4 | 2 |" in report
    assert "| dashboard.yml | 2026-12-07 07:23Z schedule・success（113） | 3.1.2 | 見えない | 0 | 0 |" in report
    assert "| datetime_audit.yml | — | — | — | 数えていない: 数えられる実行が無い" in report
    assert "| `src/build_report.py:38` | Pandas4Warning | 2 | daily_cycle.yml（Build report） |" in report
    assert "| `src/sync_to_sheets.py:85` | Pandas4Warning | 1 | daily_cycle.yml（Sync to Google Sheets） |" in report
    assert "### ライブラリの中の行" in report and "yfinance/scrapers/history.py:321" in report
    assert "| `src/repair_evaluations_tab.py:96` | DeprecationWarning | 1 |" in report          # ほかの予告（赤にはしない）
    assert "RuntimeWarning" not in report                                                        # 予告でない警告は出さない
    assert "結果: 読めたログ 2/5 本。このリポジトリの Pandas4Warning は 4 行（3 か所）。" in report
    assert "import された側が見えていない実行: 1 本（dashboard.yml）。" in report


def test_the_report_is_not_counted_when_the_next_run_reads_this_log(tmp_path, capsys):
    """数えた結果は、見張りのジョブのログに残る。次の回がそのログを読んでも、自分の出力を警告として数えない。"""
    logs = tmp_path / "logs"
    logs.mkdir()
    (logs / "daily_cycle.yml.log").write_text(DAILY_LOG, encoding="utf-8")
    assert census.main(["--logs-dir", str(logs), "--workflow", "daily_cycle.yml", "--fail-on-found"]) == 2
    printed = capsys.readouterr().out
    assert "src/build_report.py:38" in printed and "::error::" in printed
    as_next_log = log(*printed.splitlines(), job="pandas4-warnings", step="Count pandas 4 deprecation lines")
    assert census.parse_log(as_next_log)["warnings"] == []
    assert census.parse_log(printed)["warnings"] == []


def test_exit_codes():
    rows = all_rows()
    assert census.exit_code(rows, fail_on_found=True) == 2
    assert census.exit_code(rows, fail_on_found=False) == 0             # 表を出すだけの使い方では、見つけても 0
    clean = census.census(["dashboard.yml"], *fake_sources({"dashboard.yml": BLIND_LOG}))
    assert census.exit_code(clean, fail_on_found=True) == 0
    unread = census.census(["weekly_review.yml", "datetime_audit.yml"], *fake_sources({}, list_errors=["weekly_review.yml"]))
    assert census.exit_code(unread, fail_on_found=True) == 1            # 1本も読めていないのに「0 行」と言わない
    assert census.exit_code(unread, fail_on_found=False) == 1


def test_library_lines_and_other_notices_do_not_turn_the_watch_red():
    only_theirs = log(f"{SITE}/yfinance/scrapers/history.py:321: Pandas4Warning: Timestamp.utcnow is deprecated",
                      f"{WORK}/src/repair_evaluations_tab.py:96: DeprecationWarning: The order of arguments has changed.")
    rows = census.census(["daily_cycle.yml"], *fake_sources({"daily_cycle.yml": only_theirs}))
    assert census.exit_code(rows, fail_on_found=True) == 0
    assert census.watched_ours(rows) == []


def test_main_reads_saved_logs_and_appends_the_same_table_to_the_summary(tmp_path, capsys):
    logs = tmp_path / "logs"
    logs.mkdir()
    (logs / "dashboard.yml.log").write_text(BLIND_LOG, encoding="utf-8")
    summary = tmp_path / "summary.md"
    summary.write_text("前のステップの要約\n", encoding="utf-8")
    code = census.main(["--logs-dir", str(logs), "--workflow", "dashboard.yml", "--workflow", "daily_cycle.yml",
                        "--summary", str(summary), "--fail-on-found"])
    printed = capsys.readouterr().out
    assert code == 0 and "::error::" not in printed
    assert "| dashboard.yml | 保存したログ | 3.1.2 | 見えない | 0 | 0 |" in printed
    assert "| daily_cycle.yml | — | — | — | 数えていない:" in printed
    text = summary.read_text(encoding="utf-8")
    assert text.startswith("前のステップの要約\n") and "## 定期実行のログの Pandas4Warning" in text


def test_main_says_so_when_no_log_could_be_read(tmp_path, capsys):
    assert census.main(["--logs-dir", str(tmp_path), "--workflow", "daily_cycle.yml"]) == 1
    assert "::error::定期実行のログを1本も読めなかった" in capsys.readouterr().out


# ------------------------------------------------------------------------------------------------ 数える対象と gh

def test_targets_are_the_workflows_that_run_this_repositorys_python():
    targets = census.workflow_targets(ROOT)
    assert {"daily_cycle.yml", "dashboard.yml", "validation_suite.yml", "monthly_calibration.yml"} <= set(targets)
    assert "tests.yml" not in targets and "pr_review_gate.yml" not in targets        # pytest だけ・Python を動かさない
    assert targets == sorted(targets) and len(targets) >= 20


@pytest.mark.parametrize("text, runs", [
    ("        run: python src/build_report.py\n", True),
    ("          python tools/throughput_watch.py --fail-on-alert || echo x\n", True),
    ("          out=$(python3 -B tools/ledger_freshness.py --fail-on-alert)\n", True),
    ("        run: python -m pytest -q --junitxml=results/pytest.xml\n", False),
    ("        run: pip install -r requirements.txt\n", False),
    ("          bash tools/ci_push_main.sh main\n", False),
])
def test_which_lines_run_this_repositorys_python(text, runs):
    assert bool(census.RUNS_REPO_PYTHON.search(text)) is runs


def test_gh_failures_come_back_as_text_not_as_exceptions(monkeypatch):
    def missing(*args, **kwargs):
        raise FileNotFoundError("gh")

    def slow(*args, **kwargs):
        raise subprocess.TimeoutExpired(cmd="gh", timeout=180)

    monkeypatch.setattr(census.subprocess, "run", missing)
    assert census.list_runs("daily_cycle.yml", "o/r", "main") == (None, "gh が見つからない")
    monkeypatch.setattr(census.subprocess, "run", slow)
    assert census.fetch_log(1, "o/r") == (None, "gh が 300 秒で終わらなかった")


def test_gh_is_asked_for_the_runs_on_main_and_for_the_log(monkeypatch):
    calls = []

    class Done:
        def __init__(self, returncode, stdout, stderr=""):
            self.returncode, self.stdout, self.stderr = returncode, stdout, stderr

    def fake(cmd, **kwargs):
        calls.append(cmd)
        if cmd[1:3] == ["run", "list"]:
            return Done(0, '[{"databaseId": 7, "event": "schedule", "status": "completed", "conclusion": "success", "createdAt": "2026-12-07T07:23:10Z"}]')
        if cmd[1:3] == ["run", "view"] and cmd[3] == "7":
            return Done(0, DAILY_LOG)
        return Done(1, "", "failed to get run log: HTTP 410: Server Error\n")

    monkeypatch.setattr(census.subprocess, "run", fake)
    runs, error = census.list_runs("daily_cycle.yml", "o/r", "main")
    assert error == "" and runs[0]["databaseId"] == 7
    assert calls[0] == ["gh", "run", "list", "--workflow", "daily_cycle.yml", "--branch", "main", "--limit", "20",
                        "--json", "databaseId,event,status,conclusion,createdAt", "--repo", "o/r"]
    text, error = census.fetch_log(7, "o/r")
    assert error == "" and text == DAILY_LOG
    assert calls[1] == ["gh", "run", "view", "7", "--log", "--repo", "o/r"]
    assert census.fetch_log(8, "") == (None, "failed to get run log: HTTP 410: Server Error")
    assert calls[2] == ["gh", "run", "view", "8", "--log"]
