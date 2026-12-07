"""EVALUATIONS タブの作り直し（repair_evaluations_tab.py）が Sheets にすること。

2026-12-08、作り直したタブへ中身を書く `update()` を、名前付きの引数に変えた。gspread 6 で `update()` の位置引数の順が
「値・範囲」に変わり、範囲を先に書く古い順は予告（DeprecationWarning）つきで入れ替えられていた。この1行は、古いタブを
消して新しいタブを作った**あと**に動く。ここで落ちると、EVALUATIONS が空のタブのまま残る（退避のタブは残る）。

この試験は、偽のブックで「何を・どの順に・どんな値で」呼ぶかを固定する。偽のシートの `update()` は gspread 6 と同じ
引数の並びで、古い順は断る。本物の gspread での確認は src/test_sheets_update_real_gspread.py。
"""
from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import repair_evaluations_tab as repair  # noqa: E402
import sync_to_sheets  # noqa: E402

LEGIT = ["signal_id", "asset", "side", "r_multiple"]
HEADER = ["signal_id", "junk_1", "asset", "Signal ID", "side", "", "r_multiple", "junk_2"]
DATA = [
    ["S1", "x", "USDJPY", "dup", "LONG", "", "1.2", "y"],
    ["S2", "x", "GOLD"],                                   # 短い行（右側が空で返ってくる）
    ["", "junk only", "", "", "", "", "", "z"],            # 正規の列に値が無い行は落とす
    ["   ", "", " ", "", "", "", "", ""],                  # 空白だけの行も落とす
    ["S3", "", "BTC", "", "SHORT", "", "", ""],
]
KEPT_HEADER = ["signal_id", "asset", "side", "r_multiple"]
KEPT_ROWS = [["S1", "USDJPY", "LONG", "1.2"], ["S2", "GOLD", "", ""], ["S3", "BTC", "SHORT", ""]]
BACKUP = "EVALUATIONS_BACKUP_202612080102"


class Tab:
    """偽のシート。`update()` は gspread 6 と同じ引数の並び（値が先・範囲が後）で、古い順は断る。"""

    def __init__(self, book, title, values, rows=1000, cols=26):
        self.book, self.title, self.values, self.rows, self.cols = book, title, [list(r) for r in values], rows, cols

    def get_all_values(self):
        self.book.calls.append(("get_all_values", self.title))
        return [list(r) for r in self.values]

    def duplicate(self, insert_sheet_index=None, new_sheet_id=None, new_sheet_name=None):
        self.book.calls.append(("duplicate", self.title, new_sheet_name))
        copy = Tab(self.book, new_sheet_name, self.values, self.rows, self.cols)
        self.book.tabs.insert(0, copy)
        return copy

    def update(self, values, range_name=None, raw=True, major_dimension=None, value_input_option=None,
               include_values_in_response=None, response_value_render_option=None,
               response_date_time_render_option=None):
        if isinstance(values, str) or not (range_name is None or isinstance(range_name, str)):
            raise TypeError("worksheet.update(): 範囲を先に書く古い順は受け付けない")
        option = value_input_option or ("RAW" if raw else "USER_ENTERED")
        self.book.calls.append(("update", self.title, range_name, values, option))
        if range_name == "A1":
            self.values = [list(r) for r in values]


class Book:
    def __init__(self, header, data):
        self.calls = []
        self.tabs = []
        self.tabs.append(Tab(self, "EVALUATIONS", [header] + data, rows=1000, cols=len(header)))

    def worksheet(self, title):
        self.calls.append(("worksheet", title))
        return next(tab for tab in self.tabs if tab.title == title)

    def del_worksheet(self, tab):
        self.calls.append(("del_worksheet", tab.title))
        self.tabs.remove(tab)

    def add_worksheet(self, title, rows, cols, index=None):
        self.calls.append(("add_worksheet", title, rows, cols))
        tab = Tab(self, title, [], rows, cols)
        self.tabs.append(tab)
        return tab

    def shape(self):
        return [(tab.title, tab.rows, tab.cols, len(tab.values)) for tab in self.tabs]


class _Frozen(dt.datetime):
    @classmethod
    def now(cls, tz=None):
        return cls(2026, 12, 8, 1, 2, tzinfo=tz)


@pytest.fixture
def book(monkeypatch, tmp_path):
    made = Book(HEADER, DATA)
    monkeypatch.setattr(sync_to_sheets, "get_client", lambda: object())
    monkeypatch.setattr(sync_to_sheets, "open_spreadsheet", lambda client: made)
    monkeypatch.setattr(repair, "legit_columns", lambda: list(LEGIT))
    monkeypatch.setattr(repair, "RESULTS_DIR", tmp_path / "results")
    monkeypatch.setattr(repair, "datetime", _Frozen)
    monkeypatch.delenv("REPAIR_APPLY", raising=False)
    return made


def _report(tmp_path):
    return json.loads((tmp_path / "results" / "evaluations_repair_report.json").read_text(encoding="utf-8"))


