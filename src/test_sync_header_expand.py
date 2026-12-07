"""
Tests for the header-expansion logic in sync_to_sheets.py.

These tests run entirely in-process with lightweight mock objects so that no
real Google Sheets connection is required.  Run with:

    python src/test_sync_header_expand.py
"""
from __future__ import annotations

import io
import sys
import unittest
from pathlib import Path
from unittest.mock import MagicMock, call, patch

# ---------------------------------------------------------------------------
# Minimal gspread.utils stub so the module can import without gspread installed.
# ---------------------------------------------------------------------------
import types

_fake_gspread = types.ModuleType("gspread")
_fake_utils = types.ModuleType("gspread.utils")


def _rowcol_to_a1(row: int, col: int) -> str:  # noqa: ARG001
    letters = ""
    while col:
        col, rem = divmod(col - 1, 26)
        letters = chr(65 + rem) + letters
    return f"{letters}{row}"


_fake_utils.rowcol_to_a1 = _rowcol_to_a1
_fake_gspread.utils = _fake_utils
_fake_gspread.WorksheetNotFound = type("WorksheetNotFound", (Exception,), {})

sys.modules.setdefault("gspread", _fake_gspread)
sys.modules.setdefault("gspread.utils", _fake_utils)

# pandas must be available (it is listed in requirements.txt).
import pandas as pd  # noqa: E402

# Now import the module under test.
sys.path.insert(0, str(Path(__file__).parent))
import sync_to_sheets as sts  # noqa: E402

# ---------------------------------------------------------------------------
# Helper: build a mock worksheet whose get_all_values() returns `rows`.
# ---------------------------------------------------------------------------

def _make_ws(rows: list[list[str]]) -> MagicMock:
    ws = MagicMock()
    ws.get_all_values.return_value = rows
    return ws


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------

class TestExpandHeader(unittest.TestCase):
    """Unit tests for expand_header()."""

    def test_no_missing_columns_returns_sheet_header(self) -> None:
        ws = _make_ws([])  # get_all_values not called by expand_header directly
        sheet_header = ["signal_id", "asset", "side"]
        csv_columns = ["signal_id", "asset", "side"]

        result = sts.expand_header(ws, csv_columns, sheet_header, "EVALUATIONS")

        self.assertEqual(result, sheet_header)
        ws.update.assert_not_called()

    def test_new_columns_appended_to_header(self) -> None:
        ws = _make_ws([])
        sheet_header = ["signal_id", "asset", "side"]
        csv_columns = ["signal_id", "asset", "side", "mfe", "mae", "r_multiple"]

        result = sts.expand_header(ws, csv_columns, sheet_header, "EVALUATIONS")

        expected = ["signal_id", "asset", "side", "mfe", "mae", "r_multiple"]
        self.assertEqual(result, expected)
        # 範囲・値・入力の扱いは、名前で渡す。gspread 6 で update() の位置引数の順が「値・範囲」に変わったので、
        # 位置では渡さない（この試験は 2026-12-08 まで、範囲が先・値が後の古い順を前提にしていた）。
        ws.update.assert_called_once_with(values=[expected], range_name="A1:F1", value_input_option="RAW")

    def test_log_message_on_new_columns(self) -> None:
        ws = _make_ws([])
        sheet_header = ["signal_id", "asset", "side"]
        csv_columns = ["signal_id", "asset", "side", "mfe", "mae"]

        buf = io.StringIO()
        with patch("sys.stdout", buf):
            sts.expand_header(ws, csv_columns, sheet_header, "EVALUATIONS")

        output = buf.getvalue()
        self.assertIn("added 2 new columns", output)
        self.assertIn("mfe", output)
        self.assertIn("mae", output)

    def test_log_message_already_up_to_date(self) -> None:
        ws = _make_ws([])
        sheet_header = ["signal_id", "asset"]
        csv_columns = ["signal_id", "asset"]

        buf = io.StringIO()
        with patch("sys.stdout", buf):
            sts.expand_header(ws, csv_columns, sheet_header, "EVALUATIONS")

        self.assertIn("already up to date", buf.getvalue())


