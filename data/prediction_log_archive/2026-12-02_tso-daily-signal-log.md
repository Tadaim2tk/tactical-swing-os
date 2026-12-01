<!-- source: ChatGPT会話「TSO Daily Signal Log v2」定時実行 2026-12-02 07:00 JST -->
<!-- transport: Complete original read_thread message 8910d2a0-b219-44ee-97cd-3a3d6358ce8e; raw markdown -->
<!-- archived_at: 2026-12-01T22:58:43Z / chars: 14085 / 値は無修正 -->

# Tactical Swing OS — Daily Signal Report

2026年12月2日（水）日本時間朝

使用モデル：GPT-6.2

## 1\. 本日の結論

**本日はドル高・金利上昇を中心とした相場構造の継続を想定する。ただし、株式市場には独立した買い需要が残っている。**

本日の市場の主役：DXY

| 項目 | 判断 |
|--------|--------|
| 市場レジーム | MIXED |
| 運用モード | 通常寄り防御 |
| A級候補 | 0件 |
| B級候補 | 6件 |
| B+観察候補 | 1件 |
| NO\_TRADE | 4件 |
| 最優先観察 | GOLD・DXY |
| 最大日次リスク | 0.50% |
| 基本決済 | 5営業日 |

金の売り方向が比較的明瞭である。一方、NASDAQは金利上昇に抵抗しており、単純なリスクオフ相場として扱うべきではない。

米国の利上げ観測が強まる中、今週の雇用関連指標によって現在の市場構造がさらに強化されるか、反転するかが重要となる。

なお、私は金融アドバイザーではない。以下の確率・期待値はTSO研究用の主観推定値である。

## 2\. 前回判断の簡易検証

12月1日の方向あり判断として、7資産のシグナルを確認した。

| 資産 | 前回方向 | 無効化水準 | 現時点の評価 |
|--------|--------|--------|--------|
| GOLD | SELL | 3820超 | 売り方向と整合 |
| ETH | SELL | 1805超 | 反発に注意 |
| USDJPY | BUY | 158.20割れ | 買い方向と整合 |
| SPX | BUY | 7080割れ | 買い方向と整合 |
| NASDAQ | BUY | 25400割れ | 買い方向と整合 |
| DXY | BUY | 103.30割れ | 買い方向と整合 |
| US10Y | BUY | 4.81%割れ | 買い方向と整合 |

金は12月1日のCOMEX12月限が3600.40ドルで決済され、前日比約1%下落した。ドル高と金利上昇が売り方向を支持している。citeturn167767news33turn167767news32

ただし、各シグナル発行後の全価格経路を取得できていないため、現在値だけから無効化未発動とは断定しない。

`invalidation_check: 20261201_GOLD_SELL_PULLBACK=unknown, 20261201_ETH_SELL_PULLBACK=unknown, 20261201_USDJPY_BUY_PULLBACK=unknown, 20261201_SPX_BUY_PULLBACK=unknown, 20261201_NASDAQ_BUY_PULLBACK=unknown, 20261201_DXY_BUY_PULLBACK=unknown, 20261201_US10Y_BUY_PULLBACK=unknown`

BTC・WTI・VIXについては、対象期間内の最新方向あり判断のIDを確定できていない。検証対象が存在しないと判断したわけではなく、台帳照合上の未解決事項として残す。

## 3\. 市場全体の前提

### 市場データ

12月1日付の市場報道、米国市場の日中価格、ATR参照表を使用した。すべて同時刻の価格ではない。

| 資産 | 取得基準値 | ATR10 | データ時点 |
|--------|--------|--------|--------|
| GOLD | 3600.40 | 126.22 | 12/1 決済値 |
| BTC | 60500.61 | 3213.70 | 12/1 日中 |
| ETH | 1698.77 | 102.40 | 12/1 報告値 |
| WTI | 83.76 | 3.347 | 12/1 米国朝 |
| USDJPY | 159.68 | 0.7262 | 12/1 日中 |
| SPX（ES） | 7393 | 214.30 | 12/1 米国朝 |
| NASDAQ（NQ） | 27345 | 1175.70 | 12/1 米国朝 |
| DXY | 104.01 | 0.495 | 11/27 参照値 |
| US10Y | 5.005% | 0.0769 | 12/1 日中 |
| VIX | 21.96 | 7.47 | 12/1付報告値 |

