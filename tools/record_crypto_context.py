"""週次cryptoタスク(日曜20:30)の機械取込行を追記型台帳へ記録する（changelog(14)）。

受け付ける2行:
  CRYPTO_CTX,<week_start>,<driver>,<etf_flow_dir>,<cme_basis>,<regulation_event>,<confidence>,<prev_result>
  CRYPTO_PRED,<week_start>,<asset>,<direction>,<level>,<deadline>

閉じた語彙はここで強制する。GPT本文の自由記述は採らない
（規約: 閉じた値はルール側で検証し、LLMには自由記述だけをさせる。SPEC-RNC-001 §監査の教訓4）。
語彙の外の語は行ごと弾く。別の語に書き換えて入れることはしない。

弾いた行は data/crypto_weekly_rejected.csv に残す（追記型。台帳本体には書かない）。
弾かれた行が、取込を動かした側の手元にしか無いと、手元が片付いた時点で消える
（2026-11-23 の週から 4 週ぶんの CTX が regulation_event=UNKNOWN で弾かれ、台帳に入っていなかった）。
この記録は、取込のコミットに必ず含めること。公開の記録なので、原文を残すのは機械行の文字
（英数字と _ . , -）だけでできた行に限る。それ以外の文字が混じった行は、弾いた事実だけを残す。

usage:
  python tools/record_crypto_context.py "CRYPTO_CTX,2026-08-31,MACRO,OUTFLOW,CONTANGO,PROPOSAL,MEDIUM,NONE"
  python tools/record_crypto_context.py "CRYPTO_PRED,2026-08-31,BTC,ABOVE,80000,2026-09-11"
複数行をまとめて渡してもよい（改行区切りの1引数）。
"""
from __future__ import annotations

import csv
import hashlib
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path

CTX_PATH = Path("data/crypto_context_weekly.csv")
PRED_PATH = Path("data/crypto_predictions_weekly.csv")
CTX_FIELDS = ["week_start", "driver", "etf_flow_dir", "cme_basis", "regulation_event",
              "confidence", "prev_result", "source", "recorded_at"]
PRED_FIELDS = ["week_start", "asset", "direction", "level", "deadline", "source", "recorded_at"]
REJECTED_PATH = Path("data/crypto_weekly_rejected.csv")
REJECTED_FIELDS = ["rejected_at", "kind", "week_start", "line", "reason"]
# 公開の記録に原文を残してよい行 = 機械行の文字だけでできた短い行
# （tools/ingest_from_export.py の CRYPTO_LINE_RE が拾う文字と同じ）。
MACHINE_LINE_RE = re.compile(r"CRYPTO_(?:CTX|PRED),[A-Za-z0-9_.,\-]+")
MACHINE_LINE_MAX = 160
CTX_VOCAB = {
    "driver": {"MACRO", "IDIOSYNCRATIC", "MIXED", "UNKNOWN"},
    "etf_flow_dir": {"INFLOW", "OUTFLOW", "FLAT", "UNKNOWN"},
    "cme_basis": {"CONTANGO", "BACKWARDATION", "FLAT", "UNKNOWN"},
    # UNKNOWN = 規制イベントの有無を確かめられなかった（2026-12-28 追加）。NONE は「無かった」のまま。
    # 本文は「UNKNOWN を選ぶことは失敗ではない」と言い、ほかの 3 欄は UNKNOWN を受けるのに、この欄だけ
    # 無かった。GPT が UNKNOWN と書いた週（2026-11-23 の週から 4 週）は、CTX の行ごと弾かれていた。
    "regulation_event": {"NONE", "PROPOSAL", "ENFORCEMENT", "APPROVAL", "HEARING", "OTHER", "UNKNOWN"},
    "confidence": {"HIGH", "MEDIUM", "LOW"},
    "prev_result": {"HIT", "MISS", "DATA_PENDING", "NONE"},
}
PRED_VOCAB = {"asset": {"BTC", "ETH"}, "direction": {"ABOVE", "BELOW"}}
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def monday(token: str) -> str:
    try:
        d = date.fromisoformat(token)
    except ValueError:
        raise SystemExit(f"week_start が ISO 日付でない: '{token}'")
    if d.weekday() != 0:
        raise SystemExit(f"week_start は月曜であること: {token} は {d.strftime('%A')}")
    return token


