"""Sheets の「列数の外への書き込み」を、本番のブックの試験用タブ 1 枚で確かめる（所有者の決定 2026-12-08）。

確かめること
    毎晩の同期（sync_to_sheets.append_csv_with_result）は、行を足したあと、シートの列数を見出しの幅まで刈り込む。
    だから、次に CSV の列が増えた日は、見出しを広げる書き込み（expand_header の `values.update`）が、いまの列数より
    右へ書くことになる。Google がこれを拒むのか（`exceeds grid limits`）、受け付けて列を増やすのかは、公式の説明に
    書かれていない（2026-12-08 の時点で、同期している 4 枚はどれも「列数 = 見出しの幅」）。

結果（2026-12-08・本番のブックで 1 回）
    Google は拒まなかった。列数 3 のタブへ `A1:E1` を書くと、列が 5 に増えて通った。列が増えた日の同期（本番と同じ関数）も通った。
    記録は docs/operations_runbook.md §1k。Google の動きが変わっていないかを確かめ直すときは、同じ手順でもう一度動かす。

やり方（試験用のタブを 1 枚だけ作り、最後に消す。ほかのタブには書かない・中身も読まない）
    1. 試験用のタブを作る（名前は `ZZ_GRID_PROBE_<UTC の時刻>_<乱数>`。20 行 × 8 列）。
    2. 同期の 1 晩め: 3 列の CSV を、本番と同じ関数で入れる（見出しを入れる → 行を足す → 列数を 3 まで刈り込む）。
    3. 対照: 列数の中への書き込み（`A1:C1`）。本題: 列数の外への書き込み（`A1:E1`）。どちらも gspread で直接送る。
    4. 同期の 2 晩め: 列が 2 つ増えた CSV を、本番と同じ関数で入れる（CSV の列が増えた日の再現）。
    5. 4 が拒まれたら、先に列を足してから（`add_cols`）、もう一度 4（直し方の候補が通るか）。
    6. 試験用のタブを消し、ブックのタブの並びが、始める前と同じかを見る。

安全
    - 環境変数 `PROBE_GRID=run` のときだけ動く。それ以外は、やることを表示するだけで、Google に接続しない。
    - 消すのは、この回が作ったタブだけ。この回が決めた名前（時刻 + 乱数）の形のタブが、始める前のブックに 1 枚も
      無いことを確かめてから作り、消すときは、その名前と完全に一致するタブを、取り直した一覧の ID で消す。
    - 途中のどこで落ちても、作ったタブは消す。消せたかどうかは、消す呼び出しの返事ではなく、取り直した一覧で決める。
      残ったら終了コード 2 で、残ったタブの名前を表示する。`PROBE_GRID=sweep` は、この道具の名前の形に完全に一致する
      タブだけを消す。
    - 報告（results/sheets_grid_probe_report.json）とログに、ブックの ID と認証情報は書かない。

終了コード
    0  確かめ終えた（Google が拒んでも受け付けても 0。答えは報告の `answers`）。後片付けも確かめた
    1  始めなかった（認証情報が無い／前の回の試験用タブが残っている）
    2  後片付けを確かめられなかった（試験用のタブが残っている／ほかのタブの並びが変わった）
    3  途中で止まって、答えが出なかった（後片付けは確かめた）
"""
from __future__ import annotations

import json
import os
import re
import secrets
import tempfile
import time
from collections.abc import Mapping
from datetime import datetime, timezone
from pathlib import Path

