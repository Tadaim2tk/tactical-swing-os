# Tactical Swing OS — Operational Runbook

> このドキュメントは「研究OSを毎日どう運用・確認するか」の一次手順書です。
> コードの仕様ではなく、人間（主任研究員）が迷わず運用するための背骨です。

## 0. 最重要前提（毎回思い出すこと）

本システムの目的は「**AIの意味ベクトル的な文章判断能力を従来のテクニカル分析に組み込み、
ナラティブ評価を記録し、自己改善を繰り返してスイングトレードの予測精度を高める**」こと。
実売買・発注をしないのは手段の制約であって、「予測精度で勝つための道具」という目的は
変わらない（2026-07 ガバナンス改定で目的を復元。[governance_reform_2026-07.md](governance_reform_2026-07.md)）。

- **実売買・発注・XM/証券会社操作はしない**（不可侵）。Dashboard・レポート・提案は分析出力。
- weights の**本採用（active昇格）は人間承認（PRマージ）必須**。shadow weights の自動計算・
  記録は日次で行ってよい（実推奨には影響しない）。
- 主KPI は**予測精度の改善**（Brier / prediction calibration / net R）。EVALUATIONS 蓄積件数は
  精度計算の分母となる補助指標であり、それ自体は成果ではない。
- 統計的な**採用判断**はデータを待つが、**実装はデータを待たない**。shadow / inactive で先に
  実装し、データが揃い次第ゲートが自動で開く構造を標準とする。
- 監査・ガード・健全性レイヤーは既に十分にある。**新しいガードの追加は、既存ゲートを
  1つ緩和・統合するのとセットでのみ可**（アンチ停滞ルール）。

---

## 1. 自動実行スケジュール（JST）

GitHub Actions が毎日この順で走る（UTC cron を JST 換算）。

| 時刻(JST) | workflow | 役割 |
|---|---|---|
| 06:50 | news_narratives | ニュース取得・ナラティブ分類 |
| 06:55 | daily_cycle | 市場取得 → シグナル生成 → 評価 → レポート → Sheets同期 |
| 07:05 | reevaluate_pending | 未決着シグナルの継続再評価 |
| 07:10 | **dashboard** | 全レイヤー生成 → **Dashboard公開(GitHub Pages)** |
| 07:20 | narrative_lookahead_audit | ナラティブの未来情報混入監査 |
| 07:30 | adversarial_review | 提案レイヤーの横断敵対監査 |
| 14:40 | atr_reference | 朝の判断が読む ATR10 の表を作り直す（§1j。2026-11-27〜） |
| 土 12:10 | weekly_review | 週次レビュー |
| 1日 12:30 | monthly_calibration | 月次較正（機械側レポート + **先月の GPT 判断の草稿** `tools/monthly_calibration_run.py`。2026-11-09〜） |

> dashboard workflow は内部で各監査も再生成してから公開するため、07:10 時点の
> Dashboard は自己完結している。07:20/07:30 の単独監査workflowは追加のartifact生成。

確認は基本 **公開Dashboard** を見る: https://tadaim2tk.github.io/tactical-swing-os/

---

## 1b. ChatGPT側の定期タスク（JST）

GitHub Actions とは別に、ChatGPT のスケジュール実行が判断そのものを生む。
**正本は必ず `prompts/` に置き、タスク本文と同時に改定する**（片方だけ直すと乖離が静かに残る）。
下表は 2026-09-03 に実査し、2026-09-05 に全件を数え直した結果（アクティブ5・一時停止16・完了2＝計23）。

### アクティブ

| 時刻(JST) | タスク名（ChatGPT上の表記） | 正本 | 着地先 |
|---|---|---|---|
| 毎日 07:00 | TSO Daily Signal Log v2 | `prompts/tso_daily_signal_log.md` | `data/signal_log.csv` ほか |
| 土 12:00 | レビューする短期スイングモデル（TSO週次レビュー） | `prompts/tso_weekly_review.md` | 会話のみ（REVIEW_LOG の取込先は未整備） |
| 日 20:30 | Weekly Sunday crypto-theme dashboard | `prompts/tso_weekly_crypto_context.md` | `data/crypto_context_weekly.csv` / `data/crypto_predictions_weekly.csv` |
| 1日 12:30 | 較正する短期スイングモデル（月次較正） | `prompts/tso_monthly_calibration.md` | `docs/monthly_calibration_YYYY-MM.md` |
| 月 | 週次決算ウォッチ（監視9銘柄） | （TSO対象外・日本株監視） | 会話のみ |

### 取込の担当（2026-11-12 更新）

日次の出力（毎日 07:00 のタスク）を台帳へ入れる経路は二つある。主が動いていれば予備は何もしない。

| 順 | 担当 | 時刻(JST) | 道具 | 状態（2026-11-12） |
|---|---|---|---|---|
| 主 | Codex の自動化 tso-2 | 毎日 08:00 | read_thread → `src/ingest_daily_log.py` と記録ツール | 11/12 に動いた。read_thread が本文そのもの（17,915 文字）を返し、#212 で取込。11/10・11/11 は参照しか返らず読めなかった |
| 予備 | Claude の定期タスク「TSO 日次取込」 | 毎日 09:40 と 12:40 | Chrome の会話 API → `tools/ingest_from_export.py`（docs/daily_log_ingestion.md 経路3） | **止めてある**。権限モードが既定のままで、走らせると最初のコマンドで承認待ちになる（下記）。人間がモードを選んだら有効に戻す |

経緯: Codex は 2026-10-28 のレポートから本文を読めなくなり（changelog (22)）、11/3〜11/11 のぶんは Claude の
セッションが会話 API 経由で手で入れた（#205・#209・#210）。11/12 の出力は Codex が読めた。直近3日を会話 JSON で
数えると、本文中の部品タグは 11/10 が `<Cite>` 4、11/11 が `<Cite>` 7、11/12 が 0 で、描画方式の印 `model_dil_v2` は
3日とも付いている。「部品タグが1つも無ければ読める」と合うが、読めた日は1日だけで原因は確定していない
（changelog (22) の 11/12 追記）。出典の部品が1つ戻るだけでまた読めなくなる見込みがあるので、予備と警報を残す。
**毎朝見るもの**: Codex の証跡（Codex 側の作業ツリーの `inbox/<日付>/provenance.json`）の `transport` が
`read_thread actual full text` か、`status` が `retrieval_blocked` か。予備は主の後に動く（主の PR は 08:40 ごろにマージされる）。同じ日を
二重に出さないよう、予備は main の台帳と、開いている取込 PR（`codex/`・`claude/tso-ingest-` で始まるブランチ）の両方を
見てから動く。

台帳が2日続けて増えなければ **daily_cycle が赤になる**（§1g。2026-11-11 追加）。Dashboard の鮮度レイヤー
`gpt_signal_ledger` も stale になる。予備が止めてある間、赤になったときに埋めるのは人間か Claude のセッション
（`tools/ingest_from_export.py`。欠けた日はまとめて入る。出力は ChatGPT の会話に残っているので、遅れても失われない）。
月次は Codex の自動化 `tso`（毎月1日 12:30、ローカルのスクリプトだけで動く）。

定期タスクの権限モード（2026-11-11 の試運転と 11/12 の実績で確認）:

- 権限モードは**タスクごと**に持つ。人間がタスクの編集画面（Scheduled → タスク → 鉛筆 → 指示文の欄のメニュー）で選ぶ。
  Claude は変えない（権限の設定は人間が決める）。選ぶなら Auto（確認なしで進み、実行前に自動の見張りが中身を確かめる）。
- 設定が入ったかは、アプリが持つタスク定義（`scheduled-tasks.json`）のそのタスクに `permissionMode` があるかで分かる。
  「TSO 日次取込」には 11/12 時点で無い（= 既定）。同じ日に別のセッションが作ったタスクには、作成元のモードが
  記録されていた（`permissionModeCarried`）。引き継がれる条件は確かめていない。11/11 に「引き継がれない」と
  書いたのは、この1本だけを見た言い過ぎだった。
- 既定（毎回確認する）のままだと、最初のコマンド（`git fetch`）で承認待ちになって進まない。
- 承認待ちで止まった回が残っていると、次の回は飛ばされる（理由は `per_task_limit`）。止まった回は、そのセッションを
  開いて承認するか停止する。
- **止まった回は「終わらない」ので、完了通知は来ない。** 11/12 は 07:50 の回が 13 時間止まったまま 12:40 の回が
  飛ばされ、人間が指摘するまで誰も知らなかった（完了通知を頼りにしていた）。止まっているかは定期タスクの一覧の
  `waiting` に `run_needs_input` と出る。予備が動かないことは、主が動いている日には台帳からは見えない。
- 走るのは Claude アプリが開いていて Mac が起きている間だけ。寝ていた回は、起きたときに直近の1回だけやり直される。

### 一時停止中（16本）— 放置されているもの

TSO関連で、再開の可否を判断すべきもの:

