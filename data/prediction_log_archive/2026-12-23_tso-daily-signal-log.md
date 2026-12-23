<!-- source: ChatGPT会話「TSO Daily Signal Log v2」手動復旧実行 2026-12-23 13時台 JST -->
<!-- transport: ChatGPT read_thread raw Markdown (manual recovery) -> tools/archive_gpt_prose.py -->
<!-- archived_at: 2026-12-23T23:01:58Z / chars: 14767 / 値は無修正 -->

# Tactical Swing OS｜2026年12月23日（水）

実行モデル：GPT-6.2
実行区分：手動復旧・13時台（日本時間）
運用モード：通常寄り防御
市場レジーム：EVENT
本日の市場の主役：NASDAQ

atr\_table: as\_of=2026-12-21
atr\_table\_updated: 2026-12-22T17:31:57Z

## 1\. 本日の結論

**昨日までのNASDAQ・SPXの買い判断を売りに転換する。GOLDは売り方向を継続するが、暗号資産は急反発を受けてETHを買い方向へ変更する。**

今晩22時30分に米国のPCE物価指数とGDP確報値の発表が予定されている。

| 優先 | 資産 | 方向 | 判定 | 主観勝率 | 期待R |
|--------|--------|--------|--------|--------|--------|
| 1 | NASDAQ | SELL | B+ | 62% | \+0.48 |
| 2 | GOLD | SELL | B+ | 61% | \+0.43 |
| 3 | US10Y | BUY | B+ | 60% | \+0.40 |
| 4 | USDJPY | SELL | B+ | 56% | \+0.28 |
| 5 | ETH | BUY | B | 55% | \+0.26 |
| 6 | SPX | SELL | B | 55% | \+0.25 |
| 7 | DXY | BUY | B+ | 55% | \+0.25 |
| 8 | VIX | BUY | B | 56% | \+0.25 |
| — | BTC | NONE | NO\_TRADE | — | — |
| — | WTI | NONE | NO\_TRADE | — | — |

### 本日の売買水準一覧

| 資産 | 方向 | Entry帯 | SL | TP1 | RR |
|--------|--------|--------|--------|--------|--------|
| NASDAQ | SELL | 27950～28150 | 29000 | 26550 | 1.58 |
| GOLD | SELL | 3625～3645 | 3750 | 3460 | 1.52 |
| US10Y | BUY | 4.99～5.01 | 4.91 | 5.14 | 1.56 |
| USDJPY | SELL | 161.65～161.85 | 162.80 | 160.10 | 1.57 |
| ETH | BUY | 1500～1530 | 1360 | 1750 | 1.52 |
| SPX | SELL | 7410～7450 | 7620 | 7145 | 1.50 |
| DXY | BUY | 105.90～106.05 | 105.15 | 107.25 | 1.55 |
| VIX | BUY | 16.50～17.50 | 12.80 | 23.30 | 1.50 |

- A級：0件
- B級：8件
- B+参考候補：5件（B級の内数）
- NO\_TRADE：2件

**現時点で特に注目するのはNASDAQの戻り売りとGOLDの戻り売り。** ただし、PCE発表前後には方向が大きく変化する可能性がある。上記は本日の分析・監視水準であり、取得価格は遅延値を含むため、発注前には現在値と指定系列との価格差を確認する必要がある。

## 2\. 前回判断の簡易検証

GitHubのシグナル台帳を直接取得し、12月22日分の10資産すべてが正常に登録されていることを確認した。

| 資産 | 前回方向 | 無効化水準 | 確認高値・安値 | 判定 |
|--------|--------|--------|--------|--------|
| GOLD | SELL | 3790超 | 高値3644.70 | not\_fired |
| ETH | SELL | 1640超 | 高値1581.90 | not\_fired |
| WTI | SELL（12/17） | 84.50超 | 旧限月高値82.73 | not\_fired |
| USDJPY | SELL | 163.20超 | 高値161.80 | not\_fired |
| SPX | BUY | 7150割れ | 安値7344.25 | not\_fired |
| NASDAQ | BUY | 27000割れ | 安値27577.75 | not\_fired |
| DXY | BUY | 105.05割れ | 安値106.00 | not\_fired |
| US10Y | BUY | 4.87割れ | 安値5.002 | not\_fired |
| VIX | SELL（12/21） | 24.50超 | 高値18.22 | not\_fired |

