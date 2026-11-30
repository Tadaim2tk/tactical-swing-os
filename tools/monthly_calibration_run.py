#!/usr/bin/env python3
"""月次較正の手順を一つにまとめる（毎月1日。10月はこの3つが全部抜けた）。

  1. 遡及コーパスを対象月の末まで延長する（tools/retro_build_market.py --extend。失敗しても続行）
  2. 先月の数値を出す（tools/analysis/monthly_calib.py）
  3. 草稿を書く: reports/monthly/YYYY-MM_calibration_draft.md（常に）、
     --docs なら docs/monthly_calibration_YYYY-MM.md（**無いときだけ**。あれば .draft.md に書く）

決定は書かない。人間（または人間に頼まれた Claude）が草稿を読んで「決定待ち」を埋める。

    python tools/monthly_calibration_run.py                 # 先月、延長あり、reports だけ
    python tools/monthly_calibration_run.py --docs          # docs にも草稿
    python tools/monthly_calibration_run.py --extend --docs # 同上（延長は既定。--extend は明示するための別名）
    python tools/monthly_calibration_run.py --month 2026-10 --no-extend
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "analysis"))
import monthly_calib  # noqa: E402


def extend_notes(returncode: int, stdout: str, stderr: str) -> list:
    """延長の結果を1〜2行にする。成功なら標準出力の最後の行（何行延びたか）、失敗なら標準エラーの最後の行（例外）。

    2026-11-30 までは「標準出力＋標準エラーの最後の1行」を出していた。成功した回に警告が1つでも出ると、
    何行延びたかの行が警告の末尾（ソースの1行）に置き換わって読めなかった。警告は別の行に、件数と先頭を出す。
    """
    out = [line for line in (stdout or "").strip().splitlines() if line.strip()]
    err = [line for line in (stderr or "").strip().splitlines() if line.strip()]
    if returncode != 0:
        tail = (err or out or [""])[-1]
        return [f"retro extend rc={returncode}: {tail[:160]}"]
    notes = [f"retro extend rc=0: {(out or [''])[-1][:160]}"]
    if err:
        notes.append(f"retro extend の警告 {len(err)} 行（先頭: {err[0][-160:]}）")
    return notes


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
    ap.add_argument("--docs", action="store_true", help="docs/monthly_calibration_YYYY-MM.md にも草稿を書く（既存なら .draft.md）")
    ap.add_argument("--root", type=Path, default=ROOT)
    args = ap.parse_args(argv)

    notes = []
    if args.extend:
        r = subprocess.run([sys.executable, str(args.root / "tools" / "retro_build_market.py"), "--extend"],
                           cwd=args.root, capture_output=True, text=True)
        notes.extend(extend_notes(r.returncode, r.stdout, r.stderr))
        if r.returncode != 0:
            print("warning - retro extend failed; continuing with the existing corpus", file=sys.stderr)
    md, R = monthly_calib.build(args.root, args.month)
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
    return 0


if __name__ == "__main__":
    sys.exit(main())