| タスク名 | 設定 | 判断（2026-09-05 に本文を確認） |
|---|---|---|
| TSO Daily Signal Log | 毎日 | v2 の前身。**停止のままでよい**（v2が現役） |
| Weekly Saturday crypto-sentiment dashboard | 2026-07-04 最終 | 日曜版に統合済み。**停止のままでよい** |
| Observation Review | 毎週 21:30 | **停止のままでよい（供給元が死んでいる）**。過去7日分の「TSO Daily Signal Log(v1)」と「Daily Market Observation」の出力を材料にする設計だが、その2本とも停止中。機能は土12:00の週次レビューが引き継いでいる（しかも会話ログでなく台帳CSVを直接読む、より良い設計） |
| Weekly Archive Pack | 毎週 22:15 | **停止のままでよい**。Observation Review の出力を「Codexに貼るプロンプト」に整形してObsidian/GitHubへ反映させるためのもの。PROTO-0001 / Issue #27 / Idea Freezer という旧設計語彙に依存。ただし**これが止まったことで副作用がある**（下記§1c） |
| Daily Market Observation | 2026-06-27 最終 | 上記2本の供給元。旧Observationループ本体。`data/observation_log.csv` も1行しか無く、ループ自体が既に死んでいる |
| Provide daily asset regime analysis | 2026-06-04 最終 | 旧系列 |
| Rebalance portfolio quarterly | 2026-07-01 最終 | TSO対象外（長期ポートフォリオ） |

残り9本はTSO以前の系列。USDJPY系4本（Analyze USDJPY / Weekly USDJPY hybrid model review /
Run USDJPY daily diagnostic / Check USDJPY strong entry signals、いずれも2026-05〜06で停止）と、
2025年12月前後で止まっている5本（Check for strong lagging-asset buy signals /
Weekly Saturday crypto-news initial analysis / Weekly Sunday crypto-news final analysis /
Check strong assets morning / Check strong assets）。
内訳の合計: 表7本 + USDJPY 4本 + 旧系列5本 = 16本。

### 完了（2本）

SOXX Read Review（2026-07-07）/ Provide strong asset update（2025-12-05）

### 実査で分かったこと（2026-09-03）

1. **会話スレッドの題名をタスク名と取り違えない**。サイドバーの
   「Crypto market update: macro vs regulation dynamics」はタスクではなく、
   日曜タスクが生成した会話の題名だった。廃止しかけた（changelog(14)）。
2. **月次較正タスクは存在した。停止されていただけだった。**
   「較正する短期スイングモデル」（毎月1日12:30、最終実行 2026-08-01）が一時停止中だった。
   9/1 に月次較正が動かなかったのはタスクが無かったからではなく停止されていたから。
   → 本文を全面改定して再開した（次回 10月1日）。
   **一度「存在しない」と報告したのは実査の読み取りミス**（下記4）。
3. **土12:00の週次レビューに正本が無かった** → `prompts/tso_weekly_review.md` に写した。
   写す過程で本文側の課題が3つ見つかっている（同ファイルの「既知の課題」節）。
   うち1つは**「決着nが5未満は判定不能」が行数の閾値でクラスタ数を見ていない**こと。
4. **一覧の読み取りには全 article を列挙すること**。`get_page_text` は最初の1件しか返さず、
   一時停止中を「1本」と誤読した（実際は16本）。実査するときは
   `[...document.querySelectorAll('article')].map(...)` で全件を数える。
5. **この表に無いChatGPTタスクは作らない**。着地先の無い定期実行は、検証もできないまま
   人間の判断だけに影響する。新規に作るときは正本と着地先を同時に用意する。

## 1c. 週次レビューには耐久的な着地先が無かった（2026-09-05 判明・同日修正）

土曜の週次レビューは2系統あるが、**どちらも残らない**。

| 系統 | 出力先 | 寿命 |
|---|---|---|
| ChatGPT 12:00「レビューする短期スイングモデル」 | 会話のみ | ChatGPTの会話が残る限り |
| GitHub Actions 12:10 `weekly_review` | `results/weekly_review.csv` / `reports/weekly/*.md` | **どちらも .gitignore 済み**。実体はCI artifact のみで、retention-days の指定がゼロなので**既定の90日で消える**。2026-09-05 から1週1行を `data/weekly_review_log.csv` に追記（dashboard の鮮度はこちらで見る。§3.1） |

つまり `best_module` / `next_week_mode` / `missed_r` といった週次でしか作られない値は、
90日より前のものが既に取り出せない。これは監査 P1-7「一次データの時限消失」と同じ構造で、
週次レビューにも同じ穴が空いていた。

**過去には残っていた**: `data/prediction_log_archive/` に 2026-06-20〜2026-07-05 の
GPT出力（日次シグナルログ・週次レビュー・crypto週末レビュー）が手動アーカイブされている。
**2026-07-05 で止まっている**のは、これを作っていた「Weekly Archive Pack」を
同時期に停止したためと考えられる。つまり**GPTの散文出力は7月上旬から誰も保存していない**。
台帳CSVは構造化された行を保つが、判断の理由・因果モデル・主役の申告根拠は文章側にしかない。

対策の候補（未着手・要判断）:
1. ~~`weekly_review` workflow に、`results/weekly_review.csv` を
   `data/weekly_review_log.csv` へ追記コミットする段を足す~~ → **2026-09-05 実装済み**（PR #143）。
   ただしこの台帳は **week_start ごとに初回だけ保存する**ため、
   「その週を最初に集計した土曜時点の観測」であって最終成績台帳ではない
   （実行時点では多くの判断が awaiting_horizon）。最終成績が要るなら
   revision / as_of を持つ別設計が要る（監査 2026-09-06 の仕様確認事項）
2. route-3 取込のときに、その日のGPT本文を `data/prediction_log_archive/` へ保存する手順を足す
3. 全workflowに `retention-days` を明示する（90日→最大値）。応急策にすぎない

---

## 1d. invalidation_check の申告漏れ（2026-09-09 判明・同日に検出を実装）

`invalidation_check` は 2026-09-07 に入れた欄で、契約は
**「fired になるか5営業日を過ぎるまで、未決着の方向あり判断すべてを毎日聞き直す」**
（`prompts/tso_daily_signal_log.md`、#157 Codex P1）。

2026-09-09 の取込で、GPTの申告は8件、台帳上まだ窓の内側にいたのは13件だった。
落ちていたのは 9/2 BTC・9/2 WTI・9/3 GOLD・9/3 NASDAQ・9/4 GOLD の5件。
**同じ 9/3 でも WTI は申告され GOLD と NASDAQ は落ちている**ので、
日付での足切りではなく銘柄単位の取りこぼしである。

これが放置されると、この欄で測りたい発動率の**分母が黙って縮む**。
発動しなかったのか聞かれなかったのかが、台帳を見ても区別できない。

対策: `tools/record_signal_extras.py invalidation` が、台帳と
`data/invalidation_checks.csv` だけを見て未申告の未決着判断を数え、
漏れがあれば stderr に `!! 申告漏れ:` を出す。**警告であって取込は止めない**
（append-only 台帳なので、止めても申告された分まで失われるだけ）。

窓の判定は契約側に合わせて平日カウント（`WINDOW_BUSINESS_DAYS = 5`）。
採点表の `result_5d` は使わない — UTC同日ラベルのバーを確定扱いしない防御
（#137 Codex P2）のぶん、朝の取込時には窓が実際より長く見えるため。

警告が出たときの手順:
1. 落ちた signal_id が本当に未決着か台帳で確認する
2. 未決着ならChatGPT側に聞き直し、返ってきた値だけを追記する
3. **こちらで `unknown` を代入して埋めない。** GPTが言っていない値を
   台帳に入れると、申告漏れの記録そのものが消える

### 最終日の発動が1行欄から落ちていた（2026-09-21 判明）

GPTは各判断を5営業日目の朝で1行欄から外していたが、**5本目の値動きを観測できるのは
その翌朝の確認が最初で最後**。本文の検証節には最終判定が書かれているのに台帳へ届かず、
`20260909_USDJPY_SELL`（9/16 に 156.31 まで上昇）と `20260912_BTC_SELL`（9/18 に 80850 を
上抜き）の fired が落ちていた。本文の明言を転記して回収し、fired は累計5件。
**5件中2件が最終日の発動**なので、放置すれば発動率は4割低く出ていたことになる。

突合の窓は「5本目の翌日の確認まで開ける」。警告が出たら、まずその日の本文の
「前回判断の検証」に signal_id 名指しの最終判定が無いか探す。あればそれを転記する
（GPT自身の明言であって推測ではない）。無ければ警告をそのまま残す。

### 初の fired 2件（2026-09-09 に遡って回収）

聞き直して回収した5件のうち2件が `fired` だった。**発動記録はこれが初めて**である。

| signal_id | entry_touched | r_close_1d | invalidation の条件 |
|---|---|---|---|
| `20260903_GOLD_BUY_REVERSAL` | True | +1.76 | `4340_break_or_US10Y_reacceleration` |
| `20260904_GOLD_BUY_PULLBACK` | False（窓が開いたままなので暫定） | -1.19 | `4440_break_or_US10Y_reversal_above_4.82` |

ここから、この欄を集計するときの注意が2つ出る。