価格出典：Reuters、Barron's、BTR Trading Group、Amber Markets、Horizon、TSO ATR参照表。citeturn167767news33turn167767news35turn167767search14turn167767search12turn167767search13turn167767view0

`atr_table: as_of=2026-11-27`

ATR参照表は取得成功。BTC・ETHのみ11月29日、それ以外は11月27日の日足を基準としている。今回は参照表の更新に遅れがあるため、前日の値幅との比較を完全には実施できていない。

GOLD基準限月：COMEX 2026年12月限（GCZ26）。

urlATR10参照CSVhttps://raw.githubusercontent.com/Tadaim2tk/tactical-swing-os/main/data/atr10_reference.csv

### マクロ環境

米国10月JOLTS求人件数は773.9万件となり、前月から21.4万件増加。労働市場の底堅さが金融引き締め観測を支えている。12月の25bp利上げが市場でほぼ織り込まれ、翌年1月の追加利上げも意識されている。citeturn167767news33turn167767news32

| 市場要因 | 方向性 | 影響先 |
|--------|--------|--------|
| 米国金融引き締め観測 | 強い | DXY・US10Y上昇 |
| ドル高 | 継続 | GOLD下落圧力 |
| 円安 | 継続 | USDJPY上昇圧力 |
| 株式買い需要 | 残存 | NASDAQ・SPX |
| 暗号資産 | 短期反発 | BTC・ETH |
| 為替介入警戒 | 高い | USDJPY |

### 重要イベント

| 日付 | イベント | 警戒度 |
|--------|--------|--------|
| 12/2 | 米ADP雇用統計 | 高 |
| 12/4 | 米雇用統計 | 非常に高い |
| 12/9 | FOMC | 非常に高い |
| 随時 | 日本の為替介入関連発言 | 高 |

今回の5営業日保有期間には米雇用統計が含まれる。金利・ドル関連のポジションは相関リスクを考慮する。

## 4\. 10資産別判断

### GOLD — B+ / SELL / PULLBACK

**本日の最優先観察候補。**

金は直近9営業日のうち7営業日で下落していると報じられている。実質金利上昇とドル高が重なり、戻り売りの方向性を支持する。citeturn167767news32turn167767news33

| 項目 | 評価 |
|--------|--------|
| Entry | 3620–3650 |
| SL | 3780 |
| TP1 | 3410 |
| TP2 | 3320 |
| SL距離 | 145 |
| ATR10 | 126.22 |
| SL/ATR | 1.15 |
| RR | 1.55 |
| win\_prob | 0.59 |
| expected\_r | \+0.39 |
| MAE想定 | 0.33R |
| CBS | 74 |
| EMS | 72 |

Entry中点3635、リスク145、TP1まで225。

金の下落構造は比較的明確だが、ATRが大きく、短期反発による逆行も想定される。期待値・MAE条件からB級とする。

無効化：3780超。

### BTC — NO\_TRADE

基準価格：60500.61ドル。

短期的には反発しているが、月間の下落幅が大きく、トレンド転換とショートカバーを区別できない。

現物ETFフロー、CME建玉、basisの最新値は未確認。MESは47と評価し、BTC固有の見送り条件を適用する。

### ETH — NO\_TRADE

基準価格：1698.77ドル。

前回は売り方向だったが、今回はBTCと同時に反発している。直近の弱い構造と短期の反発が競合しており、売り継続の優位性が低下した。

前回の売り判断が無効化されたという意味ではない。

### WTI — NO\_TRADE

基準価格：83.76ドル。

ATR10は3.347ドルと大きい。供給・地政学リスクと直近の価格変動を考慮すると、現在の方向性を安定したトレンドとして評価しにくい。

前日高安と最新の供給関連材料の照合も不十分である。

### USDJPY — B / BUY / PULLBACK

米国の利上げ観測はドル円上昇を支持する。一方、160円付近の介入警戒によって上値の期待値が制約される。

