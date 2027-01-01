<!-- source: ChatGPT会話「TSO Daily Signal Log v2」定時実行 2027-01-02 07:00 JST -->
<!-- transport: ChatGPT read_thread complete -->
<!-- archived_at: 2027-01-01T22:57:45Z / chars: 16380 / 値は無修正 -->

# Tactical Swing OS｜2027-01-02（土）

実行モデル：GPT-6.2 Sol

本日の市場の主役：US10Y

運用モード：通常寄り防御

## 1\. 本日の結論

本日の新規Web検索では、年末最終営業日における米長期金利の急上昇、米国株の続落、原油価格の急騰を確認しました。

前回までの単純なドル高・原油安シナリオは修正が必要です。特にWTIは供給ショックへの警戒を優先します。

| 項目 | 本日の判断 |
|--------|--------|
| 市場レジーム | RISK\_OFF |
| A級 | 0件 |
| B級 | 7件 |
| うちB+観察候補 | 3件 |
| NO\_TRADE | 3件 |
| 日次最大リスク | 0.50% |
| 最優先観察 | NASDAQ・USDJPY・DXY |

**年明けの中心シナリオは、原油高によるインフレ再燃懸念、米金利上昇、株式市場の調整です。**

ただし、原油高は供給懸念に起因する可能性があり、通常の景気拡大に伴う原油高とは区別します。

私は金融アドバイザーではありません。以下はTSOの研究用判断であり、価格系列と執行条件の確認が必要です。

### データ取得状況

atr\_table: unavailable

今回、新規Web検索は実行し、市場情報を取得しました。一方、指定ATR10表の直接閲覧と再試行は未実施です。この点は運用要件を満たしていません。

先物の限月は前回の参照系列を維持し、確認できないATR10は過去の参考値を用いて推定します。

## 2\. 前回判断の簡易検証

2027年1月1日の方向あり判断は7件でした。

| 資産 | 前回方向 | 無効化水準 | 判定 |
|--------|--------|--------|--------|
| GOLD | SELL | 3770超 | unknown |
| ETH | SELL | 1730超 | unknown |
| WTI | SELL | 86.2超 | unknown |
| USDJPY | BUY | 160.45割れ | unknown |
| SPX | SELL | 7690超 | unknown |
| NASDAQ | SELL | 29400超 | unknown |
| DXY | BUY | 105.40割れ | unknown |

invalidation\_check: 20270101\_GOLD\_SELL\_RALLY=unknown, 20270101\_ETH\_SELL\_RALLY=unknown, 20270101\_WTI\_SELL\_RALLY=unknown, 20270101\_USDJPY\_BUY\_PULLBACK=unknown, 20270101\_SPX\_SELL\_RALLY=unknown, 20270101\_NASDAQ\_SELL\_RALLY=unknown, 20270101\_DXY\_BUY\_PULLBACK=unknown, 20261227\_US10Y\_BUY\_PULLBACK=unknown

判断後の高値・安値を網羅的に確認できていないため、終値だけでnot\_firedとは判定しません。BTC・VIXについては追跡対象となる最新の方向あり判断を特定できていません。

## 3\. 市場全体の前提

### 年末最終営業日の市場動向

| 指標 | 12月31日付近 | 変化 |
|--------|--------|--------|
| 米10年債利回り | 5.206% | \+13.1bp |
| 米2年債利回り | 4.986% | \+13.4bp |
| WTI原油 | 80.87 | \+5.91% |
| Brent原油 | 90.33 | \+7.13% |
| S&amp;P500現物 | 7265.61 | \-0.90% |
| NASDAQ総合 | 24493.17 | \-0.96% |
| SOX指数 | 9339.92 | \-1.60% |
| USDJPY | 162.95付近 | 円安 |
| DXY | 107.45付近 | ドル高水準 |

出典：url1月1日市場レポートhttps://glosedge.co.jp/market_real/2027-01-01/market_real.html、urlCommodity Newshttps://commoditynews.morgandowney.com/news/2027-01-01、url年末市場サマリーhttps://note.com/natty_lion962/n/n58bb65b82e74

### 現在想定する市場の因果構造

```text
中東情勢への懸念
        ↓
     原油急騰
        ↓
インフレ再燃への警戒
        ↓
 米追加利上げ観測
        ↓
   米長期金利上昇
        │
        ├── ドル高圧力
        ├── 株式下落圧力
        ├── 暗号資産下落圧力
        └── 金価格への下落圧力
              ↑
         安全資産需要が相殺
```