**1. `entry_touched` と一緒に読まないと、発動が2種類混ざる。**
9/4 GOLD は Entry に届いていない。**建っていない判断が壊れても、手仕舞う玉が無い。**
「シナリオ崩壊で降りたら助かったか」を測りたいなら、分母は
`fired かつ entry_touched` に限る。ここを混ぜると、そもそも参加しなかった分が
「早期撤退が効いた」側に計上され、退出ルールの効き目が水増しされる。

**2. 毎日聞くことの価値は、網羅性だけでなく発動日が入ることにある。**
この2件は 9/3・9/4 の判断を 9/9 にまとめて聞いたので、
**いつ壊れたのかが5日幅でしか分からない**。降りた値段が決まらないので、
損益の比較には使えない。毎日聞いていれば、最初に `fired` が付いた `check_date` が
そのまま発動日（±1日）になる。10月の較正で使えるのは、日次で聞き始めた
2026-09-09 以降に発動したぶんだけである。

---

## 1e. 押し目が来ないときに入る規則（2026-09-09 人間承認・併走観測）

`no_fill` は32件あるのに何を逃したかが記録されておらず、Entry規則の良し悪しを
測れていなかった。`forgone_r` を足して測ったところ:

| | 件数 | 合計R |
|---|---|---|
| 約定した | 110 | **−6.53** |
| 約定しなかった | 32 | **+24.53** |

**方向は当たっているのに参加できていない。** 強く当たった日は価格が走って帯へ戻らず
不参加、判断が弱い日は価格が戻ってきて約定する。**Entry規則が「当たった判断ほど
落とす」側に働いていた**（逆選択）。

規則: **判断日ラベルのバーの終値までに帯へ来なければ、その終値で成行**。
対象は **NASDAQ / BTC / USDJPY** のみ（未約定ぶんの方向Rが正で厚い3資産）。
WTIは −3.04R で唯一の逆なので入れない。既に損切り水準の向こう、または目標を
過ぎている場合は追わない。

**既定の執行規約は変えていない。** `r_result` は押し目待ちのまま計算し、追った場合を
`chase_r` に別置きして併走させる。理由は、過去データでの改善が小さいから:
母集団を「朝に指値を出したもの」に揃えると（rank A/B かつ risk_pct>0）、
待ち本数1が50件で **+2.01R・平均+0.040R**、押し目待ちのままなら −1.05R。
**待ち本数×追う下限の総当たりで選んだ最良値であり、min-P補正をすれば残らない大きさ**。
前向きに測って10月の較正で判断する。

### TP1で半分だけ降りる（2026-09-09 人間承認・併走観測）

同じ窓で「TP1をどれだけ追い越したか」を測ると、**約定した118件のうち46件が
TP1を中央値 1.14R ぶん超えて伸びていた（合計55R）**。未約定側の17.1Rより大きい。
「大相場に乗れない」の主因は、入れないことより **TP1で降りてしまうこと**だった。

規則: **TP1で半分だけ降り、残りを時間決済（6本目の終値）まで持つ。** 全資産が対象。
TP2は使わない（人間の指定は「残りを時間決済まで持つ」であって二段目の利確ではない）。

| | 合計R |
|---|---|
| TP1で全部降りる（現行） | **−6.53** |
| 半分降りて残りは元のSLのまま | **+3.39** |
| 半分降りて残りは建値で降りる | +0.31（不利側）〜 +3.16（有利側） |

110件のうち**差が出るのはTP1を踏んだ28件だけ**で、その合計差が +9.92R。
**20件が改善・8件が悪化**（最悪 −1.00R）。上位3件を除いても +6.54R 残るので、
外れ値で作られた数字ではない。資産×7日超で束ねると9クラスタ中6つがプラス。

残りに置く損切りは、**元のSLのままにする**。建値へ上げる版は日足では測れない:
TP1を踏んだ足の値幅が建値まで被っている日は「TP1が先か戻りが先か」が決まらず、
同じ足の順序不明を不利側に倒す規約では残りが0になる（#168 Codex P2）。
その差はWTIの3件・2.86Rで、有利側に倒せば +3.16、不利側なら +0.31。
元のSL版にはこの曖昧さが無い（SL未到達はTP1判定の前に確認済み）。
最初に「3.39 vs 3.16 でどちらでもよい」と書いたのは、有利側だけを見た誤り。

効いたのは **WTI +6.89（10件）・GOLD +2.89（10件）** で、BTC −0.67・NASDAQ −0.21。
押し目を追う規則が効いた3資産（NASDAQ/BTC/USDJPY）とほぼ逆で、
**トレンドの出る商品では伸ばす方が、上下する資産では入る方が効く**という形になっている。

**既定の執行規約は変えていない。** `r_result` はTP1全決済のままで、
`half_exit_r` / `half_exit_be_r` に別置きして併走させる。理由は、
**この仮説を見つけたのと同じデータで検証しているから**（in-sample）。
分岐した28件・9クラスタは結論を出すには薄い。10月の較正で前向きぶんを見る。

### SL幅を ATR10 以上に広げた場合（2026-10-23 人間承認・併走観測）

> **2026-11-03 人間決定: プロンプトの下限として採用（changelog(20)）。** あわせて「XM最小ロットの実損≤3,000円」を
> 判断条件から外した（ロットと損失上限は人間が発注時に決める）。貼り替え後は `atr_floor_widened` が
> False に転じ、`sl_width_vs_atr.py` の中央値が 1.0 以上になるはず。ならなければ GPT が守っていない。

SL幅 ÷ ATR10 の中央値が 6〜8月 1.71 → 9/16 以降 0.57 に落ち、9/17 以降に約定した6件中5件が
SL になっていた（`docs/sl_width_2026-10-23.md`）。主因は GPT が SL を価格比で半分以下に
狭めたことで、相場の値幅はほぼ横ばい。

規則: **SL幅 = max(申告の SL幅, 1×判断時の ATR10)。Entry帯と TP1 は申告のまま。** R は広げた幅で測る
（risk_pct 一定なら玉が小さくなるのと同じなので、資金ベースでは比較できる）。
`atr_floor_status` / `atr_floor_r` / `atr_floor_widened` に別置きし、`r_result` は変えない。

最初の測定: 全期間 −3.45R → +4.95R（124件、SL 44 → 33）。9/16 以降は −5.47R → −2.38R（SL 5 → 2）。
揺れ負けは減るが方向の誤りは残り、当たった日の R は薄まる。**案1（プロンプトに SL の下限）は、
この列が溜まってから次の較正で決める。**

### まだ手を付けていない

- 2026-10 の月次較正は 11/3 に実施（docs/monthly_calibration_2026-10.md）。§8 の決定は人間待ち
  （SL幅の下限 1×ATR10、3,000円上限、B級記帳の6項目、観測欄2行の削減、週次 crypto の記録を Codex へ）。
- 月初の手順は `tools/monthly_calibration_run.py --docs` に固定した（2026-11-09。docs/monthly_calibration.md）。
  Codex の月次自動化 `tso` の本文は人間が設定する必要がある（10/1・11/1 は仮置きのまま空回り）。

`invalidation_check` が `fired` になった判断を、その時点で降りた場合と
5営業日持った場合で比べること。9/9から日次で発動日が入り始めたので、
**10月には「シナリオ崩壊で降りる」が正しかったかを初めて測れる**。

---

---

## 1f. 売買頻度の監視（2026-11-02 導入）

注文(rank A/B 行)が 8月78 → 9月25 → 10月5 と落ちたのに、11/2 に人間が指摘するまで誰も数えていなかった。
`tools/throughput_watch.py` が daily_cycle(06:55 JST)で毎日、直近14日を前56日と比べる。

- **ALERT**: 見立て(資産×方向の並びの始まり)が14日で3本未満＝週1本以下、または注文も見立ても基準の
  半分以下、または WARN が14日続いた。**daily_cycle のジョブが赤になる**。
- **WARN**: 注文か見立てのどちらかが半分以下、または見立てが4本未満。`::warning::` だけ。
- 読む場所: **Dashboard の先頭ピル「売買頻度」とカード「売買頻度(試行回数)」**（2026-11-03 追加）、`reports/throughput_watch.md`（Actions の artifact）、`data/throughput_watch.csv`（1日1行）。
- 遡ると WARN は 9/16、ALERT は 9/29 に出ていた。8/17〜26 にも ALERT 区間がある（注文は37〜41行あったが
  見立ては0〜2本。同じ見立ての書き直し）。
- 介入日（`config/interventions.json`）の前後14日の表が同じ報告に出る。**プロンプトを変えたら14日後に
  この表を見る**。月次較正を待たない（2026-10 の月次は行われず、(13)〜(17) の評価が宙に浮いた）。
- 診断と提案: docs/signal_drought_2026-11-02.md。

## 1g. 台帳の鮮度（取込が止まっていないか。2026-11-11 導入）

取込の経路（ChatGPT → 台帳）は外の道具に依存していて、黙って止まる。2026-10-28 のレポートから Codex が
ChatGPT の本文を読めなくなり、台帳は 10/27 で止まって 10/31 朝まで、次に 11/2 で止まって 11/9 朝まで
増えなかったが、daily_cycle は緑のままだった。§1f の監視は
台帳の最終日を基準に数えるので、台帳が止まると一緒に止まって何も言わない。

