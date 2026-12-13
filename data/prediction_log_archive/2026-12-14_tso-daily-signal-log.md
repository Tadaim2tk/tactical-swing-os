<!-- source: ChatGPT会話「TSO Daily Signal Log v2」定時実行 2026-12-14 07:00 JST -->
<!-- transport: DOM innerText -> Blob download -> tools/archive_gpt_prose.py -->
<!-- archived_at: 2026-12-13T22:59:10Z / chars: 14276 / 値は無修正 -->

# Tactical Swing OS — 2026年12月14日（月）

実行モデル：GPT-6.2
運用モード：通常寄り防御
判断期間：12月14日～18日（5営業日）
市場レジーム：MIXED
本日の市場の主役：USDJPY

`atr_table: as_of=2026-12-11`

`atr_table_updated: 2026-12-13T20:19:01Z`

本日はATR10参照表の取得に成功。10資産すべての基準価格・ATR10を確認した。先物4資産についても指定限月を使用する。

## 1\. 本日の結論

今週は、米国株の急落後の反発、原油価格の急落、BTCへの資金流入の回復、日銀金融政策決定会合という四つのテーマが交錯する。

特に注目するのはドル円。米国の金融引き締めがドルを支える一方、161円台という価格水準と日銀会合を考慮すると、円高方向への非対称性が生じている。

| 資産 | 方向 | 判定 | 勝率推定 | 期待R |
|--------|--------|--------|--------|--------|
| USDJPY | SELL | B+ | 59% | \+0.48 |
| GOLD | BUY | B+ | 57% | \+0.39 |
| NASDAQ | SELL | B | 54% | \+0.28 |
| SPX | SELL | B | 55% | \+0.31 |
| ETH | SELL | B | 55% | \+0.29 |
| WTI | SELL | B | 57% | \+0.34 |
| US10Y | SELL | B | 56% | \+0.32 |
| BTC | NONE | NO\_TRADE | — | — |
| DXY | NONE | NO\_TRADE | — | — |
| VIX | NONE | NO\_TRADE | — | — |

- A級：0件
- B級：7件（うちB+は2件）
- NO\_TRADE：3件
- データ基準価格取得率：10/10
- 最大日次リスク：0.50%

本日はUSDJPYとGOLDを優先観察する。ただし両者にはドル安という共通リスク要因がある。

私は金融アドバイザーではありません。以下の勝率・期待値・売買水準はTSOの研究用主観推定であり、統計的に保証された数値ではない。

## 2\. 前回判断の簡易検証

12月11日の米国市場では、前日の急落に対する反発が発生した。ただし週間ベースでは米国株の下落が続いている。

| 観察項目 | 最新確認結果 |
|--------|--------|
| 米国株 | 金曜反発・週間下落 |
| WTI | 約6%の急落 |
| GOLD | 安全資産需要が下支え |
| BTC | 週末に反発 |
| ETH | BTCに比べ資金フローが弱い |
| USDJPY | 161円台 |
| VIX | 26.23から23.25へ低下 |

出典：urlReuters・12月11日市場総括https://www.reuters.com/world/china/global-markets-wrapup-1-2026-12-11/、url12月11日市場データhttps://digest.quantmarketsresearch.com/markets-daily-digest-2026-12-11/

### Invalidation確認

過去台帳の所在確認のためGitHubのdataディレクトリへのアクセスを試みたが、Internal Errorが返った。直近の方向あり判断の正確なsignal\_idと無効化水準を復元できていない。

このため、本日の個別invalidation\_checkは未完了。存在を確認できないIDや判定結果は生成しない。これは今回の検証工程の欠損であり、新規10資産の記帳は継続する。

## 3\. 市場全体の前提

### 3-1. 基準価格・ATR10

url本日取得したATR10参照CSVhttps://raw.githubusercontent.com/Tadaim2tk/tactical-swing-os/main/data/atr10_reference.csv?d=20261214

