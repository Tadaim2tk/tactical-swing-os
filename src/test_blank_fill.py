"""数値の列に空欄がある表を、警告なしで、これまでと同じ文字にする（blank_fill.fill_blank と、それを使う2か所）。

2026-12-01、夜の定期実行のログに Pandas4Warning（pandas 4 で例外になる、という予告）が残っていた。
日次レポートの表（build_report.py）と Sheets へ送る行（sync_to_sheets.py）の `fillna("")` が、空欄のある数値の列に当たっていた。
試験の警告は 0 のままだった。試験が「空欄のある数値の列」を1度も通していなかったからで、ここで通す。

- ここの試験は、直した形の警告（数値の列への `fillna("")`）が出たら失敗する。入っている pandas の版に依らない。
  ほかの警告では落とさない: pandas の小さな版が別の予告を足しただけで、PR の試験が赤になるのを避けるため（手順書 §1k）。
  別の予告は、週次の見張り（validation suite の pandas4-warnings ジョブ）が、この試験も含めて誤りとして回して拾う。
- 「直す前の書き方」と毎回突き合わせる（期待値として置いた文字も、直す前の書き方で同じになることを見る）。
  2026-12-01 の時点で、pandas 2.0.3・3.0.3・3.1.2 のどれでも同じ文字だった。
  pandas 4 でその書き方が例外になったら、その突き合わせだけ飛ばす。

経緯は docs/operations_runbook.md §1k。
"""
from __future__ import annotations

import io
import warnings

import pandas as pd
import pytest

import build_report
import sync_to_sheets
from blank_fill import fill_blank

# 直した形の警告が出たら失敗にする（警告の文の先頭に当てる正規表現。警告の型の名前は使わない: 古い pandas には無い）
pytestmark = pytest.mark.filterwarnings("error:.*is not supported as a fill value")

PANDAS_VERSION = tuple(int(part) for part in pd.__version__.split(".")[:2])
warns_on_this_pandas = pytest.mark.skipif(
    not ((3, 1) <= PANDAS_VERSION < (4, 0)),
    reason="この予告の警告を出すのは pandas 3.1〜3.x だけ（それより前は黙って通し、4 は例外にする）")

# 日次の results/signals.csv と同じ形: 文字・整数・空欄のある数値・全部が空欄の数値・真偽・空欄のある文字
SIGNALS_CSV = """signal_id,date,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,tq_score,expected_r,bars_checked,hit_level,missed_opportunity,note
s1,2026-12-01,BTC,LONG,B,pullback,90500.5,91000.0,89000.0,93000.0,,62,1.4,5.0,,False,
s2,2026-12-01,GOLD,NONE,NO_TRADE,none,,,,,,35,,,,True,見送り
s3,2026-12-01,WTI,SHORT,B,breakout,58.11,58.4,59.2,56.9,55.0,58,1.25,3.0,,False,a|b
"""


def signals_frame() -> pd.DataFrame:
    return pd.read_csv(io.StringIO(SIGNALS_CSV))


def the_old_form(df: pd.DataFrame) -> pd.DataFrame:
    """直す前の書き方。pandas 3.1 からは警告を出すので、ここでだけ無視する。例外になる版では比べる相手が無い。"""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        try:
            return df.fillna("")
        except TypeError:
            pytest.skip("この pandas では、直す前の書き方（数値の列に fillna(\"\")）が例外になる")


def cells(df: pd.DataFrame):
    """列の名前・型と、1つ1つの値（値の型の名前つき）。object の列の中身が数か文字かまで比べるため。"""
    return (
        [repr(c) for c in df.columns],
        [str(t) for t in df.dtypes],
        [repr(i) for i in df.index],
        [[(type(v).__name__, repr(v)) for v in df.iloc[:, pos].tolist()] for pos in range(df.shape[1])],
    )


