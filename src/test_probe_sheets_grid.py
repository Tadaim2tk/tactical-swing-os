"""試験用のタブで「列数の外への書き込み」を確かめる道具（probe_sheets_grid.py）が、ブックにすること。

この道具は、本番のブックに試験用のタブを 1 枚作って消す（2026-12-08 所有者の決定）。ここで固定するのは、
- 作るのも書くのも消すのも、この回の名前のタブだけ。ほかのタブは、始める前と同じまま
- 途中のどの呼び出しが落ちても（届く前に落ちても、届いた後で返事が来なくても）、作ったタブは消える
- Google が拒む場合・受け付けて列を増やす場合のどちらでも、答えを出して終わる。別の理由の失敗を「拒んだ」と読まない
- 報告とログに、ブックの ID と認証情報が出ない

偽のブックは、列数の外への `update()` を「拒む」か「受け付けて広げる」かを選べる（本物がどちらかを確かめるのが、この道具）。
同期の 1 晩め・2 晩めは、本物の関数（sync_to_sheets.append_csv_with_result）を、偽のブックに向けて動かす。
"""
from __future__ import annotations

import copy
import json
import re
import sys
import tempfile
import types
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import probe_sheets_grid as probe  # noqa: E402
import sync_to_sheets  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
TITLE = "ZZ_GRID_PROBE_20261208T010203Z_0a1b2c3d"
BASE = ["signal_id", "asset", "side"]
WIDE = BASE + ["probe_new_a", "probe_new_b"]
SHEET_ID = "sheet-id-SECRET-0123456789"
ACCOUNT = {
    "type": "service_account",
    "project_id": "project-SECRET-42",
    "private_key_id": "keyid-SECRET-abcdef",
    "private_key": "-----BEGIN PRIVATE KEY-----\nSECRETKEYLINE\n-----END PRIVATE KEY-----\n",
    "client_email": "robot-SECRET@project-SECRET-42.iam.gserviceaccount.com",
    "client_id": "1234567890SECRET",
}
REFUSED = ["create_tab", "sync_night_1", "look_after_night_1", "write_inside_grid", "write_outside_grid",
           "look_after_outside_write", "sync_night_2", "look_after_night_2", "add_columns", "look_after_add_columns",
           "sync_night_2_again", "look_after_night_2_again"]
CLEAN_RUN_CALLS = 34         # 何も落ちない回（Google が拒む場合）の、呼び出しの数
ACCEPTED = ["create_tab", "sync_night_1", "look_after_night_1", "write_inside_grid", "write_outside_grid",
            "look_after_outside_write", "restore_trimmed_grid", "look_after_restore", "sync_night_2", "look_after_night_2"]


# ------------------------------------------------------------------------------------------------ 偽のブック

class Refusal(Exception):
    """gspread の APIError の代わり。Google の答え（HTTP の番号・状態・文）を、同じ場所に持つ。"""

    def __init__(self, http, status, message):
        super().__init__(f"APIError: [{http}]: {message}")
        self.response = types.SimpleNamespace(status_code=http)
        self.error = {"code": http, "status": status, "message": message}
        self.code = http


RANGE = re.compile(r"([A-Z]+)(\d+)(?::([A-Z]+)(\d+))?")


def _column_number(letters):
    number = 0
    for letter in letters:
        number = number * 26 + ord(letter) - 64
    return number


def _filled(values):
    rows = []
    for row in values:
        row = list(row)
        while row and row[-1] == "":
            row.pop()
        rows.append(row)
    while rows and not rows[-1]:
        rows.pop()
    return rows


class Tab:
    """偽のシートの取っ手。行数・列数は、取った時点の値を持つ（gspread と同じ）。"""

    def __init__(self, book, sheet):
        self.book, self.sheet = book, sheet
        self.id, self.title = sheet["id"], sheet["title"]
        self.row_count, self.col_count = sheet["rows"], sheet["cols"]

    def _put(self, row, col, values):
        cells = self.sheet["values"]
        while len(cells) < row + len(values):
            cells.append([])
        for i, item in enumerate(values):
            target = cells[row + i]
            while len(target) < col + len(item):
                target.append("")
            for j, value in enumerate(item):
                target[col + j] = "" if value is None else str(value)

    def _size(self, rows, cols):
        sheet = self.sheet
        if rows is not None:
            sheet["rows"] = self.row_count = rows
        if cols is not None:
            sheet["cols"] = self.col_count = cols
        sheet["values"] = [row[: sheet["cols"]] for row in sheet["values"][: sheet["rows"]]]

    def get_all_values(self):
        with self.book.call("get_all_values", self.title):
            rows = _filled(self.sheet["values"])
            if not rows:
                return [[]]                                         # 本物の gspread 6 は、空のシートをこう返す
            width = max(len(row) for row in rows)
            return [row + [""] * (width - len(row)) for row in rows]

    def update(self, values, range_name=None, raw=True, major_dimension=None, value_input_option=None,
               include_values_in_response=None, response_value_render_option=None,
               response_date_time_render_option=None):
        if isinstance(values, str) or not (range_name is None or isinstance(range_name, str)):
            raise TypeError("worksheet.update(): 範囲を先に書く古い順は受け付けない")
        with self.book.call("update", self.title, range_name, copy.deepcopy(values), value_input_option):
            match = RANGE.fullmatch(range_name or "A1")
            row, col = int(match.group(2)) - 1, _column_number(match.group(1)) - 1
            last_row = int(match.group(4)) if match.group(4) else row + len(values)
            last_col = _column_number(match.group(3)) if match.group(3) else col + max(len(item) for item in values)
            sheet = self.sheet
            if last_row > sheet["rows"] or last_col > sheet["cols"]:
                if self.book.google == "refuses":
                    raise Refusal(400, "INVALID_ARGUMENT", f"Range ('{self.title}'!{range_name}) exceeds grid limits. "
                                                           f"Max rows: {sheet['rows']}, max columns: {sheet['cols']}")
                sheet["rows"], sheet["cols"] = max(sheet["rows"], last_row), max(sheet["cols"], last_col)
            self._put(row, col, values)

    def append_rows(self, values, value_input_option=None, **_):
        with self.book.call("append_rows", self.title):
            row = len(_filled(self.sheet["values"]))
            self.sheet["rows"] = max(self.sheet["rows"], row + len(values))     # append は、足りない行・列を足す
            self.sheet["cols"] = max(self.sheet["cols"], max(len(item) for item in values))
            self._put(row, 0, values)

    def append_row(self, values, value_input_option=None, **_):
        self.append_rows([values], value_input_option=value_input_option)

    def insert_row(self, values, index=1, value_input_option=None, **_):
        with self.book.call("insert_row", self.title):
            cells = self.sheet["values"]
            while len(cells) < index - 1:
                cells.append([])
            cells.insert(index - 1, [])
            self.sheet["rows"] += 1
            self.sheet["cols"] = max(self.sheet["cols"], len(values))
            self._put(index - 1, 0, [values])

    def resize(self, rows=None, cols=None):
        with self.book.call("resize", self.title, rows, cols):
            self._size(rows, cols)

    def add_cols(self, cols):
        with self.book.call("add_cols", self.title, cols):
            self._size(None, self.col_count + cols)                 # gspread と同じく、取った時点の列数に足す


