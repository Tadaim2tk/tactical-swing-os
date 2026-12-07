"""このリポジトリの Python を動かす workflow は、import された側の行の警告もログに出す設定になっていること。

Python の既定では、DeprecationWarning（pandas の Pandas4Warning はその仲間）は、実行したスクリプト自身の行の分しか表示されない。
2026-12-01、pending reevaluation が `sync_to_sheets.py` を import して同じ行を通っていたのに、ログは 0 行だった。
見えない実行の「0 行」は「無い」ではない。workflow に `PYTHONWARNINGS` を付けて、import された側まで出す（2026-12-07）。

ここでは、付け忘れた workflow（新しく足したもの・ステップで上書きしたもの）を PR の試験で見つける。
数えるのは週次の validation suite の pandas4-warnings ジョブ（tools/pandas4_log_census.py）。経緯は docs/operations_runbook.md §1k。
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml", reason="PyYAML が無い環境ではスキップ(CIには存在)")

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW_DIR = ROOT / ".github" / "workflows"
sys.path.insert(0, str(ROOT / "tools"))
import pandas4_log_census as census  # noqa: E402

EXPECTED = "default::DeprecationWarning"


def steps_running_repo_python():
    """(workflow, ジョブ, ステップ, そのステップに効く PYTHONWARNINGS の値) を、`python src/…`・`python tools/…` を動かすステップごとに返す。"""
    for path in sorted(WORKFLOW_DIR.glob("*.yml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        top = data.get("env") or {}
        for job_name, job in (data.get("jobs") or {}).items():
            for index, step in enumerate(job.get("steps") or []):
                if census.RUNS_REPO_PYTHON.search(step.get("run") or ""):
                    env = {**top, **(job.get("env") or {}), **(step.get("env") or {})}       # 内側の指定が勝つ
                    yield path.name, job_name, step.get("name") or f"#{index + 1}", env.get("PYTHONWARNINGS")


def test_the_steps_were_found():
    found = list(steps_running_repo_python())
    assert len(found) >= 100                                    # 探し方を間違えて「0 件で合格」にならないように
    assert len({workflow for workflow, *_ in found}) >= 20


def test_every_step_that_runs_repo_python_shows_warnings_from_imported_modules():
    missing = [f"{workflow} / {job} / {step}: PYTHONWARNINGS={value!r}"
               for workflow, job, step, value in steps_running_repo_python() if value != EXPECTED]
    assert not missing, (
        "import された側の行の警告がログに出ないステップ（workflow の先頭に env: PYTHONWARNINGS: "
        f'"{EXPECTED}" を置く）:\n' + "\n".join(missing))


def test_the_census_counts_exactly_these_workflows_and_reads_this_value_as_visible():
    """数える道具（文字で探す）と、この試験（YAML を読む）が、同じ workflow を対象にしていること。"""
    assert sorted({workflow for workflow, *_ in steps_running_repo_python()}) == census.workflow_targets(ROOT)
    assert census.sees_imported_modules([EXPECTED])


def test_the_watch_job_can_read_logs_and_counts_even_when_the_tests_fail():
    job = yaml.safe_load((WORKFLOW_DIR / "validation_suite.yml").read_text(encoding="utf-8"))["jobs"]["pandas4-warnings"]
    assert job["permissions"] == {"contents": "read", "actions": "read"}          # ログを読むだけ。書く権限は持たせない
    counting = [step for step in job["steps"] if "pandas4_log_census.py" in (step.get("run") or "")]
    assert len(counting) == 1
    step = counting[0]
    assert "--fail-on-found" in step["run"] and "$GITHUB_STEP_SUMMARY" in step["run"]
    assert step["if"] == "always()"
    assert list(step["env"]) == ["GH_TOKEN"]
    # `gh run view --log` は各行の先頭にステップ名を付ける。名前に警告の型の名前があると、語で探したときに全行が当たる（#262）
    assert all("Pandas4Warning" not in (s.get("name") or "") for s in job["steps"])