| 項目 | 評価 |
|--------|--------|
| Entry | 159.25–159.55 |
| SL | 158.45 |
| TP1 | 160.50 |
| TP2 | 161.10 |
| SL距離 | 0.95 |
| ATR10 | 0.7262 |
| SL/ATR | 1.31 |
| RR | 1.16 |
| win\_prob | 0.58 |
| expected\_r | \+0.21 |
| MAE想定 | 0.39R |
| CBS | 69 |
| EMS | 70 |

Entry中点159.40。

方向は買いだが、RRが1.2を下回るためB級。介入による急変ではSL価格での決済が保証されない点にも注意する。

無効化：158.45割れ。

### SPX — B / BUY / PULLBACK

参照系列：ES先物。

米金利上昇下でも株式の買い需要が残っている。金融引き締め観測が強まっても指数が崩れないことを、相対的な強さとして評価する。

| 項目 | 評価 |
|--------|--------|
| Entry | 7320–7360 |
| SL | 7100 |
| TP1 | 7650 |
| TP2 | 7800 |
| SL距離 | 240 |
| ATR10 | 214.30 |
| SL/ATR | 1.12 |
| RR | 1.29 |
| win\_prob | 0.55 |
| expected\_r | \+0.19 |
| MAE想定 | 0.38R |
| CBS | 65 |
| EMS | 61 |

無効化：7100割れ。

### NASDAQ — B / BUY / PULLBACK

参照系列：NQ先物。

金利上昇に対する耐性を評価する。NASDAQの相対的な強さは買い方向を支持するものの、ATR10が1175.7ポイントと大きく、5営業日以内の期待収益とのバランスが難しい。

| 項目 | 評価 |
|--------|--------|
| Entry | 27000–27200 |
| SL | 25800 |
| TP1 | 29050 |
| TP2 | 30000 |
| SL距離 | 1300 |
| ATR10 | 1175.70 |
| SL/ATR | 1.11 |
| RR | 1.50 |
| win\_prob | 0.57 |
| expected\_r | \+0.31 |
| MAE想定 | 0.35R |
| CBS | 69 |
| EMS | 66 |

無効化：25800割れ。

Entry帯未到達による不参加確率はexpected\_rから差し引いていない。終値成行参加規則を維持する。

### DXY — B / BUY / PULLBACK

本日の市場の主役。

ドル指数は2025年3月以来の高値圏に達したと報じられている。米国の金融引き締め観測が現在のドル高を支える。citeturn167767news33turn167767search12

ただし、12月1日の正確な指数値は未取得。11月27日の参照値104.01と、その後のドル高報道を基に監視帯を設定する。

| 項目 | 評価 |
|--------|--------|
| Entry | 104.10–104.30 |
| SL | 103.55 |
| TP1 | 105.15 |
| TP2 | 105.60 |
| SL距離 | 0.65 |
| ATR10 | 0.495 |
| SL/ATR | 1.31 |
| RR | 1.46 |
| win\_prob | 0.61 |
| expected\_r | \+0.40 |
| MAE想定 | 0.32R |
| CBS | 76 |
| EMS | 73 |

無効化：103.55割れ。

### US10Y — B / BUY / PULLBACK

基準値：5.005%。

米国10年債利回りは5%付近に到達。金融引き締め観測と雇用市場の底堅さから、利回り上昇方向を評価する。

ここでのBUYは債券価格の買いではなく、利回り上昇の予測である。

| 項目 | 評価 |
|--------|--------|
| Entry | 4.970–5.000 |
| SL | 4.880 |
| TP1 | 5.140 |
| TP2 | 5.220 |
| SL距離 | 0.105 |
| ATR10 | 0.0769 |
| SL/ATR | 1.37 |
| RR | 1.48 |
| win\_prob | 0.60 |
| expected\_r | \+0.37 |
| MAE想定 | 0.34R |
| CBS | 73 |
| EMS | 71 |

無効化：4.880%割れ。

### VIX — NO\_TRADE

基準値：21.96。

株式市場の買い需要に伴うボラティリティ低下が示唆されるが、ATR10が7.47と大きい。雇用統計前のイベントリスクもあり、5営業日の方向予測に十分な優位性を認めない。