class Book:
    """偽のブック。google="refuses": 列数の外への update() を 400 で拒む／"grows": 受け付けて、行・列を増やす。"""

    def __init__(self, google="refuses"):
        self.google = google
        self.sheets = [
            {"id": 0, "title": "シート1", "rows": 50, "cols": 1, "values": []},
            {"id": 11, "title": "SIGNALS", "rows": 3, "cols": 3,
             "values": [["signal_id", "asset", "side"], ["S1", "GOLD", "BUY"], ["S2", "WTI", "SELL"]]},
            {"id": 12, "title": "EVALUATIONS", "rows": 2, "cols": 2, "values": [["signal_id", "outcome"], ["S1", "TP1"]]},
        ]
        self.next_id = 9000
        self.calls = []
        self.fail = {}                  # {何回めの呼び出しか: (例外, "before" = 届く前に落ちる / "after" = 届いた後で返事が来ない)}
        self.on_call = {}               # {何回めの呼び出しか: その直前に動かす関数}（ほかの誰かが同時に触った、の再現）
        self.never_delete = False

    @contextmanager
    def call(self, op, title=None, *extra):
        self.calls.append((op, title) + extra)
        number = len(self.calls)
        if number in self.on_call:
            self.on_call[number](self)
        exc, when = self.fail.get(number, (None, None))
        if when == "before":
            raise exc
        yield
        if when == "after":
            raise exc

    def fetch_sheet_metadata(self, params=None):
        with self.call("fetch_sheet_metadata"):
            return {"sheets": [{"properties": {"sheetId": sheet["id"], "title": sheet["title"], "index": index,
                                               "sheetType": "GRID",
                                               "gridProperties": {"rowCount": sheet["rows"], "columnCount": sheet["cols"]}}}
                               for index, sheet in enumerate(self.sheets)]}

    def worksheet(self, title):
        with self.call("worksheet", title):
            return Tab(self, next(sheet for sheet in self.sheets if sheet["title"] == title))

    def add_worksheet(self, title, rows, cols, index=None):
        with self.call("add_worksheet", title, rows, cols):
            if any(sheet["title"] == title for sheet in self.sheets):
                raise Refusal(400, "INVALID_ARGUMENT", f'A sheet with the name "{title}" already exists.')
            self.next_id += 1
            sheet = {"id": self.next_id, "title": title, "rows": rows, "cols": cols, "values": []}
            self.sheets.append(sheet)
            return Tab(self, sheet)

    def del_worksheet_by_id(self, worksheet_id):
        found = [sheet for sheet in self.sheets if sheet["id"] == worksheet_id]
        with self.call("del_worksheet_by_id", found[0]["title"] if found else None, worksheet_id):
            if self.never_delete:
                raise Refusal(503, "UNAVAILABLE", "The service is currently unavailable.")
            if not found:
                raise Refusal(400, "INVALID_ARGUMENT", f"No sheet with id: {worksheet_id}")
            self.sheets.remove(found[0])

    # -- 試験が読むもの ----------------------------------------------------------------------------
    def titles(self):
        return [sheet["title"] for sheet in self.sheets]

    def others(self):
        return copy.deepcopy([sheet for sheet in self.sheets if not probe.is_probe_title(sheet["title"])])

    def touched_titles(self):
        return {call[1] for call in self.calls if call[1] is not None}

    def updates(self):
        return [call[2:] for call in self.calls if call[0] == "update"]

    def number_of(self, op, nth=1):
        """`op` の nth 回めが、全体で何回めの呼び出しか。"""
        return [index for index, call in enumerate(self.calls, start=1) if call[0] == op][nth - 1]


@pytest.fixture(autouse=True)
def _gspread_can_be_imported(monkeypatch):
    """sync_to_sheets は、関数の中で gspread を import する。入っていない環境で、この試験だけを回しても動くように、
    読み込めないときだけ、この試験のあいだ最小限の入れ物を置く（終わったら外す）。"""
    try:
        import gspread  # noqa: F401
        import gspread.utils  # noqa: F401
        return
    except ModuleNotFoundError:
        pass
    package, utils = types.ModuleType("gspread"), types.ModuleType("gspread.utils")
    utils.rowcol_to_a1 = lambda row, col: f"{probe.column_letters(col)}{row}"
    package.utils = utils
    package.WorksheetNotFound = type("WorksheetNotFound", (Exception,), {})
    monkeypatch.setitem(sys.modules, "gspread", package)
    monkeypatch.setitem(sys.modules, "gspread.utils", utils)


@pytest.fixture
def open_book(monkeypatch, tmp_path):
    """main() が開くブックを、偽のブックに差し替える。返すのは「このブックで動かす」関数。"""
    monkeypatch.setattr(probe, "RESULTS_DIR", tmp_path / "results")
    monkeypatch.setattr(probe, "new_title", lambda: TITLE)
    monkeypatch.setattr(probe, "pause", lambda seconds: None)
    monkeypatch.setenv("PROBE_GRID", "run")
    monkeypatch.setenv("GOOGLE_SHEET_ID", SHEET_ID)
    monkeypatch.setenv("GOOGLE_SERVICE_ACCOUNT_JSON", json.dumps(ACCOUNT))

    def use(book):
        monkeypatch.setattr(sync_to_sheets, "get_client", lambda: object())
        monkeypatch.setattr(sync_to_sheets, "open_spreadsheet", lambda client: book)
        return book
    return use


def _report(tmp_path):
    return json.loads((tmp_path / "results" / probe.REPORT_NAME).read_text(encoding="utf-8"))


def _steps(report):
    return {step["step"]: step for step in report["steps"]}