金については、金利上昇と地政学リスクが反対方向に作用します。原油についても、急騰後の反落と供給懸念の継続を区別する必要があります。

## 4\. 10資産別判断

### 参照価格とデータ品質

| 資産 | 参照系列 | 基準価格 | 推定ATR10 | 検証状態 |
|--------|--------|--------|--------|--------|
| GOLD | GCG27 | 3579 | 93.3 | 部分確認 |
| BTC | BTC/USD | 49365 | 2515.9 | 未確認・旧値 |
| ETH | ETH/USD | 1560 | 99.16 | 未確認・旧値 |
| WTI | CLG27 | 80.87 | 3.039 | 部分確認 |
| USDJPY | USD/JPY | 162.95 | 0.7294 | 部分確認 |
| SPX | ESH27 | 7306 | 157.68 | 限月未確認 |
| NASDAQ | NQH27 | 28142.50 | 805.71 | 未確認・旧値 |
| DXY | ドル指数 | 107.45 | 0.646 | 部分確認 |
| US10Y | 米10年債利回り | 5.206 | 0.061 | 部分確認 |
| VIX | VIX指数 | 15.68 | 3.205 | 未確認・旧値 |

GOLD・WTIは2月限を参照する市場報告を利用しています。SPXの7306は先物報告値ですが、ESH27との一致は未確認です。NASDAQ総合指数をNQ先物の価格として代用していません。

### 売買判断一覧

| 資産 | 方向 | ランク | Entry帯 | SL | TP1 | TP2 |
|--------|--------|--------|--------|--------|--------|--------|
| GOLD | SELL | B | 3610–3640 | 3740 | 3450 | 3370 |
| BTC | NONE | NO\_TRADE | — | — | — | — |
| ETH | SELL | B | 1590–1620 | 1730 | 1420 | 1340 |
| WTI | NONE | NO\_TRADE | — | — | — | — |
| USDJPY | BUY | B+ | 162.30–162.60 | 161.40 | 164.10 | 165.00 |
| SPX | SELL | B | 7350–7400 | 7570 | 7050 | 6900 |
| NASDAQ | SELL | B+ | 28000–28200 | 29100 | 26500 | 25700 |
| DXY | BUY | B+ | 107.00–107.20 | 106.20 | 108.50 | 109.20 |
| US10Y | BUY | B | 5.12–5.16 | 5.00 | 5.35 | 5.45 |
| VIX | NONE | NO\_TRADE | — | — | — | — |

### 定量評価

| 資産 | RR | 主観勝率 | expected\_r | MAE想定 | CBS | EMS |
|--------|--------|--------|--------|--------|--------|--------|
| GOLD | 1.52 | 52% | \+0.20R | 0.42R | 65 | 58 |
| ETH | 1.48 | 54% | \+0.24R | 0.46R | 67 | 58 |
| USDJPY | 1.57 | 58% | \+0.40R | 0.32R | 74 | 64 |
| SPX | 1.67 | 56% | \+0.36R | 0.35R | 73 | 63 |
| NASDAQ | 1.60 | 59% | \+0.43R | 0.36R | 76 | 66 |
| DXY | 1.56 | 59% | \+0.40R | 0.29R | 75 | 65 |
| US10Y | 1.50 | 55% | \+0.29R | 0.40R | 70 | 59 |

すべてモデルによる主観評価です。時間決済による利益縮小などをexpected\_rに織り込んでいます。

### GOLD：B・戻り売り

金利上昇は売り材料ですが、地政学的な安全資産需要は買い材料です。スポット金は年末に3500ドル付近から反発したとの報告もあり、売り方向の確信度は低下しています。

- SL距離：115ドル
- 推定ATR比：1.23倍
- 無効化：3740超

### BTC：NO\_TRADE

米金利上昇は逆風ですが、現物価格の更新、ETFフロー、CME建玉を確認できていません。MESは42と推定し、既存のBTC固有ルールを適用します。

### ETH：B・戻り売り

高金利によるリスク資産の調整を想定します。ただし価格水準は旧値に基づくため、信頼度は低い状態です。

- SL距離：125ドル
- 推定ATR比：1.26倍
- 無効化：1730超

### WTI：NO\_TRADE

**前日の戻り売り判断から変更します。**

年末最終営業日の約6%の上昇は、通常のテクニカルな反発として処理すべきではありません。

供給懸念が継続すれば売りは危険ですが、急騰直後の買い追随も既存ルールに反します。供給リスクの再評価まで方向判断を保留します。

