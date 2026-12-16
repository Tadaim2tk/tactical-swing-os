<!-- source: ChatGPT会話「TSO Daily Signal Log v2」手動復旧実行 2026-12-17 -->
<!-- transport: ChatGPT read_thread raw Markdown (manual recovery) -> tools/archive_gpt_prose.py -->
<!-- archived_at: 2026-12-16T23:05:53Z / chars: 17144 / 値は無修正 -->

確認しました。**今回は実行履歴が「完了」なのに、生成結果が存在しない状態です。**

| 項目 | 確認結果 |
|--------|--------|
| TSOタスク | 有効 |
| 12月16日 | 実行完了の記録あり |
| 12月17日 | 07:00:54に実行完了の記録あり |
| 最新レポート | 取得結果なし |
| 次回実行予定 | 12月18日 07:00 |

単なる通知漏れとは断定できません。今朝の処理は約6秒で終了しており、正常に市場分析を完了したことは確認できません。

定期タスクの設定は変更せず、本日分をここで手動生成します。

# Tactical Swing OS — 2026年12月17日（木）

実行モデル：GPT-6.2
実行区分：手動復旧実行
適用仕様：changelog(25)
運用モード：通常寄り防御
市場レジーム：EVENT
本日の市場の主役：DXY

atr\_table: as\_of=2026-12-15

atr\_table\_updated: 2026-12-16T16:17:40Z

## 1\. 本日の結論

今回は新規Web検索、GitHub経由のATR10参照表取得、シグナル台帳取得に成功した。

**前回からの大きな変更はGOLDの売り転換、DXYの買い転換、米長期金利の上昇方向への転換である。**

米国株は反発しているが、暗号資産と金は下落。全面的なリスクオンではなく、ドル高と米金融引き締め観測の影響が強い市場と判断する。

| 資産 | 方向 | 判定 | 主観勝率 | 期待R |
|--------|--------|--------|--------|--------|
| GOLD | SELL | B+ | 59% | \+0.40 |
| BTC | NONE | NO\_TRADE | — | — |
| ETH | SELL | B+ | 58% | \+0.38 |
| WTI | SELL | B | 55% | \+0.26 |
| USDJPY | SELL | B+ | 56% | \+0.35 |
| SPX | NONE | NO\_TRADE | — | — |
| NASDAQ | SELL | B | 53% | \+0.20 |
| DXY | BUY | B+ | 59% | \+0.41 |
| US10Y | BUY | B+ | 57% | \+0.31 |
| VIX | NONE | NO\_TRADE | — | — |

A級0件、B級7件（うちB+参考判定5件）、NO\_TRADE3件。

優先順位はDXY、GOLD、ETH。ただし、いずれもドル高という共通要因の影響を受ける。

私は金融アドバイザーではありません。以下の確率・期待R・売買水準は研究モデルによる主観推定である。

## 2\. 前回判断の簡易検証

urlGitHubシグナル台帳原本https://github.com/Tadaim2tk/tactical-swing-os/blob/main/data/signal_log.csvを直接取得した。

台帳の最終記録日は12月15日。**12月16日・17日のログは未登録であることを確認した。**

単なる画面表示の問題だけではなく、研究データの連続性にも欠損が発生している。

| 資産 | 最新判断日 | 無効化水準 | 判定 |
|--------|--------|--------|--------|
| GOLD | 12/15 | 3530割れ | unknown |
| BTC | 12/11 | 44000割れ | **fired** |
| ETH | 12/15 | 1640超え | unknown |
| WTI | 12/15 | 86.30超え | unknown |
| USDJPY | 12/15 | 163.40超え | unknown |
| SPX | 12/15 | 7200超え | unknown |
| NASDAQ | 12/15 | 27200超え | unknown |
| DXY | 12/9・会話記録 | 103.90割れ | unknown |
| US10Y | 12/15 | 5.01超え | unknown |
| VIX | 12/15 | 19.50割れ | unknown |

BTCについては12月16日のUSD建て価格が42559ドル付近まで下落したことを確認。44000ドル割れの無効化条件が発動している。

urlYahoo Finance：BTC/USD価格履歴https://finance.yahoo.com/quote/BTC-USD/history/?filter=history