class _Gspread6Worksheet:
    """gspread 6 の Worksheet.update() と同じ引数の並び（値が先・範囲が後）を持つ偽のシート。

    本物の 6.x は、範囲を先に書く古い順を受け取ると、予告（DeprecationWarning）を出して入れ替える。
    この偽物は入れ替えずに断る（入れ替えをやめた将来の版を想定）。呼び方を古い順に戻すと、ここで落ちる。
    本物の gspread での確認は src/test_sheets_update_real_gspread.py（この試験の中では、上の偽の gspread が本物を隠す）。
    """

    def __init__(self) -> None:
        self.sent: list[dict] = []

    def update(self, values, range_name=None, raw=True, major_dimension=None, value_input_option=None,
               include_values_in_response=None, response_value_render_option=None,
               response_date_time_render_option=None):
        if isinstance(values, str) or not (range_name is None or isinstance(range_name, str)):
            raise TypeError("worksheet.update(): 範囲を先に書く古い順は受け付けない")
        self.sent.append({"range_name": range_name, "values": values,
                          "value_input_option": value_input_option or ("RAW" if raw else "USER_ENTERED")})


class TestExpandHeaderSendsTheSameCells(unittest.TestCase):
    """見出しを広げるときにシートへ送るもの（範囲・値・入力の扱い）は、呼び方を変える前と同じ。"""

    def test_the_range_the_values_and_the_input_option(self) -> None:
        ws = _Gspread6Worksheet()
        sheet_header = ["signal_id", "asset", "side"]
        csv_columns = ["signal_id", "asset", "side", "mfe", "mae", "r_multiple"]

        result = sts.expand_header(ws, csv_columns, sheet_header, "EVALUATIONS")

        expected = ["signal_id", "asset", "side", "mfe", "mae", "r_multiple"]
        self.assertEqual(result, expected)
        self.assertEqual(ws.sent, [{"range_name": "A1:F1", "values": [expected], "value_input_option": "RAW"}])

    def test_the_range_ends_at_the_last_column_also_past_z(self) -> None:
        # (シートにある列の数, CSV で増えた列の数, 範囲の右端)。右端は列の数だけで決まる。
        cases = [(3, 3, "F"), (25, 1, "Z"), (26, 1, "AA"), (25, 5, "AD"), (50, 2, "AZ"), (52, 1, "BA"), (700, 2, "ZZ"), (700, 3, "AAA")]
        for existing, added, last_column in cases:
            with self.subTest(existing=existing, added=added):
                ws = _Gspread6Worksheet()
                sheet_header = ["signal_id"] + [f"c{n}" for n in range(1, existing)]
                new_columns = [f"new{n}" for n in range(added)]

                with patch("sys.stdout", io.StringIO()):
                    result = sts.expand_header(ws, sheet_header + new_columns, sheet_header, "SIGNALS")

                self.assertEqual(result, sheet_header + new_columns)
                self.assertEqual(ws.sent, [{"range_name": f"A1:{last_column}1", "values": [sheet_header + new_columns],
                                            "value_input_option": "RAW"}])

    def test_the_new_columns_keep_the_names_written_in_the_csv(self) -> None:
        ws = _Gspread6Worksheet()
        sheet_header = ["Signal ID", "asset"]              # シートの見出しは書き換えない（足すだけ）
        csv_columns = ["signal_id", "asset", "R Multiple", "note-1"]

        with patch("sys.stdout", io.StringIO()):
            sts.expand_header(ws, csv_columns, sheet_header, "EVALUATIONS")

        self.assertEqual(ws.sent, [{"range_name": "A1:D1", "values": [["Signal ID", "asset", "R Multiple", "note-1"]],
                                    "value_input_option": "RAW"}])

    def test_nothing_is_sent_when_no_column_is_new(self) -> None:
        ws = _Gspread6Worksheet()

        with patch("sys.stdout", io.StringIO()):
            result = sts.expand_header(ws, ["signal_id", "asset"], ["signal_id", "asset", "side"], "SIGNALS")

        self.assertEqual(result, ["signal_id", "asset", "side"])
        self.assertEqual(ws.sent, [])

    def test_the_fake_sheet_refuses_the_old_order(self) -> None:
        """偽のシートが古い順を本当に断ること（断らない偽物では、上の試験が何も守らない）。"""
        ws = _Gspread6Worksheet()
        range_first = ("A1:C1", [["signal_id", "asset", "side"]])

        with self.assertRaises(TypeError):
            ws.update(*range_first, value_input_option="RAW")
        self.assertEqual(ws.sent, [])

    def test_the_whole_sync_writes_the_header_through_the_same_call(self) -> None:
        """同期の入口から通しても、見出しは同じ形で送られる（ensure_header → expand_header）。"""
        old_header = ["signal_id", "asset", "side"]
        ws = _make_ws([old_header, ["S001", "USDJPY", "LONG"]])
        strict = _Gspread6Worksheet()
        new_header = old_header + ["mfe", "mae"]

        def update(*args, **kwargs):
            strict.update(*args, **kwargs)                  # 古い順なら、ここで TypeError
            ws.get_all_values.return_value[0] = new_header

        ws.update.side_effect = update

        with patch("sys.stdout", io.StringIO()):
            result = sts.ensure_header(ws, new_header, "EVALUATIONS")

        self.assertEqual(result, new_header)
        self.assertEqual(strict.sent, [{"range_name": "A1:E1", "values": [new_header], "value_input_option": "RAW"}])