### USDJPY：B+・押し目買い

米長期・短期金利が同時に上昇しており、ドル優位の根拠が前日より強まりました。

一方、163円付近では円買い介入への警戒も必要です。

- SL距離：1.05円
- 推定ATR比：1.44倍
- 無効化：161.40割れ

### SPX：B・戻り売り

米株の続落と金利上昇を受け、戻り売りを継続します。年初の新規資金流入による反発が主な反証要因です。

- SL距離：195ポイント
- 推定ATR比：1.24倍
- 無効化：7570超

### NASDAQ：B+・戻り売り

本日の方向判断として最も注目しています。

原油高、金利上昇、半導体株の相対的な弱さが重なっています。ただしNQH27の最新価格を確認できていないため、Entry水準の信頼性は方向判断より低くなっています。

- SL距離：1000ポイント
- 推定ATR比：1.24倍
- 無効化：29100超

### DXY：B+・押し目買い

米金利上昇を直接反映しやすく、現在の市場テーマとの整合性が高い資産です。

- SL距離：0.90ポイント
- 推定ATR比：1.39倍
- 無効化：106.20割れ

### US10Y：B・押し目買い

前日の方向なし判断から、利回り上昇方向へ変更します。

5.2%台まで上昇しているため、債券価格の反発による一時的な利回り低下を待つ想定です。

- SL距離：0.14ポイント
- 推定ATR比：2.30倍
- 無効化：5.00%割れ

### VIX：NO\_TRADE

株式市場の下落から上昇方向を想定する余地はありますが、最新のVIX水準が未確認であり、既にどの程度リスクを織り込んだか判断できません。

## 5\. A級候補

該当なし。

NASDAQとDXYはCBS・EMSの条件を満たしていますが、expected\_rおよびMAE条件が未達です。

A級条件の緩和は行いません。

## 6\. B級監視候補

| 優先順位 | 資産 | 方向 | 評価 | expected\_r |
|--------|--------|--------|--------|--------|
| 1 | NASDAQ | SELL | B+ | \+0.43R |
| 2 | DXY | BUY | B+ | \+0.40R |
| 3 | USDJPY | BUY | B+ | \+0.40R |
| 4 | SPX | SELL | B+条件該当 | \+0.36R |
| 5 | US10Y | BUY | B | \+0.29R |
| 6 | ETH | SELL | B | \+0.24R |
| 7 | GOLD | SELL | B | \+0.20R |

SPXも定量的にはB+条件を満たします。したがって、厳密なB+該当数は冒頭の3件ではなく**4件**です。CSVでは全件rank=Bとして記帳します。

NASDAQ売りとSPX売り、DXY買いとUSDJPY買いは、それぞれ共通要因へのエクスポージャーが大きい点に注意します。

1取引0.25%、日次合計0.50%の既存上限を維持します。

## 7\. 触らない資産

| 資産 | 見送り理由 | NO\_TRADEスコア |
|--------|--------|--------|
| BTC | ETF・CME根拠不足、MES低位 | 82 |
| WTI | 供給ショック後の方向不確実性 | 87 |
| VIX | 最新水準・織り込み度合い未確認 | 78 |

## 8\. 後日検証ポイント

今回の市場変化はTSOの市場間連動性を検証するうえで重要です。

- 原油急騰が一時的な地政学プレミアムなのか、持続的な供給ショックなのか。
- 米10年債利回りが5.2%台を維持するか。
- NASDAQがSPXより弱い状態を維持するか。
- USDJPYが163円台に定着するか、介入警戒によって反落するか。
- GOLDで安全資産需要と金利上昇のどちらが優勢になるか。
- 1月4日の市場再開時に年末の方向性が継続するか。
- 年始の資金流入がリスクオフの市場構造を反転させるか。

NASDAQ・USDJPYの終値参加規則は変更しません。休場中に架空の約定を発生させず、実際の取引可能な価格で検証します。

## 9\. Obsidian保存用Observation Draft

