"""次の大きな版で消える呼び方を、コードに戻さない（文字で探す。入っている pandas・Python の版に依らず同じ結果になる）。

2026-11-30、CI が入れている pandas（3.1.1）で全体を回すと、採点・取込・売買頻度の経路に「将来の版で消える」警告が出ていた。
手元の既定の pandas（2.0.3）でも、少し古い 3.0.3 でも警告は出ないので、手元の試験では気付けない。
requirements.txt は pandas の上限を 4 の手前に置いたが、上限を外す日にこれらが残っていると、その日に毎晩の採点が落ちる。
経緯は docs/operations_runbook.md §1k。

2026-12-08 に、gspread の `worksheet.update()` を足した（下の「範囲を先に書く update」）。こちらは pandas ではなく gspread 6 の予告で、
引数の並びを見るので、文字ではなく構文の木で探す。
"""
from __future__ import annotations

import ast
import re
import tokenize
import warnings
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SOURCES = sorted(p for d in ("src", "tools") for p in (ROOT / d).rglob("*.py") if p.name != Path(__file__).name)

# (探す形, 代わりに書くもの)。pandas 3.1.1 で、日付まわりの呼び方を1つずつ試して、警告が出たものを並べた（2026-11-30）。
REMOVED = [
    (re.compile(r"\.dayofweek\b"), ".day_of_week（Series.dt / DatetimeIndex / Timestamp のどれでも同じ値）"),
    (re.compile(r"\.weekday\b(?!\s*\()"), ".day_of_week（丸括弧の付く .weekday() は Python の日付の関数で、消えない）"),
    (re.compile(r"\.dayofyear\b"), ".day_of_year"),
    (re.compile(r"\.daysinmonth\b"), ".days_in_month"),
    (re.compile(r"\bTimestamp\.utcnow\("), 'pd.Timestamp.now("UTC")'),
    (re.compile(r"\bTimestamp\.utcfromtimestamp\("), 'pd.Timestamp.fromtimestamp(ts, tz="UTC")'),
    (re.compile(r"\bdatetime\.utcnow\("), "datetime.now(timezone.utc)（Python 3.12 から廃止予定）"),
    (re.compile(r"\bdatetime\.utcfromtimestamp\("), "datetime.fromtimestamp(ts, timezone.utc)（Python 3.12 から廃止予定）"),
    (re.compile(r"\bfloat_precision\s*="), "引数を付けない（pandas 3.1 から既定が正確。桁を落とせない読み込みは tools/retro_build_market.py の read_prices_exact）"),
]


SKIPPED_TOKENS = {tokenize.COMMENT, tokenize.STRING, tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT,
                  tokenize.ENCODING, tokenize.ENDMARKER}


def _code_lines(path: Path):
    """(行番号, その行のコードだけ) を返す。コメントと文字列（docstring を含む）は空白にする。

    説明の文章に古い呼び方の名前が出てくるのは構わない（経緯を書けなくなる）。動くコードにあるものだけを数える。
    字句の間の空白は元のまま残す（詰めると `return datetime.utcnow()` の語の境目が消えて見逃す）。
    """
    code = {}
    with tokenize.open(path) as handle:
        for tok in tokenize.generate_tokens(handle.readline):
            if tok.type in SKIPPED_TOKENS or tok.start[0] != tok.end[0]:
                continue
            line = code.get(tok.start[0], "")
            code[tok.start[0]] = line.ljust(tok.start[1]) + tok.string
    for lineno in sorted(code):
        yield lineno, code[lineno]


def _hits(paths):
    out = []
    for path in paths:
        source = path.read_text(encoding="utf-8").splitlines()
        for lineno, code in _code_lines(path):
            for pattern, instead in REMOVED:
                if pattern.search(code):
                    out.append((path, lineno, source[lineno - 1].strip(), instead))
    return out


def test_sources_were_found():
    assert len(SOURCES) > 100          # 探す場所を間違えて「0 件で合格」にならないように


def test_no_call_that_the_next_major_version_removes():
    hits = [f"{path.relative_to(ROOT)}:{lineno}: {line[:90]}  →  {instead}" for path, lineno, line, instead in _hits(SOURCES)]
    assert not hits, "次の大きな版で消える呼び方:\n" + "\n".join(hits)


def test_only_running_code_is_checked_not_comments_or_strings(tmp_path):
    sample = tmp_path / "sample.py"
    sample.write_text(
        '"""経緯: 以前は df["date"].dt.dayofweek と pd.Timestamp.utcnow() を使っていた。"""\n'
        "import pandas as pd\n"
        "from datetime import datetime\n"
        "\n"
        "# 以前の書き方: x.dt.weekday < 5\n"
        'NOTE = "read_csv(path, float_precision=\'round_trip\') は使わない"\n'
        "\n"
        "def f(df):\n"
        '    weekend = df["date"].dt.dayofweek >= 5      # ここは動くコード\n'
        "    return datetime.utcnow(), weekend\n",
        encoding="utf-8")
    found = [(lineno, instead.split("（")[0]) for _, lineno, _, instead in _hits([sample])]
    assert found == [(9, ".day_of_week"), (10, "datetime.now(timezone.utc)")]