def frames():
    nan = float("nan")
    duplicated = pd.DataFrame([[1.0, nan, "x"], [nan, 2.0, None]])
    duplicated.columns = ["a", "a", "b"]
    return {
        "signals csv": signals_frame(),
        "float with blanks": pd.DataFrame({"a": [1.5, nan, 2.0]}),
        "float without blanks": pd.DataFrame({"a": [1.5, 3.25, 2.0]}),
        "float, all blank": pd.DataFrame({"a": [nan, nan]}),
        "float32 with a blank": pd.DataFrame({"a": pd.Series([1.5, nan], dtype="float32")}),
        "two floats, one with blanks": pd.DataFrame({"a": [1.0, nan, 3.0], "b": [0.1, 0.2, 0.3]}),
        "only numbers, with a blank": pd.DataFrame({"i": [1, 2], "f": [0.5, nan]}),
        "only numbers, no blank": pd.DataFrame({"i": [1, 2], "f": [0.5, 1.5]}),
        "text with blanks": pd.DataFrame({"a": ["x", None, "z"]}),
        "true/false with a blank": pd.DataFrame({"a": pd.Series([True, nan, False], dtype=object)}),
        "int and bool": pd.DataFrame({"i": [1, 2, 3], "ok": [True, False, True]}),
        "large and small numbers": pd.DataFrame({"a": [1e16, 1e-5, 0.1 + 0.2, -0.0, nan, 100.0, float("inf")]}),
        "same column name twice": duplicated,
        "labelled rows": pd.DataFrame({"a": [1.0, nan]}, index=["r1", "r2"]),
        "no rows": pd.DataFrame({"a": pd.Series([], dtype="float64"), "b": pd.Series([], dtype=object)}),
        "no columns": pd.DataFrame(),
    }


# ---------------------------------------------------------------------------------------------- fill_blank

@pytest.mark.parametrize("name", sorted(frames()))
def test_same_table_as_the_old_form(name):
    df = frames()[name]
    before = cells(df)
    assert cells(fill_blank(df)) == cells(the_old_form(df))
    assert cells(df) == before                      # 渡された表は書き換えない


def test_blank_numbers_become_empty_text_and_the_other_columns_keep_their_type():
    out = fill_blank(signals_frame())
    assert out["entry_low"].tolist() == [90500.5, "", 58.11]            # 数は数のまま（文字にはしない）、空欄だけ ""
    assert out["tp2"].tolist() == ["", "", 55.0]
    assert out["hit_level"].tolist() == ["", "", ""]                    # 全部が空欄の列
    assert out["bars_checked"].tolist() == [5.0, "", 3.0]
    assert [type(v).__name__ for v in out["entry_low"].tolist()] == ["float", "str", "float"]
    assert out["note"].tolist() == ["", "見送り", "a|b"]
    assert out["tq_score"].dtype == "int64" and out["tq_score"].tolist() == [62, 35, 58]       # 欠損の無い列は型もそのまま
    assert out["missed_opportunity"].dtype == bool
    assert not out.isna().any().any()


def test_a_float_column_without_blanks_is_left_as_float():
    out = fill_blank(pd.DataFrame({"a": [1.5, 2.0], "b": [1.0, float("nan")]}))
    assert out["a"].dtype == "float64"
    assert out["b"].dtype == object


@warns_on_this_pandas
def test_the_signals_csv_here_is_the_shape_that_warned():
    """この試験の入力が、本番で警告を出していた形（空欄のある float64 の列）を実際に通っていること。"""
    with pytest.warns(pd.errors.Pandas4Warning, match="not supported as a fill value for float64"):
        signals_frame().fillna("")


# ---------------------------------------------------------------------------------------------- build_report

SIGNAL_COLUMNS = ["date", "asset", "side", "rank", "type", "entry_low", "entry_high", "sl", "tp1", "tp2", "tq_score", "expected_r"]