```markdown
# TSO Observation 2027-01-02

model: GPT-6.2 Sol
regime: RISK_OFF
market_leader: US10Y
mode: defensive_normal
daily_risk_cap_pct: 0.50

A_count: 0
B_count: 7
B_plus_count: 4
NO_TRADE_count: 3

B_plus:
  - NASDAQ SELL
  - DXY BUY
  - USDJPY BUY
  - SPX SELL

market_observation:
  US10Y: 5.206
  US02Y: 4.986
  WTI: 80.87
  USDJPY: 162.95
  DXY: 107.45

dominant_hypothesis:
  - Oil supply risk increases inflation concerns
  - Rising US yields pressure risk assets
  - USD strength persists
  - NASDAQ remains vulnerable

signal_changes:
  WTI: SELL_to_NO_TRADE
  US10Y: NONE_to_BUY

fresh_web_search: executed
atr_table: unavailable
atr_fetch: not_executed
atr_method: historical_proxy
latest_crypto_prices: unverified
previous_signal_validation: incomplete

research_focus:
  - Oil supply shock persistence
  - Yield driven equity repricing
  - Gold competing drivers
  - Post holiday gap risk

permanent_rule_change: none
log_rows: 10
external_save: not_executed
```

## 10\. TSO\_LOG

### CSV

```csv
date,signal_id,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,rr,win_prob,expected_r,tq_score,opp_score,no_trade_score,risk_pct,regime,ems,ffs,cds,ias,cbs,mes,invalidation,verification_target,verified_status
2027-01-02,20270102_GOLD_SELL_RALLY,GOLD,SELL,B,RALLY,3610,3640,3740,3450,3370,1.52,0.52,0.20,62,63,49,0.25,MIXED,58,61,60,55,65,53,price_above_3740_geopolitical_risk,GCG27_5D,partially_verified
2027-01-02,20270102_BTC_NONE_NO_TRADE,BTC,NONE,NO_TRADE,NO_TRADE,,,,,,,,,36,31,82,,RISK_OFF,43,38,44,37,44,42,ETF_CME_evidence_missing,BTCUSD_5D,unverified
2027-01-02,20270102_ETH_SELL_RALLY,ETH,SELL,B,RALLY,1590,1620,1730,1420,1340,1.48,0.54,0.24,61,65,46,0.25,RISK_OFF,58,56,64,53,67,49,price_above_1730,ETHUSD_5D,unverified
2027-01-02,20270102_WTI_NONE_NO_TRADE,WTI,NONE,NO_TRADE,NO_TRADE,,,,,,,,,44,48,87,,EVENT,48,72,43,40,49,52,supply_shock_direction_unclear,CLG27_5D,partially_verified
2027-01-02,20270102_USDJPY_BUY_PULLBACK,USDJPY,BUY,B,PULLBACK,162.30,162.60,161.40,164.10,165.00,1.57,0.58,0.40,73,76,34,0.25,RISK_OFF,64,74,72,63,74,66,price_below_161.40_intervention_risk,USDJPY_5D,partially_verified
2027-01-02,20270102_SPX_SELL_RALLY,SPX,SELL,B,RALLY,7350,7400,7570,7050,6900,1.67,0.56,0.36,71,73,37,0.25,RISK_OFF,63,70,71,62,73,64,price_above_7570,ESH27_5D,partially_verified
2027-01-02,20270102_NASDAQ_SELL_RALLY,NASDAQ,SELL,B,RALLY,28000,28200,29100,26500,25700,1.60,0.59,0.43,75,79,31,0.25,RISK_OFF,66,75,76,65,76,68,price_above_29100,NQH27_5D,unverified
2027-01-02,20270102_DXY_BUY_PULLBACK,DXY,BUY,B,PULLBACK,107.00,107.20,106.20,108.50,109.20,1.56,0.59,0.40,74,77,32,0.25,RISK_OFF,65,75,73,64,75,67,price_below_106.20,DXY_5D,partially_verified
2027-01-02,20270102_US10Y_BUY_PULLBACK,US10Y,BUY,B,PULLBACK,5.12,5.16,5.00,5.35,5.45,1.50,0.55,0.29,67,70,43,0.25,RISK_OFF,59,73,66,57,70,63,yield_below_5.00,US10Y_5D,partially_verified
2027-01-02,20270102_VIX_NONE_NO_TRADE,VIX,NONE,NO_TRADE,NO_TRADE,,,,,,,,,41,38,78,,RISK_OFF,45,43,46,40,47,44,VIX_current_level_unverified,VIX_index_5D,unverified
```

### JSON

