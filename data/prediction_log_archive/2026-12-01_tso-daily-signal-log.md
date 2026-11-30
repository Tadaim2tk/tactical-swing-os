<!-- source: ChatGPT会話「TSO Daily Signal Log v2」定時実行 2026-12-01 07:00 JST -->
<!-- transport: Complete original read_thread message 373994aa-5f40-4bdd-b813-d03536cd88a4; raw markdown -->
<!-- archived_at: 2026-11-30T23:02:42Z / chars: 14298 / 値は無修正 -->

# Tactical Swing OS — 2026年12月1日（火）

実行モデル：GPT-6.2

運用モード：通常寄り防御
市場レジーム：MIXED
本日の市場の主役：NASDAQ

atr\_table: as\_of=2026-11-27

## 1\. 本日の結論

本日は、米国ハイテク株の回復継続と、暗号資産の低迷という資産間の方向性の違いに注目する。

米国株は11月の大幅下落から反発している一方、米国の長期金利は依然として4.9%台にある。全面的なリスクオンではなく、ハイテク株を中心とした選択的な資金流入と判断する。

| 資産 | 方向 | 判定 | 主観勝率 | 期待R |
|--------|--------|--------|--------|--------|
| GOLD | SELL | B | 56% | \+0.28 |
| BTC | — | NO\_TRADE | — | — |
| ETH | SELL | B | 55% | \+0.23 |
| WTI | — | NO\_TRADE | — | — |
| USDJPY | BUY | B+ | 59% | \+0.39 |
| SPX | BUY | B | 57% | \+0.31 |
| NASDAQ | BUY | B+ | 62% | \+0.43 |
| DXY | BUY | B | 56% | \+0.27 |
| US10Y | BUY | B | 56% | \+0.24 |
| VIX | — | NO\_TRADE | — | — |

- A級：0件
- B級：7件（うちB+観察候補2件）
- NO\_TRADE：3件
- 最優先観察：NASDAQ
- 次点：USDJPY
- 最大日次リスク：0.50%

NASDAQは方向性の確信が比較的強い。ただし、直近の大きな反発と日足変動幅を考慮すると、逆行幅の想定がA級条件を満たさない。

私は金融アドバイザーではありません。以下はTSOの研究・検証用の主観的な売買評価です。

## 2\. 前回判断の簡易検証

前回までの方向あり判断について、最新のsignal\_idとinvalidation水準を含む台帳原本を今回確認できていない。

過去の判断を推測で復元すると検証データを汚染するため、架空のsignal\_idは作成しない。

`invalidation_check:`

今回は対象IDの特定が未完了。対象なしという意味ではない。過去判断の勝敗、SL到達、無効化については未検証として扱う。

本日の新規判断は、この欠損とは切り離して継続する。

## 3\. 市場全体の前提

### マクロ環境

| 項目 | 状況 | 市場への影響 |
|--------|--------|--------|
| 米国株 | 11月30日に反発 | 株価指数にプラス |
| AI・半導体 | 買い戻し継続 | NASDAQ優位 |
| 米10年債 | 4.925%付近 | GOLD・暗号資産の重荷 |
| FRB | 12月利上げ観測 | ドルを下支え |
| 暗号資産 | 11月に大幅下落 | 戻り売り圧力 |
| 原油 | 月間では軟調 | 方向性不安定 |
| 米雇用統計 | 12月4日 | 5営業日保有時のリスク |

Reutersの11月30日報道では、S&amp;P500が約0.64%、NASDAQ総合が約1.45%上昇した一方、月間ではそれぞれ下落している。

米国株の反発は確認できるが、中期的な上昇トレンドへの復帰までは確認できない。

### ATR10参照表

指定されたGitHub上のATR10参照表の取得に成功した。

更新日時：2026年11月29日 14:31 UTC