RESULTS_DIR = Path("results")
REPORT_NAME = "sheets_grid_probe_report.json"
TITLE_PREFIX = "ZZ_GRID_PROBE_"
TITLE_PATTERN = re.compile(r"ZZ_GRID_PROBE_\d{8}T\d{6}Z_[0-9a-f]{8}")
BASE_COLUMNS = ["signal_id", "asset", "side"]
NEW_COLUMNS = ["probe_new_a", "probe_new_b"]
START_ROWS, START_COLS = 20, 8
CLEANUP_ROUNDS = 4              # 「一覧を取る → あれば消す」を最大この回数。最後の 1 回は、消えたかを見るだけ
CLEANUP_PAUSE_SECONDS = 2.0
REQUEST_TIMEOUT_SECONDS = 60    # gspread の既定は、返事が来るまで待ち続ける
MESSAGE_LIMIT = 400
HIDDEN = "<hidden>"
ACCOUNT_KEYS_TO_HIDE = ("client_email", "private_key_id", "project_id", "client_id", "private_key")
ANSWERS = (
    "google_refuses_update_outside_grid",            # 列数の外への values.update を、Google は拒むか
    "nightly_sync_fails_when_a_column_is_added",     # CSV の列が増えた日の同期（本番と同じ関数）は、失敗するか
    "adding_columns_first_makes_it_pass",            # 先に列を足せば通るか（上が「はい」のときだけ確かめる）
)
PLAN = """probe: 何もしていない（Google にも接続していない）。動かすのは PROBE_GRID=run のときだけ。
  run   試験用のタブを 1 枚作り、列数の外への書き込みを Google が拒むかを確かめて、タブを消す
        （sheets maintenance を手で起動して grid_probe に run。やり方は src/probe_sheets_grid.py の先頭）
  sweep 前の回が残した試験用タブ（名前が ZZ_GRID_PROBE_<時刻>_<乱数> の形に完全に一致するもの）だけを消す"""


def pause(seconds: float) -> None:
    time.sleep(seconds)


def new_title(now: datetime | None = None, token: str | None = None) -> str:
    stamp = (now or datetime.now(timezone.utc)).strftime("%Y%m%dT%H%M%SZ")
    return f"{TITLE_PREFIX}{stamp}_{token or secrets.token_hex(4)}"


def is_probe_title(title) -> bool:
    return isinstance(title, str) and TITLE_PATTERN.fullmatch(title) is not None


def column_letters(number: int) -> str:
    letters = ""
    while number > 0:
        number, rest = divmod(number - 1, 26)
        letters = chr(65 + rest) + letters
    return letters


def header_range(width: int) -> str:
    """見出しの行の範囲。expand_header が送るのと同じ形（`A1:<右端の列>1`）。"""
    return f"A1:{column_letters(width)}1"


# ------------------------------------------------------------------------------------------------ 隠す・記録する

def things_to_hide() -> list[str]:
    """報告とログから消す文字列（ブックの ID と、サービスアカウントを指す値）。長いものから置き換える。"""
    found = [os.getenv("GOOGLE_SHEET_ID", "")]
    try:
        account = json.loads(os.getenv("GOOGLE_SERVICE_ACCOUNT_JSON", "") or "{}")
    except json.JSONDecodeError:
        account = {}
    if isinstance(account, dict):
        found += [str(account.get(key) or "") for key in ACCOUNT_KEYS_TO_HIDE]
    return sorted({item for item in found if len(item) >= 6}, key=len, reverse=True)


def scrub(text: str, hide: list[str]) -> str:
    for item in hide:
        text = text.replace(item, HIDDEN)
        as_json = json.dumps(item, ensure_ascii=False)[1:-1]        # 改行などを含む値は、JSON の中では形が変わる
        if as_json != item:
            text = text.replace(as_json, HIDDEN)
    return text


def say(text: str, hide: list[str]) -> None:
    print(scrub(text, hide), flush=True)


def describe_error(exc: BaseException, hide: list[str]) -> dict:
    """例外から、Google の答え（HTTP の番号・状態・文）を取り出す。gspread の APIError でなければ、型と文だけ。"""
    error = getattr(exc, "error", None)
    error = error if isinstance(error, Mapping) else {}
    http = getattr(getattr(exc, "response", None), "status_code", None)
    if not isinstance(http, int) or isinstance(http, bool):
        http = error.get("code") if isinstance(error.get("code"), int) and error.get("code") > 0 else None
    message = error.get("message")
    if not isinstance(message, str) or not message:
        message = str(exc)
    status = error.get("status")
    return {"error_type": type(exc).__name__, "http_status": http,
            "api_status": status if isinstance(status, str) else None,
            "message": scrub(message, hide)[:MESSAGE_LIMIT]}


def step_line(outcome: dict) -> str:
    name = outcome["step"]
    if outcome["ok"]:
        details = {key: value for key, value in outcome.items() if key not in ("step", "ok")}
        return f"probe: {name}: 通った {json.dumps(details, ensure_ascii=False)}" if details else f"probe: {name}: 通った"
    return (f"probe: {name}: 通らなかった [{outcome['error_type']}] http={outcome['http_status']} "
            f"status={outcome['api_status']} 「{outcome['message']}」")