EXPECTED_SIGNAL_TABLE = """\
| date | asset | side | rank | type | entry_low | entry_high | sl | tp1 | tp2 | tq_score | expected_r |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-01 | BTC | LONG | B | pullback | 90500.5 | 91000.0 | 89000.0 | 93000.0 |  | 62 | 1.4 |
| 2026-12-01 | GOLD | NONE | NO_TRADE | none |  |  |  |  |  | 35 |  |
| 2026-12-01 | WTI | SHORT | B | breakout | 58.11 | 58.4 | 59.2 | 56.9 | 55.0 | 58 | 1.25 |"""


def use_the_old_form(monkeypatch, module):
    """module が使う fill_blank を、直す前の書き方に差し戻す（直す前の出力を作るため）。"""
    monkeypatch.setattr(module, "fill_blank", the_old_form)


def test_report_table_text_for_blank_numeric_cells(monkeypatch):
    assert build_report.markdown_table(signals_frame(), SIGNAL_COLUMNS) == EXPECTED_SIGNAL_TABLE
    use_the_old_form(monkeypatch, build_report)                       # 直す前の書き方でも、この文字になる
    assert build_report.markdown_table(signals_frame(), SIGNAL_COLUMNS) == EXPECTED_SIGNAL_TABLE


def test_report_table_escapes_and_blank_text_are_unchanged():
    table = build_report.markdown_table(signals_frame(), ["asset", "hit_level", "bars_checked", "missed_opportunity", "note"])
    assert table.splitlines()[2:] == [
        "| BTC |  | 5.0 | False |  |",
        "| GOLD |  |  | True | 見送り |",
        "| WTI |  | 3.0 | False | a\\|b |",
    ]


@pytest.mark.parametrize("name", sorted(frames()))
def test_report_table_matches_the_old_form(name, monkeypatch):
    df = frames()[name]
    new = build_report.markdown_table(df)
    use_the_old_form(monkeypatch, build_report)
    assert new == build_report.markdown_table(df)


def write_results(tmp_path):
    results = tmp_path / "results"
    results.mkdir()
    (results / "signals.csv").write_text(SIGNALS_CSV, encoding="utf-8")
    (results / "market_snapshot.csv").write_text(
        "asset,ticker,status,date,close,rows,message\n"
        "BTC,BTC-USD,ok,2026-12-01,91234.5,234,\n"
        "VIX,^VIX,error,,,0,no data\n", encoding="utf-8")
    (results / "evaluations.csv").write_text(
        "signal_id,asset,side,status,outcome,error_type,r_multiple,mfe_r,mae_r,missed_opportunity,bars_checked\n"
        "s1,BTC,LONG,closed,win_tp1,,1.0,1.6,-0.4,False,5\n"
        "s2,GOLD,NONE,open,,,,,,False,0\n", encoding="utf-8")


def daily_report(tmp_path) -> str:
    assert build_report.main() == 0
    reports = sorted((tmp_path / "reports").glob("*.md"))
    assert len(reports) == 1
    return reports[0].read_text(encoding="utf-8")


def test_daily_report_is_written_without_a_warning_and_matches_the_old_form(tmp_path, monkeypatch):
    write_results(tmp_path)
    monkeypatch.chdir(tmp_path)
    new = daily_report(tmp_path)
    assert "| BTC | BTC-USD | ok | 2026-12-01 | 91234.5 | 234 |  |" in new           # 市場データ取得状況
    assert "| VIX | ^VIX | error |  |  | 0 | no data |" in new
    assert "| 2026-12-01 | BTC | LONG | B | pullback | 90500.5 | 91000.0 | 89000.0 | 93000.0 |  | 62 | 1.4 |" in new      # B級監視候補
    assert "| 2026-12-01 | GOLD | NONE | NO_TRADE |" in new                         # No Trade
    assert "| s1 | BTC | LONG | closed | win_tp1 |  | 1.0 | 1.6 | -0.4 | False | 5 |" in new       # 評価明細
    assert "| s2 | GOLD | NONE | open |  |  |  |  |  | False | 0 |" in new
    use_the_old_form(monkeypatch, build_report)
    assert new == daily_report(tmp_path)


