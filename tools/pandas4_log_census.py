#!/usr/bin/env python3
"""定期実行のログから、pandas が「4 で例外にする」と予告している呼び方（Pandas4Warning）を数える（観測だけ）。

2026-12-01、夜の定期実行のログに Pandas4Warning が残っていた（PR #261 で直した2つの形）。試験の警告は 0 のままだった。
本番でしか通らない形は、定期実行のログを数えないと分からない。その数え方を道具にした（手順書 §1k）。

- 数えるのは、この道具が置いてある作業ツリーの workflow のうち、`python src/…`・`python tools/…` を動かすもの。
  それぞれ、main での直近の実行（定期実行か手動の起動で、成功か失敗で終わったもの）を1本ずつ読む。
- 警告の行は `/…/src/x.py:38: Pandas4Warning: 文` の形で、行の先頭がパス。この形の行だけを数える
  （語だけで探すと、コマンドの表示やステップ名まで当たる。行の途中に同じ形が出てくる行＝ほかの道具が警告を引用した行も数えない）。
- Python の既定では、import された側の行の警告はログに出ない。workflow が `PYTHONWARNINGS` を付けている実行でだけ見える。
  どの実行がそうだったかを、ログの env の表示から読んで表に出す（見えていない実行の 0 行を「無い」と読まないため）。
- このリポジトリの行（src/・tools/）と、ライブラリの中の行を分ける。直せるのは前者だけ。

    python tools/pandas4_log_census.py                    # 数えて表にする（gh が要る。読むだけ）
    python tools/pandas4_log_census.py --fail-on-found    # このリポジトリの行が1つでもあれば exit 2（週次の見張りが使う）
    python tools/pandas4_log_census.py --workflow daily_cycle.yml --save-logs /tmp/logs
    python tools/pandas4_log_census.py --logs-dir /tmp/logs   # 取ってあるログ（<workflow>.log）を数えるだけ。網に出ない

終了コード: 0 = 数えた（--fail-on-found のときは 0 行だった）／2 = このリポジトリの行があった（--fail-on-found のときだけ）／
1 = 1本もログを読めなかった（数えられていないので、「0 行」とは言えない）。
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WATCHED = ("Pandas4Warning",)                 # これが、このリポジトリの行に1つでもあれば赤

# workflow の本文に、このリポジトリの Python のスクリプトを動かす行があるか（付け忘れを見る試験も同じ式を使う）
RUNS_REPO_PYTHON = re.compile(r"\bpython3?\s+(?:-\S+\s+)*(?:src|tools)/\S+\.py\b")
# 警告の行。行の先頭が絶対パス（Python 3.9 以降、実行したスクリプトの行も絶対パスで出る）。pytest の一覧は字下げして出す
WARNING_LINE = re.compile(r"^\s*(?P<path>/[^\s:]+\.py):(?P<line>\d+): (?P<category>[A-Za-z_]\w*Warning): (?P<message>.*)$")
REPO_FILE = re.compile(r"^(?P<root>.*)/(?P<rel>(?:src|tools)/[^\s:]+\.py)$")
NOT_OURS = ("/site-packages/", "/dist-packages/", "/lib/python")
OTHER_NOTICES = re.compile(r"Deprecat|Future|^Pandas\d+Warning$")       # 一覧には出すが、赤にはしない
TIMESTAMP = re.compile(r"^\ufeff?\d{4}-\d\d-\d\dT[\d:.]+Z ?")
ENV_LINE = re.compile(r"^\s*PYTHONWARNINGS: (?P<value>\S+)\s*$")
PANDAS_VERSION = re.compile(r"\bpandas-(\d+\.\d+\.\d+)\b")
USABLE_EVENTS = ("schedule", "workflow_dispatch")
USABLE_CONCLUSIONS = ("success", "failure")


def workflow_targets(root: Path) -> list:
    """このリポジトリの Python のスクリプトを動かす workflow のファイル名（アルファベット順）。"""
    directory = root / ".github" / "workflows"
    return sorted(p.name for p in directory.glob("*.yml") if RUNS_REPO_PYTHON.search(p.read_text(encoding="utf-8")))


def repo_relative(path: str):
    """警告の行のパスが、このリポジトリの src/・tools/ の下なら相対パスを返す。ライブラリや標準ライブラリなら None。"""
    match = REPO_FILE.match(path)
    if not match or any(mark in match.group("root") + "/" for mark in NOT_OURS):
        return None
    return match.group("rel")


def split_log_line(raw: str) -> tuple:
    """`gh run view --log` の1行を (ジョブ, ステップ, 本文) に分ける。時刻は落とす。タブが無い行は本文だけ。"""
    parts = raw.rstrip("\n").split("\t", 2)
    job, step, rest = parts if len(parts) == 3 else ("", "", raw.rstrip("\n"))
    return job, step, TIMESTAMP.sub("", rest)


def parse_log(text: str) -> dict:
    """1本の実行のログを読む。警告の行・pandas の版・PYTHONWARNINGS の値を返す。"""
    warnings_found, env_values, versions = [], set(), set()
    for raw in text.splitlines():
        job, step, message = split_log_line(raw)
        env = ENV_LINE.match(message)
        if env:
            env_values.add(env.group("value"))
            continue
        if "Successfully installed" in message or "Downloading pandas-" in message:
            versions.update(PANDAS_VERSION.findall(message))
        hit = WARNING_LINE.match(message)
        if not hit:
            continue
        rel = repo_relative(hit.group("path"))
        warnings_found.append({
            "ours": rel is not None,
            "file": rel or hit.group("path"),
            "line": int(hit.group("line")),
            "category": hit.group("category"),
            "message": hit.group("message").strip(),
            "job": job,
            "step": step,
        })
    return {"warnings": warnings_found, "env": sorted(env_values), "pandas": sorted(versions)}


def sees_imported_modules(env_values) -> bool:
    """その実行で、import された側の行の DeprecationWarning（Pandas4Warning はその仲間）までログに出ていたか。"""
    return any(re.match(r"^(default|always|module|once|error)::(Deprecation)?Warning$", value) for value in env_values)


def pick_run(runs: list):
    """`gh run list` の結果（新しい順）から、数える実行を1本選ぶ。無ければ None。"""
    for run in runs:
        if (run.get("status") == "completed" and run.get("conclusion") in USABLE_CONCLUSIONS
                and run.get("event") in USABLE_EVENTS):
            return run
    return None


def gh(args: list, timeout: int = 180) -> tuple:
    """gh を呼ぶ。(終了コード, 標準出力, 標準エラーの最後の行) を返す。gh が無い・時間切れも終了コードで返す。"""
    try:
        done = subprocess.run(["gh", *args], capture_output=True, text=True, timeout=timeout)
    except FileNotFoundError:
        return 127, "", "gh が見つからない"
    except subprocess.TimeoutExpired:
        return 124, "", f"gh が {timeout} 秒で終わらなかった"
    tail = (done.stderr or "").strip().splitlines()
    return done.returncode, done.stdout, tail[-1] if tail else ""


def list_runs(workflow: str, repo: str, branch: str) -> tuple:
    args = ["run", "list", "--workflow", workflow, "--branch", branch, "--limit", "20",
            "--json", "databaseId,event,status,conclusion,createdAt"]
    if repo:
        args += ["--repo", repo]
    code, out, err = gh(args)
    if code != 0:
        return None, err or f"gh run list rc={code}"
    try:
        return json.loads(out or "[]"), ""
    except json.JSONDecodeError:
        return None, "gh run list の出力を読めなかった"


def fetch_log(run_id, repo: str) -> tuple:
    args = ["run", "view", str(run_id), "--log"]
    if repo:
        args += ["--repo", repo]
    code, out, err = gh(args, timeout=300)
    if code != 0 or not out.strip():
        return None, err or f"gh run view --log rc={code}"
    return out, ""


def census(workflows: list, list_runs_fn, fetch_log_fn) -> list:
    """workflow ごとに、直近の実行を1本選んでログを読む。1行ぶんの結果のリストを返す（網に出る部分は引数で差し替える）。"""
    rows = []
    for workflow in workflows:
        row = {"workflow": workflow, "run": None, "error": "", "warnings": [], "env": [], "pandas": [], "read": False}
        runs, error = list_runs_fn(workflow)
        if runs is None:
            row["error"] = f"実行の一覧を取れなかった（{error}）"
        else:
            row["run"] = pick_run(runs)
            if row["run"] is None:
                row["error"] = "数えられる実行が無い（main での定期実行・手動の起動で、成功か失敗で終わったもの）"
            else:
                text, error = fetch_log_fn(workflow, row["run"])
                if text is None:
                    row["error"] = f"ログを取れなかった（{error}）"
                else:
                    row.update(parse_log(text), read=True)
        rows.append(row)
    return rows


def watched_ours(rows: list, watched=WATCHED) -> list:
    return [dict(w, workflow=row["workflow"]) for row in rows for w in row["warnings"]
            if w["ours"] and w["category"] in watched]


def _grouped(items: list) -> list:
    """同じ場所・同じ型・同じ文の行をまとめる。(場所, 型, 文, 行数, [workflow（ステップ）…]) のリスト。"""
    groups = {}
    for w in items:
        key = (w["file"], w["line"], w["category"], w["message"])
        entry = groups.setdefault(key, {"count": 0, "where": []})
        entry["count"] += 1
        step = w["step"] if w["step"] and w["step"] != "UNKNOWN STEP" else ""
        where = f"{w['workflow']}（{step}）" if step else w["workflow"]
        if where not in entry["where"]:
            entry["where"].append(where)
    return [(f"{file}:{line}", category, message, entry["count"], entry["where"])
            for (file, line, category, message), entry in sorted(groups.items())]


def _cell(text: str, limit: int = 110) -> str:
    text = text.replace("|", "\\|")
    return text if len(text) <= limit else text[: limit - 1] + "…"


def _when(run) -> str:
    if not run:
        return "—"
    created = str(run.get("createdAt") or "")[:16].replace("T", " ")
    kind = "・".join(part for part in (run.get("event"), run.get("conclusion")) if part)
    return f"{created}Z {kind}（{run.get('databaseId')}）" if created else f"{run.get('databaseId')}"


def _table(title: str, groups: list) -> list:
    lines = ["", f"### {title}", "", "| 場所 | 型 | 行数 | workflow（ステップ） | 警告の文 |", "|---|---|---|---|---|"]
    for place, category, message, count, where in groups:
        lines.append(f"| `{place}` | {category} | {count} | {'・'.join(where)} | {_cell(message)} |")
    return lines


def render(rows: list, watched=WATCHED) -> str:
    """表にする。この出力そのものがログに残るので、警告の行と同じ形（絶対パス:行: 型: 文）の行は1行も書かない。"""
    names = "・".join(watched)
    lines = [
        f"## 定期実行のログの {names}（pandas 4 で例外になる呼び方）",
        "",
        "各 workflow の、main での直近の実行（定期実行か手動の起動で、成功か失敗で終わったもの）を1本ずつ数えた。",
        "「import された側」が「見えない」の実行は、実行したスクリプト自身の行しかログに出ていない（0 行でも「無い」とは言えない）。",
        "",
        "| workflow | 数えた実行 | pandas | import された側 | このリポジトリの行 | ライブラリの中の行 |",
        "|---|---|---|---|---|---|",
    ]
    for row in rows:
        if not row["read"]:
            lines.append(f"| {row['workflow']} | {_when(row['run'])} | — | — | 数えていない: {row['error']} | — |")
            continue
        ours = sum(1 for w in row["warnings"] if w["ours"] and w["category"] in watched)
        theirs = sum(1 for w in row["warnings"] if not w["ours"] and w["category"] in watched)
        seen = "見える" if sees_imported_modules(row["env"]) else "見えない"
        lines.append(f"| {row['workflow']} | {_when(row['run'])} | {'・'.join(row['pandas']) or '?'} | {seen} | {ours} | {theirs} |")

    everything = [dict(w, workflow=row["workflow"]) for row in rows for w in row["warnings"]]
    ours = _grouped([w for w in everything if w["ours"] and w["category"] in watched])
    theirs = _grouped([w for w in everything if not w["ours"] and w["category"] in watched])
    others = _grouped([w for w in everything if w["ours"] and w["category"] not in watched
                       and OTHER_NOTICES.search(w["category"])])
    if ours:
        lines += _table("このリポジトリの行（直す場所）", ours)
    if theirs:
        lines += _table("ライブラリの中の行（ここでは直せない。pandas の上限を外すときの材料）", theirs)
    if others:
        lines += _table("このリポジトリの行の、ほかの予告（赤にはしない）", others)

    read = [row for row in rows if row["read"]]
    blind = [row["workflow"] for row in read if not sees_imported_modules(row["env"])]
    lines += ["", f"結果: 読めたログ {len(read)}/{len(rows)} 本。このリポジトリの {names} は "
                  f"{sum(g[3] for g in ours)} 行（{len(ours)} か所）。"]
    if blind:
        lines.append(f"import された側が見えていない実行: {len(blind)} 本（{'・'.join(blind)}）。")
    return "\n".join(lines)


def exit_code(rows: list, fail_on_found: bool, watched=WATCHED) -> int:
    if not any(row["read"] for row in rows):
        return 1
    if fail_on_found and watched_ours(rows, watched):
        return 2
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", type=Path, default=ROOT)
    ap.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", ""),
                    help="owner/name。省くと、gh がいまのディレクトリから決める")
    ap.add_argument("--branch", default="main")
    ap.add_argument("--workflow", action="append", default=[], help="数える workflow のファイル名（繰り返せる。省くと全部）")
    ap.add_argument("--logs-dir", type=Path, help="取ってあるログ（<workflow>.log）を数える。gh を呼ばない")
    ap.add_argument("--save-logs", type=Path, help="取ったログを <workflow>.log として残す")
    ap.add_argument("--summary", type=Path, help="同じ表を、このファイルの末尾にも足す（GitHub Actions の要約）")
    ap.add_argument("--fail-on-found", action="store_true", help="このリポジトリの行が1つでもあれば exit 2")
    args = ap.parse_args(argv)

    workflows = args.workflow or workflow_targets(args.root)
    if args.logs_dir:
        def list_fn(workflow):
            path = args.logs_dir / f"{workflow}.log"
            if not path.exists():
                return [], ""
            return [{"databaseId": "保存したログ", "event": "schedule", "status": "completed", "conclusion": "success",
                     "createdAt": ""}], ""

        def fetch_fn(workflow, run):
            return (args.logs_dir / f"{workflow}.log").read_text(encoding="utf-8", errors="replace"), ""
    else:
        def list_fn(workflow):
            return list_runs(workflow, args.repo, args.branch)

        def fetch_fn(workflow, run):
            text, error = fetch_log(run["databaseId"], args.repo)
            if text is not None and args.save_logs:
                args.save_logs.mkdir(parents=True, exist_ok=True)
                (args.save_logs / f"{workflow}.log").write_text(text, encoding="utf-8")
            return text, error

    rows = census(workflows, list_fn, fetch_fn)
    report = render(rows)
    print(report)
    if args.summary:
        with args.summary.open("a", encoding="utf-8") as handle:
            handle.write(report + "\n")
    code = exit_code(rows, args.fail_on_found)
    found = watched_ours(rows)
    if code == 2:
        places = sorted({f"{w['file']}:{w['line']}" for w in found})
        print(f"::error::定期実行のログに、このリポジトリの {'・'.join(WATCHED)} が {len(found)} 行ある（{', '.join(places[:8])}）。"
              "pandas 4 で例外になる。出力を変えない形で直す（docs/operations_runbook.md §1k）")
    elif code == 1:
        print("::error::定期実行のログを1本も読めなかった。数えられていないので「0 行」ではない（gh の権限と、このステップのログを見る）")
    return code


if __name__ == "__main__":
    sys.exit(main())