def attempt(name: str, call, hide: list[str]) -> dict:
    """call() を 1 回だけ動かす。通れば call が返した辞書を、落ちれば Google の答えを、結果に入れて返す（例外は外へ出さない）。"""
    try:
        details = call() or {}
    except Exception as exc:  # noqa: BLE001 - 何が返ってきたかを記録するのが目的
        outcome = {"step": name, "ok": False, **describe_error(exc, hide)}
    else:
        outcome = {"step": name, "ok": True, **details}
    say(step_line(outcome), hide)
    return outcome


# ------------------------------------------------------------------------------------------------ ブックを見る

def tab_list(spreadsheet) -> list[dict]:
    """ブックのタブの並び（ID・名前・行数・列数）。中身は読まない。"""
    tabs = []
    for item in spreadsheet.fetch_sheet_metadata().get("sheets", []):
        properties = item.get("properties", {})
        grid = properties.get("gridProperties", {})
        tabs.append({"id": properties.get("sheetId"), "title": properties.get("title"),
                     "rows": grid.get("rowCount"), "cols": grid.get("columnCount")})
    return tabs


def compare_tabs(before: list[dict], now: list[dict]) -> dict:
    """始める前と後で、タブの並び（ID と名前）が同じか。行数・列数だけが違うタブは、別に並べる（同時に同期が走ると起きる）。"""
    names_before = [(tab["id"], tab["title"]) for tab in before]
    names_now = [(tab["id"], tab["title"]) for tab in now]
    sizes = {tab["id"]: (tab["rows"], tab["cols"]) for tab in before}
    resized = [{"title": tab["title"], "before": "{}x{}".format(*sizes[tab["id"]]), "after": f"{tab['rows']}x{tab['cols']}"}
               for tab in now if tab["id"] in sizes and sizes[tab["id"]] != (tab["rows"], tab["cols"])]
    return {"same_tabs_as_before": names_before == names_now,
            "tabs_added": [title for key, title in names_now if (key, title) not in names_before],
            "tabs_removed": [title for key, title in names_before if (key, title) not in names_now],
            "other_tabs_grid_changed": resized}


def look(spreadsheet, title: str, name: str, hide: list[str]) -> dict:
    """試験用のタブを取り直して、行数・列数・見出しの行・中身のある行の数を読む。"""
    def call():
        handle = spreadsheet.worksheet(title)                       # 行数・列数は、取り直した時点の値
        rows = []
        for row in handle.get_all_values():
            row = [str(cell) for cell in row]
            while row and row[-1] == "":
                row.pop()
            rows.append(row)
        while rows and not rows[-1]:
            rows.pop()
        return {"grid": f"{handle.row_count}x{handle.col_count}", "rows": handle.row_count, "cols": handle.col_count,
                "header": rows[0] if rows else [], "rows_with_data": len(rows),
                "widest_row": max((len(row) for row in rows), default=0)}
    return attempt(name, call, hide)


# ------------------------------------------------------------------------------------------------ 確かめる

def write_csvs(workdir: Path) -> tuple[Path, Path]:
    """1 晩め（3 列・2 行）と、2 晩め（列が 2 つ増えて 5 列・新しい 1 行）の CSV。"""
    night_1, night_2 = workdir / "night_1.csv", workdir / "night_2.csv"
    night_1.write_text(",".join(BASE_COLUMNS) + "\nprobe-1,GOLD,BUY\nprobe-2,WTI,SELL\n", encoding="utf-8")
    night_2.write_text(",".join(BASE_COLUMNS + NEW_COLUMNS) + "\nprobe-3,BTC,BUY,a3,b3\n", encoding="utf-8")
    return night_1, night_2


def create_tab(spreadsheet, title: str) -> dict:
    spreadsheet.add_worksheet(title=title, rows=START_ROWS, cols=START_COLS)
    return {"grid": f"{START_ROWS}x{START_COLS}"}


def write_header(handle, names: list[str]) -> dict:
    """見出しの行を、expand_header と同じ形（範囲 `A1:<右端>1`・値 1 行・RAW）で書く。"""
    target = header_range(len(names))
    handle.update(values=[list(names)], range_name=target, value_input_option="RAW")
    return {"range": target}


def restore_trimmed(handle) -> dict:
    handle.resize(cols=len(BASE_COLUMNS))
    return {"cols": len(BASE_COLUMNS)}


