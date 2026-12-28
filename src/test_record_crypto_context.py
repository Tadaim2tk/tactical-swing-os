"""tools/record_crypto_context.py — 週次 crypto の機械行（CRYPTO_CTX / CRYPTO_PRED）の記録。

固定する原則:
1. 閉じた語彙の外の語は、行ごと弾く。別の語に書き換えて入れない
2. 確かめられなかった欄は UNKNOWN と書ける（driver / etf_flow_dir / cme_basis / regulation_event）。
   2026-11-23 の週から 4 週ぶんの CTX が regulation_event=UNKNOWN で弾かれ、台帳に入っていなかった
3. 弾いた行は data/crypto_weekly_rejected.csv に残る（台帳本体には書かない）。同じ行は 1 回だけ
4. 公開の記録に原文を残すのは、機械行の文字だけでできた行。それ以外は、弾いた事実だけを残す
5. 弾いた行で止まる（1 回の呼び出しに複数行を渡したとき、後ろの行は処理しない）のは今までどおり
"""
from __future__ import annotations

import csv
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "record_crypto_context.py"
CTX_COLUMNS = ("week_start", "driver", "etf_flow_dir", "cme_basis", "regulation_event", "confidence", "prev_result")

# ChatGPT の週次の会話にある原文の行（2026-12-28 に確かめた）。4 行とも regulation_event=UNKNOWN で弾かれていた
REJECTED_IN_PRODUCTION = [
    "CRYPTO_CTX,2026-11-23,IDIOSYNCRATIC,OUTFLOW,UNKNOWN,UNKNOWN,MEDIUM,NONE",
    "CRYPTO_CTX,2026-12-07,MIXED,INFLOW,UNKNOWN,UNKNOWN,MEDIUM,DATA_PENDING",
    "CRYPTO_CTX,2026-12-14,MIXED,OUTFLOW,UNKNOWN,UNKNOWN,MEDIUM,DATA_PENDING",
    "CRYPTO_CTX,2026-12-21,IDIOSYNCRATIC,UNKNOWN,UNKNOWN,UNKNOWN,LOW,MISS",
]
GOOD_CTX = "CRYPTO_CTX,2026-12-21,MIXED,OUTFLOW,CONTANGO,NONE,MEDIUM,HIT"
GOOD_PRED = "CRYPTO_PRED,2026-12-21,BTC,ABOVE,48000,2027-01-01"
OUTSIDE_VOCAB = "CRYPTO_CTX,2026-12-21,MIXED,OUTFLOW,CONTANGO,LAWSUIT,MEDIUM,HIT"


@pytest.fixture
def repo(tmp_path):
    (tmp_path / "data").mkdir()
    return tmp_path


