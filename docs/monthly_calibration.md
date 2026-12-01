# 月次較正

月次較正は、Tactical Swing OS の過去約1か月分の `SIGNALS` と `EVALUATIONS` を集計し、翌月の暫定方針と重み変更案を確認するためのレビューです。

このフェーズでは、`models/weights.json` を自動更新しません。現在は評価データがまだ少ないため、成績に偶然の偏りが入りやすく、少数サンプルで売買ロジックや重みを自動変更すると判断が不安定になります。

当面は、月次レポートに「提案」として小さな変更幅だけを出します。closed評価が30〜50件以上たまってから、本格的な較正や自動適用の可否を検討します。

## 出力ファイル

- `reports/monthly/YYYY-MM-DD_monthly_calibration.md`
- `results/monthly_calibration.csv`
- `results/monthly_calibration.json`
- `models/weights.json`

## 見方

- `月次サマリー`: 全体の勝率、R損益、翌月モードを確認します。
- `資産別較正`: どの資産が相対的に良いか、悪いかを確認します。
- `Rank別較正`: A/B/NO_TRADE の判定が期待通りに働いているかを確認します。
- `Side別較正`: LONG/SHORT/NONE の偏りを確認します。
- `重み変更案`: あくまで提案です。`models/weights.json` は自動更新されません。

この処理は分析と仮想評価の集計だけを行います。実売買、発注、XM操作、Google Sheetsへの書き込み、GitHub Actionsからのgit pushは行いません。

## 月初の手順（2026-11-09 固定。10月はこの3つが全部抜けた）

GPT 判断の月次較正（`docs/monthly_calibration_YYYY-MM.md`）は、上の機械側レポートとは別物。手順を一つの入口にまとめた。

```bash
python tools/monthly_calibration_run.py --docs     # 先月。価格の取り直し → 遡及コーパス延長 → 数値 → 草稿
```

0. `src/fetch_market.py` で価格系列（`data/raw`。git に入っていない）を取り直す（2026-12-02 から。`--no-fetch` で飛ばす）。
   取れなかったときも草稿は出すが、先頭に注意書きが入る（どの資産が欠けたか・どの節が空か）。
1. `tools/retro_build_market.py --extend` で遡及コーパス（主役の機械判定）を先月末まで延ばす。
2. `tools/analysis/monthly_calib.py --month YYYY-MM` が、毎月同じ物差しで数値を出す
   （売買頻度 / SL率・SL幅÷ATR10・併走 atr_floor / regime / 主役 / 週次 crypto / invalidation の時系列 /
   併走観測 / win_prob 較正 / 介入の前後14日）。
3. 草稿を `reports/monthly/YYYY-MM_calibration_draft.md` と `docs/monthly_calibration_YYYY-MM.md`（無いときだけ）に書く。
   **数値の採否・ルール変更は書かない。** 「決定待ち」は人間が埋める。

誰が回すか: GitHub Actions `monthly_calibration.yml`（毎月1日 12:30 JST）が草稿を artifact に出す。
docs への PR は Codex の月次自動化 `tso`（毎月1日 12:30）が同じコマンドを回して作る（本文は人間が設定。
2026-10-01・11-01 は本文が仮置きのまま走って何もしていなかった）。自動化の本文は `--extend --docs` で呼ぶ。
延長は既定で行うので `--extend` は明示用の別名（2026-11-11 までは未定義の旗で、そのまま 12/1 を迎えると
exit 2 で草稿が出なかった）。延長そのもの（`tools/retro_build_market.py --extend`）は、2026-11-30 まで
pandas 3 で必ず落ちていた（主役を決める1行。全部が空の行に idxmax を掛けていた）。GitHub Actions は pandas 3 なので、
直す前に 12/1 を迎えると、**GitHub 側の草稿（成果物）**は 11/2 までのコーパスで出ていた。Codex の月次自動化は手元のマシンの
pandas 2.0.3 で動くので、docs へ PR される草稿のほうは延長できていた（同じ月の草稿が、作る場所で違う数字になるところだった。
§3 の一致率で 0.209 と 0.077）。前日に同じコマンドを手元で回して見つけた。
**月初の前日に、同じコマンドを2つの環境（CI と同じ版・Codex の自動化が使う Python）で1回ずつ試すこと**
（試したあとの data/retro と草稿は捨てる。手順は operations_runbook.md §1k）。ChatGPT 側の月次タスク
「較正する短期スイングモデル」は 2026-11-09 時点で有効一覧に無い（一時停止または削除）。

### 2026-12-01 の月次で分かったこと（2026-12-02 記録）

- **実際に動く時刻は、決めてある 12:30 ではない。** GitHub Actions の `monthly_calibration` は 19〜20時台（10/1 は 19:22、11/1 は 19:43。
  12/1 は翌 02:45 の時点でまだ始まっていなかった）。Codex の月次自動化は、10/1・11/1・12/1 とも 21:30。
  月次の草稿を手で作るのは、1日の 22:30 を過ぎても PR が無いときにする（12/1 は 15:30 に「動かなかった」と判断して手で作り、
  21:30 に自動化の草稿が2本目として入った。PR #258 と #260）。
- **草稿は、価格系列なしのまま作られていた。** 価格系列は git に入っておらず、GitHub Actions と Codex の月次自動化は、どちらも取ってきたばかりの
  作業ツリーで回す。#260 の草稿は、§1 の「申告SL幅÷ATR10」・§4 の機械判定・§5 の分類が空だった。上の手順 0 を足して直した。
- 同じ月の文書が2本になったら（`.md` と `.draft.md`）、読み比べて1本にまとめる。11月は、価格を取り直して作り直した1本に置き換えた（PR #263）。
- 前日の予行は、価格系列の無い作業ツリーで回し、出来た草稿の空の節を数える（operations_runbook.md §1k）。