def add_columns(handle, count: int) -> dict:
    handle.add_cols(count)
    return {"added": count}


def is_trimmed(seen: dict) -> bool:
    """列数が見出しの幅（3）ちょうどで、見出しが 1 晩めのまま（= 刈り込んだ直後の形）。"""
    return bool(seen.get("ok") and seen.get("cols") == len(BASE_COLUMNS) and seen.get("header") == BASE_COLUMNS)


def experiment(spreadsheet, title: str, workdir: Path, hide: list[str], report: dict) -> None:
    from sync_to_sheets import append_csv_with_result

    steps, answers = report["steps"], report["answers"]
    wide = BASE_COLUMNS + NEW_COLUMNS
    night_1, night_2 = write_csvs(workdir)

    def sync(name: str, csv_path: Path) -> dict:
        def call():
            result = append_csv_with_result(spreadsheet, csv_path, title)
            return {"status": result.get("status"), "appended_rows": result.get("appended_rows")}
        steps.append(attempt(name, call, hide))
        return steps[-1]

    def see(name: str) -> dict:
        steps.append(look(spreadsheet, title, name, hide))
        return steps[-1]

    def direct(name: str, call) -> dict:
        steps.append(attempt(name, call, hide))
        return steps[-1]

    # 1 晩め: 見出しを入れる → 行を足す → 列数を見出しの幅まで刈り込む（本番と同じ関数）
    first = sync("sync_night_1", night_1)
    seen = see("look_after_night_1")
    if not first["ok"]:
        report["stopped"] = "1 晩めの同期が通らなかった（確かめる前提が無い）"
        return
    if not seen["ok"]:
        report["stopped"] = "1 晩めのあと、タブの形を読めなかった（確かめる前提が無い）"
        return
    if not is_trimmed(seen):
        report["stopped"] = "1 晩めのあと、列数が見出しの幅になっていない（確かめる前提が無い）"
        return

    # 対照（列数の中）と本題（列数の外）。同じタブ・同じ呼び方で、違うのは範囲の右端と、その先の 2 つの値だけ
    handle = spreadsheet.worksheet(title)
    inside = direct("write_inside_grid", lambda: write_header(handle, BASE_COLUMNS))
    outside = direct("write_outside_grid", lambda: write_header(handle, wide))
    seen = see("look_after_outside_write")
    if inside["ok"] and outside["ok"]:
        answers["google_refuses_update_outside_grid"] = False
    elif inside["ok"] and outside.get("http_status") == 400:
        answers["google_refuses_update_outside_grid"] = True

    # 受け付けられて列が増えていたら、2 晩めの前に、刈り込んだ直後の形へ戻す
    if seen["ok"] and not is_trimmed(seen):
        direct("restore_trimmed_grid", lambda: restore_trimmed(spreadsheet.worksheet(title)))
        seen = see("look_after_restore")
    if not is_trimmed(seen):
        report["stopped"] = "2 晩めの前に、刈り込んだ直後の形（列数 = 見出しの幅）を確かめられなかった"
        return

    # 2 晩め: CSV の列が 2 つ増えた日（本番と同じ関数）
    second = sync("sync_night_2", night_2)
    seen = see("look_after_night_2")
    if second["ok"]:
        if second.get("status") == "success" and seen["ok"] and seen.get("header") == wide:
            answers["nightly_sync_fails_when_a_column_is_added"] = False
        return
    if second.get("http_status") != 400:
        return                                                      # 別の理由で落ちた。答えは出さない
    answers["nightly_sync_fails_when_a_column_is_added"] = True

    # 直し方の候補: 先に列を足してから、同じ 2 晩め
    widened = direct("add_columns", lambda: add_columns(spreadsheet.worksheet(title), len(NEW_COLUMNS)))
    see("look_after_add_columns")
    again = sync("sync_night_2_again", night_2)
    seen = see("look_after_night_2_again")
    if not widened["ok"]:
        return
    if again["ok"]:
        if again.get("status") == "success" and seen["ok"] and seen.get("header") == wide:
            answers["adding_columns_first_makes_it_pass"] = True     # 通って、見出しが広がったのを読み戻せたときだけ「はい」
    elif again.get("http_status") == 400:
        answers["adding_columns_first_makes_it_pass"] = False        # 列を足しても、また拒まれた


# ------------------------------------------------------------------------------------------------ 後片付け