判定は取得できた日足および本日の途中観測範囲に基づく。

WTIについては、旧1月限CLF27の満期までの価格を確認できた。新2月限の急上昇と混同せず判定した。citeturn475303819search1turn749078994search0

invalidation\_check: 20261222\_GOLD\_SELL\_RALLY=not\_fired, 20261222\_ETH\_SELL\_RALLY=not\_fired, 20261217\_WTI\_SELL\_RALLY=not\_fired, 20261222\_USDJPY\_SELL\_REVERSAL=not\_fired, 20261222\_SPX\_BUY\_PULLBACK=not\_fired, 20261222\_NASDAQ\_BUY\_PULLBACK=not\_fired, 20261222\_DXY\_BUY\_PULLBACK=not\_fired, 20261222\_US10Y\_BUY\_PULLBACK=not\_fired, 20261221\_VIX\_SELL\_RALLY=not\_fired

新規判断の方向転換は、過去シグナルの無効化とは独立して行う。

## 3\. 市場全体の前提

### 基準価格・ATR10

| 資産 | 最新取得参考価格 | ATR表終値 | ATR10 |
|--------|--------|--------|--------|
| GOLD | 3614.27 | 3635.90 | 99.85 |
| BTC | 47437.12 | 44984.30 | 2087.10 |
| ETH | 1530.27 | 1485.67 | 85.772 |
| WTI | 84.25 | 81.67 | 2.626 |
| USDJPY | 161.61 | 161.691 | 0.8126 |
| SPX | 7391.25 | 7414.75 | 161.25 |
| NASDAQ | 27860.00 | 28177.50 | 788.61 |
| DXY | 106.20 | 106.16 | 0.663 |
| US10Y | 5.0236% | 5.010% | 0.063 |
| VIX | 17.35 | 17.00 | 3.413 |

先物指定限月：

- GOLD：GCG27
- WTI：CLG27
- SPX：ESH27
- NASDAQ：NQH27

価格は12月23日のアジア時間に取得できた観測値を中心とする。VIXは12月22日の終値。BTC・ETHの参考価格は日本時間9時台、米金利は10時台の観測値であり、13時台のリアルタイムティックではない。citeturn456108483search4turn505725291search0turn877977126search0turn813845396search1turn634311917search2turn498881292search3turn475821283news24turn771951049search0turn645964023search0

urlATR10参照表原本https://github.com/Tadaim2tk/tactical-swing-os/blob/main/data/atr10_reference.csv

### 今日の市場を動かす4つの要因

**① 半導体輸出規制懸念の再燃**

米国議会による対中AI半導体輸出規制の強化案が、テクノロジー株に対する売り圧力となっている。昨晩の米国市場では半導体株指数が4.5%下落し、本日のアジア市場にも波及している。citeturn869968404news47turn869968404news48

**② 米10年債利回りが5%を突破**

株式市場、とりわけ高PERの成長株に対する逆風。金価格の下落とも整合する。

**③ 原油価格の急上昇**

中東の供給懸念からWTIが3%以上上昇。エネルギー価格上昇によるインフレ再加速も警戒される。citeturn869968404news48

**④ 暗号資産市場は独自の買い戻し**

BTCは45000ドル付近から、一時49000ドル台まで急反発した。株式市場が下落する中での上昇であり、単純なリスクオンとは異なる。citeturn505725291search3turn351845125search3

## 4\. 10資産別判断

### GOLD — B+ SELL\_RALLY

- CBS：80
- EMS：73
- 想定MAE：0.29R

米金利上昇を背景とする下落構造が継続している。昨日の2027年2月限清算値も3607.30ドルまで下落した。citeturn498881292news24

売りの方向性は維持するが、すでに下落が進んでいるため、3625～3645ドルへの反発を想定した戻り売りとする。

### BTC — NO\_TRADE

- CBS：63
- EMS：58
- MES：54

短期的な上昇構造は改善した。ただし、12月22日の大幅な反発にはショートカバーの影響がある。