```json
[
  {
    "date":"2027-01-02",
    "signal_id":"20270102_GOLD_SELL_RALLY",
    "asset":"GOLD",
    "side":"SELL",
    "rank":"B",
    "type":"RALLY",
    "entry_low":3610,
    "entry_high":3640,
    "sl":3740,
    "tp1":3450,
    "tp2":3370,
    "rr":1.52,
    "win_prob":0.52,
    "expected_r":0.20,
    "tq_score":62,
    "opp_score":63,
    "no_trade_score":49,
    "risk_pct":0.25,
    "regime":"MIXED",
    "ems":58,
    "ffs":61,
    "cds":60,
    "ias":55,
    "cbs":65,
    "mes":53,
    "invalidation":"price_above_3740_geopolitical_risk",
    "verification_target":"GCG27_5D",
    "verified_status":"partially_verified"
  },
  {
    "date":"2027-01-02",
    "signal_id":"20270102_BTC_NONE_NO_TRADE",
    "asset":"BTC",
    "side":"NONE",
    "rank":"NO_TRADE",
    "type":"NO_TRADE",
    "entry_low":null,
    "entry_high":null,
    "sl":null,
    "tp1":null,
    "tp2":null,
    "rr":null,
    "win_prob":null,
    "expected_r":null,
    "tq_score":36,
    "opp_score":31,
    "no_trade_score":82,
    "risk_pct":null,
    "regime":"RISK_OFF",
    "ems":43,
    "ffs":38,
    "cds":44,
    "ias":37,
    "cbs":44,
    "mes":42,
    "invalidation":"ETF_CME_evidence_missing",
    "verification_target":"BTCUSD_5D",
    "verified_status":"unverified"
  },
  {
    "date":"2027-01-02",
    "signal_id":"20270102_ETH_SELL_RALLY",
    "asset":"ETH",
    "side":"SELL",
    "rank":"B",
    "type":"RALLY",
    "entry_low":1590,
    "entry_high":1620,
    "sl":1730,
    "tp1":1420,
    "tp2":1340,
    "rr":1.48,
    "win_prob":0.54,
    "expected_r":0.24,
    "tq_score":61,
    "opp_score":65,
    "no_trade_score":46,
    "risk_pct":0.25,
    "regime":"RISK_OFF",
    "ems":58,
    "ffs":56,
    "cds":64,
    "ias":53,
    "cbs":67,
    "mes":49,
    "invalidation":"price_above_1730",
    "verification_target":"ETHUSD_5D",
    "verified_status":"unverified"
  },
  {
    "date":"2027-01-02",
    "signal_id":"20270102_WTI_NONE_NO_TRADE",
    "asset":"WTI",
    "side":"NONE",
    "rank":"NO_TRADE",
    "type":"NO_TRADE",
    "entry_low":null,
    "entry_high":null,
    "sl":null,
    "tp1":null,
    "tp2":null,
    "rr":null,
    "win_prob":null,
    "expected_r":null,
    "tq_score":44,
    "opp_score":48,
    "no_trade_score":87,
    "risk_pct":null,
    "regime":"EVENT",
    "ems":48,
    "ffs":72,
    "cds":43,
    "ias":40,
    "cbs":49,
    "mes":52,
    "invalidation":"supply_shock_direction_unclear",
    "verification_target":"CLG27_5D",
    "verified_status":"partially_verified"
  },
  {
    "date":"2027-01-02",
    "signal_id":"20270102_USDJPY_BUY_PULLBACK",
    "asset":"USDJPY",
    "side":"BUY",
    "rank":"B",
    "type":"PULLBACK",
    "entry_low":162.30,
    "entry_high":162.60,
    "sl":161.40,
    "tp1":164.10,
    "tp2":165.00,
    "rr":1.57,
    "win_prob":0.58,
    "expected_r":0.40,
    "tq_score":73,
    "opp_score":76,
    "no_trade_score":34,
    "risk_pct":0.25,
    "regime":"RISK_OFF",
    "ems":64,
    "ffs":74,
    "cds":72,
    "ias":63,
    "cbs":74,
    "mes":66,
    "invalidation":"price_below_161.40_intervention_risk",
    "verification_target":"USDJPY_5D",
    "verified_status":"partially_verified"
  },
  {
    "date":"2027-01-02",
    "signal_id":"20270102_SPX_SELL_RALLY",
    "asset":"SPX",
    "side":"SELL",
    "rank":"B",
    "type":"RALLY",
    "entry_low":7350,
    "entry_high":7400,
    "sl":7570,
    "tp1":7050,
    "tp2":6900,
    "rr":1.67,
    "win_prob":0.56,
    "expected_r":0.36,
    "tq_score":71,
    "opp_score":73,
    "no_trade_score":37,
    "risk_pct":0.25,
    "regime":"RISK_OFF",
    "ems":63,
    "ffs":70,
    "cds":71,
    "ias":62,
    "cbs":73,
    "mes":64,
    "invalidation":"price_above_7570",
    "verification_target":"ESH27_5D",
    "verified_status":"partially_verified"
  },
  {
    "date":"2027-01-02",
    "signal_id":"20270102_NASDAQ_SELL_RALLY",
    "asset":"NASDAQ",
    "side":"SELL",
    "rank":"B",
    "type":"RALLY",
    "entry_low":28000,
    "entry_high":28200,
    "sl":29100,
    "tp1":26500,
    "tp2":25700,
    "rr":1.60,
    "win_prob":0.59,
    "expected_r":0.43,
    "tq_score":75,
    "opp_score":79,
    "no_trade_score":31,
    "risk_pct":0.25,
    "regime":"RISK_OFF",
    "ems":66,
    "ffs":75,
    "cds":76,
    "ias":65,
    "cbs":76,
    "mes":68,
    "invalidation":"price_above_29100",
    "verification_target":"NQH27_5D",
    "verified_status":"unverified"
  },
  {
    "date":"2027-01-02",
    "signal_id":"20270102_DXY_BUY_PULLBACK",
    "asset":"DXY",
    "side":"BUY",
    "rank":"B",
    "type":"PULLBACK",
    "entry_low":107.00,
    "entry_high":107.20,
    "sl":106.20,
    "tp1":108.50,
    "tp2":109.20,
    "rr":1.56,
    "win_prob":0.59,
    "expected_r":0.40,
    "tq_score":74,
    "opp_score":77,
    "no_trade_score":32,
    "risk_pct":0.25,
    "regime":"RISK_OFF",
    "ems":65,
    "ffs":75,
    "cds":73,
    "ias":64,
    "cbs":75,
    "mes":67,
    "invalidation":"price_below_106.20",
    "verification_target":"DXY_5D",
    "verified_status":"partially_verified"
  },
  {
    "date":"2027-01-02",
    "signal_id":"20270102_US10Y_BUY_PULLBACK",
    "asset":"US10Y",
    "side":"BUY",
    "rank":"B",
    "type":"PULLBACK",
    "entry_low":5.12,
    "entry_high":5.16,
    "sl":5.00,
    "tp1":5.35,
    "tp2":5.45,
    "rr":1.50,
    "win_prob":0.55,
    "expected_r":0.29,
    "tq_score":67,
    "opp_score":70,
    "no_trade_score":43,
    "risk_pct":0.25,
    "regime":"RISK_OFF",
    "ems":59,
    "ffs":73,
    "cds":66,
    "ias":57,
    "cbs":70,
    "mes":63,
    "invalidation":"yield_below_5.00",
    "verification_target":"US10Y_5D",
    "verified_status":"partially_verified"
  },
  {
    "date":"2027-01-02",
    "signal_id":"20270102_VIX_NONE_NO_TRADE",
    "asset":"VIX",
    "side":"NONE",
    "rank":"NO_TRADE",
    "type":"NO_TRADE",
    "entry_low":null,
    "entry_high":null,
    "sl":null,
    "tp1":null,
    "tp2":null,
    "rr":null,
    "win_prob":null,
    "expected_r":null,
    "tq_score":41,
    "opp_score":38,
    "no_trade_score":78,
    "risk_pct":null,
    "regime":"RISK_OFF",
    "ems":45,
    "ffs":43,
    "cds":46,
    "ias":40,
    "cbs":47,
    "mes":44,
    "invalidation":"VIX_current_level_unverified",
    "verification_target":"VIX_index_5D",
    "verified_status":"unverified"
  }
]
```

---

### 実行監査

| 監査項目 | 結果 |
|--------|--------|
| 新規Web検索 | 実施 |
| 新規市場材料の反映 | 実施 |
| 10資産記帳 | 10/10 |
| CSV固定28列 | 10/10 |
| JSON出力 | 10/10 |
| RR中点再計算 | 7/7 |
| 推定ATR以上のSL中点距離 | 7/7 |
| 正式ATR表の直接閲覧 | 未実施 |
| 指定された取得再試行 | 未完了 |
| 暗号資産の最新価格取得 | 未完了 |
| 前回判断の無効化検証 | 未完了 |
| B+該当数 | 4件 |
| 恒久的ルール変更 | なし |
| 外部保存 | 未実施 |

**総合実行状態：PARTIAL\_COMPLETE**

今回は新規市場情報を取得できたことで、WTIの売り判断撤回とUS10Yの上昇判断への変更が可能になりました。ただし、ATR表の閲覧、暗号資産の最新価格取得、過去シグナルの検証が未完了です。

日次ログの蓄積は継続します。
