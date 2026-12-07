"""一度きりの測定スクリプト tools/analysis/weekly_2026_11_27.py が、読み込めて、入力が無いときに正直に止まること。

数字の再現は実データと価格（git 管理外）が要るので、ここでは確かめない。
"""
from __future__ import annotations

import importlib.util
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _mod():
    spec = importlib.util.spec_from_file_location("weekly_2026_11_27", ROOT / "tools" / "analysis" / "weekly_2026_11_27.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_unknown_section_name_is_rejected(capsys):
    assert _mod().main(["nope"]) == 2
    assert "知らない名前" in capsys.readouterr().out


def test_sections_are_the_ones_named_in_the_document():
    # 最初の6つが §3 の切り口。follow と notes は同じ日の夕方の追記（§7）
    assert list(_mod().SECTIONS) == ["geometry", "flips", "direction", "rows", "chase", "weekend", "follow", "notes"]


def test_notes_counts_days_by_wording_in_the_archived_write_ups(tmp_path, monkeypatch, capsys):
    arch = tmp_path / "data" / "prediction_log_archive"
    arch.mkdir(parents=True)
    (arch / "2026-11-01_tso-daily-signal-log.md").write_text("SL距離は暫定値。ATR10 の実測は未完了。\nA級は該当なし\n", encoding="utf-8")
    (arch / "2026-11-02_tso-daily-signal-log.md").write_text("ATR10実測値との比較が未完了のためA級にしない\n", encoding="utf-8")
    (arch / "2026-11-03_tso-daily-signal-log.md").write_text("ATR10 は 120。SL は 1.5 倍。\nA級は条件を満たさず見送り\n", encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    _mod().notes(None, None)
    out = capsys.readouterr().out
    assert "11月で (1) に当たる日: 01 02" in out      # 同じ行に ATR10 と、計算できなかった旨の語
    assert "11月で (2) に当たる日: 02" in out          # A級にしない理由として ATR10 を挙げた行


def test_stops_without_prices_instead_of_printing_empty_tables(tmp_path, monkeypatch, capsys):
    (tmp_path / "data" / "raw").mkdir(parents=True)
    for name in ("signal_log.csv", "execution_simulation.csv"):
        shutil.copy(ROOT / "data" / name, tmp_path / "data" / name)
    monkeypatch.chdir(tmp_path)
    assert _mod().main([]) == 1
    assert "価格が無い" in capsys.readouterr().out


def test_notes_reads_the_atr_table_line_in_both_spellings_after_the_change(tmp_path, monkeypatch, capsys):
    # (23): 2026-11-28 から、本文は ATR10 の表を開けたかを1行で書く。Codex が保存した本文では `_` が `\\_` になる
    arch = tmp_path / "data" / "prediction_log_archive"
    arch.mkdir(parents=True)
    (arch / "2026-11-27_tso-daily-signal-log.md").write_text("atr_table: as_of=2026-11-25\n", encoding="utf-8")            # 境界より前は数えない
    (arch / "2026-11-28_tso-daily-signal-log.md").write_text("`atr\\_table: as\\_of=2026-11-26`\n", encoding="utf-8")
    (arch / "2026-11-29_tso-daily-signal-log.md").write_text("atr_table: unavailable\nATR10 は推定。SL は暫定。\n", encoding="utf-8")
    (arch / "2026-11-30_tso-daily-signal-log.md").write_text("本日の結論\n", encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    _mod().notes(None, None)
    out = capsys.readouterr().out
    assert "本文のある日 3" in out
    assert "表を開けたと書いた日 1 / 開けなかったと書いた日 1 / 行が無い日 1 / なお「計算できない」と書いた日 1" in out
    assert "2026-11-28: atr_table=2026-11-26（判断日の 2 日前）" in out
    assert "2026-11-29: atr_table=unavailable ・「計算できない」の文面あり" in out
    assert "2026-11-30: atr_table=行なし" in out



# --- 2026-12-01 追加: 朝の判断が表のどの版を読んだか（本文に写された atr10 の値を、表の版と突き合わせる）
def _versions():
    import pandas as pd

    def mk(sha, at, **vals):
        return {"sha": sha, "at": pd.Timestamp(at, tz="UTC"), "atr10": vals}

    shared = {"WTI": 3.347, "USDJPY": 0.7262, "SPX": 214.3}       # 週末は、週5日の資産の行が前の版と同じになる
    return [mk("aaaaaaa", "2026-11-28 14:29", GOLD=126.37, BTC=3376.1, ETH=108.55, WTI=3.346),
            mk("bbbbbbb", "2026-11-29 14:31", GOLD=129.15, BTC=3215.1, ETH=103.03, **shared),
            mk("ccccccc", "2026-11-30 17:02", GOLD=126.22, BTC=3213.7, ETH=102.4, **shared)]


def test_quoted_version_reads_trailing_zeros_separators_and_numbers_next_to_japanese_text():
    text = "| GOLD | 129.15 |\n| BTC | 3,215.10 |\nETHのATR10は103.03ドル\nWTI 3.347\nATR10 と GCZ26 の 10 や 26 は値として数えない"
    hit, n = _mod().quoted_version(text, _versions())
    assert [v["sha"] for v in hit] == ["bbbbbbb"]
    assert n == 4                                               # GOLD・BTC・ETH・WTI（ccccccc と一致するのは WTI だけ）


def test_quoted_version_does_not_decide_from_fewer_than_three_assets_and_returns_ties():
    mod, vs = _mod(), _versions()
    assert mod.quoted_version("GOLD 129.15 / BTC 3215.1", vs) == ([], 2)
    hit, n = mod.quoted_version("WTI 3.347 / USDJPY 0.7262 / SPX 214.30", vs)       # 2つの版で同じ行だけが書かれている
    assert [v["sha"] for v in hit] == ["bbbbbbb", "ccccccc"] and n == 3


def test_table_read_lines_compare_with_the_newest_version_at_the_morning_run():
    a = "| GOLD | 126.37 |\n| BTC | 3376.10 |\n| ETH | 108.55 |\n| WTI | 3.346 |"
    b = "| GOLD | 129.15 |\n| BTC | 3215.10 |\n| ETH | 103.03 |\n| WTI | 3.347 |"
    c = "| GOLD | 126.22 |\n| BTC | 3213.70 |\n| ETH | 102.40 |\n| WTI | 3.347 |"
    days = ["2026-11-29", "2026-11-30", "2026-12-01", "2026-12-02", "2026-12-03", "2026-12-04"]
    texts = dict(zip(days, [a, a, b, "数値を写していない本文", "WTI 3.347 / USDJPY 0.7262 / SPX 214.3", c]))
    lines = _mod().table_read_lines(days, texts, _versions())
    assert lines[0] == "  2026-11-29: aaaaaaa（11/28 23:29 JST 作成）と 4 資産が一致 = その時点でいちばん新しい版"
    assert lines[1] == ("  2026-11-30: aaaaaaa（11/28 23:29 JST 作成）と 4 資産が一致 = 1 つ前の版"
                        "（その時点でいちばん新しい版は bbbbbbb・11/29 23:31 JST 作成・定時実行の 7.5 時間前）")
    assert lines[2] == ("  2026-12-01: bbbbbbb（11/29 23:31 JST 作成）と 4 資産が一致 = 1 つ前の版"
                        "（その時点でいちばん新しい版は ccccccc・12/01 02:02 JST 作成・定時実行の 5.0 時間前）")
    assert lines[3] == "  2026-12-02: 分からない（本文の数値と一致した資産は 0）"
    assert lines[4] == "  2026-12-03: 分からない（bbbbbbb・ccccccc のどれとも 3 資産が一致し、区別できない）"
    assert lines[5] == "  2026-12-04: ccccccc（12/01 02:02 JST 作成）と 4 資産が一致 = その時点でいちばん新しい版"
    assert lines[6] == "  いちばん新しい版を読んだ日 2 / 古い版を読んだ日 2 / 分からない日 2"


def test_table_read_lines_say_whether_a_stale_read_is_the_version_that_was_newest_at_the_previous_open():
    a = "| GOLD | 126.37 |\n| BTC | 3376.10 |\n| ETH | 108.55 |\n| WTI | 3.346 |"
    b = "| GOLD | 129.15 |\n| BTC | 3215.10 |\n| ETH | 103.03 |\n| WTI | 3.347 |"
    c = "| GOLD | 126.22 |\n| BTC | 3213.70 |\n| ETH | 102.40 |\n| WTI | 3.347 |"
    mod, vs = _mod(), _versions()
    # 11/29 はいちばん新しい版。11/30 と 12/01 は、前に開けた朝（11/29・11/30 の 07:00 JST）の時点でいちばん新しかった版
    days = ["2026-11-29", "2026-11-30", "2026-12-01"]
    lines = mod.table_read_lines(days, dict(zip(days, [a, a, b])), vs)
    assert lines[-2] == "  いちばん新しい版を読んだ日 1 / 古い版を読んだ日 2 / 分からない日 0"
    assert lines[-1] == ("  古い版を読んだ 2 日のうち、前に表を開けた朝の定時実行の時点でいちばん新しかった版を読んだ日 2"
                         "（2026-11-30・2026-12-01） / それとも違う版を読んだ日 0 / 比べられない日 0")
    # 12/02 に2つ前の版（aaaaaaa）を読んだ日は、前に開けた朝（12/01）の時点の版（ccccccc）とも違う
    days = ["2026-12-01", "2026-12-02"]
    lines = mod.table_read_lines(days, dict(zip(days, [c, a])), vs)
    assert lines[1].startswith("  2026-12-02: aaaaaaa（11/28 23:29 JST 作成）と 4 資産が一致 = 2 つ前の版")
    assert lines[-1] == ("  古い版を読んだ 1 日のうち、前に表を開けた朝の定時実行の時点でいちばん新しかった版を読んだ日 0"
                         " / それとも違う版を読んだ日 1（2026-12-02） / 比べられない日 0")
    # 前に表を開けた朝が無い日（最初の日）は、比べられない。あいだに開けなかった日があれば、その前の開けた朝と比べる
    lines = mod.table_read_lines(["2026-11-30"], {"2026-11-30": a}, vs)
    assert lines[-1].endswith("読んだ日 0 / それとも違う版を読んだ日 0 / 比べられない日 1")
    days = ["2026-11-29", "2026-12-02"]                           # 11/30・12/01 は表を開けなかった（days に入らない）
    lines = mod.table_read_lines(days, dict(zip(days, [a, a])), vs)
    assert lines[-1] == ("  古い版を読んだ 1 日のうち、前に表を開けた朝の定時実行の時点でいちばん新しかった版を読んだ日 1"
                         "（2026-12-02） / それとも違う版を読んだ日 0 / 比べられない日 0")


def test_table_read_lines_leave_the_second_line_out_when_no_morning_read_a_stale_version():
    a = "| GOLD | 126.37 |\n| BTC | 3376.10 |\n| ETH | 108.55 |\n| WTI | 3.346 |"
    lines = _mod().table_read_lines(["2026-11-29"], {"2026-11-29": a}, _versions())
    assert lines[-1] == "  いちばん新しい版を読んだ日 1 / 古い版を読んだ日 0 / 分からない日 0"
    assert len(lines) == 2


def test_table_read_lines_do_not_compare_when_the_text_cannot_tell_two_stale_versions_apart():
    import pandas as pd

    vs = _versions() + [{"sha": "ddddddd", "at": pd.Timestamp("2026-12-01 17:31", tz="UTC"),
                         "atr10": {"GOLD": 130.28, "BTC": 3005.5, "ETH": 90.792, "WTI": 3.42}}]
    shared = "WTI 3.347 / USDJPY 0.7262 / SPX 214.3"              # bbbbbbb と ccccccc で同じ行だけ。どちらも 12/02 の時点では古い版
    days = ["2026-12-01", "2026-12-02"]
    lines = _mod().table_read_lines(days, dict(zip(days, ["| GOLD | 126.22 |\n| BTC | 3213.70 |\n| ETH | 102.40 |", shared])), vs)
    assert lines[1].startswith("  2026-12-02: ccccccc（12/01 02:02 JST 作成）と 3 資産が一致 = 少なくとも 1 つ前の版")
    assert lines[-1].endswith("読んだ日 0 / それとも違う版を読んだ日 0 / 比べられない日 1")


def test_table_read_lines_never_pick_a_version_made_after_the_morning_run():
    # 11/30 の定時実行（11/29 22:00 UTC）の時点で、ccccccc（11/30 17:02 UTC 作成）はまだ無い。値が一致しても、読んだ版にしない
    c = "| GOLD | 126.22 |\n| BTC | 3213.70 |\n| ETH | 102.40 |"
    lines = _mod().table_read_lines(["2026-11-30"], {"2026-11-30": c}, _versions())
    assert lines[0] == "  2026-11-30: 分からない（本文の数値と一致した資産は 0）"


def test_table_versions_is_empty_where_there_is_no_git_history(tmp_path, monkeypatch):
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path.parent))
    monkeypatch.chdir(tmp_path)
    assert _mod().table_versions() == []


def test_notes_prints_the_version_each_morning_quoted_and_says_so_when_history_is_missing(tmp_path, monkeypatch, capsys):
    arch = tmp_path / "data" / "prediction_log_archive"
    arch.mkdir(parents=True)
    table = "| GOLD | 126.37 |\n| BTC | 3376.10 |\n| ETH | 108.55 |\n"
    (arch / "2026-11-28_tso-daily-signal-log.md").write_text("atr_table: unavailable\n", encoding="utf-8")
    (arch / "2026-11-29_tso-daily-signal-log.md").write_text("atr_table: as_of=2026-11-25\n" + table, encoding="utf-8")
    (arch / "2026-11-30_tso-daily-signal-log.md").write_text(
        "atr_table: as_of=2026-11-25\n" + table + "ATR10 は取得できている。ただし日足の高安は取得できていない。\n", encoding="utf-8")
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path.parent))
    monkeypatch.chdir(tmp_path)
    mod = _mod()
    mod.notes(None, None)
    out = capsys.readouterr().out
    assert "表の版の履歴を読めない" in out
    # 文面の一致は意味を読まないので、当たった行を添える
    assert "2026-11-30: atr_table=2026-11-25（判断日の 5 日前） ・「計算できない」の文面あり（当たった行: ATR10 は取得できている。ただし日足の高安は取得できていない。）" in out

    monkeypatch.setattr(mod, "table_versions", _versions)
    mod.notes(None, None)
    out = capsys.readouterr().out
    assert "2026-11-28: " not in out.split("表のどの版を読んだか")[1]          # 表を開けなかった日は、版を当てる対象にしない
    assert "2026-11-29: aaaaaaa（11/28 23:29 JST 作成）と 3 資産が一致 = その時点でいちばん新しい版" in out
    assert "2026-11-30: aaaaaaa（11/28 23:29 JST 作成）と 3 資産が一致 = 1 つ前の版" in out
    assert "いちばん新しい版を読んだ日 1 / 古い版を読んだ日 1 / 分からない日 0" in out