BTC現物ETFは直近7日間で約5.68億ドルの純流出となっており、最新日の集計も未完了。CME建玉・basisの十分な裏付けがないため見送る。citeturn869968404search2

### ETH — B BUY\_PULLBACK

- CBS：68
- EMS：61
- 想定MAE：0.38R

1447ドル台から1579ドル台まで反発。昨日の売り継続よりも、1500ドル付近での押し目形成を優先して観察する。

ただし、1580～1590ドル付近の抵抗帯を明確に突破していないため、強いトレンド反転とは判断しない。

前日の値幅約134ドルを考慮し、SLを1360ドルに設定した。

### WTI — NO\_TRADE

- CBS：59
- EMS：58
- MES：58

供給ショックによる急上昇直後。現段階では供給懸念がさらに拡大するのか、リスクプレミアムが剥落するのか判断しにくい。

方向を追随するより、新しい価格帯の形成を待つ。

### USDJPY — B+ SELL\_REVERSAL

- CBS：71
- EMS：63
- 想定MAE：0.34R

本日公表された日銀金融政策決定会合議事要旨でも、追加利上げに前向きな姿勢が確認された。citeturn475821283news24

円高方向を維持するが、米国の金利上昇が反対材料となる。161.65～161.85円を戻り売りの観察帯とする。

### SPX — B SELL\_RALLY

- CBS：68
- EMS：61
- 想定MAE：0.39R

昨日までの買い判断を売りへ変更する。

ただし、半導体株の下落に比べると市場全体の下落は限定的である。そのためNASDAQより確信度は低い。

### NASDAQ — B+ SELL\_RALLY

**本日の第一観察候補。**

- CBS：84
- EMS：77
- 想定MAE：0.29R

輸出規制、半導体株の売り、長期金利上昇という複数の下落要因が重なっている。

前営業日のNQH27の高安値を確認したうえで、27950～28150の戻り売りを設定した。

Entry帯に到達しなかった場合の終値成行参加規則は変更しない。期待Rにも未到達による不参加確率を含めていない。

### DXY — B+ BUY\_PULLBACK

- CBS：70
- EMS：63
- 想定MAE：0.38R

米金融引き締め観測はドルを支える一方、すでにドル高が相当程度織り込まれている。

PCEが市場予想を下回った場合には、ドルの利益確定売りが加速する可能性がある。

### US10Y — B+ BUY\_PULLBACK

- CBS：80
- EMS：75
- 想定MAE：0.30R

5%突破を評価し、利回り上昇方向を維持する。

エネルギー価格上昇が追加的なインフレ要因となるが、今晩のPCE発表が主要な分岐点になる。

BUYは債券価格ではなく利回りの上昇予測を意味する。

### VIX — B BUY\_PULLBACK

- CBS：68
- EMS：62
- 想定MAE：0.40R

半導体株の急落に対し、VIXの上昇はまだ限定的である。

17台という水準から、イベント発表や年末の流動性低下を背景とするボラティリティ上昇を観察する。VIX現物指数の方向予測であり、VIX先物の売買価格ではない。

## 5\. A級候補

該当なし。

NASDAQはCBS・EMS・期待R・RRの条件を満たしているが、想定MAEが0.29Rである。また、今夜の重要指標発表を控えている。

ATR10取得失敗やロット制約を理由とした格下げではない。

## 6\. B級監視候補

実際に取引対象を絞るなら、本日は以下の順番で観察する。

| 優先順位 | 資産 | 評価 |
|--------|--------|--------|
| 1 | NASDAQ SELL | 下落要因が最も重複 |
| 2 | GOLD SELL | 金利との整合性が高い |
| 3 | USDJPY SELL | 日銀の引き締め姿勢 |
| 4 | ETH BUY | 独自の反発だが持続性は未確定 |
| 5 | SPX SELL | NASDAQより下落圧力が弱い |

DXY・US10Y・VIXについても通常どおり検証対象として記帳する。

各B級のリスク配分は0.25%。日次合計上限は0.50%とする。NASDAQとSPXなど、相関の高いポジションへの重複配分には注意する。

## 7\. 触らない資産

- BTC：急反発の持続性、ETF・CME需給の裏付け不足
- WTI：供給ショック直後の方向不安定性

## 8\. 後日検証ポイント