| 資産 | 参照日 | 基準価格 | ATR10 | ATR比率 |
|--------|--------|--------|--------|--------|
| GOLD | 11/27 | 3668.50 | 129.15 | 3.52% |
| BTC | 11/28 | 59321.40 | 3215.10 | 5.42% |
| ETH | 11/28 | 1645.99 | 103.03 | 6.26% |
| WTI | 11/27 | 83.08 | 3.347 | 4.03% |
| USDJPY | 11/27 | 159.281 | 0.7262 | 0.46% |
| SPX | 11/27 | 7308.25 | 214.30 | 2.93% |
| NASDAQ | 11/27 | 26765.00 | 1175.70 | 4.39% |
| DXY | 11/27 | 104.01 | 0.495 | 0.48% |
| US10Y | 11/27 | 4.936 | 0.0769 | 1.56% |
| VIX | 11/27 | 23.81 | 7.47 | 31.37% |

出典：urlATR10 Reference CSVhttps://raw.githubusercontent.com/Tadaim2tk/tactical-swing-os/main/data/atr10_reference.csv

今回は全10資産の基準価格とATR10を取得できている。ただし、11月30日の正確な先物終値および日足高安を全資産について取得できていない。

株価指数先物の判断水準には11月27日の参照価格と11月30日の現物市場の方向性を使用する。現物指数の価格を先物価格に置き換えることはしない。

全資産のverified\_statusはpartially\_verifiedとする。

### 主要情報源

| 情報源 | 日付 | 内容 |
|--------|--------|--------|
| urlReutershttps://www.reuters.com/world/china/global-markets-global-markets-2026-11-30/ | 11/30 | 世界株式市場・米株反発 |
| urlAPhttps://apnews.com/article/01d37d1c7da807972b4c6e288369340b | 11/30 | 米国株終値 |
| urlWSJhttps://www.wsj.com/finance/investing/jgb-yields-rise-as-japan-chip-stocks-gain-sharply-6bd5ee4a | 11/30 | 米国債利回り |
| urlMEXChttps://www.mexc.com/learn/article/monthly-crypto-market-analysis-bitcoin-worst-november-since-capitulation-begun | 11/30 | BTC月間動向 |
| urlBarron'shttps://www.barrons.com/articles/s-p-500-futures-rise-in-premarket-trading-dolby-laboratories-applied-indl-techs-lead-000144e8 | 11/30 | 米国先物・BTC |

## 4\. 10資産別判断

### GOLD — B級 SELL

基準限月：COMEX 2026年12月限（GCZ26）。参照表自体には限月の記載がないため、同限月との一致は未確認。

米長期金利の高止まりとドル高圧力から、金には下方向の優位性があると判断する。ただし、安全資産需要による反発も考慮する必要がある。

| 項目 | 評価 |
|--------|--------|
| Entry | 3650–3690 |
| SL | 3820 |
| TP1 | 3460 |
| TP2 | 3370 |
| SL距離 | 150 |
| ATR倍率 | 1.16 |
| RR | 1.40 |
| 勝率 | 56% |
| 期待R | \+0.28 |
| MAE想定 | 0.34R |
| CBS / EMS | 67 / 62 |

無効化：3820上抜け。

12月限の受渡し期に伴う流動性変化にも注意する。

### BTC — NO\_TRADE

11月30日の報道価格は59233ドル付近。11月28日の参照価格59321ドルから大きく離れていない。

11月の下落幅は約23%。月間の売り圧力は強いが、既に大幅な下落を経ており、安値圏での売りと急反発リスクの比較が難しい。

ETFフローおよびCME建玉の最新値は未確認。

MES：44

現段階では明確な方向あり判断を形成しない。

### ETH — B級 SELL

BTCと比較しても値幅が大きく、暗号資産市場の資金流出が続く場合には下方向へ拡大しやすいと推定する。

| 項目 | 評価 |
|--------|--------|
| Entry | 1660–1700 |
| SL | 1805 |
| TP1 | 1500 |
| TP2 | 1420 |
| SL距離 | 125 |
| ATR倍率 | 1.21 |
| RR | 1.44 |
| 勝率 | 55% |
| 期待R | \+0.23 |
| MAE想定 | 0.39R |
| CBS / EMS | 65 / 58 |

無効化：1805上抜け。

### WTI — NO\_TRADE

参照価格：83.08ドル。ATR10：3.347ドル。

原油市場には供給懸念と需要減速懸念が混在している。直近の報道にはBrent価格が多く、WTIの最新価格構造を十分に特定できない。