def record(repo, text):
    p = subprocess.run([sys.executable, str(TOOL), text], cwd=repo, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def _rows(path):
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def ctx(repo):
    return _rows(repo / "data" / "crypto_context_weekly.csv")


def pred(repo):
    return _rows(repo / "data" / "crypto_predictions_weekly.csv")


def rejected(repo):
    return _rows(repo / "data" / "crypto_weekly_rejected.csv")


# ---------------------------------------------------------------- UNKNOWN と書ける欄

@pytest.mark.parametrize("line", REJECTED_IN_PRODUCTION)
def test_the_lines_that_were_rejected_in_production_are_recorded_as_written(repo, line):
    rc, out = record(repo, line)
    assert rc == 0, out
    got = ctx(repo)
    assert len(got) == 1
    assert [got[0][k] for k in CTX_COLUMNS] == line.split(",")[1:]
    assert got[0]["regulation_event"] == "UNKNOWN"
    assert rejected(repo) == []


@pytest.mark.parametrize("field,position", [("driver", 2), ("etf_flow_dir", 3), ("cme_basis", 4), ("regulation_event", 5)])
def test_every_field_that_can_be_unverifiable_accepts_unknown(repo, field, position):
    parts = GOOD_CTX.split(",")
    parts[position] = "UNKNOWN"
    rc, out = record(repo, ",".join(parts))
    assert rc == 0, out
    assert ctx(repo)[0][field] == "UNKNOWN"


def test_none_and_unknown_stay_two_different_words(repo):
    # NONE = 規制イベントは無かった。UNKNOWN = 有無を確かめられなかった。どちらも書かれたとおりに残る
    assert record(repo, "CRYPTO_CTX,2026-12-14,MIXED,OUTFLOW,CONTANGO,NONE,MEDIUM,HIT")[0] == 0
    assert record(repo, "CRYPTO_CTX,2026-12-21,MIXED,OUTFLOW,CONTANGO,UNKNOWN,MEDIUM,HIT")[0] == 0
    assert [r["regulation_event"] for r in ctx(repo)] == ["NONE", "UNKNOWN"]


@pytest.mark.parametrize("line,field", [
    ("CRYPTO_CTX,2026-12-21,MIXED,OUTFLOW,CONTANGO,NONE,UNKNOWN,HIT", "confidence"),
    ("CRYPTO_CTX,2026-12-21,MIXED,OUTFLOW,CONTANGO,NONE,MEDIUM,UNKNOWN", "prev_result"),
])
def test_confidence_and_prev_result_do_not_accept_unknown(repo, line, field):
    # prev_result には「まだ決着していない」の DATA_PENDING と「前回の予測が無い」の NONE が、もうある
    rc, out = record(repo, line)
    assert rc != 0 and field in out
    assert ctx(repo) == []
    assert [r["line"] for r in rejected(repo)] == [line]


# ---------------------------------------------------------------- 弾いた行はリポジトリに残る

def test_a_word_outside_the_vocabulary_rejects_the_whole_line_and_keeps_it(repo):
    rc, out = record(repo, OUTSIDE_VOCAB)
    assert rc != 0
    assert "regulation_event" in out and "LAWSUIT" in out
    assert ctx(repo) == [], "別の語に書き換えて入れない"
    kept = rejected(repo)
    assert len(kept) == 1
    assert kept[0]["line"] == OUTSIDE_VOCAB
    assert kept[0]["kind"] == "CRYPTO_CTX" and kept[0]["week_start"] == "2026-12-21"
    assert "regulation_event" in kept[0]["reason"] and "LAWSUIT" in kept[0]["reason"]
    assert kept[0]["rejected_at"].endswith("Z")


@pytest.mark.parametrize("line,why", [
    ("CRYPTO_CTX,2026-12-22,MIXED,OUTFLOW,CONTANGO,NONE,MEDIUM,HIT", "月曜"),   # 火曜
    ("CRYPTO_CTX,2026-12-21,MIXED,OUTFLOW,CONTANGO,NONE,MEDIUM", "8欄"),        # 欄が足りない
    ("CRYPTO_PRED,2026-12-21,BTC,ABOVE,48k,2027-01-01", "level"),               # 数値でない
    ("CRYPTO_PRED,2026-12-21,BTC,ABOVE,48000,2027-13-01", "deadline"),          # 日付でない
    ("CRYPTO_PRED,2026-12-21,SOL,ABOVE,48000,2027-01-01", "asset"),             # 語彙の外
])
def test_every_kind_of_rejection_is_kept(repo, line, why):
    rc, out = record(repo, line)
    assert rc != 0 and why in out
    assert ctx(repo) == [] and pred(repo) == []
    kept = rejected(repo)
    assert [r["line"] for r in kept] == [line]
    assert why in kept[0]["reason"]


def test_the_same_rejected_line_is_kept_once(repo):
    record(repo, OUTSIDE_VOCAB)
    record(repo, OUTSIDE_VOCAB)
    assert len(rejected(repo)) == 1


def test_a_week_that_is_already_recorded_is_not_a_rejection(repo):
    assert record(repo, GOOD_CTX)[0] == 0
    rc, out = record(repo, GOOD_CTX.replace("MIXED", "MACRO"))
    assert rc == 0 and "already recorded" in out
    assert [r["driver"] for r in ctx(repo)] == ["MIXED"], "追記型。上書きしない"
    assert rejected(repo) == []


def test_accepted_lines_leave_no_rejection_record(repo):
    rc, out = record(repo, GOOD_CTX + "\n" + GOOD_PRED)
    assert rc == 0, out
    assert len(ctx(repo)) == 1 and len(pred(repo)) == 1
    assert not (repo / "data" / "crypto_weekly_rejected.csv").exists()


# ---------------------------------------------------------------- 公開の記録に自由記述を残さない

def test_a_line_with_free_text_is_rejected_without_keeping_its_text(repo):
    line = "CRYPTO_CTX,2026-12-21,MIXED,OUTFLOW,CONTANGO,個別の相談の文 secret words,MEDIUM,HIT"
    rc, out = record(repo, line)
    assert rc != 0
    assert ctx(repo) == []
    kept = rejected(repo)
    assert len(kept) == 1
    assert kept[0]["kind"] == "UNREADABLE" and kept[0]["line"] == "" and kept[0]["week_start"] == ""
    text = (repo / "data" / "crypto_weekly_rejected.csv").read_text(encoding="utf-8")
    assert "secret" not in text and "個別の相談" not in text


def test_two_different_free_text_lines_are_two_records_and_the_same_one_is_one(repo):
    one = "CRYPTO_CTX,2026-12-21,MIXED,OUTFLOW,CONTANGO,free text one,MEDIUM,HIT"
    two = "CRYPTO_CTX,2026-12-21,MIXED,OUTFLOW,CONTANGO,free text two,MEDIUM,HIT"
    record(repo, one)
    record(repo, two)
    record(repo, one)
    assert len(rejected(repo)) == 2


def test_an_unknown_kind_of_line_is_rejected_without_keeping_its_text(repo):
    rc, out = record(repo, "SOMETHING_ELSE,2026-12-21,hello")
    assert rc != 0 and "未知の行種別" in out
    kept = rejected(repo)
    assert len(kept) == 1 and kept[0]["kind"] == "UNREADABLE" and kept[0]["line"] == ""
    assert "hello" not in (repo / "data" / "crypto_weekly_rejected.csv").read_text(encoding="utf-8")


def test_a_very_long_machine_line_is_not_kept_verbatim(repo):
    line = "CRYPTO_CTX,2026-12-21," + ",".join(["X" * 20] * 12)
    rc, out = record(repo, line)
    assert rc != 0
    kept = rejected(repo)
    assert len(kept) == 1 and kept[0]["kind"] == "UNREADABLE" and kept[0]["line"] == ""


# ---------------------------------------------------------------- 弾いた行で止まる（今までどおり）

def test_a_rejected_line_stops_the_call_before_the_lines_after_it(repo):
    rc, out = record(repo, OUTSIDE_VOCAB + "\n" + GOOD_PRED)
    assert rc != 0
    assert pred(repo) == []
    assert len(rejected(repo)) == 1


def test_lines_before_a_rejected_line_stay_recorded(repo):
    rc, out = record(repo, GOOD_PRED + "\n" + OUTSIDE_VOCAB)
    assert rc != 0
    assert len(pred(repo)) == 1 and ctx(repo) == []
    assert len(rejected(repo)) == 1


def test_the_last_line_of_the_output_is_still_the_reason(repo):
    # tools/ingest_from_export.py は、道具の出力の最後の行を結果として読む。隔離の知らせはその前に出る
    rc, out = record(repo, OUTSIDE_VOCAB)
    assert rc != 0
    assert "regulation_event" in out.strip().splitlines()[-1]
    assert any("隔離" in ln for ln in out.splitlines())


def test_a_missing_data_directory_does_not_hide_the_reason(tmp_path):
    rc, out = record(tmp_path, OUTSIDE_VOCAB)   # data/ が無い
    assert rc != 0
    assert "regulation_event" in out.strip().splitlines()[-1]
    assert "隔離の記録を書けなかった" in out