class TestEnsureHeader(unittest.TestCase):
    """Unit tests for ensure_header() covering the three cases."""

    def test_case1_empty_sheet_creates_header(self) -> None:
        ws = _make_ws([])
        header = ["signal_id", "asset"]

        result = sts.ensure_header(ws, header, "EVALUATIONS")

        ws.append_row.assert_called_once_with(header, value_input_option="RAW")
        self.assertEqual(result, header)

    def test_case2_invalid_header_inserts_at_row1(self) -> None:
        # Sheet has rows but no signal_id in header -> invalid.
        ws = _make_ws([["foo", "bar"], ["1", "2"]])
        header = ["signal_id", "asset"]

        result = sts.ensure_header(ws, header, "EVALUATIONS")

        ws.insert_row.assert_called_once_with(header, index=1, value_input_option="RAW")
        self.assertEqual(result, header)

    def test_case3_valid_header_with_missing_columns_expands(self) -> None:
        old_header = ["signal_id", "asset", "side"]
        ws = _make_ws([old_header, ["S001", "USDJPY", "LONG"]])
        csv_columns = ["signal_id", "asset", "side", "mfe", "mae"]

        result = sts.ensure_header(ws, csv_columns, "EVALUATIONS")

        # expand_header should have been called -> update() was invoked.
        ws.update.assert_called_once()
        self.assertEqual(result, ["signal_id", "asset", "side", "mfe", "mae"])

    def test_case3_valid_header_already_complete_no_update(self) -> None:
        old_header = ["signal_id", "asset", "side", "mfe", "mae"]
        ws = _make_ws([old_header])
        csv_columns = ["signal_id", "asset", "side", "mfe", "mae"]

        result = sts.ensure_header(ws, csv_columns, "EVALUATIONS")

        ws.update.assert_not_called()
        self.assertEqual(result, old_header)