def _clean_run_calls(google="refuses"):
    """何も落ちない回の、呼び出しの列（何回めに何を呼ぶかを数えるため）。試験の中からだけ呼ぶ（集める段階では呼ばない）。"""
    book = Book(google)
    saved, probe.pause = probe.pause, lambda seconds: None
    try:
        with tempfile.TemporaryDirectory() as workdir:
            probe.run_probe(book, TITLE, Path(workdir), [])
    finally:
        probe.pause = saved
    return book


# ------------------------------------------------------------------------------------------------ 2 つの答え

def test_when_google_refuses_the_probe_says_so_and_checks_that_adding_columns_first_passes(open_book, tmp_path, capsys):
    book = open_book(Book("refuses"))
    before = book.others()

    assert probe.main() == 0

    report = _report(tmp_path)
    assert [step["step"] for step in report["steps"]] == REFUSED
    assert report["answers"] == {"google_refuses_update_outside_grid": True,
                                 "nightly_sync_fails_when_a_column_is_added": True,
                                 "adding_columns_first_makes_it_pass": True}
    steps = _steps(report)
    assert steps["look_after_night_1"]["grid"] == "13x3"            # 20x8 で作る → 見出し 1 行 + 2 行 → 刈り込んで (3 + 10)x3
    assert steps["look_after_night_1"]["header"] == BASE and steps["look_after_night_1"]["rows_with_data"] == 3
    assert steps["write_inside_grid"] == {"step": "write_inside_grid", "ok": True, "range": "A1:C1"}
    outside = steps["write_outside_grid"]
    assert (outside["ok"], outside["http_status"], outside["api_status"]) == (False, 400, "INVALID_ARGUMENT")
    assert outside["message"] == f"Range ('{TITLE}'!A1:E1) exceeds grid limits. Max rows: 13, max columns: 3"
    assert steps["look_after_outside_write"]["grid"] == "13x3"      # 拒まれた書き込みは、何も変えていない
    assert steps["look_after_outside_write"]["header"] == BASE
    night_2 = steps["sync_night_2"]
    assert (night_2["ok"], night_2["http_status"], night_2["message"]) == (False, 400, outside["message"])
    assert steps["look_after_night_2"]["header"] == BASE and steps["look_after_night_2"]["rows_with_data"] == 3
    assert steps["look_after_add_columns"]["grid"] == "13x5"
    assert steps["sync_night_2_again"] == {"step": "sync_night_2_again", "ok": True, "status": "success", "appended_rows": 1}
    assert steps["look_after_night_2_again"]["header"] == WIDE and steps["look_after_night_2_again"]["rows_with_data"] == 4
    assert report["cleanup"] == {"create_attempted": True, "delete_calls": 1, "tab_remains": False, "tabs_after": 3,
                                 "same_tabs_as_before": True, "tabs_added": [], "tabs_removed": [],
                                 "other_tabs_grid_changed": [], "verified": True}
    assert (report["tabs_before"], report["exit_code"], report["mode"], report["tab_title"]) == (3, 0, "run", TITLE)
    assert book.titles() == ["シート1", "SIGNALS", "EVALUATIONS"] and book.others() == before
    out = capsys.readouterr().out
    assert "probe: 答え 1) 列数の外への values.update を、Google は拒むか: はい" in out
    assert "probe: 答え 2) CSV の列が増えた日の同期（本番と同じ関数）は、失敗するか: はい" in out
    assert "probe: 答え 3) 先に列を足せば通るか（2 が「はい」のときだけ確かめる）: はい" in out
    assert "probe: 後片付け: 試験用のタブは残っていない・ほかのタブの並びは始める前と同じ" in out
    assert "probe: 報告（成果物と同じ中身）" not in out               # 0 で終わる回は、成果物が上がる


def test_when_google_accepts_and_grows_the_grid_the_probe_says_the_sync_passes(open_book, tmp_path, capsys):
    book = open_book(Book("grows"))
    before = book.others()

    assert probe.main() == 0

    report = _report(tmp_path)
    assert [step["step"] for step in report["steps"]] == ACCEPTED
    assert report["answers"] == {"google_refuses_update_outside_grid": False,
                                 "nightly_sync_fails_when_a_column_is_added": False,
                                 "adding_columns_first_makes_it_pass": None}
    steps = _steps(report)
    assert steps["write_outside_grid"] == {"step": "write_outside_grid", "ok": True, "range": "A1:E1"}
    assert steps["look_after_outside_write"]["grid"] == "13x5" and steps["look_after_outside_write"]["header"] == WIDE
    assert steps["look_after_restore"]["grid"] == "13x3" and steps["look_after_restore"]["header"] == BASE   # 2 晩めの前に戻す
    assert steps["sync_night_2"] == {"step": "sync_night_2", "ok": True, "status": "success", "appended_rows": 1}
    assert steps["look_after_night_2"]["header"] == WIDE and steps["look_after_night_2"]["rows_with_data"] == 4
    assert report["cleanup"]["verified"] is True and book.others() == before and TITLE not in book.titles()
    out = capsys.readouterr().out
    assert "Google は拒むか: いいえ" in out and "失敗するか: いいえ" in out
    # 3 つめは、確かめる必要が無かった。「分からなかった」（確かめようとして、できなかった）とは書かない
    assert "通るか（2 が「はい」のときだけ確かめる）: 確かめていない（2 が「いいえ」なので、要らない）" in out
    assert "分からなかった" not in out


@pytest.mark.parametrize("second, third, words", [
    (False, None, "確かめていない（2 が「いいえ」なので、要らない）"),
    (None, None, "分からなかった"),                                  # 2 が出なかった。3 は、要るかどうかも分からない
    (True, None, "分からなかった"),                                  # 要るのに、確かめられなかった
    (True, True, "はい"),
    (True, False, "いいえ"),
])
def test_the_third_answer_tells_not_needed_from_not_found_out(second, third, words):
    report = {"mode": "run", "cleanup": {},
              "answers": {"google_refuses_update_outside_grid": second, "nightly_sync_fails_when_a_column_is_added": second,
                          "adding_columns_first_makes_it_pass": third}}
    line = next(line for line in probe.summary_lines(report) if line.startswith("probe: 答え 3)"))
    assert line == f"probe: 答え 3) 先に列を足せば通るか（2 が「はい」のときだけ確かめる）: {words}"


