"""本物の gspread を通して確かめる: 見出しを広げる書き込みと、EVALUATIONS を作り直す書き込み。

2026-12-08、この2か所の `worksheet.update()` を名前付きの引数に変えた（gspread 6 で位置引数の順が「値・範囲」に変わり、
範囲を先に書く古い順は、予告（DeprecationWarning）つきで入れ替えられていた）。ここでは、入っている gspread で

- 2か所とも、引数の順の予告が出ないこと
- Google へ送る要求（どのシートのどの範囲に・どの値を・どの入力の扱いで）が、決めたとおりであること
- 古い順をこの gspread が予告つきで受け取るあいだは、古い順が送っていた要求と同じであること

を見る。Google には何も送らない（送る直前の `HTTPClient.request` を、記録するだけのものに差し替える）。

**なぜ別のプロセスで動かすか。** 全体の試験では、src/test_sync_header_expand.py が偽の `gspread`（`rowcol_to_a1` だけの入れ物）を
`sys.modules` に置く。試験を集める段階で置かれるので、gspread が入っている環境（CI）でも、同じプロセスの `import gspread` は
偽物を返す（2026-12-08 に確かめた）。本物の受け取り方は、新しく起動した Python でしか見られない。

**飛ばすとき。** gspread が入っていない環境と、記録用の接続を組めない版（gspread の内側が変わったとき）では、落とさずに飛ばす。
引数の順の予告のほかの予告でも落とさない（PR の試験は予告で赤にしない。docs/operations_runbook.md §1k）。
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import subprocess
import sys
import warnings
from pathlib import Path
from urllib.parse import unquote

SHEET_HEADER = ["signal_id", "asset", "side"] + [f"m{n:02d}" for n in range(4, 26)]          # 25 列（Y 列まで）
NEW_COLUMNS = ["atr10", "contract", "roll_note", "source", "fetched_at"]                       # 足すと 30 列（AD 列まで）
EXPANDED = SHEET_HEADER + NEW_COLUMNS

LEGIT = ["signal_id", "asset", "side", "r_multiple"]
TAB_HEADER = ["signal_id", "junk_1", "asset", "Signal ID", "side", "", "r_multiple", "junk_2"]
TAB_DATA = [["S1", "x", "USDJPY", "dup", "LONG", "", "1.2", "y"], ["S2", "x", "GOLD"], ["", "junk only", "", "", "", "", "", "z"],
            ["S3", "", "BTC", "", "SHORT", "", "", "it's ok"]]
REBUILT = [["signal_id", "asset", "side", "r_multiple"], ["S1", "USDJPY", "LONG", "1.2"], ["S2", "GOLD", "", ""], ["S3", "BTC", "SHORT", ""]]

ORDER_WARNING = "order of arguments in worksheet.update"


def _child() -> None:
    """新しく起動した Python の中で、本物の gspread に書き込みを通し、送ろうとした要求と予告を JSON で1行出す。"""
    try:
        from gspread.http_client import HTTPClient
        from gspread.worksheet import Worksheet
        import gspread
    except ImportError as exc:
        print(json.dumps({"status": "no-gspread", "detail": str(exc)}))
        return

    class Reply:
        def json(self):
            return {}

    class Recorder(HTTPClient):
        """Google へ送る要求を記録するだけの接続。認証も通信もしない。"""

        def __init__(self):
            self.sent = []

        def request(self, method, endpoint, params=None, **rest):
            self.sent.append({"method": method, "endpoint": unquote(endpoint), "params": dict(params or {}), "body": rest.get("json")})
            return Reply()

    def tab(client, title):
        properties = {"sheetId": 7, "title": title, "index": 0, "gridProperties": {"rowCount": 100, "columnCount": 50}}
        return Worksheet(None, properties, "SHEET", client)

    try:
        probe = Recorder()
        tab(probe, "PROBE").update([["x"]], "A1")           # gspread 6 の説明どおりの順（値が先）
        if [one["method"] for one in probe.sent] != ["put"]:
            raise RuntimeError(f"the probe write was recorded as {probe.sent!r}")
    except Exception as exc:  # noqa: BLE001 - 記録用の接続を組めない版では、試験を飛ばす
        print(json.dumps({"status": "harness", "detail": f"{type(exc).__name__}: {exc}", "gspread": gspread.__version__}))
        return

    def observe(call):
        client = Recorder()
        printed = io.StringIO()
        error = None
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            with contextlib.redirect_stdout(printed):
                try:
                    call(client)
                except Exception as exc:  # noqa: BLE001 - 何で落ちたかを親の試験に渡す
                    error = f"{type(exc).__name__}: {exc}"
        return {"sent": client.sent, "error": error, "printed": printed.getvalue(),
                "warnings": [{"category": w.category.__name__, "message": str(w.message), "file": Path(str(w.filename)).name,
                              "line": w.lineno} for w in caught]}

    import repair_evaluations_tab as repair
    import sync_to_sheets

    def expand(client):
        sync_to_sheets.expand_header(tab(client, "EVALUATIONS"), EXPANDED, SHEET_HEADER, "EVALUATIONS")

    def rebuild(client):
        class OldTab:
            def get_all_values(self):
                return [list(TAB_HEADER)] + [list(row) for row in TAB_DATA]

            def duplicate(self, new_sheet_name=None):
                return None

        class Book:
            def worksheet(self, title):
                return OldTab()

            def del_worksheet(self, worksheet):
                return None

            def add_worksheet(self, title, rows, cols):
                return tab(client, title)                    # 作り直した先は、本物の Worksheet

        sync_to_sheets.get_client = lambda: object()
        sync_to_sheets.open_spreadsheet = lambda _client: Book()
        repair.legit_columns = lambda: list(LEGIT)
        os.environ["REPAIR_APPLY"] = "true"
        repair.main()

    def range_first(client):
        old_order = ("A1:AD1", [EXPANDED])                   # 2026-12-08 までの呼び方: 範囲が先・値が後
        tab(client, "EVALUATIONS").update(*old_order, value_input_option="RAW")

    print(json.dumps({"status": "ok", "gspread": gspread.__version__, "expand": observe(expand), "rebuild": observe(rebuild),
                      "range_first": observe(range_first)}, default=str))


if __name__ == "__main__":
    _child()
    raise SystemExit(0)


import pytest  # noqa: E402


@pytest.fixture(scope="module")
def real(tmp_path_factory):
    """別のプロセスで本物の gspread を通した結果。作業用の場所で動かす（修復は results/ に報告を書く）。"""
    work = tmp_path_factory.mktemp("real_gspread")
    done = subprocess.run([sys.executable, str(Path(__file__).resolve())], cwd=str(work), stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, universal_newlines=True, timeout=300)
    assert done.returncode == 0, done.stderr[-3000:]
    report = json.loads(done.stdout.strip().splitlines()[-1])
    if report["status"] == "no-gspread":
        pytest.skip(f"gspread が入っていない環境: {report['detail']}")
    if report["status"] == "harness":
        pytest.skip(f"gspread {report['gspread']} では記録用の接続を組めない: {report['detail']}")
    return report


def _order_warnings(observed):
    return [w for w in observed["warnings"] if ORDER_WARNING in w["message"]]


def _the_one_write(observed):
    assert observed["error"] is None, observed["error"]
    assert len(observed["sent"]) == 1, observed["sent"]
    return observed["sent"][0]


def test_expanding_the_header_sends_one_write_with_no_order_warning(real):
    write = _the_one_write(real["expand"])

    assert write["method"] == "put"
    assert write["endpoint"].endswith("/values/'EVALUATIONS'!A1:AD1"), write["endpoint"]
    assert write["params"]["valueInputOption"] == "RAW"
    assert write["body"]["values"] == [EXPANDED]
    assert _order_warnings(real["expand"]) == []
    assert "added 5 new columns" in real["expand"]["printed"]


def test_rebuilding_the_tab_sends_one_write_with_no_order_warning(real):
    write = _the_one_write(real["rebuild"])

    assert write["method"] == "put"
    assert write["endpoint"].endswith("/values/'EVALUATIONS'!A1"), write["endpoint"]
    assert write["params"]["valueInputOption"] == "RAW"
    assert write["body"]["values"] == REBUILT
    assert _order_warnings(real["rebuild"]) == []
    assert "ok: EVALUATIONS rebuilt: 3 rows x 4 cols (was 4 x 8)" in real["rebuild"]["printed"]


def test_while_the_old_order_is_still_accepted_it_sent_the_same_request(real):
    """古い順（範囲が先）を、この gspread が予告つきで入れ替えているあいだは、送る要求が今の呼び方と同じ。

    予告が見えることも、ここで確かめている（見えない仕掛けでは、上の「予告が出ない」が何も言っていない）。
    """
    old = real["range_first"]
    if not _order_warnings(old):
        pytest.skip(f"gspread {real['gspread']} は、範囲を先に書く古い順を予告つきで受け取らない（比べる相手が無い）")

    assert [(w["category"], w["file"]) for w in _order_warnings(old)] == [("DeprecationWarning", Path(__file__).name)]
    assert old["error"] is None
    assert old["sent"] == real["expand"]["sent"]