def append(path: Path, fields: list[str], key: str, row: dict) -> bool:
    rows = list(csv.DictReader(path.open(encoding="utf-8"))) if path.exists() else []
    if any(all(r.get(k) == row[k] for k in key.split("+")) for r in rows):
        print(f"already recorded: {path.name} {row[key.split('+')[0]]}; append-only台帳のため上書きしない")
        return False
    new = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        if new:
            w.writeheader()
        w.writerow(row)
    return True


def quarantine(line: str, reason: str) -> None:
    """弾いた行を、リポジトリの中の追記型の記録へ残す（台帳本体には書かない）。同じ行は 1 回だけ。"""
    if len(line) <= MACHINE_LINE_MAX and MACHINE_LINE_RE.fullmatch(line):
        parts = line.split(",")
        row = {"rejected_at": NOW, "kind": parts[0], "week_start": parts[1] if len(parts) > 1 else "",
               "line": line, "reason": reason}
    else:
        # 自由記述が混じった行。公開の記録に原文も、原文を含む理由の文も残さない。照合用に長さと要約値だけ残す
        digest = hashlib.sha256(line.encode("utf-8")).hexdigest()[:12]
        row = {"rejected_at": NOW, "kind": "UNREADABLE", "week_start": "", "line": "",
               "reason": f"機械行の文字（英数字と _ . , -）以外を含むか長すぎる。原文は残さない（{len(line)} 字・sha256 先頭 {digest}）"}
    rows = list(csv.DictReader(REJECTED_PATH.open(encoding="utf-8"))) if REJECTED_PATH.exists() else []
    if any(all(r.get(k) == row[k] for k in ("kind", "line", "reason")) for r in rows):
        return
    new = not REJECTED_PATH.exists()
    with REJECTED_PATH.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=REJECTED_FIELDS)
        if new:
            w.writeheader()
        w.writerow(row)
    print(f"隔離: 弾いた行を {REJECTED_PATH} に残した（台帳本体には入っていない。この記録も取込のコミットに含めること）",
          file=sys.stderr)


def handle(line: str) -> None:
    parts = [p.strip() for p in line.split(",")]
    kind = parts[0]
    if kind == "CRYPTO_CTX":
        if len(parts) != 8:
            raise SystemExit(f"CRYPTO_CTX は 8欄が必要（受領 {len(parts)}欄）: {line}")
        row = dict(zip(CTX_FIELDS[1:7], parts[2:8]))
        for k, v in row.items():
            if v not in CTX_VOCAB[k]:
                raise SystemExit(f"{k}: '{v}' は閉じた語彙にない。許容値 {sorted(CTX_VOCAB[k])}")
        if append(CTX_PATH, CTX_FIELDS, "week_start",
                  {"week_start": monday(parts[1]), **row, "source": "chatgpt_app", "recorded_at": NOW}):
            print(f"recorded ctx: {parts[1]} driver={row['driver']} prev={row['prev_result']}")
    elif kind == "CRYPTO_PRED":
        if len(parts) != 6:
            raise SystemExit(f"CRYPTO_PRED は 6欄が必要（受領 {len(parts)}欄）: {line}")
        asset, direction, level, deadline = parts[2], parts[3], parts[4], parts[5]
        for k, v in (("asset", asset), ("direction", direction)):
            if v not in PRED_VOCAB[k]:
                raise SystemExit(f"{k}: '{v}' は閉じた語彙にない。許容値 {sorted(PRED_VOCAB[k])}")
        try:
            float(level)
        except ValueError:
            raise SystemExit(f"level は数値のみ: '{level}'（単位や記号を書かない）")
        try:
            date.fromisoformat(deadline)
        except ValueError:
            raise SystemExit(f"deadline が ISO 日付でない: '{deadline}'")
        if append(PRED_PATH, PRED_FIELDS, "week_start+asset",
                  {"week_start": monday(parts[1]), "asset": asset, "direction": direction,
                   "level": level, "deadline": deadline, "source": "chatgpt_app", "recorded_at": NOW}):
            print(f"recorded pred: {parts[1]} {asset} {direction} {level} by {deadline}")
    else:
        raise SystemExit(f"未知の行種別: '{kind}'（CRYPTO_CTX か CRYPTO_PRED のみ）")


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    for line in sys.argv[1].splitlines():
        if line.strip():
            try:
                handle(line.strip())
            except SystemExit as e:
                if e.code not in (0, None):
                    try:
                        quarantine(line.strip(), str(e.code))
                    except OSError as err:
                        print(f"隔離の記録を書けなかった（{REJECTED_PATH}）: {err}", file=sys.stderr)
                raise  # 弾いた行で止まるのは今までどおり（後ろの行は処理しない）
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