## 5\. A級候補

本日は該当なし。

| 資産 | A級に届かない主因 |
|--------|--------|
| GOLD | expected\_r・MAE |
| DXY | expected\_r・MAE |
| US10Y | CBS・expected\_r・MAE |
| USDJPY | CBS・RR・expected\_r・MAE |
| NASDAQ | CBS・expected\_r・MAE |
| SPX | CBS・EMS・expected\_r・MAE |

ATR参照表の取得不能やロット制約を理由とした格下げは行っていない。

## 6\. B級監視候補

| 優先 | 資産 | 方向 | Entry | SL | TP1 | RR | 勝率 | 期待R |
|--------|--------|--------|--------|--------|--------|--------|--------|--------|
| 1 | GOLD | SELL | 3620–3650 | 3780 | 3410 | 1.55 | 59% | \+0.39 |
| 2 | DXY | BUY | 104.10–104.30 | 103.55 | 105.15 | 1.46 | 61% | \+0.40 |
| 3 | US10Y | BUY | 4.970–5.000 | 4.880 | 5.140 | 1.48 | 60% | \+0.37 |
| 4 | NASDAQ | BUY | 27000–27200 | 25800 | 29050 | 1.50 | 57% | \+0.31 |
| 5 | USDJPY | BUY | 159.25–159.55 | 158.45 | 160.50 | 1.16 | 58% | \+0.21 |
| 6 | SPX | BUY | 7320–7360 | 7100 | 7650 | 1.29 | 55% | \+0.19 |

### B+観察候補

GOLDのみ。

- CBS：74
- EMS：72
- RR：1.55
- 生の主観勝率：0.59
- 較正後参考勝率：0.59（追加補正なし）

GOLD売り、DXY買い、US10Y上昇、USDJPY買いは、実質的に米国金融引き締めという共通要因に依存する。別々の独立した機会としてリスクを加算しない。

## 7\. 触らない資産

| 資産 | 見送り理由 |
|--------|--------|
| BTC | MES不足・需給根拠不足 |
| ETH | 下落構造と短期反発の競合 |
| WTI | 供給リスク・方向性不明瞭 |
| VIX | 大きな変動幅・イベントリスク |

## 8\. 後日検証ポイント

今回の研究上の中心は、金利上昇と株高が同時に発生する市場構造の持続性である。

| 検証仮説 | 観測条件 |
|--------|--------|
| 金の下落継続 | GOLDが3410方向へ進むか |
| ドル高の持続 | DXYが105.15へ到達するか |
| 金利上昇継続 | US10Yが5.140%へ到達するか |
| 株式の金利耐性 | US10Y上昇中もNQが上昇するか |
| 円安の上値制約 | USDJPYが160円台を維持できるか |
| 暗号資産の反発の質 | BTC・ETHの反発が持続するか |
| SL幅の有効性 | 1ATR以上のSLで方向判断を維持できるか |

全方向あり判断について、5営業日後の時間決済損益、MFE、MAE、SL到達、TP1到達を検証する。

NASDAQ・USDJPYについてはEntry帯未到達時の終値成行参加も検証対象とする。

## 9\. Obsidian保存用 Observation Draft

```markdown
---
date: 2026-12-02
project: Tactical Swing OS
model: GPT-6.2
regime: MIXED
market_leader: DXY
atr_table_as_of: 2026-11-27
a_count: 0
b_count: 6
b_plus_count: 1
no_trade_count: 4
daily_risk_limit_pct: 0.50
---

# Market Observation

米国金融引き締め観測を背景にドル高・金利上昇。
GOLDは下落構造を維持。
株式市場は金利上昇に対して相対的な耐性を示す。

## Primary Hypothesis

GOLD SELL
DXY BUY
US10Y BUY

## Secondary Hypothesis

NASDAQ BUY
SPX BUY
USDJPY BUY

## B Plus

GOLD

## Research Focus

- 金利上昇と株高の共存期間
- GOLDの下落継続性
- USDJPYの160円付近での上値制約
- 1ATR以上のSLによる方向判断の改善
- 5営業日の時間決済損益

## Data Limitations

ATR reference acquired.
Reference table is dated November 27–29.
Latest DXY exact quote unavailable.
BTC ETF flow and CME positioning unverified.
Full post-signal price paths unavailable.
Previous BTC WTI VIX signal IDs unresolved.

## Logging

10 assets.
28 columns.
6 directional B signals.
4 NO_TRADE signals.
No A signals.
```