BrentをWTIの代替価格として使用しない。方向性は中立。

### USDJPY — B+観察候補 BUY

米国の金利上昇観測がドル円の下支えになる一方、159円台では日本当局の介入リスクを無視できない。

金利差を根拠とする押し目買い仮説を維持する。

| 項目 | 評価 |
|--------|--------|
| Entry | 158.95–159.25 |
| SL | 158.20 |
| TP1 | 160.55 |
| TP2 | 161.20 |
| SL距離 | 0.90 |
| ATR倍率 | 1.24 |
| RR | 1.61 |
| 勝率 | 59% |
| 期待R | \+0.39 |
| MAE想定 | 0.32R |
| CBS / EMS | 73 / 66 |

無効化：158.20下抜け。

判断日の終値までにEntry帯へ到達しない場合は、既定の終値成行参加規則を適用する研究対象とする。期待RにEntry未到達による不参加割引は入れていない。

### SPX — B級 BUY

参照系列：E-mini S&amp;P500先物（ES）。

11月30日の現物株市場では反発が確認された。ただし、ハイテク株以外への買いの広がりは限定的と判断する。

| 項目 | 評価 |
|--------|--------|
| Entry | 7300–7380 |
| SL | 7080 |
| TP1 | 7700 |
| TP2 | 7850 |
| SL距離 | 260 |
| ATR倍率 | 1.21 |
| RR | 1.38 |
| 勝率 | 57% |
| 期待R | \+0.31 |
| MAE想定 | 0.35R |
| CBS / EMS | 69 / 63 |

無効化：7080下抜け。

### NASDAQ — B+観察候補 BUY

参照系列：E-mini NASDAQ100先物（NQ）。

**本日の最優先観察資産。**

AI・半導体株の買い戻しが継続し、S&amp;P500よりも上昇の方向性が強いと判断する。

一方、ATR10は1175.7ポイントと非常に大きい。直近の値動きから、狭いSLを設定することは適切ではない。

| 項目 | 評価 |
|--------|--------|
| Entry | 26800–27200 |
| SL | 25400 |
| TP1 | 29400 |
| TP2 | 30600 |
| SL距離 | 1600 |
| ATR倍率 | 1.36 |
| RR | 1.50 |
| 勝率 | 62% |
| 期待R | \+0.43 |
| MAE想定 | 0.31R |
| CBS / EMS | 76 / 71 |

無効化：25400下抜け。

A級にしない理由は、期待Rが0.45未満であり、MAE想定も0.25Rを超えるため。

終値成行参加規則を適用する研究対象。Entry未到達による不参加割引は行っていない。

### DXY — B級 BUY

米国の金融引き締め観測と欧州の財政不安がドル指数を下支えする可能性がある。

| 項目 | 評価 |
|--------|--------|
| Entry | 103.90–104.10 |
| SL | 103.30 |
| TP1 | 105.00 |
| TP2 | 105.50 |
| SL距離 | 0.70 |
| ATR倍率 | 1.41 |
| RR | 1.43 |
| 勝率 | 56% |
| 期待R | \+0.27 |
| MAE想定 | 0.33R |
| CBS / EMS | 68 / 63 |

無効化：103.30下抜け。

USDJPYとのドル高要因の重複に注意する。

### US10Y — B級 BUY

米10年債利回り：4.925%付近。

利上げ観測とインフレへの警戒から、利回りの上昇方向を観察する。

| 項目 | 評価 |
|--------|--------|
| Entry | 4.90–4.94 |
| SL | 4.81 |
| TP1 | 5.07 |
| TP2 | 5.13 |
| SL距離 | 0.11 |
| ATR倍率 | 1.43 |
| RR | 1.36 |
| 勝率 | 56% |
| 期待R | \+0.24 |
| MAE想定 | 0.36R |
| CBS / EMS | 66 / 61 |

無効化：4.81%下抜け。

BUYは利回り上昇を意味する。米国債価格の買いとは逆方向である。

### VIX — NO\_TRADE

参照価格：23.81。ATR10：7.47。

株式市場の反発に伴う低下圧力はあるが、日足の変動幅が非常に大きく、雇用統計を控えていることから方向性の優位性を認めない。