def test_apply_rebuilds_the_tab_with_the_kept_columns_in_one_write(book, monkeypatch, tmp_path, capsys):
    monkeypatch.setenv("REPAIR_APPLY", "true")

    assert repair.main() == 0

    assert book.calls == [
        ("worksheet", "EVALUATIONS"),
        ("get_all_values", "EVALUATIONS"),
        ("duplicate", "EVALUATIONS", BACKUP),                       # 先に退避する
        ("del_worksheet", "EVALUATIONS"),
        ("add_worksheet", "EVALUATIONS", 100, 4),                   # 行は max(3 + 50, 100)、列は残す列の数
        ("update", "EVALUATIONS", "A1", [KEPT_HEADER] + KEPT_ROWS, "RAW"),
    ]
    assert book.shape() == [(BACKUP, 1000, 8, 6), ("EVALUATIONS", 100, 4, 4)]
    assert book.tabs[0].values == [HEADER] + DATA                    # 退避のタブは元のまま
    assert book.tabs[1].values == [KEPT_HEADER] + KEPT_ROWS
    assert _report(tmp_path) == {"mode": "apply", "header_cols": 8, "keep_cols": 4, "junk_cols": 4,
                                 "junk_samples": ["junk_1", "Signal ID", "", "junk_2"], "data_rows": 5}
    out = capsys.readouterr().out
    assert f"ok: backup created: {BACKUP}" in out
    assert "ok: EVALUATIONS rebuilt: 3 rows x 4 cols (was 5 x 8)" in out


def test_the_write_starts_at_a1_whatever_the_size(book, monkeypatch):
    """書き始めは A1 で、値は「見出し＋残した行」の1つの表（行が多くても範囲は同じ）。"""
    wide = [f"c{n}" for n in range(60)]
    monkeypatch.setattr(repair, "legit_columns", lambda: list(wide))
    big = Book(wide + ["junk"], [[f"r{r}c{c}" for c in range(61)] for r in range(180)])
    monkeypatch.setattr(sync_to_sheets, "open_spreadsheet", lambda client: big)
    monkeypatch.setenv("REPAIR_APPLY", "true")

    assert repair.main() == 0

    assert big.calls[-2] == ("add_worksheet", "EVALUATIONS", 230, 60)             # 行は 180 + 50
    kind, title, range_name, values, option = big.calls[-1]
    assert (kind, title, range_name, option) == ("update", "EVALUATIONS", "A1", "RAW")
    assert values == [wide] + [[f"r{r}c{c}" for c in range(60)] for r in range(180)]


def test_inspect_only_reads(book, tmp_path, capsys):
    assert repair.main() == 0

    assert book.calls == [("worksheet", "EVALUATIONS"), ("get_all_values", "EVALUATIONS")]
    assert book.shape() == [("EVALUATIONS", 1000, 8, 6)]
    assert _report(tmp_path)["mode"] == "inspect"
    assert "inspect only" in capsys.readouterr().out


def test_any_other_value_of_the_switch_is_inspect(book, monkeypatch):
    for value in ("false", "1", "yes", ""):
        book.calls.clear()
        monkeypatch.setenv("REPAIR_APPLY", value)
        assert repair.main() == 0
        assert [call[0] for call in book.calls] == ["worksheet", "get_all_values"], value


def test_an_empty_tab_is_left_alone(monkeypatch, book):
    book.tabs[0].values = []
    monkeypatch.setenv("REPAIR_APPLY", "true")

    assert repair.main() == 0

    assert [call[0] for call in book.calls] == ["worksheet", "get_all_values"]


def test_no_credentials_is_an_error_before_anything_is_read(book, monkeypatch):
    monkeypatch.setattr(sync_to_sheets, "get_client", lambda: None)
    monkeypatch.setenv("REPAIR_APPLY", "true")

    assert repair.main() == 1

    assert book.calls == []


def test_the_fake_sheet_refuses_the_old_order(book):
    """偽のシートが古い順を本当に断ること（断らない偽物では、上の試験が何も守らない）。"""
    range_first = ("A1", [KEPT_HEADER] + KEPT_ROWS)

    with pytest.raises(TypeError):
        book.tabs[0].update(*range_first, value_input_option="RAW")
    assert book.calls == []


def test_if_the_write_fails_the_new_tab_is_empty_and_the_backup_stays(book, monkeypatch):
    """書き込みは、古いタブを消したあとに動く。落ちたときに残るもの（退避のタブから戻せること）を固定する。"""
    def refuse(self, *args, **kwargs):
        raise TypeError("worksheet.update(): 受け付けない呼び方")

    monkeypatch.setattr(Tab, "update", refuse)
    monkeypatch.setenv("REPAIR_APPLY", "true")

    with pytest.raises(TypeError):
        repair.main()

    assert book.shape() == [(BACKUP, 1000, 8, 6), ("EVALUATIONS", 100, 4, 0)]
    assert book.tabs[0].values == [HEADER] + DATA


def test_the_columns_to_keep_come_from_the_evaluation_code():
    """残す列の一覧は、採点が書く列（evaluate_signal.base_result）から作る。先頭は signal_id で、重複は無い。"""
    legit = repair.legit_columns()

    assert legit[0] == "signal_id"
    assert len(legit) == len(set(legit)) > 10
    plan = repair.classify_header(legit + ["junk", legit[1].upper()], legit)
    assert plan["keep_idx"] == list(range(len(legit)))
    assert plan["junk_count"] == 2 and plan["missing_legit"] == []