`tools/ledger_freshness.py` が daily_cycle(06:55 JST)で毎日、**今日（JST）から**台帳の最終日までの日数を数える。

| 遅れ（今日 − 台帳の最終日） | 判定 | 意味 |
|---|---|---|
| 1日以下 | OK | 06:55 の時点では当日の出力（07:00）はまだ無い。前日分まで入っていれば正常 |
| 2日 | WARN（`::warning::` だけ） | 1日ぶん取り込めていない。取込は欠けた日をまとめて入れるので、次の回が拾えば戻る |
| 3日以上、または台帳が無い・読めない | **ALERT（ジョブが赤）** | 2日続けて取り込めていない = 経路が壊れている。読めない（権限・文字コード・CSV の壊れ）も同じ扱い |
| 確認のスクリプトが異常終了した | **ジョブが赤**（`ledger freshness could not run`） | 警報そのものが動いていない。警告で流さない（#211 Codex P2） |

赤になったら見る順: (1) Codex の自動化 tso-2 の報告（`retrieval_blocked` と言っていないか）と、開いたままの取込 PR
(2) Claude の定期タスク「TSO 日次取込」（予備。有効か・承認待ちで止まっていないか。§1b）
(3) ChatGPT の定時タスクがその日の出力を出しているか。直すまで毎日赤のまま（偽の緑にしない）。
手で埋めるときは docs/daily_log_ingestion.md 経路3（`tools/ingest_from_export.py`）。

実際に止まった2回に当てると:

| 台帳が止まった日 | 復旧した朝 | WARN が出る朝 | ALERT が出る朝 | 早まる日数 |
|---|---|---|---|---|
| 10/27 | 10/31（10/28・10/29 のぶんを #195 で） | 10/29 | 10/30 | 1日 |
| 11/2 | 11/9（11/3〜11/8 のぶんを #205 で） | 11/4 | 11/5 | 4日 |

---

## 1h. 定期実行の push が弾かれたとき（2026-11-25 判明・同日修正）

main へ直接 push する定期実行は5本ある（daily cycle・news narratives・narrative reliability・weekly review と、
2026-11-27 に足した atr reference。この節を書いた 11/25 の時点では前の4本。
専用鍵の例外経路）。daily cycle と news narratives は cron では5分ずれているが、GitHub は定期実行を数時間遅らせ、
2本を同じ分にまとめて始めることがある。どちらも約40秒で終わる。

**2026-11-25 に起きたこと。** 2本が 13:37:00 と 13:37:05（JST）に始まり、同じ秒に push した。先に入ったのは
news narratives で、daily cycle は `cannot lock ref 'refs/heads/main': is at … but expected …` で弾かれた。
push は1回きりで、弾かれたあと取り込み直す手順が無かったので、その日の夜間の台帳（採点・執行シミュレーション・
市場コンテキストの写し・売買頻度の記録・機械生成シグナル）は main に入らず、ジョブは赤で終わった。
そのあとの定期実行（評価・ダッシュボードなど）は、その日の台帳が無い main を読んだ。

- 気付いたのは 19:59（6時間あと）。同じ run を再実行し、20:02 に台帳が main に入った（`d678880`）。ダッシュボードは
  そのあと作り直した。
- **その日の行は、ふだんより遅い時刻の価格で作られている。** 定期実行はふだん 9〜14時台（JST）に走る。
  市場コンテキストの写しには作った時刻が残る（`generated_at_jst` が 20:02:41）。機械生成シグナル
  （`data/generated_signal_log.csv`）には時刻の列が無い。11/25 の再実行では VIX が当日の日付の行になった
  （ふだんの時刻なら前日の足まで）。GPT の判断の台帳（`data/signal_log.csv`）は取込で入るので、影響を受けない。
- **Sheets には、弾かれた回の行も残っている。** 同期は push より前の手順なので、13:37 の回が MARKET_SNAPSHOT 5行・
  SIGNALS 7行・EVALUATIONS 7行を入れ、20:02 の回が鍵の違う行（6・7・7行）を足した。リポジトリに無い行が
  Sheets に数行ある。正はリポジトリ。

**直し（同日）。** push を `tools/ci_push_main.sh` にまとめ、どの実行もそれを呼ぶ（試験 `src/test_ci_push_main.py` の `PUSHERS`）。

| 場面 | 動き |
|---|---|
| push が弾かれた | 取り込み直して（`git pull --rebase --autostash`）やり直す。最大5回、あいだは 5・10・15・20秒 |
| 取り込みが衝突した（同じファイルの同じ場所を別の実行が書き換えた） | やり直さずに赤。機械がどちらかを選ばない |
| 5回とも弾かれた | 赤。`This run's data is NOT on main` と書く |

鍵は push の直前に書き、直後に消す（取り込みや待ちのあいだは置かない）。narrative reliability は、取り込み直さずに
push して失敗を警告で流す作りだったので、同じスクリプトに寄せた（この手順が add するファイルは `.gitignore` の対象で、
2026-11 時点では毎回「変更なし」で終わり、push まで来ていない）。試験は `src/test_ci_push_main.py`。

**daily cycle が push の失敗で赤になったら、その日のうちに同じ run を再実行する**（`gh run rerun <run-id>`）。
市場コンテキストの写しは、日をまたぐと埋められない（当時の値を作り直すと、あとの情報が混ざる）。再実行は最初から
やり直すので、二重には入らない（弾かれた回のコミットは main に無い）。

## 1i. 進行中の擬似取引の含みと、週末の読み（2026-11-27 導入）

Dashboard の執行シミュレーションは、**決着した擬似取引の合計だけ**を出していた。進行中の取引は件数しか出ない。

**2026-11-23 の週に起きたこと。** 前の週の下げで当たった売りを出し続けたところへ、11/23（月）の急反発と
11/26（木）の上昇が来た。この週に決着したのは 13 件で +2.8R。同じ時点で、進行中の 34 件は −11.5R の含み損を
抱えていた。画面の合計は増えていたので、週は良く見えた。含み損は、5営業日後に時間決済で確定するまで
どこにも出ない作りだった（負けの週が、終わってから1週間後に見える）。

**直し（同日）。** 進行中の擬似取引を、いまの値で測って出す（`src/open_book.py`）。

- 読む場所: **Dashboard の先頭ピル「今週の変化(擬似執行・確定＋含み)」**と、カード「SL/TP執行シミュレーション」の
  「進行中の擬似取引を、いまの値で測ると」（含み・確定＋含み・今週の変化・資産ごとの表）。
- 週末に一度に読むには:

  ```bash
  python src/fetch_market.py                    # 価格(data/raw は git 管理外)を先に取る
  python tools/analysis/weekly_readout.py       # 直近4週。--weeks で変える
  ```

  週ごとの「確定＋含み」の変化（うち確定ぶん）、判断した週ごとの注文の内訳、いまの建玉（資産ごと）、
  その週に決着した行、日ごとの曲線が出る。取引しない資産（DXY・US10Y）は分けて出る。

数え方（`src/open_book.py` の冒頭に同じものがある）:

| 言葉 | 中身 |
|---|---|
| 建玉 | 執行シミュレーションで約定済み（`fill_price` あり）で、まだ決着していない（`status=open`）行 |
| 含みR | 向き ×（最新の日足の終値 − 約定価格）÷ `risk_unit`。**確定した結果ではない** |
| 確定＋含み | その日までに決着した行の `r_result` の合計 ＋ その日の建玉の含みR |
| 週の変化 | その週（月曜〜日曜）の最後の日の「確定＋含み」− 前の週の最後の日の値 |

読むときの注意:

- **含みRは、行を全部足した数字**。同じ見立てを毎日出し直した日数ぶん重なる（11/21（土）と 11/22（日）に出た
  売り 10 行は、どれも 11/23（月）に約定していて、同じ値動きを2回ずつ数えている）。見立て単位の読みは
  `tools/analysis/intervention_review.py`。
- 最新の足は形成途中のことがある。執行シミュレーションは形成途中の足では決着させないので、SL を越えた足を
  抱えた建玉の含みRは −1R より悪く出ることがある。次の更新で決着として確定する。
- 価格が読めなかった日は「未計算」と出る（0 とは書かない）。ダッシュボードの job が価格を取れなかったとき。
- **週の途中で読んだ数字は、途中の値。** 2026-11-23 の週は、11/27（金）13:45 JST に取った価格で −8.41R（取引する資産）と読んだ。
  週が閉じた数字は **−5.23R**（確定 +1.10R・週末の含み −6.28R。全資産では −5.48R）。金曜の足が閉じるまでに含みが戻り、そのあと
  週のうちに決着した行が4つ増えた（−1.37R）。11/27 の記録のまま、確定した足で測り直すと金曜の終わりで −5.42R なので、差は価格を取った
  時刻による。**次の読みの最初に、前の週が閉じた数字を読み直して、前の文書に追記する**（`docs/weekly_readout_2026-11-27.md` の追記が例）。