## 5\. A級候補

該当なし。

NASDAQはCBSとEMSの条件を満たすが、期待RとMAEの条件を満たさない。

USDJPYはRRと勝率が良好だが、介入リスクを含めた逆行幅の評価からB+とする。

ATR10の取得不能、ロット制約、追随禁止を理由としたA級除外は行っていない。

## 6\. B級監視候補

| 優先順位 | 資産 | 方向 | Entry | SL | TP1 | RR |
|--------|--------|--------|--------|--------|--------|--------|
| 1 | NASDAQ | BUY | 26800–27200 | 25400 | 29400 | 1.50 |
| 2 | USDJPY | BUY | 158.95–159.25 | 158.20 | 160.55 | 1.61 |
| 3 | SPX | BUY | 7300–7380 | 7080 | 7700 | 1.38 |
| 4 | GOLD | SELL | 3650–3690 | 3820 | 3460 | 1.40 |
| 5 | DXY | BUY | 103.90–104.10 | 103.30 | 105.00 | 1.43 |
| 6 | US10Y | BUY | 4.90–4.94 | 4.81 | 5.07 | 1.36 |
| 7 | ETH | SELL | 1660–1700 | 1805 | 1500 | 1.44 |

B+観察候補はNASDAQ、USDJPYの2資産。

各B級の基準リスクは0.25%。全候補を同時に採用することを意味せず、日次合計0.50%を上限とする。

NASDAQとSPX、USDJPYとDXY、GOLD売りとUS10Y上昇は、それぞれ共通の市場要因を持つ。

## 7\. 触らない資産

| 資産 | 見送り理由 | NO\_TRADEスコア |
|--------|--------|--------|
| BTC | 安値圏での反発リスク・MES不足 | 78 |
| WTI | 価格構造と供給材料の不確実性 | 76 |
| VIX | 大きな変動幅とイベントリスク | 82 |

## 8\. 後日検証ポイント

今回の研究上の主題は、**ハイテク株の反発が暗号資産の回復を伴わずに継続するか**である。

NASDAQの上昇とETHの下落が同時に成立するなら、単純なリスクオン・リスクオフ分類よりも、資産別の資金移動を重視する必要がある。

| 検証対象 | 反証可能な条件 |
|--------|--------|
| NASDAQ上昇継続 | 5営業日以内に29400到達、または時間決済時にプラス |
| USDJPY金利差仮説 | 158.20を割らず160.55方向へ推移 |
| GOLD金利圧力仮説 | 3820を超えず3460方向へ推移 |
| ETH相対的弱さ | 1805を超えず1500方向へ推移 |
| US10Y上昇 | 4.81%を割らず5.07%方向へ推移 |
| ATR10ルール | SL到達率・MAE・5営業日後の方向正答率 |
| 終値成行規則 | 指値参加との損益差 |

基本決済は5営業日の時間決済。TP1・TP2は参考目標として扱う。

12月4日の米雇用統計による早期撤退の影響は、通常の時間決済と区別して検証する。

## 9\. Obsidian保存用 Observation Draft

```markdown
---
date: 2026-12-01
project: Tactical Swing OS
model: GPT-6.2
regime: MIXED
market_leader: NASDAQ
mode: normal_defensive
atr_table_as_of: 2026-11-27
atr_table_status: available
asset_count: 10
a_count: 0
b_count: 7
b_plus_count: 2
no_trade_count: 3
max_daily_risk_pct: 0.50
verified_status: partially_verified
---

# Market Observation

米国ハイテク株の反発と暗号資産の低迷が併存。
米10年債利回りは4.9%台。
全面的なリスクオンではなく選択的な資金流入と判断。

## Directional hypotheses

NASDAQ: BUY
USDJPY: BUY
SPX: BUY
GOLD: SELL
DXY: BUY
US10Y: BUY
ETH: SELL

## Priority

NASDAQ
USDJPY

## Research focus

- 株式と暗号資産の方向性の分離
- 1ATR10以上のSL幅による方向正答率
- NASDAQとUSDJPYの終値成行参加
- 米雇用統計前後の期待値変化

## Data limitations

- ATR10参照表取得成功
- 最新先物終値と前日日足高安は一部未取得
- ETF/CME最新詳細未確認
- GOLD参照表の限月一致未確認
- 過去signal_idとinvalidation水準の復元未完了
- 新規判断10資産分の記帳は継続
```