### 今晩の重要イベント

| 日本時間 | イベント |
|--------|--------|
| 22:30 | 米11月PCE物価指数 |
| 22:30 | 米第3四半期GDP確報値 |
| 翌1:00以降 | 米国市場の指標消化・方向確認 |

PCE・GDPの発表時刻は米経済分析局の公式スケジュールで確認済み。citeturn416035770search0

| PCE結果 | 想定される市場反応 |
|--------|--------|
| 予想を上回る | GOLD・NASDAQ下落、米金利・ドル上昇 |
| 予想付近 | 半導体規制懸念など既存テーマを継続 |
| 予想を下回る | GOLD・NASDAQ反発、米金利低下 |

### SL・RR検算

| 資産 | ATR10 | 最短SL幅 | 中点SL幅 | RR |
|--------|--------|--------|--------|--------|
| GOLD | 99.85 | 105 | 115 | 1.52 |
| ETH | 85.772 | 140 | 155 | 1.52 |
| USDJPY | 0.8126 | 0.95 | 1.05 | 1.57 |
| SPX | 161.25 | 170 | 190 | 1.50 |
| NASDAQ | 788.61 | 850 | 950 | 1.58 |
| DXY | 0.663 | 0.75 | 0.825 | 1.55 |
| US10Y | 0.063 | 0.08 | 0.09 | 1.56 |
| VIX | 3.413 | 3.70 | 4.20 | 1.50 |

ATR10下限は8件すべて適合。今回はRRとCSV列数もプログラムによる検算を実施した。

12月24日の短縮取引、25日のクリスマス休場を考慮し、通常市場の5営業日目の参考日は12月30日とする。citeturn532279820search24

## 9\. Obsidian保存用Observation Draft

```markdown
# TSO Observation — 2026-12-23

model: GPT-6.2
execution: MANUAL_RECOVERY
execution_window: 13 JST
regime: EVENT
market_leader: NASDAQ

atr_table: as_of=2026-12-21
atr_table_updated: 2026-12-22T17:31:57Z
atr_source: github_direct

A_count: 0
B_count: 8
B_plus_reference_count: 5
NO_TRADE_count: 2

## Direction changes
NASDAQ: BUY to SELL
SPX: BUY to SELL
ETH: SELL to BUY
VIX: NO_TRADE to BUY

## Market themes
AI chip export restrictions
US10Y above 5 percent
Gold weakness
Crypto short covering
Oil supply shock
US PCE and GDP release

## Infrastructure
fresh_web_search: success
github_raw_dated: failed
github_raw_plain: failed
github_direct_fetch: success
ledger_latest_date: 2026-12-22
previous_day_rows: 10
atr_coverage: 10/10
reference_price_coverage: 10/10
atr_floor_compliant: 8/8
rr_program_check: passed
csv_column_check: passed
external_write: false

## Observation
定時出力失敗後の午後の再生成。
朝の価格への遡及約定は禁止。
株価指数の買い判断から売り判断への転換。
PCE発表後の方向整合性を検証する。
```

## 10\. TSO\_LOG

### CSV

