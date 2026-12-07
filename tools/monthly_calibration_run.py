#!/usr/bin/env python3
"""月次較正の手順を一つにまとめる（毎月1日。10月はこの3つが全部抜けた）。

  0. 価格系列（data/raw）を取り直す（src/fetch_market.py。失敗しても続行）
  1. 遡及コーパスを対象月の末まで延長する（tools/retro_build_market.py --extend。失敗しても続行）
  2. 先月の数値を出す（tools/analysis/monthly_calib.py）
  3. 草稿を書く: reports/monthly/YYYY-MM_calibration_draft.md（常に）、
     --docs なら docs/monthly_calibration_YYYY-MM.md（**無いときだけ**。あれば .draft.md に書く）

決定は書かない。人間（または人間に頼まれた Claude）が草稿を読んで「決定待ち」を埋める。

0 を足した理由（2026-12-01）: 価格系列は git に入っていない。草稿を作る2つの場所（GitHub Actions の monthly_calibration と、
Codex の月次自動化）は、どちらも取ってきたばかりの作業ツリーでこの道具を回すので、価格系列が無いまま数字を出していた。
SL幅÷ATR10・週次 crypto の機械判定・invalidation の分類が空の草稿が、そのまま PR された。価格が欠けたときは、草稿の先頭に
注意書きが入り、ここでも `::warning::` を出す（草稿は必ず出すので、終了コードは 0 のまま）。

    python tools/monthly_calibration_run.py                 # 先月、価格の取り直し・延長あり、reports だけ
    python tools/monthly_calibration_run.py --docs          # docs にも草稿
    python tools/monthly_calibration_run.py --extend --docs # 同上（延長は既定。--extend は明示するための別名）
    python tools/monthly_calibration_run.py --month 2026-10 --no-extend
    python tools/monthly_calibration_run.py --no-fetch --no-extend   # ネットワークに出ない（手元の価格系列のまま）
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "analysis"))
import monthly_calib  # noqa: E402


def step_notes(label: str, returncode: int, stdout: str, stderr: str) -> list:
    """外で回した手順の結果を1〜2行にする。成功なら標準出力の最後の行、失敗なら標準エラーの最後の行（例外）。

    2026-11-30 までは「標準出力＋標準エラーの最後の1行」を出していた。成功した回に警告が1つでも出ると、
    何行延びたかの行が警告の末尾（ソースの1行）に置き換わって読めなかった。警告は別の行に、件数と先頭を出す。
    """
    out = [line for line in (stdout or "").strip().splitlines() if line.strip()]
    err = [line for line in (stderr or "").strip().splitlines() if line.strip()]
    if returncode != 0:
        tail = (err or out or [""])[-1]
        return [f"{label} rc={returncode}: {tail[:160]}"]
    notes = [f"{label} rc=0: {(out or [''])[-1][:160]}"]
    if err:
        notes.append(f"{label} の警告 {len(err)} 行（先頭: {err[0][-160:]}）")
    return notes


def relay_stderr(stderr: str) -> None:
    """外で回した手順の標準エラーを、この道具の標準エラーにもそのまま流す（ログに全部の行が残るように）。

    記録の1〜2行（step_notes）は変えない。草稿にも入らない（草稿に入るのは数字だけ）。
    2026-12-07: 定期実行のログから「pandas 4 で例外になる呼び方」の警告を数える見張り（tools/pandas4_log_census.py）を足したとき、
    ここで回す2つ（価格の取り直し・遡及コーパスの延長）の警告は、記録の行に「先頭の1行の末尾 160 字」しか出ず、数えられなかった。
    延長は月に1回、この道具からしか動かない。失敗した回は、例外の行だけでなく、そこまでの全部がログに残るようにもなる。
    """
    if stderr and stderr.strip():
        sys.stderr.write(stderr if stderr.endswith("\n") else stderr + "\n")


def extend_notes(returncode: int, stdout: str, stderr: str) -> list:
    """延長の結果。成功なら何行延びたかの行、失敗なら例外の行。"""
    return step_notes("retro extend", returncode, stdout, stderr)


def fetch_prices(root: Path) -> tuple:
    """価格系列（data/raw/*.csv）を取り直す。(記録に出す行のリスト, 取り直せなかった資産名のリスト) を返す。

    src/fetch_market.py は、取れた資産のファイルだけを書き直す（取れなかった資産は、前のファイルが残るか、無いまま）。
    だから「始める前からあって、書き直されなかったファイル」が、今回は取り直せなかった資産。出力の文は読まない。
    ファイルが無い資産は、ここでは数えない（数字を出す側が「価格系列が無い」と数える）。
    """
    raw = root / "data" / "raw"
    before = {p.stem: p.stat().st_mtime_ns for p in raw.glob("*.csv")} if raw.is_dir() else {}
    r = subprocess.run([sys.executable, str(root / "src" / "fetch_market.py")], cwd=root, capture_output=True, text=True)
    relay_stderr(r.stderr)
    notes = step_notes("price fetch", r.returncode, r.stdout, r.stderr)
    if r.returncode != 0:
        print("warning - price fetch failed; continuing with the prices already on disk (if any)", file=sys.stderr)
    untouched = sorted(a for a, t in before.items()
                       if (raw / f"{a}.csv").exists() and (raw / f"{a}.csv").stat().st_mtime_ns == t)
    return notes, untouched


def price_warning(gaps: dict) -> str:
    """価格系列の欠けを1行にする（欠けが無ければ空文字）。GitHub Actions では注釈になる。"""
    parts = []
    if gaps.get("missing"):
        parts.append("無い: " + ", ".join(gaps["missing"]))
    if gaps.get("stale"):
        parts.append("古い: " + ", ".join(f"{a}（{d} まで）" for a, d in gaps["stale"].items()))
    if gaps.get("refetch_failed"):
        parts.append("取り直せなかった: " + ", ".join(gaps["refetch_failed"]))
    if not parts:
        return ""
    return ("価格系列（data/raw）が欠けたまま草稿を作った（" + "／".join(parts)
            + "）。SL幅÷ATR10・週次 crypto の機械判定・invalidation の分類が、空か古い足のまま。草稿の先頭の注意書きを読むこと")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--month", default=monthly_calib.default_month())
    # 延長は既定で行う。--extend は「延長する」を明示するための別名（月次の自動化の手順書がこの形で呼ぶ。
    # 未定義のままだと argparse が exit 2 で落ち、草稿が1行も出ない）。--no-extend と同時には指定できない。
    ext = ap.add_mutually_exclusive_group()
    ext.add_argument("--extend", dest="extend", action="store_true", default=True,
                     help="遡及コーパスを対象月の末まで延長する（既定。明示用）")
    ext.add_argument("--no-extend", dest="extend", action="store_false",
                     help="遡及コーパスの延長を飛ばす（ネットワーク無し）")
    # 価格の取り直しも既定で行う（延長と同じ形）。
    fet = ap.add_mutually_exclusive_group()
    fet.add_argument("--fetch", dest="fetch", action="store_true", default=True,
                     help="価格系列（data/raw）を取り直す（既定。明示用）")
    fet.add_argument("--no-fetch", dest="fetch", action="store_false",
                     help="価格系列の取り直しを飛ばす（ネットワーク無し。手元の data/raw のまま数字を出す）")
    ap.add_argument("--docs", action="store_true", help="docs/monthly_calibration_YYYY-MM.md にも草稿を書く（既存なら .draft.md）")
    ap.add_argument("--root", type=Path, default=ROOT)
    args = ap.parse_args(argv)

    notes = []
    refetch_failed = None
    if args.fetch:
        fetch_lines, refetch_failed = fetch_prices(args.root)
        notes.extend(fetch_lines)
    if args.extend:
        r = subprocess.run([sys.executable, str(args.root / "tools" / "retro_build_market.py"), "--extend"],
                           cwd=args.root, capture_output=True, text=True)
        relay_stderr(r.stderr)
        notes.extend(extend_notes(r.returncode, r.stdout, r.stderr))
        if r.returncode != 0:
            print("warning - retro extend failed; continuing with the existing corpus", file=sys.stderr)
    md, R = monthly_calib.build(args.root, args.month, refetch_failed=refetch_failed)
    rep = args.root / "reports" / "monthly" / f"{args.month}_calibration_draft.md"
    rep.parent.mkdir(parents=True, exist_ok=True)
    rep.write_text(md + "\n", encoding="utf-8")
    written = [rep]
    if args.docs:
        doc = args.root / "docs" / f"monthly_calibration_{args.month}.md"
        if doc.exists():
            doc = args.root / "docs" / f"monthly_calibration_{args.month}.draft.md"
            notes.append("docs に同月の文書が既にあるので .draft.md に書いた")
        doc.parent.mkdir(parents=True, exist_ok=True)
        doc.write_text(md + "\n", encoding="utf-8")
        written.append(doc)
    print(f"month={args.month}")
    for n in notes:
        print(n)
    for w in written:
        print(f"wrote {w.relative_to(args.root)}")
    if R.get("errors"):
        print("sections with errors:", R["errors"], file=sys.stderr)
    warning = price_warning(R.get("prices") or {})
    if warning:
        print(f"::warning::{warning}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