@pytest.mark.parametrize("google", ["refuses", "grows"])
def test_the_outside_write_is_the_request_the_nightly_sync_sends(google, open_book):
    """本題の書き込み（直接）と、2 晩めの同期が送る見出しの書き込み（expand_header）は、範囲・値・入力の扱いが同じ。"""
    book = open_book(Book(google))

    assert probe.main() == 0

    updates = book.updates()
    assert updates[0] == ("A1:C1", [BASE], "RAW")                   # 対照: 列数の中
    assert updates[1] == ("A1:E1", [WIDE], "RAW")                   # 本題: 違うのは範囲の右端と、その先の 2 つの値だけ
    assert updates[2:] and all(update == updates[1] for update in updates[2:])       # 同期が送ったもの
    assert len(updates) == (4 if google == "refuses" else 3)


@pytest.mark.parametrize("google", ["refuses", "grows"])
def test_only_the_probe_tab_is_created_written_and_deleted(google, open_book):
    book = open_book(Book(google))
    before = book.others()

    assert probe.main() == 0

    assert book.touched_titles() == {TITLE}                         # タブを名指しする呼び出しは、試験用のタブだけ
    assert [call for call in book.calls if call[0] in ("add_worksheet", "del_worksheet_by_id")] == [
        ("add_worksheet", TITLE, 20, 8), ("del_worksheet_by_id", TITLE, 9001)]
    assert book.others() == before and book.titles() == ["シート1", "SIGNALS", "EVALUATIONS"]


def test_tabs_whose_names_only_resemble_the_probe_tab_survive_a_run(open_book):
    """後片付けが消すのは、この回の名前と完全に一致するタブだけ。似た名前のタブ（人が作ったもの）は、そのまま残る。"""
    book = open_book(Book("refuses"))
    lookalikes = ["ZZ_GRID_PROBE_notes", TITLE + "_copy", TITLE[:-1], "x" + TITLE]
    for offset, title in enumerate(lookalikes):
        book.sheets.append({"id": 600 + offset, "title": title, "rows": 5, "cols": 2, "values": [["keep", "me"]]})
    before = book.others()

    assert probe.main() == 0

    assert book.titles() == ["シート1", "SIGNALS", "EVALUATIONS"] + lookalikes and book.others() == before
    assert book.touched_titles() == {TITLE}


# ------------------------------------------------------------------------------------------------ 途中で落ちても消す

def test_a_clean_run_makes_this_many_calls():
    """下の「どの呼び出しが落ちても」が、全部の呼び出しを回っていることの確認。

    回す番号は、集める段階で決める（そこで道具を動かすと、全体の試験で、偽の gspread より先に本物を読み込んでしまう）。
    だから数は定数で持ち、ここで実際の回と突き合わせる。道具の呼び出しを増減したら、この試験が落ちて定数を直すことになる。
    """
    book = _clean_run_calls("refuses")
    assert len(book.calls) == CLEAN_RUN_CALLS
    assert {call[0] for call in book.calls} == {"fetch_sheet_metadata", "add_worksheet", "worksheet", "get_all_values",
                                                "insert_row", "append_rows", "resize", "update", "add_cols",
                                                "del_worksheet_by_id"}


@pytest.mark.parametrize("number", range(1, CLEAN_RUN_CALLS + 1))
@pytest.mark.parametrize("when", ["before", "after"])
def test_whichever_call_fails_the_tab_is_gone_and_the_other_tabs_are_as_before(number, when, open_book, tmp_path):
    book = open_book(Book("refuses"))
    before = book.others()
    book.fail = {number: (RuntimeError("boom"), when)}

    code = probe.main()

    assert TITLE not in book.titles() and book.others() == before
    assert book.touched_titles() <= {TITLE}
    report = _report(tmp_path)
    assert code == report["exit_code"] and code in (0, 3)           # 1 回の失敗で「後片付けを確かめられない」にはならない
    if code == 0:
        assert all(answer is True for answer in report["answers"].values())
    if report["cleanup"]["create_attempted"]:
        assert report["cleanup"]["verified"] is True


def test_the_tab_is_deleted_even_when_the_reply_to_creating_it_never_came(open_book, tmp_path):
    book = open_book(Book("refuses"))
    book.fail = {book_number: (TimeoutError("read timed out"), "after")
                 for book_number in [_clean_run_calls().number_of("add_worksheet")]}

    assert probe.main() == 3

    report = _report(tmp_path)
    assert [step["step"] for step in report["steps"]] == ["create_tab"] and report["steps"][0]["ok"] is False
    assert report["cleanup"]["delete_calls"] == 1 and report["cleanup"]["verified"] is True
    assert TITLE not in book.titles()


def test_a_keyboard_interrupt_still_deletes_the_tab(open_book):
    book = open_book(Book("refuses"))
    book.fail = {_clean_run_calls().number_of("update", 2): (KeyboardInterrupt(), "before")}

    with pytest.raises(KeyboardInterrupt):
        probe.main()

    assert TITLE not in book.titles() and book.titles() == ["シート1", "SIGNALS", "EVALUATIONS"]


def test_when_the_tab_cannot_be_deleted_the_run_is_red_and_names_it_then_sweep_removes_it(open_book, tmp_path, capsys,
                                                                                         monkeypatch):
    book = open_book(Book("refuses"))
    before = book.others()
    book.never_delete = True

    assert probe.main() == 2

    report = _report(tmp_path)
    assert report["cleanup"]["tab_remains"] is True and report["cleanup"]["verified"] is False
    assert report["cleanup"]["delete_calls"] == probe.CLEANUP_ROUNDS - 1 == 3
    assert report["cleanup"]["last_error"]["http_status"] == 503
    assert all(answer is True for answer in report["answers"].values())      # 答えは出ているが、終了コードは 2
    out = capsys.readouterr().out
    assert f"::error::probe: 試験用のタブ {TITLE} を消せたか確かめられなかった（PROBE_GRID=sweep で消す）" in out
    assert "probe: 後片付け: 試験用のタブは残っている" in out
    printed = [line for line in out.splitlines() if line.startswith("probe: 報告（成果物と同じ中身）: ")]
    assert len(printed) == 1                                        # 0 以外の回は成果物が上がらないので、ログに中身を出す
    assert json.loads(printed[0].split(": ", 2)[2]) == report
    assert TITLE in book.titles()

    # 次の回は、残っているあいだは始めない
    assert probe.main() == 1
    refused = _report(tmp_path)
    assert refused["refused"]["leftover_tabs"] == [TITLE] and refused["steps"] == []
    assert [call[0] for call in book.calls].count("add_worksheet") == 1
    assert f"probe: 始めなかった: 前の回の試験用タブが残っている（PROBE_GRID=sweep で消してから） ['{TITLE}']" in capsys.readouterr().out

    # sweep で消す
    book.never_delete = False
    monkeypatch.setenv("PROBE_GRID", "sweep")
    assert probe.main() == 0
    swept = _report(tmp_path)
    assert swept["leftover_tabs"] == [TITLE] and swept["cleanup"]["remaining_tabs"] == []
    assert swept["cleanup"]["verified"] is True and swept["cleanup"]["delete_calls"] == 1
    assert book.titles() == ["シート1", "SIGNALS", "EVALUATIONS"] and book.others() == before