## 10\. TSO\_LOG

### CSV

```csv
date,signal_id,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,rr,win_prob,expected_r,tq_score,opp_score,no_trade_score,risk_pct,regime,ems,ffs,cds,ias,cbs,mes,invalidation,verification_target,verified_status
2026-12-02,20261202_GOLD_SELL_PULLBACK,GOLD,SELL,B,PULLBACK,3620,3650,3780,3410,3320,1.55,0.59,0.39,73,76,36,0.25,MIXED,72,76,74,61,74,72,price_above_3780_payrolls_risk,GCZ26_5session,partially_verified
2026-12-02,20261202_BTC_NONE_NO_TRADE,BTC,NONE,NO_TRADE,NO_TRADE,,,,,,,,,43,42,78,,MIXED,48,39,46,44,46,47,ETF_CME_unverified,BTCUSD_spot,partially_verified
2026-12-02,20261202_ETH_NONE_NO_TRADE,ETH,NONE,NO_TRADE,NO_TRADE,,,,,,,,,46,44,71,,MIXED,49,45,48,46,49,50,rebound_direction_conflict,ETHUSD_spot,partially_verified
2026-12-02,20261202_WTI_NONE_NO_TRADE,WTI,NONE,NO_TRADE,NO_TRADE,,,,,,,,,44,40,76,,MIXED,47,48,43,42,45,48,supply_risk_direction_unclear,CL_futures,partially_verified
2026-12-02,20261202_USDJPY_BUY_PULLBACK,USDJPY,BUY,B,PULLBACK,159.25,159.55,158.45,160.50,161.10,1.16,0.58,0.21,64,66,46,0.25,MIXED,70,75,65,45,69,70,price_below_158.45_intervention_payrolls_risk,USDJPY_5session,partially_verified
2026-12-02,20261202_SPX_BUY_PULLBACK,SPX,BUY,B,PULLBACK,7320,7360,7100,7650,7800,1.29,0.55,0.19,62,63,48,0.25,MIXED,61,57,64,57,65,60,price_below_7100_payrolls_risk,ES_5session,partially_verified
2026-12-02,20261202_NASDAQ_BUY_PULLBACK,NASDAQ,BUY,B,PULLBACK,27000,27200,25800,29050,30000,1.50,0.57,0.31,68,71,42,0.25,MIXED,66,58,71,62,69,65,price_below_25800_payrolls_risk,NQ_5session,partially_verified
2026-12-02,20261202_DXY_BUY_PULLBACK,DXY,BUY,B,PULLBACK,104.10,104.30,103.55,105.15,105.60,1.46,0.61,0.40,73,76,35,0.25,MIXED,73,81,72,62,76,76,price_below_103.55_payrolls_risk,DXY_5session,partially_verified
2026-12-02,20261202_US10Y_BUY_PULLBACK,US10Y,BUY,B,PULLBACK,4.970,5.000,4.880,5.140,5.220,1.48,0.60,0.37,71,73,39,0.25,MIXED,71,78,70,60,73,74,yield_below_4.880_payrolls_risk,US10Y_yield_5session,partially_verified
2026-12-02,20261202_VIX_NONE_NO_TRADE,VIX,NONE,NO_TRADE,NO_TRADE,,,,,,,,,40,36,81,,MIXED,45,43,42,37,43,45,event_volatility_direction_unclear,VIX_index,partially_verified
```

### JSON

CSVと同じ28列順の配列形式。空欄はnull。