invalidation\_check: 20261215\_GOLD\_BUY\_PULLBACK=unknown, 20261211\_BTC\_BUY\_PULLBACK=fired, 20261215\_ETH\_SELL\_RALLY=unknown, 20261215\_WTI\_SELL\_RALLY=unknown, 20261215\_USDJPY\_SELL\_REVERSAL=unknown, 20261215\_SPX\_SELL\_RALLY=unknown, 20261215\_NASDAQ\_SELL\_RALLY=unknown, 20261209\_DXY\_BUY\_PULLBACK=unknown, 20261215\_US10Y\_SELL\_RALLY=unknown, 20261215\_VIX\_BUY\_PULLBACK=unknown

その他の資産は部分的な価格確認にとどまるため、判断後の全価格経路を確認できていないものをnot\_firedとはしない。

## 3\. 市場全体の前提

### 3-1. 市場価格・ATR10

urlATR10参照表原本https://github.com/Tadaim2tk/tactical-swing-os/blob/main/data/atr10_reference.csv

日付付きRaw URL、日付なしRaw URLはいずれもInternal Errorとなったが、GitHub連携ツールによる原本の直接取得に成功した。

| 資産 | ATR表終値 | 新規参考価格 | ATR10 |
|--------|--------|--------|--------|
| GOLD | 3738.10 | 3638.80※ | 111.95 |
| BTC | 44234.40 | 43856 | 2676.40 |
| ETH | 1379.59 | 1352.89 | 81.733 |
| WTI | 76.08 | 78.05※ | 2.800 |
| USDJPY | 161.762 | 162.03 | 0.8804 |
| SPX | 6899.00 | 未確認 | 139.22 |
| NASDAQ | 25748.50 | 未確認 | 736.33 |
| DXY | 105.72 | 106.38 | 0.579 |
| US10Y | 4.839 | 4.895 | 0.0631 |
| VIX | 25.40 | 23.87 | 3.600 |

新規参考価格は12月16日の途中観測値または米国市場終了時点。全資産の観測時刻は統一されていない。

※GOLD・WTIの報道価格は指定限月との完全な照合ができていないため、方向判断の補助に使用する。帯・SL・TPはATR表の指定限月を基準とする。

### 3-2. 指定限月

| 資産 | Contract | 限月 |
|--------|--------|--------|
| GOLD | GCG27 | 2027年2月 |
| WTI | CLF27 | 2027年1月 |
| SPX | ESZ26 | 2026年12月 |
| NASDAQ | NQZ26 | 2026年12月 |

### 3-3. マクロ環境

| 市場要因 | 最新評価 |
|--------|--------|
| 米国株 | AI・半導体株主導で反発 |
| 米長期金利 | 4.895%へ上昇 |
| ドル指数 | 年間高値圏へ上昇 |
| GOLD | ドル高・金利上昇で下落 |
| BTC | 44000ドル割れ・ETF流出 |
| ETH | 1300ドル台前半まで下落 |
| 原油 | 下落後の部分反発 |
| VIX | 株式反発に伴い低下 |

米国株の反発にもかかわらず、暗号資産や金に資金が戻っていないことが重要である。

米現物BTC ETFは12月15日に約2.51億ドルの流出。Reutersによれば、米追加利上げ観測も強まっている。

参照：

- urlAP：12月16日の米国株終値https://apnews.com/article/06c2cab741b294aee574c10ebe5e6073
- urlReuters：金価格下落と追加利上げ観測https://www.reuters.com/world/india/gold-slips-fed-rate-hike-bets-2026-12-16/
- urlThe Block：BTC下落とETF流出https://www.theblock.co/news/markets/2026-12-16-bitcoin-stalls-below-44000-etf-outflows-raise-doubts-over-sustained-demand-455803
- url12月16日の米国市場終値集計https://portfolio-terminal.com/markets/stock-market-close/december-16-2026
- urlETH/USD価格履歴https://www.coinglass.com/currencies/ETH/historical-data

### 3-4. 重要イベント

| 日程 | イベント | 重要度 |
|--------|--------|--------|
| 12/17 | ECB金融政策決定 | 高 |
| 12/17 | BOE金融政策決定 | 高 |
| 12/17～18 | 日銀金融政策決定会合 | 非常に高 |
| 12/18 | ES・NQ四半期限月満期 | 高 |