```csv
date,signal_id,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,rr,win_prob,expected_r,tq_score,opp_score,no_trade_score,risk_pct,regime,ems,ffs,cds,ias,cbs,mes,invalidation,verification_target,verified_status
2026-12-23,20261223_GOLD_SELL_RALLY,GOLD,SELL,B,RALLY,3625,3645,3750,3460,3380,1.52,0.61,0.43,80,81,36,0.25,EVENT,73,76,79,69,80,74,above_3750_PCE_yield_reversal,GCG27_5D,partially_verified
2026-12-23,20261223_BTC_NONE_NO_TRADE,BTC,NONE,NO_TRADE,NO_TRADE,,,,,,,,,63,57,75,,MIXED,58,49,65,58,63,54,ETF_CME_unconfirmed_short_squeeze,BTCUSD_SPOT_5D,partially_verified
2026-12-23,20261223_ETH_BUY_PULLBACK,ETH,BUY,B,PULLBACK,1500,1530,1360,1750,1840,1.52,0.55,0.26,66,68,48,0.25,EVENT,61,62,66,63,68,61,below_1360_rebound_failure_PCE,ETHUSD_SPOT_5D,partially_verified
2026-12-23,20261223_WTI_NONE_NO_TRADE,WTI,NONE,NO_TRADE,NO_TRADE,,,,,,,,,57,59,78,,EVENT,58,61,52,55,59,58,supply_shock_no_follow_through,CLG27_5D,partially_verified
2026-12-23,20261223_USDJPY_SELL_REVERSAL,USDJPY,SELL,B,REVERSAL,161.65,161.85,162.8,160.1,159.25,1.57,0.56,0.28,70,71,46,0.25,EVENT,63,63,68,72,71,65,above_162.8_PCE_BOJ_risk,USDJPY_SPOT_5D,partially_verified
2026-12-23,20261223_SPX_SELL_RALLY,SPX,SELL,B,RALLY,7410,7450,7620,7145,7010,1.5,0.55,0.25,66,69,49,0.25,EVENT,61,60,68,63,68,63,above_7620_chip_policy_reversal_PCE,ESH27_5D,partially_verified
2026-12-23,20261223_NASDAQ_SELL_RALLY,NASDAQ,SELL,B,RALLY,27950,28150,29000,26550,25600,1.58,0.62,0.48,83,86,28,0.25,EVENT,77,76,84,75,84,77,above_29000_chip_policy_reversal_PCE,NQH27_5D,partially_verified
2026-12-23,20261223_DXY_BUY_PULLBACK,DXY,BUY,B,PULLBACK,105.9,106.05,105.15,107.25,107.8,1.55,0.55,0.25,68,69,46,0.25,EVENT,63,65,69,62,70,64,below_105.15_PCE_risk,DXY_INDEX_5D,partially_verified
2026-12-23,20261223_US10Y_BUY_PULLBACK,US10Y,BUY,B,PULLBACK,4.99,5.01,4.91,5.14,5.22,1.56,0.6,0.4,80,81,34,0.25,EVENT,75,77,80,72,80,75,below_4.91_PCE_disinflation,US10Y_YIELD_5D,partially_verified
2026-12-23,20261223_VIX_BUY_PULLBACK,VIX,BUY,B,PULLBACK,16.5,17.5,12.8,23.3,26.5,1.5,0.56,0.25,65,68,46,0.25,EVENT,62,59,69,65,68,64,below_12.8_volatility_compression,VIX_INDEX_5D,partially_verified
```

### JSON