```json
{
  "columns": [
    "date",
    "signal_id",
    "asset",
    "side",
    "rank",
    "type",
    "entry_low",
    "entry_high",
    "sl",
    "tp1",
    "tp2",
    "rr",
    "win_prob",
    "expected_r",
    "tq_score",
    "opp_score",
    "no_trade_score",
    "risk_pct",
    "regime",
    "ems",
    "ffs",
    "cds",
    "ias",
    "cbs",
    "mes",
    "invalidation",
    "verification_target",
    "verified_status"
  ],
  "rows": [
    ["2026-12-02","20261202_GOLD_SELL_PULLBACK","GOLD","SELL","B","PULLBACK",3620,3650,3780,3410,3320,1.55,0.59,0.39,73,76,36,0.25,"MIXED",72,76,74,61,74,72,"price_above_3780_payrolls_risk","GCZ26_5session","partially_verified"],
    ["2026-12-02","20261202_BTC_NONE_NO_TRADE","BTC","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,43,42,78,null,"MIXED",48,39,46,44,46,47,"ETF_CME_unverified","BTCUSD_spot","partially_verified"],
    ["2026-12-02","20261202_ETH_NONE_NO_TRADE","ETH","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,46,44,71,null,"MIXED",49,45,48,46,49,50,"rebound_direction_conflict","ETHUSD_spot","partially_verified"],
    ["2026-12-02","20261202_WTI_NONE_NO_TRADE","WTI","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,44,40,76,null,"MIXED",47,48,43,42,45,48,"supply_risk_direction_unclear","CL_futures","partially_verified"],
    ["2026-12-02","20261202_USDJPY_BUY_PULLBACK","USDJPY","BUY","B","PULLBACK",159.25,159.55,158.45,160.50,161.10,1.16,0.58,0.21,64,66,46,0.25,"MIXED",70,75,65,45,69,70,"price_below_158.45_intervention_payrolls_risk","USDJPY_5session","partially_verified"],
    ["2026-12-02","20261202_SPX_BUY_PULLBACK","SPX","BUY","B","PULLBACK",7320,7360,7100,7650,7800,1.29,0.55,0.19,62,63,48,0.25,"MIXED",61,57,64,57,65,60,"price_below_7100_payrolls_risk","ES_5session","partially_verified"],
    ["2026-12-02","20261202_NASDAQ_BUY_PULLBACK","NASDAQ","BUY","B","PULLBACK",27000,27200,25800,29050,30000,1.50,0.57,0.31,68,71,42,0.25,"MIXED",66,58,71,62,69,65,"price_below_25800_payrolls_risk","NQ_5session","partially_verified"],
    ["2026-12-02","20261202_DXY_BUY_PULLBACK","DXY","BUY","B","PULLBACK",104.10,104.30,103.55,105.15,105.60,1.46,0.61,0.40,73,76,35,0.25,"MIXED",73,81,72,62,76,76,"price_below_103.55_payrolls_risk","DXY_5session","partially_verified"],
    ["2026-12-02","20261202_US10Y_BUY_PULLBACK","US10Y","BUY","B","PULLBACK",4.970,5.000,4.880,5.140,5.220,1.48,0.60,0.37,71,73,39,0.25,"MIXED",71,78,70,60,73,74,"yield_below_4.880_payrolls_risk","US10Y_yield_5session","partially_verified"],
    ["2026-12-02","20261202_VIX_NONE_NO_TRADE","VIX","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,40,36,81,null,"MIXED",45,43,42,37,43,45,"event_volatility_direction_unclear","VIX_index","partially_verified"]
  ]
}
```

### 出力整合性

| 検査項目 | 結果 |
|--------|--------|
| 対象資産数 | 10/10 |
| CSV列数 | 各28列 |
| JSON列数 | 各28列 |
| A級 | 0件 |
| B級 | 6件 |
| NO\_TRADE | 4件 |
| RR再計算 | 6件一致 |
| SL距離・ATR参照値照合 | 6件適合 |
| ATR参照表 | 取得成功 |
| 前回シグナル照合 | 一部未完了 |
| DATA\_UNAVAILABLE | 非該当 |
| チャット上の記帳 | 完了 |

本日はGOLDの戻り売りを中心に観察する。市場全体としてはドル高・金利上昇の方向性が明確だが、雇用統計によるレジーム変化と株式市場の相対的な強さを引き続き検証する。