def clean_up(spreadsheet, title: str, before: list[dict] | None, hide: list[str]) -> dict:
    """`title` と完全に一致するタブを消し、取り直した一覧で確かめる。例外は外へ出さない。"""
    out = {"delete_calls": 0, "tab_remains": None, "same_tabs_as_before": None}
    for round_number in range(1, CLEANUP_ROUNDS + 1):
        if round_number > 1:
            pause(CLEANUP_PAUSE_SECONDS)
        try:
            now = tab_list(spreadsheet)
        except Exception as exc:  # noqa: BLE001 - 取り直せなければ、次の回でもう一度
            out["last_error"] = describe_error(exc, hide)
            continue
        mine = [tab for tab in now if tab["title"] == title]
        if not mine:
            out.update({"tab_remains": False, "tabs_after": len(now)})
            if before is not None:
                out.update(compare_tabs(before, now))
            break
        out["tab_remains"] = True
        if round_number == CLEANUP_ROUNDS:
            break
        try:
            for tab in mine:
                out["delete_calls"] += 1
                spreadsheet.del_worksheet_by_id(tab["id"])
        except Exception as exc:  # noqa: BLE001 - 消せたかどうかは、次の回の一覧で決める
            out["last_error"] = describe_error(exc, hide)
    out["verified"] = out["tab_remains"] is False and out["same_tabs_as_before"] is not False
    if out["tab_remains"] is False:
        say(f"probe: 後片付け: 試験用のタブ {title} は、取り直した一覧に無い", hide)
    else:
        say(f"::error::probe: 試験用のタブ {title} を消せたか確かめられなかった（PROBE_GRID=sweep で消す）", hide)
    return out


def run_probe(spreadsheet, title: str, workdir: Path, hide: list[str]) -> dict:
    report = {"tab_title": title, "steps": [], "answers": dict.fromkeys(ANSWERS), "cleanup": {"create_attempted": False}}
    before = None
    try:
        before = tab_list(spreadsheet)
        report["tabs_before"] = len(before)
        leftovers = [tab["title"] for tab in before if is_probe_title(tab["title"])]
        if leftovers:
            report["refused"] = {"reason": "前の回の試験用タブが残っている（PROBE_GRID=sweep で消してから）",
                                 "leftover_tabs": leftovers}
            return report
        report["cleanup"]["create_attempted"] = True
        created = attempt("create_tab", lambda: create_tab(spreadsheet, title), hide)
        report["steps"].append(created)
        if created["ok"]:
            experiment(spreadsheet, title, workdir, hide, report)
    except Exception as exc:  # noqa: BLE001 - 何が起きても、下で後片付けをしてから報告する
        report["broken"] = describe_error(exc, hide)
    finally:
        if report["cleanup"]["create_attempted"]:
            report["cleanup"].update(clean_up(spreadsheet, title, before, hide))
    return report


def sweep(spreadsheet, hide: list[str]) -> dict:
    """前の回が残した試験用タブ（名前の形に完全に一致するものだけ）を消す。"""
    before = tab_list(spreadsheet)
    others = [tab for tab in before if not is_probe_title(tab["title"])]
    leftovers = [tab["title"] for tab in before if is_probe_title(tab["title"])]
    report = {"leftover_tabs": leftovers, "tabs_before": len(before), "cleanup": {"verified": False}}
    rounds = [clean_up(spreadsheet, title, None, hide) for title in leftovers]
    after = tab_list(spreadsheet)
    remaining = [tab["title"] for tab in after if is_probe_title(tab["title"])]
    cleanup = {"delete_calls": sum(item["delete_calls"] for item in rounds), "tab_remains": bool(remaining),
               "remaining_tabs": remaining, "tabs_after": len(after),
               **compare_tabs(others, [tab for tab in after if not is_probe_title(tab["title"])])}
    cleanup["verified"] = not remaining and cleanup["same_tabs_as_before"]
    report["cleanup"] = cleanup
    return report


# ------------------------------------------------------------------------------------------------ 報告

def exit_code(report: dict) -> int:
    if report.get("refused"):
        return 1
    cleanup = report.get("cleanup") or {}
    touched = bool(cleanup.get("create_attempted")) or report.get("mode") == "sweep"
    if touched and cleanup.get("verified") is not True:
        return 2
    if report.get("broken"):
        return 3
    if report.get("mode") == "sweep":
        return 0
    answers = report.get("answers") or {}
    refuses, fails, remedy = (answers.get(key) for key in ANSWERS)
    if refuses is None or fails is None or (fails is True and remedy is None):
        return 3
    return 0