| 資産 | 基準価格 | ATR10 | ATR比率 | 限月 |
|--------|--------|--------|--------|--------|
| GOLD | 3743.70 | 113.77 | 3.04% | GCG27 |
| BTC | 47602.10 | 4554.80 | 9.57% | 現物 |
| ETH | 1457.71 | 124.91 | 8.57% | 現物 |
| WTI | 77.20 | 3.12 | 4.04% | CLF27 |
| USDJPY | 161.56 | 0.8946 | 0.55% | — |
| SPX | 7068.75 | 123.03 | 1.74% | ESZ26 |
| NASDAQ | 26322.50 | 703.42 | 2.67% | NQZ26 |
| DXY | 105.51 | 0.627 | 0.59% | 指数 |
| US10Y | 4.883 | 0.0713 | 1.46% | 利回り |
| VIX | 23.25 | 3.537 | 15.21% | 指数 |

データ時点はBTC・ETHが12月12日、それ以外は12月11日。BTCについては12月13日付の報道でも47600ドル付近を確認した。ETHの週末最新値は未確認。

### 3-2. マクロ環境

米国株は金曜日に反発したが、週間ではS&amp;P500現物が約3.2%、NASDAQ総合が約2.5%下落している。

原油急落と米長期金利低下は株式市場を支える一方、AI関連投資の資金調達問題やFRBの金融引き締めは上値を抑える要因となる。

現状は全面的なリスクオンへの転換ではなく、急落後の部分的な反発と判断する。

### 3-3. 暗号資産の資金フロー

| 項目 | BTC | ETH |
|--------|--------|--------|
| 週間現物ETFフロー | \+5.71億ドル | \-2170万ドル |
| 金曜日のフロー | \-1.97億ドル | \-300万ドル |
| 資金フロー評価 | 改善 | 弱い |
| CME建玉・basis | 未確認 | 未確認 |

BTCの週間ETFフローは6週間ぶりに流入へ転じた。一方、金曜日には再び流出しており、持続的な資金流入とはまだ断定できない。

ETHはBTCに比べ資金流入が弱く、両者を同じ方向に評価する必要はない。

出典：url12月13日ETFフロー集計https://www.secondmooncoming.com/、urlBTC週間見通しhttps://financefeeds.com/bitcoin-price-week-ahead-btc-near-47600-before-ecb-boj/

### 3-4. 今週の重要イベント

| 日付 | イベント | 重要度 |
|--------|--------|--------|
| 12/14 | 日銀短観・8:50 | 高 |
| 12/14～15 | G20首脳会議 | 中 |
| 12/14 | オラクル決算 | 高 |
| 12/15 | 米PPI | 高 |
| 12/16 | 米小売売上高 | 高 |
| 12/17 | ECB・BOE政策金利 | 高 |
| 12/18 | 日銀政策金利・総裁会見 | 非常に高 |
| 12/18 | 米株価指数先物四半期限月満期 | 高 |

出典：url三菱UFJモルガン・スタンレー証券 経済カレンダーhttps://www.sc.mufg.jp/market/mnl/pdf/mnl202612/mnl_mcal_202612.pdf、url株探・今週の重要イベントhttps://s.kabutan.jp/news/n202612120156/

特にESZ26・NQZ26は今週満期を迎えるため、ロールオーバー後の価格を混同しないことが重要。

## 4\. 10資産別判断

### GOLD — B+ / BUY\_PULLBACK

基準価格：3743.70
参照限月：GCG27

| 項目 | 数値 |
|--------|--------|
| Entry | 3700～3720 |
| SL | 3580 |
| TP1 | 3910 |
| TP2 | 4000 |
| RR | 1.54 |
| SL距離 | 130 |
| SL / ATR10 | 1.14倍 |
| 想定MAE | 0.31R |
| 勝率 | 57% |
| expected\_r | \+0.39 |
| CBS / EMS | 74 / 67 |

米長期金利の低下、株式市場の不安定化、安全資産需要が支援材料。反対にFRBの引き締め姿勢が上値を抑える。

金利低下が続くなら押し目買いが優位と推定する。直近の大きな値動きを考慮してSL幅は130ドル確保する。

無効化：3580割れ。

### BTC — NO\_TRADE

基準価格：47602.10
ATR10：4554.80

週間ETFフロー改善は明確な好材料。ただし金曜日の流出と高い日次変動率が残る。

現状では上昇転換と下落トレンド中の反発を区別しにくい。CME建玉・basisも未確認であり、方向判断は保留する。

MES：54
CBS：58
NO\_TRADEスコア：73

### ETH — B / SELL\_RALLY

基準価格：1457.71