class TestAppendCsv(unittest.TestCase):
    """Integration-style tests for append_csv() using a CSV file on disk."""

    def setUp(self) -> None:
        import tempfile

        self._tmp = tempfile.TemporaryDirectory()
        self._tmp_dir = Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _write_csv(self, filename: str, df: pd.DataFrame) -> Path:
        path = self._tmp_dir / filename
        df.to_csv(path, index=False)
        return path

    def _make_spreadsheet(self, ws: MagicMock) -> MagicMock:
        ss = MagicMock()
        ss.worksheet.return_value = ws
        return ss

    def test_new_columns_added_and_row_aligned(self) -> None:
        """
        Scenario:
        - Sheet has old header: signal_id, asset, side
        - CSV has new header:   signal_id, asset, side, mfe, mae, r_multiple
        - After sync: sheet header extended, row appended in sheet-header order.
        """
        old_header = ["signal_id", "asset", "side"]
        existing_data_row = ["S001", "USDJPY", "LONG"]
        ws = _make_ws([old_header, existing_data_row])

        # Simulate update() modifying get_all_values to return the new header.
        new_header = old_header + ["mfe", "mae", "r_multiple"]
        ws.update.side_effect = lambda *a, **kw: ws.get_all_values.return_value.__setitem__(
            0, new_header
        )

        ss = self._make_spreadsheet(ws)
        df = pd.DataFrame(
            [
                {
                    "signal_id": "S002",
                    "asset": "EURUSD",
                    "side": "SHORT",
                    "mfe": 1.5,
                    "mae": -0.3,
                    "r_multiple": 1.5,
                }
            ]
        )
        csv_path = self._write_csv("evaluations.csv", df)

        result = sts.append_csv(ss, csv_path, "EVALUATIONS")

        self.assertTrue(result)
        ws.append_rows.assert_called_once()
        appended = ws.append_rows.call_args[0][0]
        # Should have exactly one row.
        self.assertEqual(len(appended), 1)
        row = appended[0]
        # Row length should match the expanded header (6 columns).
        self.assertEqual(len(row), 6)
        # signal_id at position 0
        self.assertEqual(row[0], "S002")
        # mfe at position 3 (index of new header)
        self.assertEqual(row[3], "1.5")

    def test_duplicate_row_skipped_on_second_sync(self) -> None:
        """
        Scenario:
        - Sheet already has signal S001.
        - CSV contains S001 again.
        - append_rows should NOT be called (or called with empty list).
        """
        header = ["signal_id", "asset", "side", "mfe"]
        existing_row = ["S001", "USDJPY", "LONG", "1.2"]
        ws = _make_ws([header, existing_row])

        ss = self._make_spreadsheet(ws)
        df = pd.DataFrame(
            [{"signal_id": "S001", "asset": "USDJPY", "side": "LONG", "mfe": 1.2}]
        )
        csv_path = self._write_csv("evaluations.csv", df)

        sts.append_csv(ss, csv_path, "EVALUATIONS")

        # append_rows should not have been called because all rows are duplicates.
        ws.append_rows.assert_not_called()

    def test_new_column_log_output(self) -> None:
        old_header = ["signal_id", "asset"]
        ws = _make_ws([old_header])
        new_header = old_header + ["mfe"]
        ws.update.side_effect = lambda *a, **kw: ws.get_all_values.return_value.__setitem__(
            0, new_header
        )

        ss = self._make_spreadsheet(ws)
        df = pd.DataFrame([{"signal_id": "S001", "asset": "USDJPY", "mfe": 1.0}])
        csv_path = self._write_csv("evaluations.csv", df)

        buf = io.StringIO()
        with patch("sys.stdout", buf):
            sts.append_csv(ss, csv_path, "EVALUATIONS")

        output = buf.getvalue()
        self.assertIn("added 1 new columns", output)
        self.assertIn("mfe", output)

    def test_pending_reevaluation_key_does_not_use_signal_id_alone(self) -> None:
        candidates = sts.key_candidates_for("PENDING_REEVALUATIONS")

        self.assertNotIn(["signal_id"], candidates)
        self.assertEqual(candidates[0], ["reevaluation_run_id", "signal_id"])

    def test_pending_reevaluation_same_signal_new_run_appends(self) -> None:
        header = ["reevaluation_run_id", "signal_id", "evaluation_date", "outcome"]
        existing_row = ["run-1", "S001", "2026-06-02", "open_unresolved"]
        ws = _make_ws([header, existing_row])
        ss = self._make_spreadsheet(ws)
        df = pd.DataFrame(
            [
                {
                    "reevaluation_run_id": "run-2",
                    "signal_id": "S001",
                    "evaluation_date": "2026-06-03",
                    "outcome": "win_tp1",
                }
            ]
        )
        csv_path = self._write_csv("pending_reevaluations.csv", df)

        result = sts.append_csv_with_result(ss, csv_path, "PENDING_REEVALUATIONS")

        self.assertEqual(result["key_columns"], ["reevaluation_run_id", "signal_id"])
        self.assertEqual(result["appended_rows"], 1)
        self.assertEqual(result["skipped_duplicates"], 0)
        ws.append_rows.assert_called_once()

    def test_pending_reevaluation_same_run_signal_skips_duplicate(self) -> None:
        header = ["reevaluation_run_id", "signal_id", "evaluation_date", "outcome"]
        existing_row = ["run-1", "S001", "2026-06-02", "open_unresolved"]
        ws = _make_ws([header, existing_row])
        ss = self._make_spreadsheet(ws)
        df = pd.DataFrame(
            [
                {
                    "reevaluation_run_id": "run-1",
                    "signal_id": "S001",
                    "evaluation_date": "2026-06-02",
                    "outcome": "open_unresolved",
                }
            ]
        )
        csv_path = self._write_csv("pending_reevaluations.csv", df)

        result = sts.append_csv_with_result(ss, csv_path, "PENDING_REEVALUATIONS")

        self.assertEqual(result["appended_rows"], 0)
        self.assertEqual(result["skipped_duplicates"], 1)
        ws.append_rows.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
