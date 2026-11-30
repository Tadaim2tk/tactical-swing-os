"""次の大きな版で消える呼び方を、コードに戻さない（文字で探す。入っている pandas・Python の版に依らず同じ結果になる）。

2026-11-30、CI が入れている pandas（3.1.1）で全体を回すと、採点・取込・売買頻度の経路に「将来の版で消える」警告が出ていた。
手元の既定の pandas（2.0.3）でも、少し古い 3.0.3 でも警告は出ないので、手元の試験では気付けない。
requirements.txt は pandas の上限を 4 の手前に置いたが、上限を外す日にこれらが残っていると、その日に毎晩の採点が落ちる。
経緯は docs/operations_runbook.md §1k。
"""
from __future__ import annotations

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