| 項目 | 数値 |
|--------|--------|
| Entry | 1500～1530 |
| SL | 1660 |
| TP1 | 1290 |
| TP2 | 1200 |
| RR | 1.55 |
| SL距離 | 145 |
| SL / ATR10 | 1.16倍 |
| 想定MAE | 0.39R |
| 勝率 | 55% |
| expected\_r | \+0.29 |
| CBS / EMS | 66 / 59 |

BTCの資金フローが改善する一方、ETHでは週間流出が継続している。相対的な弱さを利用した戻り売りを観察する。

ただしBTCが強い上昇に移行すれば、ETHも連動して上昇する可能性が高い。週末最新価格が未確認である点も留意する。

無効化：1660超え。

### WTI — B / SELL\_RALLY

基準価格：77.20
参照限月：CLF27

| 項目 | 数値 |
|--------|--------|
| Entry | 79.50～80.50 |
| SL | 85.00 |
| TP1 | 72.50 |
| TP2 | 69.50 |
| RR | 1.50 |
| SL距離 | 5.00 |
| SL / ATR10 | 1.60倍 |
| 想定MAE | 0.38R |
| 勝率 | 57% |
| expected\_r | \+0.34 |
| CBS / EMS | 69 / 61 |

金曜日の急落は地政学的な供給懸念の後退による影響が大きい。急落直後の成行売りではなく、戻りを待つ。

ATR10は3.12だが、金曜日の急変を考慮して5ドルのSL距離を設定する。前日の正確な高値・安値は未確認。

無効化：85.00超え。

### USDJPY — B+ / SELL\_REVERSAL

基準価格：161.56

| 項目 | 数値 |
|--------|--------|
| Entry | 161.70～162.10 |
| SL | 163.20 |
| TP1 | 159.70 |
| TP2 | 157.80 |
| RR | 1.69 |
| SL距離 | 1.30 |
| SL / ATR10 | 1.45倍 |
| 想定MAE | 0.32R |
| 勝率 | 59% |
| expected\_r | \+0.48 |
| CBS / EMS | 78 / 69 |

本日の最優先観察候補。

米長期金利が低下している一方、ドル円は161円台に位置している。日銀会合を控え、円売りポジションの巻き戻しが発生する余地がある。

また、介入が実施された場合の下落幅は通常の上昇幅を大きく上回る可能性がある。ただし介入の実施やタイミングは予測できない。

CBS・EMS・expected\_r・RRはA級条件を満たすが、想定MAEが0.25Rを超えることと日銀イベントリスクからB級とする。

Entry未到達時は既定の終値参加規則を検証に適用する。expected\_rに未約定による減額は含めていない。

無効化：163.20超え。日銀会合・介入関連ヘッドラインに注意。

### SPX — B / SELL\_RALLY

基準価格：7068.75
参照限月：ESZ26

| 項目 | 数値 |
|--------|--------|
| Entry | 7130～7170 |
| SL | 7310 |
| TP1 | 6910 |
| TP2 | 6800 |
| RR | 1.50 |
| SL距離 | 160 |
| SL / ATR10 | 1.30倍 |
| 想定MAE | 0.36R |
| 勝率 | 55% |
| expected\_r | \+0.31 |
| CBS / EMS | 67 / 61 |

金曜日の反発は原油安と金利低下に支えられたものの、週間下落を解消していない。

AI関連以外の銘柄にも弱さが残っているため、戻り売りを観察する。

無効化：7310超え。

### NASDAQ — B / SELL\_RALLY

基準価格：26322.50
参照限月：NQZ26

| 項目 | 数値 |
|--------|--------|
| Entry | 26600～26800 |
| SL | 27500 |
| TP1 | 25400 |
| TP2 | 24500 |
| RR | 1.63 |
| SL距離 | 800 |
| SL / ATR10 | 1.14倍 |
| 想定MAE | 0.43R |
| 勝率 | 54% |
| expected\_r | \+0.28 |
| CBS / EMS | 65 / 62 |

AI投資への懸念は継続しているが、半導体株の金曜日の反発も強い。下落方向を優先するものの、ショートカバーによる上振れリスクがある。

オラクル決算と米経済指標を重点観察する。

Entry未到達時は既定の終値参加規則を適用。expected\_rに未約定による減額は含めていない。

無効化：27500超え。

### DXY — NO\_TRADE