今後48時間は金融政策による価格の急変が起こりやすい。

## 4\. 10資産別判断

### GOLD — B+ SELL\_RALLY

従来の買い仮説から売り方向へ変更する。

米長期金利の上昇とドル高が同時進行している。株式市場の反発局面でも金が売られており、金利低下を前提とした従来の買い根拠は弱まった。

| 項目 | 設定 |
|--------|--------|
| Entry | 3690～3710 |
| SL | 3830 |
| TP1 | 3490 |
| TP2 | 3400 |
| RR | 1.62 |
| ATR10 | 111.95 |
| 中点SL幅 | 130 |
| 主観勝率 | 59% |
| expected\_r | \+0.40 |
| 想定MAE | 0.33R |
| CBS / EMS | 74 / 67 |

急落後の戻り売りを採用する。

無効化：3830超え。

### BTC — NO\_TRADE

44000ドルを割り込んだことで、12月11日の買い判断は無効となった。

ETF流出、ドル高、価格下落という弱気材料は揃っているが、年初来安値に近づいており、急反発リスクも大きい。

MES：47
CBS：58

CME建玉・basisの確認も不十分であるため、BTC固有のNO\_TRADE優先規則を適用する。

### ETH — B+ SELL\_RALLY

BTCと同様に弱気構造が続いている。12月16日の途中安値は1303.7ドル。

同日の観測高値1415ドルとの差は111.3ドルであり、ATR10の81.733ドルを上回っている。この値幅をSL設計に反映する。

| 項目 | 設定 |
|--------|--------|
| Entry | 1390～1410 |
| SL | 1530 |
| TP1 | 1200 |
| TP2 | 1130 |
| RR | 1.54 |
| ATR10 | 81.733 |
| 中点SL幅 | 130 |
| 主観勝率 | 58% |
| expected\_r | \+0.38 |
| 想定MAE | 0.34R |
| CBS / EMS | 72 / 65 |

前回の売り方向を維持し、Entry帯を現在の価格構造に合わせて引き下げる。

無効化：1530超え。

### WTI — B SELL\_RALLY

原油価格は急落後に反発しているが、供給リスクプレミアムの縮小という仮説は継続する。

| 項目 | 設定 |
|--------|--------|
| Entry | 79～80 |
| SL | 84.50 |
| TP1 | 72.50 |
| TP2 | 69 |
| RR | 1.40 |
| ATR10 | 2.80 |
| 中点SL幅 | 5.00 |
| 主観勝率 | 55% |
| expected\_r | \+0.26 |
| 想定MAE | 0.39R |
| CBS / EMS | 66 / 61 |

供給関連ニュースによる急反発を考慮し、ATR10より広いSLを設定する。

無効化：84.50超え。

### USDJPY — B+ SELL\_REVERSAL

日銀会合直前の反転売り仮説を維持する。

ただし、前回とは異なり米長期金利が上昇している。ドル高も進行しており、円高方向への確信度を引き下げる。

| 項目 | 設定 |
|--------|--------|
| Entry | 162.10～162.40 |
| SL | 163.50 |
| TP1 | 160.20 |
| TP2 | 158.90 |
| RR | 1.64 |
| ATR10 | 0.8804 |
| 中点SL幅 | 1.25 |
| 主観勝率 | 56% |
| expected\_r | \+0.35 |
| 想定MAE | 0.41R |
| CBS / EMS | 73 / 64 |

日銀会合前の円売りポジション巻き戻しを想定する。介入の実施は前提としていない。

終値成行参加規則を維持する。

無効化：163.50超え。

### SPX — NO\_TRADE

12月16日のS&amp;P500現物は6974.08、前日比約1.17%上昇。

下落継続仮説に対して明確な反対材料が発生した。一方で、反発が持続的な上昇転換であるとも判断できない。

指定限月の最新価格が未確認であること、満期が近いことも考慮し、今回は方向判断を保留する。

### NASDAQ — B SELL\_RALLY

半導体株主導の反発によって売り方向の優位性が低下している。

ただし、直近の下落構造が完全に解消されたわけではなく、戻り売り仮説をB級として残す。