- 先物の4資産は、限月の切替をまたいだ行の結果が段差のぶんずれる。切替のあった週は `tools/analysis/contract_roll.py` も読む（§1l）。
- 価格や幅が読めない建玉は含みに入れず、件数を「測れない」として出す。
- **比べる2つの日（その週の最後の日と、前の週の最後の日）のどちらかに測れない建玉があれば、週の変化は出さない**
  （「比べられない」と出る）。その建玉の含みが片方にだけ入らず、変化の符号まで変わりうる。確定ぶんの変化は出る。
- 観測だけ。採点・提案・配分に入る数は変えていない。試験は `src/test_open_book.py`。

## 1j. 朝の判断に渡す ATR10 の表（2026-11-27 導入）

日次の本文は 2026-11-04 から「SL幅は 1×ATR10 以上」を求めている。ところが 11月の本文は、27 日のうち 20 日で
「ATR10 を計算できない（10日ぶんの四本値を取れない）ので SL は暫定」と書き、10 日はそれを A級にしない理由に挙げていた
（[weekly_readout_2026-11-27.md](weekly_readout_2026-11-27.md) §7.3）。規則だけがあって、計算の材料が渡っていなかった。
所有者が 2026-11-27 に「渡す」と決めた。

- **表**: `data/atr10_reference.csv`。1資産1行で `asset, as_of, close, atr10, atr10_pct, updated_at_utc`。
  朝の判断が読む場所は `https://raw.githubusercontent.com/Tadaim2tk/tactical-swing-os/main/data/atr10_reference.csv`。
- **作る人**: workflow `atr_reference`（cron 05:40 UTC。GitHub の遅れで、実際は夕方〜夜の JST）。手で作るなら
  `python src/fetch_market.py && python tools/atr_reference.py`。
- **定義**: 執行シミュレーションと同じ ATR10（`atr_at_decision`）を、**確定した最後の足**まで（`bar_is_final`）で計算する。
  形成途中の足は使わない。

読むときの注意:

| こと | 中身 |
|---|---|
| 表は古い | 夜に作るので、朝の判断時に閉まっていた足と比べて、週5日の資産は1〜2本前、暗号資産は0〜1本前で止まっている。`as_of` に出る |
| 行が古いまま残ることがある | ある資産の価格を取れなかった日は、その資産の行を前回のまま残す（`as_of` と `updated_at_utc` が古い）。0 や空欄は書かない |
| 行が無いことがある | 一度も計算できていない資産は、行そのものが無い |
| 祝日の足は付け替わる | 2026-11-26（感謝祭）の先物の足は、翌日の昼には独立した足として配られ、夕方には 11/27 の足にまとめ直されていた。確定前の足を使わないのはこのため |
| 週末をまたいだ足は、取るたびに値が違うことがある | 2026-11-27（金）の金の足は、土曜と日曜の取得で、12月限の値（終値 3639.6）と2月限の値（3668.5）が入れ替わった。金曜の足は日曜には確定扱いになるので、日曜の夜の版の GOLD の行に、2月限の値の足が1本混ざった（atr10 129.15。次の版で 126.22）。次の更新で直る |
| 先物は限月が替わる | GOLD・WTI・SPX・NASDAQ の系列（GC=F・CL=F・ES=F・NQ=F）は、継ぎ目を調整しないつなぎ足で、表には限月の列が無い。2026-11-30 の足から金は2月限（12月限との差 28.9）。いま指している限月は `yf.Ticker("GC=F").info["underlyingSymbol"]`。どの足がどちらの限月かは、限月別の足（`GCZ26.CMX`・`GCG27.CMX`）と四本値を並べると分かる。経緯と案は changelog (23) |
| 朝の判断が1つ前の版を読むことがある | 2026-11-30 と 12-01 は、夜に更新した版ではなく、その前の版の値が本文に書かれていた。どの版を読んだかは `python tools/analysis/weekly_2026_11_27.py notes`（git の履歴がある場所で動かす）。経緯と案は changelog (23) |

- この workflow が赤でも、朝の判断は止まらない（前の日の表を読む。本文は「表を開けなかった日は推定で置く」と決めている）。
  赤が2日続いたら直す。push の失敗は §1h と同じ（`could not push to main`）。
- 定期実行が遅い夜がある（2026-11-30 の回は 12/01 02:23 JST に起動。それまでの2回は 23:30 JST ごろ）。待たずに手で起動してよい:
  `gh workflow run atr_reference.yml --ref main`。同じ足からは同じ表になるので、あとから定期実行が動いても表は変わらない
  （変わらない行は `updated_at_utc` も前のまま）。
- 表を渡したことの効き目は、本文の `atr_table:` の行と、SL幅÷ATR10 の分布で見る（changelog (23)。貼った日の14日後）。
- 試験は `src/test_atr_reference.py`。観測の材料を渡すだけで、採点・執行シミュレーション・提案・配分に入る数は変えていない。

---

## 1k. ライブラリの版と、たまにしか走らない処理（2026-11-30 判明・同日修正）

**何が起きたか**

- 12/1 の月次較正を前日に同じコマンドで試したら、遡及コーパスの延長（`tools/retro_build_market.py --extend`）が落ちた。
  pandas 3 は、全部が空の行に `idxmax` を掛けると例外を出す（pandas 2 は NaN を返していた）。延長は月に1回しか走らず、
  月次の試験は延長を偽の呼び出しに差し替えていたので、試験は緑のままだった。
- 直さずに 12/1 を迎えると、**GitHub Actions が作る草稿（成果物）**は 11/2 までのコーパスで出ていた（§3 の一致率が 0.209。延ばすと 0.077）。
  Codex の月次自動化が作る docs の草稿は、pandas 2.0.3 で動くので延長できていた。同じ月の草稿が、作る場所によって違う数字になるところだった
  （2026-11-30 の最初の版のこの節は「月次の草稿は」と書いていて、主語が広すぎた。同じ日に直した）。

**版のずれ**

| 環境 | pandas | 備考 |
|---|---|---|
| GitHub Actions（`requirements.txt` の下限だけを見て、その日の最新を入れる） | 3.1.1（2026-11-30） | yfinance 1.8.0 |
| Codex の自動化（日次取込・月次。所有者のマシンの上で動く。Python 3.10） | 2.0.3 | 朝の取込と月次の草稿はこの版で作られる。その PR の試験は GitHub Actions の版で走る |
| 手元の検証用（Python 3.11） | 3.0.3 | 3.1 の「廃止予定」の警告が出ない |
| 手元の既定（Python 3.8） | 2.0.3 | 3 系で例外になる書き方が通ってしまう |

同じコードが2つの版で動いている: 朝の取込と月次の草稿は 2.0.3、夜の採点・ダッシュボード・PR の試験は 3 系。どちらでも同じ数字になる書き方にする。
Codex の自動化がどの Python を使うかは、その作業ツリーに残る `.pyc` の名前（`cpython-310`）で確かめた（自分のシェルの `python` とは別物）。

pandas 3.1.1 で全体を回すと、採点（`score_prediction_log.py`）・取込（`ingest_daily_log.py`）・売買頻度（`throughput_metrics.py`）に
「次の大きな版で消える」呼び方が残っていた（`dt.dayofweek`・`dt.weekday`・`Timestamp.utcnow`）。pandas 4 が出た日に、夜の採点（GitHub Actions）が落ち、PR の試験も赤になって朝の取込の PR が入らなくなる形だった。

**手当て（PR #250・#251・この節を足した PR）**

1. 延長を直し、本体を実際に動かす試験を付けた（`src/test_retro_build_market.py`）。
2. 消える呼び方を置き換え、文字で探す試験を付けた（`src/test_no_deprecated_calls.py`。入っている pandas の版に依らず同じ結果になる）。
3. `requirements.txt` の pandas に上限を置いた（`<4`）。**上げるときは、上限を外す PR で全体の試験を新しい版で回す。**
   その PR の試験の警告一覧が、直す場所の一覧になる。
4. **月に1回・週に1回しか走らない処理は、予定の前日に予行する。** 月次は次の1行（成果物を出すだけで、リポジトリには書かない）。

   ```bash
   gh workflow run monthly_calibration.yml
   ```

   ログの `retro extend rc=0: extended: prices …→… rows` を読む。`rc=1` や、行数が増えていない（`14230→14230` のような）ときは延びていない。
   月の途中に回すと対象月は先々月になるが、延長と草稿の経路は同じものが動く。

   これは GitHub 側の版しか確かめない。docs へ PR される草稿は Codex の自動化が別の版（上の表）で作るので、手元でも2つの環境で回す。

   ```bash
   # (a) CI と同じ版の環境で  (b) Codex の自動化が使う Python で  同じコマンドを1回ずつ
   python tools/monthly_calibration_run.py --month YYYY-MM --extend --docs
   # (b) が作った data/retro のまま、(a) の環境で（本番では、Codex が作った表を GitHub Actions が試験する）
   python -m pytest -q src/test_retro_build_market.py src/test_monthly_calib.py
   # 片付け（試した結果は PR に入れない。延長は1日の本番が行う）
   git checkout -- data/retro && rm -f docs/monthly_calibration_YYYY-MM.md reports/monthly/YYYY-MM_calibration_draft.md
   ```

   2026-11-30 は (a)(b) とも `extended: prices 14230→14430 rows`、§3 はコーパス最終日 2026-11-29・一致率 0.077 で同じだった。