基準価格：105.51
ATR10：0.627

FRBの金融引き締めはドル高要因だが、米長期金利低下はドル安要因。さらに今週はECB・BOE・日銀の政策決定が重なる。

方向の優位性は低いと判断する。

CBS：49
NO\_TRADEスコア：77

### US10Y — B / SELL\_RALLY

基準利回り：4.883%

| 項目 | 数値 |
|--------|--------|
| Entry | 4.900～4.920 |
| SL | 5.010 |
| TP1 | 4.760 |
| TP2 | 4.680 |
| RR | 1.50 |
| SL距離 | 0.100 |
| SL / ATR10 | 1.40倍 |
| 想定MAE | 0.33R |
| 勝率 | 56% |
| expected\_r | \+0.32 |
| CBS / EMS | 68 / 62 |

株式市場の不安定化と原油安が長期金利を押し下げる可能性がある。一方、米PPIの上振れは逆方向のリスクとなる。

SELLは米10年債利回りの低下予測であり、債券価格の下落予測ではない。

無効化：5.010%超え。

### VIX — NO\_TRADE

基準価格：23.25
ATR10：3.537

金曜日は株式市場の反発に伴って低下したが、依然として警戒水準にある。

今週は重要イベントが多く、平均回帰による低下と再上昇の双方が考えられる。方向判断は保留する。

CBS：48
NO\_TRADEスコア：78

## 5\. A級候補

該当なし。

USDJPYが最もA級に近い。想定MAEとイベントリスクが昇格を妨げている。ATR10の取得状況やロット制約は降格理由にしていない。

## 6\. B級監視候補

| 優先 | 資産 | 方向 | 勝率 | 期待R | 判定 |
|--------|--------|--------|--------|--------|--------|
| 1 | USDJPY | SELL | 59% | \+0.48 | B+ |
| 2 | GOLD | BUY | 57% | \+0.39 | B+ |
| 3 | WTI | SELL | 57% | \+0.34 | B |
| 4 | US10Y | SELL | 56% | \+0.32 | B |
| 5 | SPX | SELL | 55% | \+0.31 | B |
| 6 | ETH | SELL | 55% | \+0.29 | B |
| 7 | NASDAQ | SELL | 54% | \+0.28 | B |

B+判定には較正による上方補正を使用していない。生の主観確率で条件を満たしている。

各候補のrisk\_pctは0.25%で記帳する。7件すべての同時参加を意味せず、日次合計0.50%の制約は維持する。

## 7\. 触らない資産

| 資産 | 見送り理由 | 再評価材料 |
|--------|--------|--------|
| BTC | 資金流入改善と価格構造の不一致 | ETF流入継続・CME確認 |
| DXY | 金融政策と金利方向の競合 | 米PPI・欧州金融政策 |
| VIX | 平均回帰とイベントリスクの競合 | 米株反発の持続性 |

## 8\. 後日検証ポイント

1. USDJPY：日銀会合前の円売りポジション巻き戻しは発生するか。
2. GOLD：長期金利低下が金価格上昇につながるか。
3. ETH：BTCとの資金フロー格差が価格の相対的な弱さにつながるか。
4. WTI：急落後の戻り売りが機能するか。
5. NASDAQ・SPX：金曜日の反発は一時的なショートカバーだったか。
6. SL幅：1ATR以上を確保した判断で、方向予測とノイズによる損切りを分離できるか。
7. 先物満期：ESZ26・NQZ26の価格系列を満期まで維持できるか。

今回の研究上の重点は、金曜日の反発がトレンド転換なのか、一時的な反発なのかを検証することに置く。

## 9\. Obsidian保存用Observation Draft