```json
{
  "date": "2026-12-23",
  "model": "GPT-6.2",
  "execution": "MANUAL_RECOVERY",
  "execution_window": "13 JST",
  "regime": "EVENT",
  "market_leader": "NASDAQ",
  "atr_table": {
    "status": "available",
    "as_of": "2026-12-21",
    "updated_at_utc": "2026-12-22T17:31:57Z",
    "source": "github_direct",
    "sha": "12d076f6301432b0b091b01c814ce8638891b886"
  },
  "counts": {
    "A": 0,
    "B": 8,
    "B_plus_reference_subset": 5,
    "NO_TRADE": 2,
    "total": 10
  },
  "columns": ["date","signal_id","asset","side","rank","type","entry_low","entry_high","sl","tp1","tp2","rr","win_prob","expected_r","tq_score","opp_score","no_trade_score","risk_pct","regime","ems","ffs","cds","ias","cbs","mes","invalidation","verification_target","verified_status"],
  "rows": [
    ["2026-12-23","20261223_GOLD_SELL_RALLY","GOLD","SELL","B","RALLY",3625,3645,3750,3460,3380,1.52,0.61,0.43,80,81,36,0.25,"EVENT",73,76,79,69,80,74,"above_3750_PCE_yield_reversal","GCG27_5D","partially_verified"],
    ["2026-12-23","20261223_BTC_NONE_NO_TRADE","BTC","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,63,57,75,null,"MIXED",58,49,65,58,63,54,"ETF_CME_unconfirmed_short_squeeze","BTCUSD_SPOT_5D","partially_verified"],
    ["2026-12-23","20261223_ETH_BUY_PULLBACK","ETH","BUY","B","PULLBACK",1500,1530,1360,1750,1840,1.52,0.55,0.26,66,68,48,0.25,"EVENT",61,62,66,63,68,61,"below_1360_rebound_failure_PCE","ETHUSD_SPOT_5D","partially_verified"],
    ["2026-12-23","20261223_WTI_NONE_NO_TRADE","WTI","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,57,59,78,null,"EVENT",58,61,52,55,59,58,"supply_shock_no_follow_through","CLG27_5D","partially_verified"],
    ["2026-12-23","20261223_USDJPY_SELL_REVERSAL","USDJPY","SELL","B","REVERSAL",161.65,161.85,162.8,160.1,159.25,1.57,0.56,0.28,70,71,46,0.25,"EVENT",63,63,68,72,71,65,"above_162.8_PCE_BOJ_risk","USDJPY_SPOT_5D","partially_verified"],
    ["2026-12-23","20261223_SPX_SELL_RALLY","SPX","SELL","B","RALLY",7410,7450,7620,7145,7010,1.5,0.55,0.25,66,69,49,0.25,"EVENT",61,60,68,63,68,63,"above_7620_chip_policy_reversal_PCE","ESH27_5D","partially_verified"],
    ["2026-12-23","20261223_NASDAQ_SELL_RALLY","NASDAQ","SELL","B","RALLY",27950,28150,29000,26550,25600,1.58,0.62,0.48,83,86,28,0.25,"EVENT",77,76,84,75,84,77,"above_29000_chip_policy_reversal_PCE","NQH27_5D","partially_verified"],
    ["2026-12-23","20261223_DXY_BUY_PULLBACK","DXY","BUY","B","PULLBACK",105.9,106.05,105.15,107.25,107.8,1.55,0.55,0.25,68,69,46,0.25,"EVENT",63,65,69,62,70,64,"below_105.15_PCE_risk","DXY_INDEX_5D","partially_verified"],
    ["2026-12-23","20261223_US10Y_BUY_PULLBACK","US10Y","BUY","B","PULLBACK",4.99,5.01,4.91,5.14,5.22,1.56,0.6,0.4,80,81,34,0.25,"EVENT",75,77,80,72,80,75,"below_4.91_PCE_disinflation","US10Y_YIELD_5D","partially_verified"],
    ["2026-12-23","20261223_VIX_BUY_PULLBACK","VIX","BUY","B","PULLBACK",16.5,17.5,12.8,23.3,26.5,1.5,0.56,0.25,65,68,46,0.25,"EVENT",62,59,69,65,68,64,"below_12.8_volatility_compression","VIX_INDEX_5D","partially_verified"]
  ],
  "invalidation_check": {
    "20261222_GOLD_SELL_RALLY": "not_fired",
    "20261222_ETH_SELL_RALLY": "not_fired",
    "20261217_WTI_SELL_RALLY": "not_fired",
    "20261222_USDJPY_SELL_REVERSAL": "not_fired",
    "20261222_SPX_BUY_PULLBACK": "not_fired",
    "20261222_NASDAQ_BUY_PULLBACK": "not_fired",
    "20261222_DXY_BUY_PULLBACK": "not_fired",
    "20261222_US10Y_BUY_PULLBACK": "not_fired",
    "20261221_VIX_SELL_RALLY": "not_fired"
  },
  "quality": {
    "fresh_web_search": true,
    "github_raw_dated_success": false,
    "github_raw_plain_success": false,
    "github_direct_fetch_success": true,
    "ledger_retrieved": true,
    "ledger_latest_date": "2026-12-22",
    "previous_day_rows": 10,
    "reference_prices_available": 10,
    "atr10_reference_available": 10,
    "directional_signals": 8,
    "atr_floor_compliant": 8,
    "rr_program_check": true,
    "csv_column_check": true,
    "log_rows": 10,
    "columns_per_row": 28,
    "calibration_verified": false,
    "realtime_tick_verified": false,
    "external_write": false
  }
}
```

---

**12月23日分の手動再生成完了。**

今回は午後の新規判断として生成しており、朝7時の予測として遡及的に扱うべきではない。最新較正係数は未取得のため、B+分類は生の主観勝率による参考評価とした。また、GitHubへの本日分の取り込みは未確認である。

自動実行タスクの設定およびTSOの恒久的な運用規則は変更していない。