**2026-12-01 の続き: #252 が直したのは「名前の呼び方」だけだった**

#252 のあとの夜の定期実行（2026-12-01）のログにも、Pandas4Warning が残っていた。名前の呼び方（`dt.dayofweek` など）の警告は 0 行になったが、
形の違うものが2つあった。**(1) 数値の列への `fillna("")`**: `pd.read_csv` は空欄のある数値の列を欠損のある float64 にし、pandas はそこへ `""` を
入れるとき、列を黙って object に広げていた（pandas 4 では例外）。日次レポート（`src/build_report.py`）と Sheets への同期（`src/sync_to_sheets.py`）が
毎晩これに当たっていた。daily cycle のログに 5 行で、11/29・11/30 のログにも同じ 5 行があったが、#252 のときは `dayofweek` の警告（11/30 は 1,567 行）に
埋もれて見落とした。**(2) まだ無い列に `.at` で書く**: `src/build_ai_feedback.py` の `apply_news_overlay` がニュースの点数を表に足すところ
（pandas 4 では KeyError。dashboard と narrative lookahead audit のログに 16 行ずつ）。
どちらも出力を変えずに直した（`src/blank_fill.py` の `fill_blank` と、`build_ai_feedback.py` の `set_cell`）。直す前のコードと、日次レポートの本文・
Sheets へ送る行・AI フィードバックの3ファイルを、pandas 2.0.3（Python 3.8 と 3.10）・3.0.3・3.1.2 で突き合わせて、どれも同じ文字だった。
試験の警告が 0 のままだったのは、試験が「空欄のある数値の列」を通しておらず、ニュースを重ねる関数を呼ぶ試験が1本も無かったから。
両方を通す試験を足した（`src/test_blank_fill.py`・`src/test_news_overlay.py`。この2つの形の警告が出たら失敗する。ほかの警告では落とさない）。
`fillna("")` はほかに 78 か所ある。警告を出すのは空欄のある数値の列に当たったものだけで、この日のログに出ていたのは上の2ファイルだけなので、
ほかは触っていない。当たったものが見つかったら、表全体なら `fill_blank`、1列なら `simulate_execution.py` の `_text()` の形に置き換える。

**ログで数える（どの workflow のどの行が警告を出しているか）**

```bash
# workflow ごとに、直近の成功した実行のログから「ファイル:行」を数える（例は daily cycle）
id=$(gh run list --workflow daily_cycle.yml --status success --limit 1 --json databaseId --jq '.[0].databaseId')
gh run view "$id" --log | grep ': Pandas4Warning: ' | sed -E 's#^.*/tactical-swing-os/##' | cut -d: -f1-2 | sort | uniq -c
```

警告の行は `ファイル:行: Pandas4Warning: 文` の形をしている。`Pandas4Warning` の語だけで探すと、その語を含むコマンドの表示（validation suite の
`pandas4-warnings` ジョブの `-W error::pandas.errors.Pandas4Warning`）まで当たるので、前後の `: ` まで含めて探す。

2026-12-01 に 26 本の workflow を数えた。警告があったのは daily cycle（`build_report.py`・`sync_to_sheets.py`）と、dashboard・narrative lookahead audit・
週次の validation suite（`build_ai_feedback.py`。validation suite の最後の実行は 11/29 で #252 より前なので、そのログには名前の呼び方の警告も残っている）。
ログから分からなかったものが3本ある（datetime audit は実行が1回も無い、embedding comparison はログの保存期限切れ、sheets maintenance は最後の実行が
7 月で pandas 3.0.3）。

**ログに出るのは、実行したスクリプト自身の行だけ。** Pandas4Warning は DeprecationWarning の仲間（FutureWarning ではない）で、Python の既定では、
import された側の行の DeprecationWarning は表示されない。たとえば pending reevaluation は `sync_to_sheets.py` を import して同じ `read_csv` を通る
（ログに `PENDING_REEVALUATIONS appended` と出ている）が、警告はログに 1 行も出ていない。手元で同じ形の CSV を import 経由で読ませると、既定では
何も表示されず、下の環境変数を付けると表示された。import された側まで見るには、環境変数を付けて回す。

```bash
PYTHONWARNINGS=default::DeprecationWarning python src/build_dashboard.py
```

2026-12-01 は、手元の写し（鍵なし）で daily cycle の 13 ステップと、dashboard・週次の 34 ステップをこれで回し、上の3ファイルのほかに出どころが無いことを
確かめた。ただし手元には Sheets の鍵が無い: Sheets への同期は読む前に終わり（偽のシートで別に確かめた）、評価は当日の 10 行だけで回っている。
本番の Sheets のデータを通した確認ではない。
本番のデータでは、直したあとの validation suite を1回、手で起動して数えた（2026-12-01。Sheets から SIGNALS 1,447 行・EVALUATIONS 1,246 行を読む実行）。
警告の行は 0（直す前の 11/29 の実行は 1,580 行。うち 16 行が `build_ai_feedback.py` で、残りは #252 が直した名前の呼び方）。これもログの数なので、見えているのは実行したスクリプト自身の行だけ。
daily cycle の2か所（日次レポート・Sheets への同期）は validation suite では動かないので、直したあとの最初の daily cycle のログで数える。

**まだ残っている弱さ**

- 上限を置いたのは pandas だけ。yfinance・numpy は下限だけ（yfinance は取得元の仕様変更に追随する必要があり、上限を置くと逆に取れなくなる）。
- PR と push の試験は、警告では赤にしない（pandas の小さな版が上がっただけで、取込のデータだけの PR が赤になるのを避けるため）。
  代わりに週に1回、日曜の validation suite の `pandas4-warnings` ジョブが、Pandas4Warning を誤りとして全体の試験を回す（2026-12-01 追加）。
  赤になったら、そのログの `E  pandas.errors.Pandas4Warning: …` の行（理由）と、そのすぐ上の `src/….py:行: in 関数` の行（場所）が、直す一覧になる。
- その見張りが見るのは、試験が通る経路だけ。本番でしか通らない形（上の2つがそうだった）は、上の「ログで数える」をやらないと分からず、
  import された側の行はログにも出ない。夜の定期実行に `PYTHONWARNINGS` を付けて数えるところまでは、まだやっていない。

---

## 1l. 先物の系列が指す限月の記録（2026-12-01 導入）

採点・執行シミュレーション・ATR10 の表が使う先物の系列（Yahoo の GC=F・CL=F・ES=F・NQ=F）は、限月をつないだ足で、
**継ぎ目の段差を調整していない**。指す限月が替わった日をまたぐ判断は、帯・SL・TP の水準と、期限までの値動きが、段差のぶんずれる。
2026-11-30 の足から金が 12月限 → 2月限に替わったとき、気付いたのは ATR10 の表の値が版ごとに違うのを人が見比べたときだった
（changelog (23) の 2026-12-01 の記録）。替わった晩に、記録が残るようにした。

- **記録**: `data/futures_contracts.csv`。資産ごとに、指す限月が替わるたびに1行。
  `asset, ticker, contract, contract_month, first_bar, gap, gap_pct, observed_at_utc`。
- **作る人**: workflow `atr_reference` の中の手順（表を作ったあと）。手で見るなら
  `python tools/futures_contracts.py --show`（書かずに、いまの状態と、直近の足がその限月の足と一致するかを出す）。
- **定義**: `contract` は、Yahoo が系列に付けている名前（"Gold Feb 27"）から組み立てた限月別の銘柄（GCG27.CMX）。
  `first_bar` は、系列の確定した足が、その限月の足と四本値まで一致しはじめた最初の日付。
  `gap` は、その1本前の足での（その限月の終値 − 系列の終値）で、**系列に入った段差の大きさ**（相場の動きではない）。

最初の記録（2026-12-01 朝に取った足）:

| 資産 | いま指している限月 | その限月の足になった最初の日 | 段差 |
|---|---|---|---|
| GOLD | GCG27.CMX（2027年2月限） | 2026-11-30（記録した時点では空欄。確定した最後の足が 11/27 だった。次の晩に埋まる） | +28.9（+0.79%） |
| WTI | CLF27.NYM（2027年1月限） | 2026-11-23 | −0.57（−0.68%） |
| SPX | ESZ26.CME（2026年12月限） | 2026-09-21 | +55.15（+0.72%） |
| NASDAQ | NQZ26.CME（2026年12月限） | 2026-09-21 | +303.57（+1.03%） |

読むときの注意:

| こと | 中身 |
|---|---|
| 空欄は「分からない」 | `first_bar` が空欄になるのは、取った窓（約3か月）より前に替わった・替わった直後でその限月の確定した足がまだ無い・限月別の足を取れなかった、のどれか。あとの2つは、分かった晩に同じ行を埋める |
| 一度書いた値は書き換えない | `first_bar` と `gap` は、最初に分かった晩の値を残す。`observed_at_utc` は気付いた時刻で、替わった時刻ではない |
| 前の限月の足は、満期のあと取れなくなる | 2026年9月限の ES・NQ は、12/01 には取れなかった。段差を測れるのは、いまの限月の足が境目より前まであるあいだ。あとからは測り直せない |
| 段差の向き | 先の限月のほうが高い資産（金・株価指数）は上向きの段差で、買いが良く・売りが悪く見える。原油は 11/23 の切替で下向きだった |
| 次の切替 | ES=F・NQ=F は12月限（満期 12/18）、CL=F は1月限（満期 12/21）を指している。前回はどれも、満期の次の足から替わった（株価指数は 9/18 満期 → 9/21 の足、原油は 11/20 満期 → 11/23 の足）。同じなら、株価指数は 12/21、原油は 12/22 の足から。金は満期ではなく、受け渡しの通知が始まる日（11/30）に替わった。次は1月末の見込み |

- 1資産を確かめられない晩は警告だけで続ける。4つとも確かめられなかった晩は、表を main に入れたあとで、この workflow を赤にする
  （記録には触らない）。赤が2日続いたら直す（§1j と同じ）。
- **観測だけ。** 採点・執行シミュレーション・提案・配分・朝の判断が読む表に入る数は変えていない。段差をまたいだ行の成績をどう読むか、
  本文に限月をどう渡すかは、所有者の決定待ち（changelog (23)）。試験は `src/test_futures_contracts.py`。

### 切替をまたいだ判断を測り直す（2026-12-01）

記録された結果が、段差のぶんどれだけずれているかを見る道具。**記録は変えない。**

```bash
python src/fetch_market.py                                   # 価格(data/raw は git 管理外)を先に取る
python tools/analysis/contract_roll.py                       # 記録にある切替（資産ごとに最後の1つ）
python tools/analysis/contract_roll.py --roll GOLD:2026-11-30   # 記録の first_bar がまだ空欄の晩
```

| 言葉 | 中身 |
|---|---|
| そろえた足 | 前の限月の値段にそろえるなら、つなぎ足の `first_bar` 以降から `gap` を引く。新しい限月にそろえるなら、`first_bar` より前に `gap` を足す。満期で持ち替えて、帯・SL・TP までの距離を保ったのと同じ。限月どうしの差は日ごとに動くので、近似 |
| そろえ先 | 台帳の `verification_target` に限月が書いてあれば、それ（切替の新しい限月と同じなら新しい限月、違えば前の限月）。書いていなければ、判断時に閉まっていた最後の足が `first_bar` より前かどうか |
| 対象の行 | その資産の注文で、判断日が `first_bar` の前後 14 日。前の限月を書いている行は、それより後でも対象 |
| 変わる | 同じ手元の足で、そろえる前と後で、status・約定・決着・R のどれかが違う行。記録と手元の足の結果が違う行には「再現できない」の印が付く |

2026-12-01 の昼に測った結果（つなぎ足 → そろえた足）:

| 資産・判断日 | 台帳の限月 | 記録 | そろえた足 |
|---|---|---|---|
| GOLD 11/27 買い | GCZ26（12月限） | 11/30 に TP1 +1.20R | TP1 に届いていない（進行中） |
| GOLD 11/30 買い | GCZ26 | 12/01 に約定 | 11/30 に約定 |
| GOLD 12/01 売り | GCZ26 | 12/01 に約定 | まだ帯に届いていない（14:40 JST ごろの足） |
| WTI 11/16 売り | 書いていない | 時間決済 +0.98R | 時間決済 +0.91R |
| WTI 11/17 売り | 書いていない | 時間決済 +0.33R | 時間決済 +0.26R |
| WTI 11/20 売り | 書いていない | 時間決済 −0.08R | 11/27 に SL −1.00R（差は 0.17 ドル） |

週の「確定＋含み」（全資産）は、11/23 の週が −5.48R → −6.40R。金の進行中の売り5行は、含みが 0.10〜0.17R ずつ違う。
金の3行は、12月限そのものの足（GCZ26.CMX）で回しても同じ結果だった。

読むときの注意:

- 資産ごとに最後の切替しか見ない（その前のぶんは、段差の記録が無い）。
- 台帳の限月が、新しい限月よりさらに先の限月でも「前の限月」として扱う。行ごとに台帳の限月が出るので、目で確かめる。
- 測り直した値を採点に使うかどうかは、所有者が決める（changelog (23)）。試験は `src/test_contract_roll.py`。

## 2. 毎朝の確認順序（上から順に5分）

Dashboard を開いて、**この順番**で見る。上ほど「土台の健全性」、下ほど「中身」。

1. **Data Health / Freshness** — まず計器自体が健全か。
   - daily_cycle が赤なら、snapshot 欠落か、**売買頻度の ALERT**（§1f。`reports/throughput_watch.md` を読む）か、
     **台帳の停止**（§1g。取込が2日続けて入っていない）。どれかはジョブの最後のステップのログに出る。
     「Commit daily ledgers」の手順で赤なら **push が入っていない**（§1h。その日のうちに再実行する）。
   - `health_status` を見る → §3.1 の解釈表へ。
   - `critical/degraded` なら attention_layers を確認し、§4 の一次対応へ。
2. **System Health** — datetime監査（タイムゾーン整合）。
3. **Adversarial Review** — 提案に危険兆候がないか（`review_status`）→ §3.3。
4. **Narrative Lookahead Audit** — ニュース/AI要約に未来情報混入がないか → §3.2。
5. **Audit Report** — 統合状態（PASS/WARNING）。
6. **Prediction Calibration / Narrative Reliability** — AIの確信度・ナラティブの統計的価値。
7. **本日のシグナル概要 / 評価概要 / 資産別成績** — 当日の中身。
   - 先頭ピル「今週の変化(擬似執行・確定＋含み)」で、進行中の含みを足した今週の動きを見る（§1i）。
     決着ぶんの合計だけを見ない。
8. **週次・月次モード** — 攻撃/通常/防御モードと日次リスク上限。
9. **安全上の注意** — 毎回最後に再確認（これは実売買ではない）。

> 原則: **土台(1〜5)が赤いまま中身(6〜8)を読まない。** 古い/空のデータを
> 正常だと思って読むのが最大の事故源（偽passed / false-fresh と同じ思想）。

---

## 3. ステータスの読み方

### 3.1 Data Health `health_status`

| status | 意味 | 行動 |
|---|---|---|
| `healthy` | 全レイヤー fresh | そのまま中身を読んでよい |
| `watch` | unknown_age または future_timestamp あり | 時刻系の軽い異常。§4へ |
| `degraded` | stale または empty あり | 古い/空のレイヤーがある。中身は割引いて読む |
| `critical` | missing または unavailable あり | 土台データ欠損。**中身を鵜呑みにしない**。§4へ |

> `critical` は「失敗」ではなく「正直な状態表示」。データ蓄積前は critical が普通。
> 重要なのは *criticalだと分かっていること*。

**2026-11-17 の点検: Data Health は 2026-09 から毎日 `critical` で、色が情報を運んでいなかった。**
要注意に出ていたのは毎日同じ4層（`weekly_review`・`monthly_calibration` が missing、`prediction_calibration`・
`narrative_reliability` が unavailable）。11/3〜11/9 に取込が本当に止まった日（`gpt_signal_ledger` が stale）も、
すでに critical だったので全体の色は変わらなかった。4層の中身は2種類ある。

| 層 | 実際の状態 | 2026-11-17 の扱い |
|---|---|---|
| `weekly_review` | 毎週土曜に動いていて、`data/weekly_review_log.csv` に1週1行が残っている。dashboard は git 管理外の `results/weekly_review.csv` と `reports/weekly/*.md` を見ていたので、常に missing だった | **直した。** job の中に成果物が無ければ、コミットされた記録の最後の `week_end` で確かめる。次の週の行が来なければ 8.5日で stale |
| `monthly_calibration` | 文書 `docs/monthly_calibration_YYYY-MM.md` は作られている（最新は 2026-10）。dashboard は git 管理外の `results/monthly_calibration.csv` と `reports/monthly/*.md` を見ていた | **直した。** 最後の対象月の末日で確かめる。翌月の文書が出なければ 35日で stale（10月分なら 12/5 ごろ） |
| `prediction_calibration` | **一度も結果を出していない。** 入力の `results/signals.csv` が、これを動かす job（dashboard・validation_suite）のどこにも無い | 未対応。入力をつなぐか、未接続の層として critical の判定から外すかを人間が決める |
| `narrative_reliability` | **一度も結果を出していない。** 探しているファイル名（`narrative_scores.csv` ほか3つ）を書くスクリプトが無い。専用の workflow も毎日 success のまま `unavailable` を出している | 同上 |

残りの2層がある間、全体は critical のまま。表示されている「週次レビューの最新の週」「月次較正の最新の対象月」の日付は、
作った日ではなく、それぞれ週の末日・対象月の末日。

レイヤー別 status: `fresh / stale / empty / missing / unavailable / unknown_age / future_timestamp`
（監査系は0件でも `fresh`＝allow_empty。詳細は [dashboard_health.md](dashboard_health.md)）

### 3.2 Narrative Lookahead Audit `audit_status`