```markdown
# TSO Observation 2026-12-14

model: GPT-6.2
mode: NORMAL_DEFENSIVE
regime: MIXED
market_leader: USDJPY
atr_table: as_of=2026-12-11
atr_table_updated: 2026-12-13T20:19:01Z
price_coverage: 10/10
atr_coverage: 10/10
A_count: 0
B_count: 7
B_plus_count: 2
NO_TRADE_count: 3
daily_risk_cap_pct: 0.50
priority_1: USDJPY_SELL_REVERSAL
priority_2: GOLD_BUY_PULLBACK

## Hypotheses
- 円売りポジションの巻き戻し
- 金利低下による金価格支援
- 米国株の反発後の下落再開
- ETHのBTCに対する相対的弱さ
- 原油急落後の戻り売り

## Events
- 12/14 BOJ Tankan
- 12/14 Oracle earnings
- 12/15 US PPI
- 12/16 US Retail Sales
- 12/17 ECB BOE
- 12/18 BOJ
- 12/18 ESZ26 NQZ26 expiration

## Limitations
- Previous signal ledger not retrieved
- Individual invalidation checks incomplete
- CME positioning and basis unverified
- Latest ETH weekend quote unverified
- Exact previous session high-low incomplete
- Scores and probabilities are subjective

## Validation
- SL distance >= ATR10 for all directional rows
- RR recalculated from entry midpoint
- Five trading day time exit
- Preserve designated futures contracts
- No position size filtering
```

## 10\. TSO\_LOG

### CSV（固定28列・10資産）

```csv
date,signal_id,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,rr,win_prob,expected_r,tq_score,opp_score,no_trade_score,risk_pct,regime,ems,ffs,cds,ias,cbs,mes,invalidation,verification_target,verified_status
2026-12-14,20261214_GOLD_BUY_PULLBACK,GOLD,BUY,B,PULLBACK,3700,3720,3580,3910,4000,1.54,0.57,0.39,73,74,35,0.25,MIXED,67,65,72,68,74,66,below_3580,GCG27_5D,partially_verified
2026-12-14,20261214_BTC_NONE_NO_TRADE,BTC,NONE,NO_TRADE,NO_TRADE,,,,,,,,,48,52,73,,MIXED,53,61,48,52,58,54,ETF_daily_outflow_CME_unverified,BTCUSD_SPOT_5D,partially_verified
2026-12-14,20261214_ETH_SELL_RALLY,ETH,SELL,B,RALLY,1500,1530,1660,1290,1200,1.55,0.55,0.29,64,66,46,0.25,MIXED,59,64,62,57,66,55,above_1660,ETHUSD_SPOT_5D,partially_verified
2026-12-14,20261214_WTI_SELL_RALLY,WTI,SELL,B,RALLY,79.5,80.5,85,72.5,69.5,1.50,0.57,0.34,68,69,44,0.25,MIXED,61,68,70,61,69,64,above_85,CLF27_5D,partially_verified
2026-12-14,20261214_USDJPY_SELL_REVERSAL,USDJPY,SELL,B,REVERSAL,161.7,162.1,163.2,159.7,157.8,1.69,0.59,0.48,77,80,31,0.25,EVENT,69,70,75,78,78,72,above_163.2_BOJ_event,USDJPY_5D,partially_verified
2026-12-14,20261214_SPX_SELL_RALLY,SPX,SELL,B,RALLY,7130,7170,7310,6910,6800,1.50,0.55,0.31,66,67,45,0.25,MIXED,61,58,69,60,67,62,above_7310,ESZ26_5D,partially_verified
2026-12-14,20261214_NASDAQ_SELL_RALLY,NASDAQ,SELL,B,RALLY,26600,26800,27500,25400,24500,1.63,0.54,0.28,65,66,48,0.25,MIXED,62,57,66,61,65,61,above_27500_earnings_event,NQZ26_5D,partially_verified
2026-12-14,20261214_DXY_NONE_NO_TRADE,DXY,NONE,NO_TRADE,NO_TRADE,,,,,,,,,43,40,77,,EVENT,46,49,43,47,49,51,central_bank_policy_conflict,DXY_INDEX_5D,partially_verified
2026-12-14,20261214_US10Y_SELL_RALLY,US10Y,SELL,B,RALLY,4.9,4.92,5.01,4.76,4.68,1.50,0.56,0.32,67,68,43,0.25,EVENT,62,65,68,60,68,63,above_5.01_PPI_event,US10Y_YIELD_5D,partially_verified
2026-12-14,20261214_VIX_NONE_NO_TRADE,VIX,NONE,NO_TRADE,NO_TRADE,,,,,,,,,42,39,78,,EVENT,45,44,48,46,48,49,volatility_direction_conflict,VIX_INDEX_5D,partially_verified
```

### JSON（固定28列・配列形式）

CSVと同じ列順。空欄はnullで表現する。