| 項目 | 設定 |
|--------|--------|
| Entry | 26100～26300 |
| SL | 27200 |
| TP1 | 24600 |
| TP2 | 24000 |
| RR | 1.60 |
| ATR10 | 736.33 |
| 中点SL幅 | 1000 |
| 主観勝率 | 53% |
| expected\_r | \+0.20 |
| 想定MAE | 0.44R |
| CBS / EMS | 66 / 60 |

指定限月NQZ26の最新清算値は未確認。監視帯はATR表の終値を基準としたモデル推定値。

終値成行参加規則は維持するが、12月18日の満期に注意する。

無効化：27200超え。

### DXY — B+ BUY\_PULLBACK

**本日の最優先観察候補。**

米国株が反発しているにもかかわらずドル高が進行しており、単純なリスク回避よりも米金融政策の影響が強いと判断する。

| 項目 | 設定 |
|--------|--------|
| Entry | 105.85～106.05 |
| SL | 105.15 |
| TP1 | 107.25 |
| TP2 | 107.80 |
| RR | 1.63 |
| ATR10 | 0.579 |
| 中点SL幅 | 0.80 |
| 主観勝率 | 59% |
| expected\_r | \+0.41 |
| 想定MAE | 0.32R |
| CBS / EMS | 75 / 68 |

ECB・BOE・日銀の政策決定が反対方向へのリスクとなる。

無効化：105.15割れ。

### US10Y — B+ BUY\_PULLBACK

米長期金利が4.839%から4.895%へ上昇。

金融引き締め観測が強まっているため、従来の利回り低下仮説から上昇方向へ変更する。

| 項目 | 設定 |
|--------|--------|
| Entry | 4.860～4.880 |
| SL | 4.770 |
| TP1 | 5.020 |
| TP2 | 5.100 |
| RR | 1.50 |
| ATR10 | 0.0631 |
| 中点SL幅 | 0.100 |
| 主観勝率 | 57% |
| expected\_r | \+0.31 |
| 想定MAE | 0.35R |
| CBS / EMS | 70 / 64 |

BUYは米10年債利回りの上昇予測であり、債券価格の上昇予測ではない。

無効化：4.770%割れ。

### VIX — NO\_TRADE

25.40から23.87へ低下した。

米国株反発による低下圧力と、中央銀行イベントによる再上昇リスクが競合している。

方向性の優位が不足しているため見送る。

## 5\. A級候補

該当なし。

| 条件 | DXY | GOLD | ETH |
|--------|--------|--------|--------|
| CBS ≥75 | 75 | 74 | 72 |
| EMS ≥65 | 68 | 67 | 65 |
| 期待R ≥0.45 | 0.41 | 0.40 | 0.38 |
| MAE ≤0.25R | 0.32 | 0.33 | 0.34 |
| RR ≥1.2 | 1.63 | 1.62 | 1.54 |

方向あり判断は7件存在する。A級未達を理由にB級判断を消していない。

## 6\. B級監視候補

| 優先 | 資産 | 方向 | Entry | SL | TP1 | RR |
|--------|--------|--------|--------|--------|--------|--------|
| 1 | DXY（B+） | BUY | 105.85～106.05 | 105.15 | 107.25 | 1.63 |
| 2 | GOLD（B+） | SELL | 3690～3710 | 3830 | 3490 | 1.62 |
| 3 | ETH（B+） | SELL | 1390～1410 | 1530 | 1200 | 1.54 |
| 4 | USDJPY（B+） | SELL | 162.1～162.4 | 163.5 | 160.2 | 1.64 |
| 5 | US10Y（B+） | BUY | 4.86～4.88 | 4.77 | 5.02 | 1.50 |
| 6 | WTI | SELL | 79～80 | 84.5 | 72.5 | 1.40 |
| 7 | NASDAQ | SELL | 26100～26300 | 27200 | 24600 | 1.60 |

B+判定は最新較正係数が未確認のため、生の主観勝率を使用した参考判定である。

各候補のrisk\_pctは0.25%。日次合計上限は0.50%。

## 7\. 触らない資産

| 資産 | 見送り理由 |
|--------|--------|
| BTC | MES不足・ETF流出・CME根拠不足 |
| SPX | 反発と下落継続仮説の競合 |
| VIX | 株式反発とイベントリスクの競合 |