## 10\. TSO\_LOG

### CSV（固定28列・10資産）

B+観察候補はrank=Bとして記帳する。win\_probは較正前の主観確率。risk\_pctは百分率単位。

```csv
date,signal_id,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,rr,win_prob,expected_r,tq_score,opp_score,no_trade_score,risk_pct,regime,ems,ffs,cds,ias,cbs,mes,invalidation,verification_target,verified_status
2026-12-01,20261201_GOLD_SELL_PULLBACK,GOLD,SELL,B,PULLBACK,3650,3690,3820,3460,3370,1.40,0.56,0.28,65,67,42,0.25,MIXED,62,65,66,60,67,63,price_above_3820,GCZ26_5D,partially_verified
2026-12-01,20261201_BTC_NONE_NO_TRADE,BTC,NONE,NO_TRADE,NO_TRADE,,,,,,,,,43,39,78,,MIXED,42,38,46,43,45,44,weak_MES_and_reversal_risk,BTCUSD_5D,partially_verified
2026-12-01,20261201_ETH_SELL_PULLBACK,ETH,SELL,B,PULLBACK,1660,1700,1805,1500,1420,1.44,0.55,0.23,61,64,48,0.25,MIXED,58,57,64,59,65,55,price_above_1805,ETHUSD_5D,partially_verified
2026-12-01,20261201_WTI_NONE_NO_TRADE,WTI,NONE,NO_TRADE,NO_TRADE,,,,,,,,,44,41,76,,MIXED,43,45,42,40,46,48,unclear_price_structure,CL_5D,partially_verified
2026-12-01,20261201_USDJPY_BUY_PULLBACK,USDJPY,BUY,B,PULLBACK,158.95,159.25,158.20,160.55,161.20,1.61,0.59,0.39,72,74,34,0.25,MIXED,66,74,70,62,73,68,price_below_158.20_intervention_risk,USDJPY_5D,partially_verified
2026-12-01,20261201_SPX_BUY_PULLBACK,SPX,BUY,B,PULLBACK,7300,7380,7080,7700,7850,1.38,0.57,0.31,68,70,40,0.25,MIXED,63,65,69,64,69,65,price_below_7080,ES_5D,partially_verified
2026-12-01,20261201_NASDAQ_BUY_PULLBACK,NASDAQ,BUY,B,PULLBACK,26800,27200,25400,29400,30600,1.50,0.62,0.43,77,79,29,0.25,MIXED,71,73,75,69,76,72,price_below_25400_payrolls_risk,NQ_5D,partially_verified
2026-12-01,20261201_DXY_BUY_PULLBACK,DXY,BUY,B,PULLBACK,103.90,104.10,103.30,105.00,105.50,1.43,0.56,0.27,66,68,43,0.25,MIXED,63,70,65,60,68,64,price_below_103.30,DXY_5D,partially_verified
2026-12-01,20261201_US10Y_BUY_PULLBACK,US10Y,BUY,B,PULLBACK,4.90,4.94,4.81,5.07,5.13,1.36,0.56,0.24,64,65,46,0.25,MIXED,61,69,63,58,66,62,yield_below_4.81_payrolls_risk,US10Y_5D,partially_verified
2026-12-01,20261201_VIX_NONE_NO_TRADE,VIX,NONE,NO_TRADE,NO_TRADE,,,,,,,,,39,35,82,,MIXED,39,42,40,37,41,43,high_ATR_and_event_risk,VIX_index_5D,partially_verified
```

### JSON（CSVと同一列順）