def summary_lines(report: dict) -> list[str]:
    words = {True: "はい", False: "いいえ", None: "分からなかった"}
    cleanup = report.get("cleanup") or {}
    lines = []
    if report.get("refused"):
        lines.append(f"probe: 始めなかった: {report['refused']['reason']} {report['refused']['leftover_tabs']}")
    if report.get("broken"):
        lines.append(f"probe: 途中で落ちた: [{report['broken']['error_type']}] 「{report['broken']['message']}」")
    if report.get("stopped"):
        lines.append(f"probe: 途中でやめた: {report['stopped']}")
    if report.get("mode") == "sweep":
        lines.append(f"probe: 残っていた試験用タブ: {report.get('leftover_tabs')} → いま残っているもの: {cleanup.get('remaining_tabs')}")
    else:
        answers = report.get("answers") or {}
        third = words[answers.get(ANSWERS[2])]
        if answers.get(ANSWERS[1]) is False and answers.get(ANSWERS[2]) is None:
            third = "確かめていない（2 が「いいえ」なので、要らない）"       # 「分からなかった」（確かめようとして、できなかった）とは別
        lines += [
            f"probe: 答え 1) 列数の外への values.update を、Google は拒むか: {words[answers.get(ANSWERS[0])]}",
            f"probe: 答え 2) CSV の列が増えた日の同期（本番と同じ関数）は、失敗するか: {words[answers.get(ANSWERS[1])]}",
            f"probe: 答え 3) 先に列を足せば通るか（2 が「はい」のときだけ確かめる）: {third}",
        ]
    if cleanup.get("create_attempted") or report.get("mode") == "sweep":
        lines.append("probe: 後片付け: 試験用のタブは{}・ほかのタブの並びは{}".format(
            {True: "残っている", False: "残っていない", None: "確かめられなかった"}[cleanup.get("tab_remains")],
            {True: "始める前と同じ", False: "始める前と違う", None: "確かめられなかった"}[cleanup.get("same_tabs_as_before")]))
        if cleanup.get("same_tabs_as_before") is False:
            lines.append(f"probe: 増えたタブ {cleanup.get('tabs_added')}・消えたタブ {cleanup.get('tabs_removed')}")
        if cleanup.get("other_tabs_grid_changed"):
            lines.append(f"probe: 行数・列数が変わったほかのタブ（同時に同期が走ると起きる）: {cleanup['other_tabs_grid_changed']}")
    return lines


def write_report(report: dict, hide: list[str]) -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    text = json.dumps(report, ensure_ascii=False, indent=2)
    (RESULTS_DIR / REPORT_NAME).write_text(scrub(text, hide) + "\n", encoding="utf-8")


def main() -> int:
    mode = os.getenv("PROBE_GRID", "").strip().lower()
    if mode not in ("run", "sweep"):
        print(PLAN)
        return 0

    from sync_to_sheets import get_client, open_spreadsheet
    client = get_client()
    if client is None:
        print("error: GOOGLE_SERVICE_ACCOUNT_JSON / GOOGLE_SHEET_ID が未設定")
        return 1

    hide = things_to_hide()
    report = {"tool": "probe_sheets_grid", "mode": mode,
              "started_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    try:
        set_timeout = getattr(client, "set_timeout", None)
        if callable(set_timeout):
            set_timeout(REQUEST_TIMEOUT_SECONDS)
        spreadsheet = open_spreadsheet(client)
        if mode == "sweep":
            report.update(sweep(spreadsheet, hide))
        else:
            with tempfile.TemporaryDirectory(prefix="sheets_grid_probe_") as workdir:
                report.update(run_probe(spreadsheet, new_title(), Path(workdir), hide))
    except Exception as exc:  # noqa: BLE001 - ブックを開けない・一覧を取れない
        report["broken"] = describe_error(exc, hide)
    code = exit_code(report)
    report["exit_code"] = code
    write_report(report, hide)
    for line in summary_lines(report):
        say(line, hide)
    if code != 0:
        # 0 以外で終わると、workflow は成果物を上げない。報告の中身を、ログでも読めるようにする
        say("probe: 報告（成果物と同じ中身）: " + json.dumps(report, ensure_ascii=False), hide)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