| status | 意味 | 行動 |
|---|---|---|
| `passed` | 未来情報混入なし | OK |
| `warning` | キーワード/評価結果語の混入疑い | 人間が時間軸を確認 |
| `high_risk` | 未来日付の材料が事前ナラティブに混入 | 当該材料を除外 |
| `blocked` | 複数の重大混入 | ナラティブ層を一旦使わない |
| `unavailable` | 監査対象が無い | データ蓄積待ち |

### 3.3 Adversarial Review `review_status`

| status | 意味 | 行動 |
|---|---|---|
| `passed` | 危険兆候なし | OK |
| `warning` | サンプル不足の強提案/過剰最適化/矛盾/過信表現 | 人間が精査 |
| `high_risk` | 高リスクpatch等 | 採用前に個別精査 |
| `blocked` | **自動適用/weights更新/patch適用の痕跡** | 即時に原因停止（§4最優先） |
| `unavailable` | 提案が無い/全て空 | データ蓄積待ち（passedではない＝偽passed防止） |

### 3.4 共通

すべての提案・監査行に `requires_human_approval=true` / `weights_json_updated=false` /
`generate_signal_updated=false` が立っていること。**ここが false/true で崩れていたら異常。**

---

## 4. 異常時の一次対応表

| 症状 | 想定原因 | 一次対応 |
|---|---|---|
| Data Health `critical`、core(signals/evaluations) が `missing` | 市場取得失敗 or daily_cycle未実行 | daily_cycle workflow のログ確認。fetch_market失敗ならRSS/API側。再実行 |
| daily_cycle が、昼を過ぎても始まっていない | GitHub の定期実行の遅れ（cron は 06:55 JST。2026-08-25〜11-29 の 97 回は、遅れの中央値 2.8 時間・最大 7.9 時間で、走らなかった日は無い。2026-12-01 は 14:30 JST になっても始まらなかった） | 14:30 JST を過ぎたら手で起動してよい: `gh workflow run daily_cycle.yml --ref main`。あとから定期実行が動いても害は無い（市場コンテキストの写しは、同じ日に2行並ぶ作り。それまでに9日の前例。台帳は同じ `signal_id` を入れ直さない） |
| 多数レイヤーが `stale` | dashboard/validation workflow が失敗で止まった | 直近の workflow run を確認、再実行 |
| レイヤーが `future_timestamp` | 生成側の時計/タイムゾーン異常 | 該当スクリプトの timestamp 生成（time_utils）を確認 |
| Adversarial Review `blocked` | weights_json_updated / patch_applied / apply_automatically が true | **最優先**。どのレイヤーが自動適用したか特定し停止。憲章違反 |
| Narrative Lookahead `high_risk/blocked` | ニュース/AI要約に未来情報混入 | 当該ナラティブを採用判断から除外。辞書/source分類を見直す |
| Audit Report `WARNING` | datetime不整合や評価欠損 | reports/audit の最新mdを読む |
| Dashboard workflow が `Upload Pages artifact` で失敗 | 生成物が出ていない（過去の `__main__`脱落のような） | Build dashboard ステップが実ファイルを出したかログ確認 |
| validation suite が赤 | いずれかのスクリプトが例外 | Step Summary の missing 項目を特定し、該当スクリプトをローカル実行 |
| validation suite が赤で、落ちたのが `pandas4-warnings` ジョブだけ | pandas が「4 で例外にする」と予告している呼び方が、試験の通る経路に入った（pandas の新しい版が予告を足したか、新しいコードが使った）。いま動いている処理は止まっていない | そのジョブのログの `E  pandas.errors.Pandas4Warning: …` の行（理由）と、すぐ上の `src/….py:行: in 関数` の行（場所）を読み、出力を変えない形で直す（§1k「2026-12-01 の続き」） |
| daily_cycle が赤、ログに `ledger freshness ALERT` | 取込の経路が止まった（Codex が本文を読めない／予備の定期タスクが止めてある・承認待ち／ChatGPT 側が出力していない）。または台帳が読めない | §1g の順で確認。欠けた日は `tools/ingest_from_export.py` でまとめて入る |
| daily_cycle が赤、ログに `ledger freshness could not run` | 鮮度を確認するスクリプトが異常終了した | Ledger freshness ステップのログを読む。手元で `python tools/ledger_freshness.py` |
| daily_cycle（または news narratives・weekly review）が赤、ログに `could not push to main after 5 attempts` か `remote rejected` | 別の定期実行と同じ瞬間に push して、5回とも弾かれた。または取り込みが衝突した | **その日のうちに**同じ run を再実行する（§1h）。衝突なら、どの実行が同じファイルを書いたかをログで確かめてから |
| Dashboard workflow が `Deploy GitHub Pages` で失敗（`No artifacts named "github-pages"`） | GitHub 側の一覧が、直前に上げた成果物をまだ返さなかった（2026-11-12 と 2026-11-22 の2回。2026-11-22 以降は同じジョブの中で30秒置いて1回やり直すので、赤になるのは2回続けて落ちたとき） | **同じ run を再実行しない**（同じ名前の成果物が2つになり `Multiple artifacts named "github-pages"` で必ず落ちる）。`gh workflow run dashboard.yml` で新しい run を起こす |

> 共通原則: **「赤い＝壊れた」ではなく「赤い＝正直に異常を表示できている」**。
> 偽の緑（false healthy / false passed / false fresh）の方が危険。

---

## 5. 役割分担（Claude / Codex / 人間）

| 主体 | 役割 |
|---|---|
| **Claude (実装AI)** | 仕様に沿って実装・テスト・ドキュメント。各フェーズで**セルフ敵対監査**(ワークフロー)を回し、自分の書いたコードのバグを潰す。PR作成まで |
| **Codex (レビューAI)** | GitHub上でPRレビュー。スコープ・安全条件・P2級の穴(偽passed等)を指摘 |
| **人間 (主任研究員)** | 研究上の最終判断。PRマージの可否、workflow手動実行、Pages確認、weights/rules/proposals の採否を研究上レビュー。AIは監査される対象であり、人間が監査機。**実資金判断・発注・証券会社操作は Tactical Swing OS の範囲外であり、このworkflowには含めない**（人間の最終判断は本プロジェクト内での発注許可を意味しない） |

ワークフロー（毎フェーズ共通）:
1. 人間が Codex 由来の仕様/方針を提示
2. Claude が実装 → テスト → セルフ敵対監査 → PR
3. Codex がレビュー（P2指摘あれば Claude が同一PRで修正）
4. 人間がマージ判断
5. マージ後、Validation Suite / Dashboard を手動実行 → Pages確認
6. 問題なければ次フェーズ

---

## 6. 安全インバリアント（2026-07 改定。対照表: [governance_reform_2026-07.md](governance_reform_2026-07.md)）

### 不可侵（今後も絶対に変えない）

- 実売買なし / 発注なし / XM・証券会社操作なし
- Secrets を ログ/Dashboard に出さない
- lookahead 防止: `source_published_at_utc <= signal_cutoff_utc` を満たさない文章情報を
  シグナルに使わない
- weights の**本採用（active昇格）は人間承認（PRマージ）必須**
- false green を作らない（`insufficient_data` 等の正直な状態表示を維持）
- 既存テストを黙って削除しない（仕様変更に伴う修正・更新は可）

### 改定済み（旧ルール → 新ルール）

- 「weights.json 自動更新なし」→ **shadow weights の自動計算・記録は許可**。
  active への昇格のみ人間承認。提案・較正・監査の `requires_human_approval=true` は不変
  （shadow 計算は「適用」ではなく「記録」であり、実推奨に影響しない）。
- 「generate_signal.py 自動変更なし」→ 禁止されるのは**実行時の自己書き換え**のみ。
  通常のPRフローによる改修・リファクタ・weights読込機構の追加は普通の開発。
- 「GitHub Actions から git push しない」→ `src / docs / .github` への自動pushは引き続き禁止。
  **`results / reports / data` 配下へのデータ追記コミットのみ Actions bot に許可**
  （学習ループの日次出力の永続化経路）。
- Google Sheets への新規書き込み追加は引き続きしない（永続化は上記 Actions データコミットで行う）。

---

## 7. 関連ドキュメント

- 仕様凍結: [SPEC_STATISTICAL_GUARDS.md](SPEC_STATISTICAL_GUARDS.md) / [SPEC_DEFLATED_SHARPE.md](SPEC_DEFLATED_SHARPE.md) / [SPEC_REGIME_DECAY.md](SPEC_REGIME_DECAY.md) / [SPEC_NARRATIVE_QUANT.md](SPEC_NARRATIVE_QUANT.md) / [SPEC_PREDICTION_CALIBRATION.md](SPEC_PREDICTION_CALIBRATION.md) / [SPEC_TRANSACTION_COST.md](SPEC_TRANSACTION_COST.md)
- レイヤー解説: [dashboard.md](dashboard.md) / [dashboard_health.md](dashboard_health.md) / [narrative_lookahead_audit.md](narrative_lookahead_audit.md) / [adversarial_review.md](adversarial_review.md) / [validation_suite.md](validation_suite.md)
- フェーズ進捗: [phase_status.md](phase_status.md)
- 週末の読み: [weekly_readout_2026-11-27.md](weekly_readout_2026-11-27.md)（最初の回。読み方は §1i）