```json
{
  "columns": [
    "date","signal_id","asset","side","rank","type",
    "entry_low","entry_high","sl","tp1","tp2","rr",
    "win_prob","expected_r","tq_score","opp_score",
    "no_trade_score","risk_pct","regime","ems","ffs",
    "cds","ias","cbs","mes","invalidation",
    "verification_target","verified_status"
  ],
  "rows": [
    ["2026-12-14","20261214_GOLD_BUY_PULLBACK","GOLD","BUY","B","PULLBACK",3700,3720,3580,3910,4000,1.54,0.57,0.39,73,74,35,0.25,"MIXED",67,65,72,68,74,66,"below_3580","GCG27_5D","partially_verified"],
    ["2026-12-14","20261214_BTC_NONE_NO_TRADE","BTC","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,48,52,73,null,"MIXED",53,61,48,52,58,54,"ETF_daily_outflow_CME_unverified","BTCUSD_SPOT_5D","partially_verified"],
    ["2026-12-14","20261214_ETH_SELL_RALLY","ETH","SELL","B","RALLY",1500,1530,1660,1290,1200,1.55,0.55,0.29,64,66,46,0.25,"MIXED",59,64,62,57,66,55,"above_1660","ETHUSD_SPOT_5D","partially_verified"],
    ["2026-12-14","20261214_WTI_SELL_RALLY","WTI","SELL","B","RALLY",79.5,80.5,85,72.5,69.5,1.50,0.57,0.34,68,69,44,0.25,"MIXED",61,68,70,61,69,64,"above_85","CLF27_5D","partially_verified"],
    ["2026-12-14","20261214_USDJPY_SELL_REVERSAL","USDJPY","SELL","B","REVERSAL",161.7,162.1,163.2,159.7,157.8,1.69,0.59,0.48,77,80,31,0.25,"EVENT",69,70,75,78,78,72,"above_163.2_BOJ_event","USDJPY_5D","partially_verified"],
    ["2026-12-14","20261214_SPX_SELL_RALLY","SPX","SELL","B","RALLY",7130,7170,7310,6910,6800,1.50,0.55,0.31,66,67,45,0.25,"MIXED",61,58,69,60,67,62,"above_7310","ESZ26_5D","partially_verified"],
    ["2026-12-14","20261214_NASDAQ_SELL_RALLY","NASDAQ","SELL","B","RALLY",26600,26800,27500,25400,24500,1.63,0.54,0.28,65,66,48,0.25,"MIXED",62,57,66,61,65,61,"above_27500_earnings_event","NQZ26_5D","partially_verified"],
    ["2026-12-14","20261214_DXY_NONE_NO_TRADE","DXY","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,43,40,77,null,"EVENT",46,49,43,47,49,51,"central_bank_policy_conflict","DXY_INDEX_5D","partially_verified"],
    ["2026-12-14","20261214_US10Y_SELL_RALLY","US10Y","SELL","B","RALLY",4.9,4.92,5.01,4.76,4.68,1.50,0.56,0.32,67,68,43,0.25,"EVENT",62,65,68,60,68,63,"above_5.01_PPI_event","US10Y_YIELD_5D","partially_verified"],
    ["2026-12-14","20261214_VIX_NONE_NO_TRADE","VIX","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,42,39,78,null,"EVENT",45,44,48,46,48,49,"volatility_direction_conflict","VIX_INDEX_5D","partially_verified"]
  ]
}
```

### 出力監査

| 検査項目 | 結果 |
|--------|--------|
| 新規Web検索 | 実施 |
| ATR10参照表 | 取得成功 |
| 基準価格 | 10/10 |
| 指定限月 | 4/4 |
| TSO\_LOG | 10/10 |
| 固定28列 | 目視確認済み |
| RR再計算 | 7/7 |
| SL幅1ATR以上 | 7/7 |
| B級監視候補の記帳 | 7/7 |
| ロット制約による除外 | なし |
| 過去invalidation確認 | 未完了 |
| 外部台帳への保存 | 未実施 |

今回の残存課題は過去台帳の取得、個別invalidation確認、前営業日の正確な高安値の照合、ETHの週末最新価格の確認である。列数の機械的検証も未実施。これらの欠損を明示したうえで、10資産分の日次判断を残す。

**本日の重点観察：USDJPYの円高方向への反転と、GOLDの押し目買い。**