## 8\. 後日検証ポイント

### RR・SL幅検算

| 資産 | ATR10 | 最短SL幅 | 中点SL幅 | TP1距離 | RR |
|--------|--------|--------|--------|--------|--------|
| GOLD | 111.95 | 120 | 130 | 210 | 1.62 |
| ETH | 81.733 | 120 | 130 | 200 | 1.54 |
| WTI | 2.800 | 4.50 | 5.00 | 7.00 | 1.40 |
| USDJPY | 0.8804 | 1.10 | 1.25 | 2.05 | 1.64 |
| NASDAQ | 736.33 | 900 | 1000 | 1600 | 1.60 |
| DXY | 0.579 | 0.70 | 0.80 | 1.30 | 1.63 |
| US10Y | 0.0631 | 0.090 | 0.100 | 0.150 | 1.50 |

プログラムによる検算を実施し、全7件でATR10下限を満たすことを確認した。

ただし、前営業日の確定高安値は全資産について取得できていない。

今回の重点検証は、ドル高・米金利上昇が金と暗号資産の下落を持続させるかどうかである。

基本時間決済日は12月24日。NQZ26については12月18日の満期により通常の5営業日評価ができないため、満期処理を別途識別する必要がある。

## 9\. Obsidian保存用Observation Draft

```markdown
# TSO Observation — 2026-12-17

model: GPT-6.2
run_type: manual_recovery
mode: NORMAL_DEFENSIVE
regime: EVENT
market_leader: DXY

atr_table: as_of=2026-12-15
atr_table_updated: 2026-12-16T16:17:40Z
atr_source: github_direct

A_count: 0
B_count: 7
B_plus_count: 5
NO_TRADE_count: 3

daily_risk_limit_pct: 0.50

## Priority
DXY BUY
GOLD SELL
ETH SELL

## Direction changes
GOLD: BUY to SELL
DXY: NONE to BUY
US10Y: SELL to BUY
SPX: SELL to NONE
VIX: BUY to NONE

## Infrastructure
scheduled_run_status: completed
scheduled_result_available: false
web_search: success
github_raw_fetch: failed
github_direct_fetch: success
signal_ledger_fetch: success
ledger_latest_date: 2026-12-15
missing_ledger_dates: 2026-12-16,2026-12-17

## Research
米株反発と暗号資産下落の乖離。
ドル高と米長期金利上昇。
GOLDの売り方向への転換。
中央銀行イベントによる逆行リスク。

## Quality
atr_coverage: 10/10
reference_price_coverage: 10/10
rr_machine_check: 7/7
atr_floor_machine_check: 7/7
csv_column_check: 10/10
invalidation_complete: false
external_write: false

## Review
time_exit: 2026-12-24
equity_futures_expiration: 2026-12-18
```

## 10\. TSO\_LOG

### CSV