# ------------------------------------------------------------------------------------------------ sweep

def test_sweep_deletes_only_titles_that_match_the_whole_pattern(open_book, tmp_path, monkeypatch):
    book = open_book(Book("refuses"))
    lookalikes = ["ZZ_GRID_PROBE_notes", TITLE + "_copy", "x" + TITLE, TITLE.lower(), "ZZ_GRID_PROBE_20261208T010203Z_0A1B2C3D",
                  "ZZ_GRID_PROBE_20261208T010203Z_0a1b2c3", "EVALUATIONS_BACKUP_202607090621"]
    second = "ZZ_GRID_PROBE_20261207T235959Z_ffffffff"
    for offset, title in enumerate(lookalikes + [TITLE, second]):
        book.sheets.append({"id": 500 + offset, "title": title, "rows": 5, "cols": 2, "values": [["keep", "me"]]})
    monkeypatch.setenv("PROBE_GRID", "sweep")

    assert probe.main() == 0

    assert book.titles() == ["シート1", "SIGNALS", "EVALUATIONS"] + lookalikes
    assert [call[1] for call in book.calls if call[0] == "del_worksheet_by_id"] == [TITLE, second]
    report = _report(tmp_path)
    assert report["leftover_tabs"] == [TITLE, second] and report["cleanup"]["same_tabs_as_before"] is True
    assert (report["tabs_before"], report["cleanup"]["tabs_after"]) == (12, 10)


def test_sweep_with_nothing_to_delete_changes_nothing(open_book, tmp_path, monkeypatch, capsys):
    book = open_book(Book("refuses"))
    before = copy.deepcopy(book.sheets)
    monkeypatch.setenv("PROBE_GRID", "sweep")

    assert probe.main() == 0

    assert book.sheets == before and {call[0] for call in book.calls} == {"fetch_sheet_metadata"}
    assert _report(tmp_path)["leftover_tabs"] == []
    assert "probe: 残っていた試験用タブ: [] → いま残っているもの: []" in capsys.readouterr().out


def test_sweep_that_cannot_read_the_tab_list_is_red(open_book, tmp_path, monkeypatch):
    book = open_book(Book("refuses"))
    book.fail = {1: (RuntimeError("no list"), "before")}
    monkeypatch.setenv("PROBE_GRID", "sweep")

    assert probe.main() == 2
    assert _report(tmp_path)["broken"]["message"] == "no list"


# ------------------------------------------------------------------------------------------------ 動かさないとき

@pytest.mark.parametrize("value", [None, "", "true", "apply", "1", "yes", "runs", "dry-run", "inspect"])
def test_without_the_exact_word_nothing_is_contacted(value, monkeypatch, tmp_path, capsys):
    def never(*args, **kwargs):
        raise AssertionError("Google に接続しようとした")
    monkeypatch.setattr(sync_to_sheets, "get_client", never)
    monkeypatch.setattr(sync_to_sheets, "open_spreadsheet", never)
    monkeypatch.setattr(probe, "RESULTS_DIR", tmp_path / "results")
    if value is None:
        monkeypatch.delenv("PROBE_GRID", raising=False)
    else:
        monkeypatch.setenv("PROBE_GRID", value)

    assert probe.main() == 0

    assert not (tmp_path / "results").exists()
    assert "probe: 何もしていない（Google にも接続していない）" in capsys.readouterr().out


@pytest.mark.parametrize("value", ["run", "Run", " RUN "])
def test_the_word_is_read_without_case_and_spaces(value, open_book, monkeypatch):
    book = open_book(Book("refuses"))
    monkeypatch.setenv("PROBE_GRID", value)

    assert probe.main() == 0
    assert ("add_worksheet", TITLE, 20, 8) in book.calls