# ---------------------------------------------------------------------------------------------- sync_to_sheets

class FakeWorksheet:
    """gspread のシートの代わり。送られた行をそのまま持つ。"""

    def __init__(self, values=None):
        self.values = [list(row) for row in (values or [])]
        self.sent = []
        self.row_count = 1000
        self.col_count = 50

    def get_all_values(self):
        return [list(row) for row in self.values]

    def append_row(self, row, value_input_option=None):
        self.values.append(list(row))

    def append_rows(self, rows, value_input_option=None):
        self.sent.extend(list(row) for row in rows)
        self.values.extend(list(row) for row in rows)

    def resize(self, rows=None, cols=None):
        self.row_count, self.col_count = rows, cols


EXPECTED_SHEET_ROWS = [
    ["s1", "2026-12-01", "BTC", "LONG", "B", "pullback", "90500.5", "91000.0", "89000.0", "93000.0", "", "62", "1.4", "5.0", "", "False", ""],
    ["s2", "2026-12-01", "GOLD", "NONE", "NO_TRADE", "none", "", "", "", "", "", "35", "", "", "", "True", "見送り"],
    ["s3", "2026-12-01", "WTI", "SHORT", "B", "breakout", "58.11", "58.4", "59.2", "56.9", "55.0", "58", "1.25", "3.0", "", "False", "a|b"],
]


def sync_signals(tmp_path, monkeypatch, sheet: FakeWorksheet) -> dict:
    path = tmp_path / "signals.csv"
    path.write_text(SIGNALS_CSV, encoding="utf-8")
    monkeypatch.setattr(sync_to_sheets, "get_or_create_worksheet", lambda spreadsheet, title: sheet)
    return sync_to_sheets.append_csv_with_result(object(), path, "SIGNALS")


def test_rows_sent_to_sheets_for_blank_numeric_cells(tmp_path, monkeypatch):
    sheet = FakeWorksheet()
    result = sync_signals(tmp_path, monkeypatch, sheet)
    assert result["status"] == "success" and result["appended_rows"] == 3 and result["key_columns"] == ["signal_id"]
    assert sheet.values[0] == SIGNALS_CSV.splitlines()[0].split(",")              # 見出し
    assert sheet.sent == EXPECTED_SHEET_ROWS                                     # 全部が文字。空欄は ""、整数は "62"、小数は "5.0"


def test_rows_sent_to_sheets_match_the_old_form(tmp_path, monkeypatch):
    new_sheet, old_sheet = FakeWorksheet(), FakeWorksheet()
    new = sync_signals(tmp_path, monkeypatch, new_sheet)
    use_the_old_form(monkeypatch, sync_to_sheets)
    old = sync_signals(tmp_path, monkeypatch, old_sheet)
    assert new == old
    assert new_sheet.values == old_sheet.values
    assert new_sheet.sent == old_sheet.sent == EXPECTED_SHEET_ROWS


def test_a_second_sync_of_the_same_csv_skips_every_row(tmp_path, monkeypatch):
    """重複の判定は、送った文字とシートにある文字を比べる。文字が1つでも変わると、同じ行がもう一度足される。"""
    sheet = FakeWorksheet()
    sync_signals(tmp_path, monkeypatch, sheet)
    again = sync_signals(tmp_path, monkeypatch, sheet)
    assert again["skipped_duplicates"] == 3 and again["appended_rows"] == 0
    assert len(sheet.values) == 1 + 3


def test_read_csv_returns_the_same_table_as_the_old_form(tmp_path):
    path = tmp_path / "signals.csv"
    path.write_text(SIGNALS_CSV, encoding="utf-8")
    assert cells(sync_to_sheets.read_csv(path)) == cells(the_old_form(pd.read_csv(path)))