```csv
date,signal_id,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,rr,win_prob,expected_r,tq_score,opp_score,no_trade_score,risk_pct,regime,ems,ffs,cds,ias,cbs,mes,invalidation,verification_target,verified_status
2026-12-17,20261217_GOLD_SELL_RALLY,GOLD,SELL,B,RALLY,3690,3710,3830,3490,3400,1.62,0.59,0.4,73,76,38,0.25,EVENT,67,71,74,66,74,65,above_3830_rates_dollar_event,GCG27_5D,partially_verified
2026-12-17,20261217_BTC_NONE_NO_TRADE,BTC,NONE,NO_TRADE,NO_TRADE,,,,,,,,,52,50,76,,EVENT,49,43,59,55,58,47,ETF_outflow_CME_unverified,BTCUSD_SPOT_5D,partially_verified
2026-12-17,20261217_ETH_SELL_RALLY,ETH,SELL,B,RALLY,1390,1410,1530,1200,1130,1.54,0.58,0.38,73,75,39,0.25,EVENT,65,68,73,64,72,61,above_1530_crypto_reversal,ETHUSD_SPOT_5D,partially_verified
2026-12-17,20261217_WTI_SELL_RALLY,WTI,SELL,B,RALLY,79,80,84.5,72.5,69,1.4,0.55,0.26,63,65,49,0.25,EVENT,61,63,65,59,66,61,above_84.5_supply_event,CLF27_5D,partially_verified
2026-12-17,20261217_USDJPY_SELL_REVERSAL,USDJPY,SELL,B,REVERSAL,162.1,162.4,163.5,160.2,158.9,1.64,0.56,0.35,70,73,43,0.25,EVENT,64,62,69,73,73,67,above_163.5_BOJ_event,USDJPY_SPOT_5D,partially_verified
2026-12-17,20261217_SPX_NONE_NO_TRADE,SPX,NONE,NO_TRADE,NO_TRADE,,,,,,,,,53,49,76,,EVENT,50,56,52,49,55,53,rebound_expiry_direction_conflict,ESZ26_5D,partially_verified
2026-12-17,20261217_NASDAQ_SELL_RALLY,NASDAQ,SELL,B,RALLY,26100,26300,27200,24600,24000,1.6,0.53,0.2,65,66,50,0.25,EVENT,60,58,66,62,66,57,above_27200_expiry_event,NQZ26_5D,partially_verified
2026-12-17,20261217_DXY_BUY_PULLBACK,DXY,BUY,B,PULLBACK,105.85,106.05,105.15,107.25,107.8,1.63,0.59,0.41,74,77,36,0.25,EVENT,68,72,74,67,75,70,below_105.15_ECB_BOE_BOJ,DXY_INDEX_5D,partially_verified
2026-12-17,20261217_US10Y_BUY_PULLBACK,US10Y,BUY,B,PULLBACK,4.86,4.88,4.77,5.02,5.1,1.5,0.57,0.31,69,70,43,0.25,EVENT,64,68,69,65,70,65,below_4.77_policy_event,US10Y_YIELD_5D,partially_verified
2026-12-17,20261217_VIX_NONE_NO_TRADE,VIX,NONE,NO_TRADE,NO_TRADE,,,,,,,,,49,45,77,,EVENT,48,50,47,51,52,50,rebound_event_conflict,VIX_INDEX_5D,partially_verified
```

### JSON