```json
{
  "date": "2026-12-01",
  "model": "GPT-6.2",
  "atr_table": {
    "status": "available",
    "as_of": "2026-11-27"
  },
  "market_leader": "NASDAQ",
  "regime": "MIXED",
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
    ["2026-12-01","20261201_GOLD_SELL_PULLBACK","GOLD","SELL","B","PULLBACK",3650,3690,3820,3460,3370,1.40,0.56,0.28,65,67,42,0.25,"MIXED",62,65,66,60,67,63,"price_above_3820","GCZ26_5D","partially_verified"],
    ["2026-12-01","20261201_BTC_NONE_NO_TRADE","BTC","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,43,39,78,null,"MIXED",42,38,46,43,45,44,"weak_MES_and_reversal_risk","BTCUSD_5D","partially_verified"],
    ["2026-12-01","20261201_ETH_SELL_PULLBACK","ETH","SELL","B","PULLBACK",1660,1700,1805,1500,1420,1.44,0.55,0.23,61,64,48,0.25,"MIXED",58,57,64,59,65,55,"price_above_1805","ETHUSD_5D","partially_verified"],
    ["2026-12-01","20261201_WTI_NONE_NO_TRADE","WTI","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,44,41,76,null,"MIXED",43,45,42,40,46,48,"unclear_price_structure","CL_5D","partially_verified"],
    ["2026-12-01","20261201_USDJPY_BUY_PULLBACK","USDJPY","BUY","B","PULLBACK",158.95,159.25,158.20,160.55,161.20,1.61,0.59,0.39,72,74,34,0.25,"MIXED",66,74,70,62,73,68,"price_below_158.20_intervention_risk","USDJPY_5D","partially_verified"],
    ["2026-12-01","20261201_SPX_BUY_PULLBACK","SPX","BUY","B","PULLBACK",7300,7380,7080,7700,7850,1.38,0.57,0.31,68,70,40,0.25,"MIXED",63,65,69,64,69,65,"price_below_7080","ES_5D","partially_verified"],
    ["2026-12-01","20261201_NASDAQ_BUY_PULLBACK","NASDAQ","BUY","B","PULLBACK",26800,27200,25400,29400,30600,1.50,0.62,0.43,77,79,29,0.25,"MIXED",71,73,75,69,76,72,"price_below_25400_payrolls_risk","NQ_5D","partially_verified"],
    ["2026-12-01","20261201_DXY_BUY_PULLBACK","DXY","BUY","B","PULLBACK",103.90,104.10,103.30,105.00,105.50,1.43,0.56,0.27,66,68,43,0.25,"MIXED",63,70,65,60,68,64,"price_below_103.30","DXY_5D","partially_verified"],
    ["2026-12-01","20261201_US10Y_BUY_PULLBACK","US10Y","BUY","B","PULLBACK",4.90,4.94,4.81,5.07,5.13,1.36,0.56,0.24,64,65,46,0.25,"MIXED",61,69,63,58,66,62,"yield_below_4.81_payrolls_risk","US10Y_5D","partially_verified"],
    ["2026-12-01","20261201_VIX_NONE_NO_TRADE","VIX","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,39,35,82,null,"MIXED",39,42,40,37,41,43,"high_ATR_and_event_risk","VIX_index_5D","partially_verified"]
  ],
  "b_plus_assets": ["NASDAQ","USDJPY"],
  "invalidation_check_status": "prior_signal_ids_unresolved",
  "invalidation_checks": [],
  "summary": {
    "asset_count": 10,
    "a_count": 0,
    "b_count": 7,
    "no_trade_count": 3,
    "max_daily_risk_pct": 0.50,
    "holding_period_business_days": 5
  }
}
```

### 出力監査

| 検査項目 | 結果 |
|--------|--------|
| 固定10資産 | PASS |
| CSV固定28列 | PASS |
| NO\_TRADE空欄配置 | PASS |
| B級本文・台帳整合 | PASS |
| ATR10参照表取得 | PASS |
| Entry中点からのSL距離1ATR以上 | 7/7 PASS |
| RR再計算 | 7/7 PASS |
| 終値成行参加規則 | 適用 |
| ロット制約による判断除外 | なし |
| 前回invalidation検証 | INCOMPLETE |
| 最新日足高安取得 | INCOMPLETE |
| 外部保存 | 未実施 |
| 日次TSO\_LOG出力 | COMPLETE |

**本日の観察重点はNASDAQの反発継続。** ただし、最新のNQ先物価格と11月30日の日足高安を確認できていないため、発注前には参照価格との乖離を確認する必要がある。日次研究記録としては10資産すべてを残す。