@pytest.mark.parametrize("sample", [
    'df["date"].dt.dayofweek >= 5', "all_days[all_days.dayofweek < 5]", 'df["date"].dt.weekday < 5', "idx.weekday", "ts.dayofweek",
    "s.dt.dayofyear", "ts.daysinmonth", "pd.Timestamp.utcnow().strftime(fmt)", "pd.Timestamp.utcfromtimestamp(0)",
    "return datetime.utcnow()", "datetime.utcfromtimestamp(0)", 'pd.read_csv(p, float_precision="round_trip")',
])
def test_the_patterns_catch_the_forms_that_will_be_removed(sample):
    assert sum(bool(pattern.search(sample)) for pattern, _ in REMOVED) == 1


@pytest.mark.parametrize("sample", [
    'df["date"].dt.day_of_week >= 5', "ts.weekday() < 5", "date.today().weekday ()", "s.dt.day_of_year", "ts.days_in_month",
    'pd.Timestamp.now("UTC")', "datetime.now(timezone.utc)", "_current_utc_date()", "weekday = 3", "is_weekday(d)",
])
def test_the_patterns_leave_the_current_forms_alone(sample):
    assert not any(pattern.search(sample) for pattern, _ in REMOVED)


def test_every_source_compiles_without_a_warning():
    """文字列の中の無効なエスケープ（例: 生文字列でない "\\d"）は、Python 3.12 から構文の警告になり、将来は誤りになる。"""
    bad = []
    for path in SOURCES + [Path(__file__)]:
        with warnings.catch_warnings():
            warnings.simplefilter("error")
            try:
                compile(path.read_text(encoding="utf-8"), str(path), "exec")
            except (SyntaxError, Warning) as exc:        # 警告を誤りに変えているので、Warning もここに来る
                bad.append(f"{path.relative_to(ROOT)}: {exc}")
    assert not bad, "\n".join(bad)


# ---- 範囲を先に書く update（gspread） ----
# gspread 6 で `worksheet.update()` の位置引数の順が「値・範囲」に変わった。範囲を先に書く古い順（`ws.update("A1", 値)`）は、
# 6.x では予告（DeprecationWarning）を出して入れ替えられる。入れ替えをやめた版が出ると、範囲の場所に値の表が入った要求になる。
# 2026-12-08 に2か所（見出しを広げる書き込み・EVALUATIONS の作り直し）を名前付きの引数に直した。
# 探す形: `.update(` の最初の位置引数が文字列（f 文字列を含む）で、その後ろにも位置引数がある呼び出し。
# 辞書の `.update()` は位置引数が1つまでなので当たらない。範囲を変数で渡す形（`ws.update(rng, 値)`）は、この探し方では見つからない。

def _is_text(node) -> bool:
    return isinstance(node, ast.JoinedStr) or (isinstance(node, ast.Constant) and isinstance(node.value, str))


def _range_first_updates(path: Path):
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    return sorted(node.lineno for node in ast.walk(tree)
                  if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "update"
                  and len(node.args) >= 2 and _is_text(node.args[0]))


def test_no_update_call_writes_the_range_first():
    hits = [f"{path.relative_to(ROOT)}:{lineno}" for path in SOURCES for lineno in _range_first_updates(path)]
    assert not hits, ("範囲を先に書く worksheet.update(): 名前で渡す（values=…, range_name=…）\n" + "\n".join(hits))


@pytest.mark.parametrize("sample", [
    'ws.update("A1", [header] + rows, value_input_option="RAW")',
    'worksheet.update(f"A1:{end_col}1", [updated_header], value_input_option="RAW")',
    "self.sheet.update('A1:B2', values)",
    'book.worksheet("EVALUATIONS").update("A1", rows)',
])
def test_the_range_first_form_is_found(tmp_path, sample):
    source = tmp_path / "sample.py"
    source.write_text("def f(ws, worksheet, book, header, rows, values, updated_header, end_col):\n    " + sample + "\n", encoding="utf-8")
    assert _range_first_updates(source) == [2]


@pytest.mark.parametrize("sample", [
    'ws.update(values=[header] + rows, range_name="A1", value_input_option="RAW")',
    'ws.update([header] + rows, "A1")',                              # gspread 6 の順（値が先）
    'result.update({"status": "failed", "error": "x"})',            # 辞書
    'counts.update("abc")',                                          # 位置引数が1つだけ
    'digest.update(b"A1", extra)',                                   # 文字列ではない
    'ws.update(*range_first, value_input_option="RAW")',             # 試験が、古い順をわざと作るときの書き方
    'ws.update_title("A1", 2)',                                      # 別の名前
])
def test_other_update_calls_are_left_alone(tmp_path, sample):
    source = tmp_path / "sample.py"
    source.write_text("def f(ws, result, counts, digest, header, rows, extra, range_first):\n    " + sample + "\n", encoding="utf-8")
    assert _range_first_updates(source) == []