```json
{
  "date": "2026-12-17",
  "model": "GPT-6.2",
  "run_type": "manual_recovery",
  "regime": "EVENT",
  "market_leader": "DXY",
  "atr_table": {
    "status": "available",
    "source": "github_direct",
    "as_of": "2026-12-15",
    "updated_at_utc": "2026-12-16T16:17:40Z"
  },
  "counts": {
    "A": 0,
    "B": 7,
    "B_plus_subset": 5,
    "NO_TRADE": 3,
    "total": 10
  },
  "columns": [
    "date","signal_id","asset","side","rank","type",
    "entry_low","entry_high","sl","tp1","tp2","rr",
    "win_prob","expected_r","tq_score","opp_score",
    "no_trade_score","risk_pct","regime","ems","ffs",
    "cds","ias","cbs","mes","invalidation",
    "verification_target","verified_status"
  ],
  "rows": [
    ["2026-12-17","20261217_GOLD_SELL_RALLY","GOLD","SELL","B","RALLY",3690,3710,3830,3490,3400,1.62,0.59,0.4,73,76,38,0.25,"EVENT",67,71,74,66,74,65,"above_3830_rates_dollar_event","GCG27_5D","partially_verified"],
    ["2026-12-17","20261217_BTC_NONE_NO_TRADE","BTC","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,52,50,76,null,"EVENT",49,43,59,55,58,47,"ETF_outflow_CME_unverified","BTCUSD_SPOT_5D","partially_verified"],
    ["2026-12-17","20261217_ETH_SELL_RALLY","ETH","SELL","B","RALLY",1390,1410,1530,1200,1130,1.54,0.58,0.38,73,75,39,0.25,"EVENT",65,68,73,64,72,61,"above_1530_crypto_reversal","ETHUSD_SPOT_5D","partially_verified"],
    ["2026-12-17","20261217_WTI_SELL_RALLY","WTI","SELL","B","RALLY",79,80,84.5,72.5,69,1.4,0.55,0.26,63,65,49,0.25,"EVENT",61,63,65,59,66,61,"above_84.5_supply_event","CLF27_5D","partially_verified"],
    ["2026-12-17","20261217_USDJPY_SELL_REVERSAL","USDJPY","SELL","B","REVERSAL",162.1,162.4,163.5,160.2,158.9,1.64,0.56,0.35,70,73,43,0.25,"EVENT",64,62,69,73,73,67,"above_163.5_BOJ_event","USDJPY_SPOT_5D","partially_verified"],
    ["2026-12-17","20261217_SPX_NONE_NO_TRADE","SPX","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,53,49,76,null,"EVENT",50,56,52,49,55,53,"rebound_expiry_direction_conflict","ESZ26_5D","partially_verified"],
    ["2026-12-17","20261217_NASDAQ_SELL_RALLY","NASDAQ","SELL","B","RALLY",26100,26300,27200,24600,24000,1.6,0.53,0.2,65,66,50,0.25,"EVENT",60,58,66,62,66,57,"above_27200_expiry_event","NQZ26_5D","partially_verified"],
    ["2026-12-17","20261217_DXY_BUY_PULLBACK","DXY","BUY","B","PULLBACK",105.85,106.05,105.15,107.25,107.8,1.63,0.59,0.41,74,77,36,0.25,"EVENT",68,72,74,67,75,70,"below_105.15_ECB_BOE_BOJ","DXY_INDEX_5D","partially_verified"],
    ["2026-12-17","20261217_US10Y_BUY_PULLBACK","US10Y","BUY","B","PULLBACK",4.86,4.88,4.77,5.02,5.1,1.5,0.57,0.31,69,70,43,0.25,"EVENT",64,68,69,65,70,65,"below_4.77_policy_event","US10Y_YIELD_5D","partially_verified"],
    ["2026-12-17","20261217_VIX_NONE_NO_TRADE","VIX","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,49,45,77,null,"EVENT",48,50,47,51,52,50,"rebound_event_conflict","VIX_INDEX_5D","partially_verified"]
  ],
  "invalidation_check": {
    "20261215_GOLD_BUY_PULLBACK": "unknown",
    "20261211_BTC_BUY_PULLBACK": "fired",
    "20261215_ETH_SELL_RALLY": "unknown",
    "20261215_WTI_SELL_RALLY": "unknown",
    "20261215_USDJPY_SELL_REVERSAL": "unknown",
    "20261215_SPX_SELL_RALLY": "unknown",
    "20261215_NASDAQ_SELL_RALLY": "unknown",
    "20261209_DXY_BUY_PULLBACK": "unknown",
    "20261215_US10Y_SELL_RALLY": "unknown",
    "20261215_VIX_BUY_PULLBACK": "unknown"
  },
  "b_plus_assets": [
    "DXY",
    "GOLD",
    "ETH",
    "USDJPY",
    "US10Y"
  ],
  "quality": {
    "fresh_web_search": true,
    "github_raw_fetch_success": false,
    "github_direct_fetch_success": true,
    "signal_ledger_retrieved": true,
    "reference_prices_available": 10,
    "atr10_available": 10,
    "futures_contracts_identified": 4,
    "directional_signals": 7,
    "rr_arithmetic_verified": 7,
    "atr_floor_compliant": 7,
    "csv_column_count_verified": true,
    "invalidation_fired": 1,
    "invalidation_complete": false,
    "previous_day_range_complete": false,
    "external_write": false,
    "log_rows": 10
  }
}
```

---

## 障害調査・復旧結果

| 項目 | 結果 |
|--------|--------|
| 定期タスク設定 | 正常・有効 |
| 自動実行ステータス | 完了 |
| 自動生成結果の取得 | 異常 |
| Web検索 | 正常 |
| GitHub直接取得 | 正常 |
| ATR10更新 | 正常 |
| 台帳の最終記録 | 12月15日 |
| 12月16日分の台帳 | 欠損 |
| 12月17日分の手動生成 | 完了 |
| RR機械検算 | 7/7 |
| CSV機械検算 | 全10行28列 |

**本日12月17日分の手動出力は完了した。**

今回の障害は、市場データの取得不能やGitHubの権限不足では説明できない。定期実行から回答生成までの工程に問題が生じている可能性が高い。

なお、12月16日分については後から得た情報で当日の予測を捏造しないため、欠損のまま明示している。今回の生成はチャット上への出力であり、GitHubへの書き込みと定期タスクの設定変更は行っていない。