def test_without_credentials_it_stops_before_opening_the_workbook(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(sync_to_sheets, "get_client", lambda: None)
    monkeypatch.setattr(sync_to_sheets, "open_spreadsheet", lambda client: pytest.fail("ブックを開こうとした"))
    monkeypatch.setattr(probe, "RESULTS_DIR", tmp_path / "results")
    monkeypatch.setenv("PROBE_GRID", "run")

    assert probe.main() == 1
    assert "error: GOOGLE_SERVICE_ACCOUNT_JSON / GOOGLE_SHEET_ID が未設定" in capsys.readouterr().out


def test_a_workbook_that_cannot_be_opened_is_reported_without_touching_anything(monkeypatch, tmp_path, capsys):
    def refuse(client):
        raise Refusal(403, "PERMISSION_DENIED", "The caller does not have permission")
    monkeypatch.setattr(sync_to_sheets, "get_client", lambda: object())
    monkeypatch.setattr(sync_to_sheets, "open_spreadsheet", refuse)
    monkeypatch.setattr(probe, "RESULTS_DIR", tmp_path / "results")
    monkeypatch.setenv("PROBE_GRID", "run")

    assert probe.main() == 3

    report = _report(tmp_path)
    assert report["broken"] == {"error_type": "Refusal", "http_status": 403, "api_status": "PERMISSION_DENIED",
                                "message": "The caller does not have permission"}
    assert "answers" not in report and "probe: 途中で落ちた: [Refusal] 「The caller does not have permission」" in capsys.readouterr().out


def test_the_request_timeout_is_set_when_the_client_has_one(open_book, monkeypatch):
    book = open_book(Book("refuses"))
    seen = []
    monkeypatch.setattr(sync_to_sheets, "get_client", lambda: types.SimpleNamespace(set_timeout=seen.append))

    assert probe.main() == 0
    assert seen == [probe.REQUEST_TIMEOUT_SECONDS] and TITLE not in book.titles()


# ------------------------------------------------------------------------------------------------ 読み違えない

def test_a_failure_that_is_not_a_refusal_is_not_read_as_one(open_book, tmp_path, capsys):
    """本題の書き込みが、込み合い（429）で落ちた。「拒んだ」とは読まない。"""
    book = open_book(Book("refuses"))
    book.fail = {_clean_run_calls().number_of("update", 2): (
        Refusal(429, "RESOURCE_EXHAUSTED", "Quota exceeded for quota metric 'Write requests'"), "before")}

    assert probe.main() == 3

    report = _report(tmp_path)
    assert report["answers"]["google_refuses_update_outside_grid"] is None
    assert report["answers"]["nightly_sync_fails_when_a_column_is_added"] is True       # 2 晩めは、ふつうに確かめられた
    assert report["cleanup"]["verified"] is True and TITLE not in book.titles()
    assert "Google は拒むか: 分からなかった" in capsys.readouterr().out


def test_when_the_write_inside_the_grid_fails_there_is_no_answer(open_book, tmp_path):
    """対照（列数の中）が通らないなら、本題が通らなくても、理由が列数だとは言えない。"""
    book = open_book(Book("refuses"))
    book.fail = {_clean_run_calls().number_of("update", 1): (Refusal(400, "INVALID_ARGUMENT", "Unable to parse range"), "before")}

    assert probe.main() == 3
    assert _report(tmp_path)["answers"]["google_refuses_update_outside_grid"] is None


def test_when_the_sync_fails_for_another_reason_the_second_answer_stays_open(open_book, tmp_path):
    book = open_book(Book("refuses"))
    book.fail = {_clean_run_calls().number_of("update", 3): (Refusal(500, "INTERNAL", "Internal error encountered."), "before")}

    assert probe.main() == 3

    report = _report(tmp_path)
    assert report["answers"] == {"google_refuses_update_outside_grid": True,
                                 "nightly_sync_fails_when_a_column_is_added": None,
                                 "adding_columns_first_makes_it_pass": None}
    assert [step["step"] for step in report["steps"]][-2:] == ["sync_night_2", "look_after_night_2"]     # 直し方の候補へは進まない


def test_when_the_tab_is_not_trimmed_after_the_first_night_the_probe_stops(open_book, tmp_path, capsys):
    """刈り込みが動かなかった（同期は、刈り込みの失敗を警告にして続ける）。列数が見出しの幅でなければ、本題にならない。"""
    book = open_book(Book("refuses"))
    book.fail = {_clean_run_calls().number_of("resize", 1): (Refusal(503, "UNAVAILABLE", "try again"), "before")}

    assert probe.main() == 3

    report = _report(tmp_path)
    assert [step["step"] for step in report["steps"]] == ["create_tab", "sync_night_1", "look_after_night_1"]
    assert report["steps"][1]["status"] == "success" and report["steps"][2]["grid"] == "21x8"
    assert report["stopped"] == "1 晩めのあと、列数が見出しの幅になっていない（確かめる前提が無い）"
    assert report["cleanup"]["verified"] is True and TITLE not in book.titles()
    assert "probe: 途中でやめた: 1 晩めのあと、列数が見出しの幅になっていない" in capsys.readouterr().out


def test_when_the_first_night_itself_fails_the_probe_says_that_and_stops(open_book, tmp_path, capsys):
    """1 晩めの同期そのものが落ちた（刈り込みの話ではない）。止めた理由は、起きたことのとおりに書く。"""
    book = open_book(Book("refuses"))
    book.fail = {_clean_run_calls().number_of("insert_row", 1): (Refusal(500, "INTERNAL", "Internal error encountered."), "before")}

    assert probe.main() == 3

    report = _report(tmp_path)
    assert [step["step"] for step in report["steps"]] == ["create_tab", "sync_night_1", "look_after_night_1"]
    assert (report["steps"][1]["ok"], report["steps"][1]["http_status"]) == (False, 500)
    assert report["steps"][2]["ok"] is True and report["steps"][2]["grid"] == "20x8"
    assert report["stopped"] == "1 晩めの同期が通らなかった（確かめる前提が無い）"
    assert report["answers"] == dict.fromkeys(probe.ANSWERS)
    assert report["cleanup"]["verified"] is True and TITLE not in book.titles()
    assert "probe: 途中でやめた: 1 晩めの同期が通らなかった" in capsys.readouterr().out


def test_when_the_tab_cannot_be_read_after_the_first_night_the_probe_says_that_and_stops(open_book, tmp_path, capsys):
    """1 晩めは通ったが、そのあとのタブの形を読めなかった。刈り込まれたかどうかは分からないので、先へ進まない。"""
    book = open_book(Book("refuses"))
    clean = _clean_run_calls()
    trimmed = clean.number_of("resize", 1)
    number = next(index for index, call in enumerate(clean.calls, start=1) if index > trimmed and call[0] == "worksheet")
    book.fail = {number: (Refusal(503, "UNAVAILABLE", "try again"), "before")}

    assert probe.main() == 3

    report = _report(tmp_path)
    assert [step["step"] for step in report["steps"]] == ["create_tab", "sync_night_1", "look_after_night_1"]
    assert report["steps"][1]["status"] == "success"
    assert (report["steps"][2]["ok"], report["steps"][2]["http_status"]) == (False, 503)
    assert report["stopped"] == "1 晩めのあと、タブの形を読めなかった（確かめる前提が無い）"
    assert report["answers"] == dict.fromkeys(probe.ANSWERS)
    assert report["cleanup"]["verified"] is True and TITLE not in book.titles()
    assert "probe: 途中でやめた: 1 晩めのあと、タブの形を読めなかった" in capsys.readouterr().out


def test_when_adding_columns_does_not_help_the_third_answer_is_no(open_book, tmp_path):
    book = open_book(Book("refuses"))
    book.fail = {_clean_run_calls().number_of("update", 4): (Refusal(400, "INVALID_ARGUMENT", "still exceeds grid limits"), "before")}

    assert probe.main() == 0
    assert _report(tmp_path)["answers"]["adding_columns_first_makes_it_pass"] is False


@pytest.mark.parametrize("op, nth", [("worksheet", 10), ("get_all_values", 10)])
def test_without_reading_the_header_back_the_third_answer_stays_open(op, nth, open_book, tmp_path):
    """列を足したあとの 2 晩めは通ったが、広がった見出しを読み戻せなかった。「通る」とは言わない。"""
    book = open_book(Book("refuses"))
    clean = _clean_run_calls()
    assert clean.calls[clean.number_of(op, nth) - 1][0] == op and clean.number_of(op, nth) in (30, 31)   # 最後の読み戻し
    book.fail = {clean.number_of(op, nth): (Refusal(503, "UNAVAILABLE", "try again"), "before")}

    assert probe.main() == 3

    report = _report(tmp_path)
    assert report["steps"][-2]["step"] == "sync_night_2_again" and report["steps"][-2]["status"] == "success"
    assert report["steps"][-1]["step"] == "look_after_night_2_again" and report["steps"][-1]["ok"] is False
    assert report["answers"] == {"google_refuses_update_outside_grid": True,
                                 "nightly_sync_fails_when_a_column_is_added": True,
                                 "adding_columns_first_makes_it_pass": None}
    assert report["cleanup"]["verified"] is True and TITLE not in book.titles()


# ------------------------------------------------------------------------------------------------ ほかの誰かが同時に触った

def test_a_tab_that_someone_else_added_during_the_run_turns_the_run_red_and_is_left_alone(open_book, tmp_path, capsys):
    book = open_book(Book("refuses"))
    book.on_call = {20: lambda b: b.sheets.append({"id": 77, "title": "ADDED_BY_SOMEONE", "rows": 4, "cols": 4, "values": []})}

    assert probe.main() == 2

    report = _report(tmp_path)
    assert report["cleanup"]["tab_remains"] is False and report["cleanup"]["same_tabs_as_before"] is False
    assert report["cleanup"]["tabs_added"] == ["ADDED_BY_SOMEONE"] and report["cleanup"]["tabs_removed"] == []
    assert book.titles() == ["シート1", "SIGNALS", "EVALUATIONS", "ADDED_BY_SOMEONE"]
    out = capsys.readouterr().out
    assert "ほかのタブの並びは始める前と違う" in out and "probe: 増えたタブ ['ADDED_BY_SOMEONE']・消えたタブ []" in out


def test_rows_that_another_run_appended_to_another_tab_are_listed_but_not_an_error(open_book, tmp_path, capsys):
    book = open_book(Book("refuses"))

    def nightly_sync_appends(b):
        b.sheets[1]["rows"] += 5
    book.on_call = {20: nightly_sync_appends}

    assert probe.main() == 0

    cleanup = _report(tmp_path)["cleanup"]
    assert cleanup["same_tabs_as_before"] is True
    assert cleanup["other_tabs_grid_changed"] == [{"title": "SIGNALS", "before": "3x3", "after": "8x3"}]
    assert "probe: 行数・列数が変わったほかのタブ（同時に同期が走ると起きる）" in capsys.readouterr().out


# ------------------------------------------------------------------------------------------------ 隠す

@pytest.mark.parametrize("where", ["a step", "the handle between steps", "the clean-up"])
def test_the_report_and_the_log_do_not_carry_the_workbook_id_or_the_account(where, open_book, tmp_path, capsys):
    book = open_book(Book("refuses"))
    leak = (f"HTTPSConnectionPool(host='sheets.googleapis.com', port=443): Max retries exceeded with url: "
            f"/v4/spreadsheets/{SHEET_ID}/values/x as {ACCOUNT['client_email']} of {ACCOUNT['project_id']} "
            f"key {ACCOUNT['private_key_id']} client {ACCOUNT['client_id']} pem {ACCOUNT['private_key']}")
    clean = _clean_run_calls()
    number = {"a step": clean.number_of("update", 2),                       # 手順の記録に入る
              "the handle between steps": clean.number_of("worksheet", 3),   # 手順の外の呼び出し（broken に入る）
              "the clean-up": clean.number_of("del_worksheet_by_id")}[where]    # 後片付けの記録に入る
    book.fail = {number: (ConnectionError(leak), "before")}

    probe.main()

    text = (tmp_path / "results" / probe.REPORT_NAME).read_text(encoding="utf-8")
    out = capsys.readouterr().out
    assert "Max retries exceeded" in text and probe.HIDDEN in text          # 文そのものは残り、隠した跡がある
    for secret in [SHEET_ID, ACCOUNT["client_email"], ACCOUNT["project_id"], ACCOUNT["private_key_id"], ACCOUNT["client_id"],
                   "SECRETKEYLINE", "SECRET"]:
        assert secret not in text and secret not in out
    assert TITLE not in book.titles()


def test_what_is_hidden(monkeypatch):
    monkeypatch.setenv("GOOGLE_SHEET_ID", SHEET_ID)
    monkeypatch.setenv("GOOGLE_SERVICE_ACCOUNT_JSON", json.dumps(ACCOUNT))
    hide = probe.things_to_hide()
    assert set(hide) == {SHEET_ID, ACCOUNT["project_id"], ACCOUNT["private_key_id"], ACCOUNT["private_key"],
                         ACCOUNT["client_email"], ACCOUNT["client_id"]}
    assert hide == sorted(hide, key=len, reverse=True)              # 長いものから（短い値が、長い値の一部を先に消さないように）
    assert probe.scrub(f"a {SHEET_ID} b", hide) == "a <hidden> b"
    assert "SECRETKEYLINE" not in probe.scrub(json.dumps({"k": ACCOUNT["private_key"]}), hide)       # JSON の中の形でも消す

    monkeypatch.setenv("GOOGLE_SERVICE_ACCOUNT_JSON", "not json")
    monkeypatch.setenv("GOOGLE_SHEET_ID", "abc")                    # 短すぎる値は、ふつうの文まで消してしまうので入れない
    assert probe.things_to_hide() == []


def test_what_is_read_from_an_error():
    gspread_like = Refusal(400, "INVALID_ARGUMENT", "Range ('X'!A1:E1) exceeds grid limits. Max rows: 13, max columns: 3")
    assert probe.describe_error(gspread_like, []) == {
        "error_type": "Refusal", "http_status": 400, "api_status": "INVALID_ARGUMENT",
        "message": "Range ('X'!A1:E1) exceeds grid limits. Max rows: 13, max columns: 3"}
    assert probe.describe_error(ValueError("plain"), []) == {
        "error_type": "ValueError", "http_status": None, "api_status": None, "message": "plain"}
    unparsed = Refusal(-1, "invalid JSON: 'x'", "<html>Bad Gateway</html>")        # gspread 6.2.1 が、読めない返事に付ける形
    unparsed.response = types.SimpleNamespace(status_code=502)
    assert probe.describe_error(unparsed, [])["http_status"] == 502
    unparsed.response = None
    assert probe.describe_error(unparsed, [])["http_status"] is None               # -1 は HTTP の番号ではない
    assert len(probe.describe_error(ValueError("x" * 1000), [])["message"]) == probe.MESSAGE_LIMIT


# ------------------------------------------------------------------------------------------------ 名前・範囲・終了コード

def test_the_title_this_run_makes_matches_the_pattern_sweep_deletes():
    assert probe.new_title(datetime(2026, 12, 8, 1, 2, 3, tzinfo=timezone.utc), "0a1b2c3d") == TITLE
    made = {probe.new_title() for _ in range(20)}
    assert len(made) == 20 and all(probe.is_probe_title(title) for title in made)


@pytest.mark.parametrize("title, mine", [
    (TITLE, True),
    ("ZZ_GRID_PROBE_20261207T235959Z_ffffffff", True),
    (TITLE + "x", False), (" " + TITLE, False), (TITLE + "\n", False), (TITLE[:-1], False),
    ("ZZ_GRID_PROBE_", False), ("EVALUATIONS", False), ("", False), (None, False), (123, False),
])
def test_which_titles_are_probe_tabs(title, mine):
    assert probe.is_probe_title(title) is mine


@pytest.mark.parametrize("width, expected", [(1, "A1:A1"), (3, "A1:C1"), (5, "A1:E1"), (26, "A1:Z1"), (27, "A1:AA1"),
                                             (39, "A1:AM1"), (51, "A1:AY1"), (52, "A1:AZ1"), (53, "A1:BA1"),
                                             (702, "A1:ZZ1"), (703, "A1:AAA1")])
def test_the_header_range(width, expected):
    assert probe.header_range(width) == expected


def test_the_header_range_is_the_one_expand_header_builds():
    import gspread.utils
    for width in list(range(1, 120)) + [701, 702, 703, 704]:
        assert probe.header_range(width) == f"A1:{gspread.utils.rowcol_to_a1(1, width)[:-1]}1"


@pytest.mark.parametrize("report, code", [
    ({"refused": {"reason": "x", "leftover_tabs": ["t"]}}, 1),
    ({"cleanup": {"create_attempted": True, "verified": False}, "answers": dict.fromkeys(probe.ANSWERS, True)}, 2),
    ({"cleanup": {"create_attempted": True}, "answers": dict.fromkeys(probe.ANSWERS, True)}, 2),
    ({"cleanup": {"create_attempted": False}, "broken": {"message": "x"}}, 3),
    ({"cleanup": {"create_attempted": True, "verified": True}, "broken": {"message": "x"},
      "answers": dict.fromkeys(probe.ANSWERS, True)}, 3),
    ({"cleanup": {"create_attempted": True, "verified": True}, "answers": dict.fromkeys(probe.ANSWERS)}, 3),
    ({"cleanup": {"create_attempted": True, "verified": True},
      "answers": dict(zip(probe.ANSWERS, (True, None, None)))}, 3),
    ({"cleanup": {"create_attempted": True, "verified": True},
      "answers": dict(zip(probe.ANSWERS, (True, True, None)))}, 3),
    ({"cleanup": {"create_attempted": True, "verified": True},
      "answers": dict(zip(probe.ANSWERS, (True, True, True)))}, 0),
    ({"cleanup": {"create_attempted": True, "verified": True},
      "answers": dict(zip(probe.ANSWERS, (True, True, False)))}, 0),
    ({"cleanup": {"create_attempted": True, "verified": True},
      "answers": dict(zip(probe.ANSWERS, (False, False, None)))}, 0),
    ({"mode": "sweep", "cleanup": {"verified": True}}, 0),
    ({"mode": "sweep", "cleanup": {"verified": False}}, 2),
    ({"mode": "sweep", "broken": {"message": "x"}}, 2),
])
def test_exit_codes(report, code):
    assert probe.exit_code(report) == code


# ------------------------------------------------------------------------------------------------ workflow

def _maintenance_workflow():
    yaml = pytest.importorskip("yaml", reason="PyYAML が無い環境ではスキップ(CIには存在)")
    return yaml.safe_load((ROOT / ".github" / "workflows" / "sheets_maintenance.yml").read_text(encoding="utf-8"))


def _maintenance_steps():
    data = _maintenance_workflow()
    triggers = data.get("on") or data.get(True)                     # YAML は `on` を真偽値として読む
    return triggers, {step["name"]: step for step in data["jobs"]["sheets-maintenance"]["steps"]}


def test_two_maintenance_runs_never_work_on_the_workbook_at_the_same_time():
    """run の最中に sweep が走ると、確かめている途中のタブを消す。後から起動した回は待たせる（先の回は止めない）。"""
    data = _maintenance_workflow()
    assert data["concurrency"] == {"group": "sheets-maintenance", "cancel-in-progress": False}
    assert list(data["jobs"]) == ["sheets-maintenance"]             # ジョブは 1 つ（組の外で動くジョブは無い）
    others = [yaml_path.name for yaml_path in sorted((ROOT / ".github" / "workflows").glob("*.yml"))
              if yaml_path.name != "sheets_maintenance.yml" and "group: sheets-maintenance" in yaml_path.read_text(encoding="utf-8")]
    assert others == []                                             # ほかの workflow を、この組に入れない（待ちの取り消しに巻き込む）


def test_the_workflow_runs_the_probe_only_when_asked_and_never_together_with_the_other_modes():
    triggers, steps = _maintenance_steps()
    assert list(triggers) == ["workflow_dispatch"]                  # 手で起動したときだけ
    assert triggers["workflow_dispatch"]["inputs"]["grid_probe"]["default"] == ""

    probe_step = steps["Probe writes outside the grid (temporary tab, deleted at the end)"]
    assert probe_step["if"] == "inputs.grid_probe != ''"
    assert probe_step["run"] == "python src/probe_sheets_grid.py"
    assert probe_step["env"] == {"GOOGLE_SERVICE_ACCOUNT_JSON": "${{ secrets.GOOGLE_SERVICE_ACCOUNT_JSON }}",
                                 "GOOGLE_SHEET_ID": "${{ secrets.GOOGLE_SHEET_ID }}",
                                 "PROBE_GRID": "${{ inputs.grid_probe }}"}
    # 既定（入力なし）は、これまでどおり刈り込みの検査だけ。試験用タブを頼んだ回は、刈り込みを動かさない
    assert steps["Trim empty grid surplus (non-destructive resize only)"]["if"] == \
        "inputs.repair_evaluations == '' && inputs.grid_probe == ''"
    assert steps["Repair EVALUATIONS column explosion"]["if"] == "inputs.repair_evaluations != ''"
    guard = steps["Refuse two modes in one run"]
    assert guard["if"] == "inputs.repair_evaluations != '' && inputs.grid_probe != ''" and "exit 1" in guard["run"]
    names = list(steps)
    assert names.index("Refuse two modes in one run") < names.index("Repair EVALUATIONS column explosion")
    assert "results/sheets_grid_probe_report.json" in steps["Upload report"]["with"]["path"]
    assert all("PROBE_GRID" not in (step.get("env") or {}) for name, step in steps.items() if step is not probe_step)
