<!-- source: ChatGPT会話「TSO Daily Signal Log v2」定時実行 2026-12-10 07:00 JST -->
<!-- transport: ChatGPT read_thread original markdown; thread 6ac17b59-89a4-83ee-9275-1718e089940d; message 6b78da46-b69a-4435-9a98-671932be1165; complete -->
<!-- archived_at: 2026-12-09T23:10:23Z / chars: 15596 / 値は無修正 -->

# Tactical Swing OS — 2026年12月10日（木）

実行モデル：GPT-6.2
判断時点：2026年12月10日 日本時間朝
運用モード：通常寄り防御
市場レジーム：EVENT
本日の市場の主役：BTC

## 1\. 本日の結論

**本日はA級0件、B級6件、NO\_TRADE4件と判断する。**

市場データの取得に成功。ATR10参照表についても、日付パラメータ付きURLから全10資産の価格・ATR10・先物限月を取得できた。

FOMCでは25bpの利上げが実施され、2027年の追加利上げも示唆された。一方、米長期金利は低下し、米国株は下落。BTCはETF資金流入を伴って大幅に反発している。

単純なリスクオフではなく、金融政策と各資産固有の需給が異なる方向に作用している。

| 資産 | 方向 | 判定 | 主観勝率 | 期待R |
|--------|--------|--------|--------|--------|
| GOLD | — | NO\_TRADE | — | — |
| BTC | BUY | B | 57% | \+0.31 |
| ETH | BUY | B | 53% | \+0.18 |
| WTI | — | NO\_TRADE | — | — |
| USDJPY | — | NO\_TRADE | — | — |
| SPX | SELL | B | 56% | \+0.29 |
| NASDAQ | SELL | B+ | 59% | \+0.40 |
| DXY | — | NO\_TRADE | — | — |
| US10Y | SELL | B | 58% | \+0.34 |
| VIX | BUY | B | 54% | \+0.21 |

最も注目するのはNASDAQの戻り売りとBTCの反発継続。両者は従来のリスク資産間の相関関係から外れる可能性があり、研究上も観察価値が高い。

なお、私は金融アドバイザーではない。勝率・期待R・売買水準はTSO研究用の主観推定値である。

## 2\. 前回判断の簡易検証

前回の方向ありシグナルについて、GitHubのデータディレクトリへのアクセスを試みたが、閲覧エラーが返された。

今回取得できたATR10参照表には過去のsignal\_idおよびinvalidation水準が含まれていないため、個別シグナルの確定判定には至っていない。

`invalidation_check:`

上記は対象なしという意味ではない。対象シグナルの特定に失敗したため空欄としている。架空のsignal\_idや発動結果は記帳しない。

この項目は本日の仕様未達部分である。

## 3\. 市場全体の前提

### データ取得状況

atr\_table: as\_of=2026-12-08

atr\_table\_updated: 2026-12-09T17:30:51Z

urlATR10参照表（本日取得分）https://raw.githubusercontent.com/Tadaim2tk/tactical-swing-os/main/data/atr10_reference.csv?d=20261210

| 資産 | 12/8基準終値 | ATR10 | ATR10率 | 参照限月 |
|--------|--------|--------|--------|--------|
| GOLD | 3797.10 | 117.42 | 3.09% | GCG27 |
| BTC | 47297.50 | 4398.80 | 9.30% | 現物 |
| ETH | 1428.83 | 123.20 | 8.62% | 現物 |
| WTI | 82.29 | 3.252 | 3.95% | CLF27 |
| USDJPY | 160.332 | 0.791 | 0.49% | 現物 |
| SPX | 7261.50 | 121.58 | 1.67% | ESZ26 |
| NASDAQ | 26713.00 | 746.83 | 2.80% | NQZ26 |
| DXY | 104.74 | 0.512 | 0.49% | 指数 |
| US10Y | 5.004 | 0.0715 | 1.43% | 利回り |
| VIX | 21.83 | 3.462 | 15.86% | 指数 |

10資産すべてについて基準価格を取得できたため、DATA\_UNAVAILABLEは使用しない。

### FOMC後の市場反応

Reutersの12月9日報道によると、FRBは政策金利を4.00～4.25%へ引き上げた。2027年にも少なくとも合計50bpの追加利上げが示唆されている。

| 指標 | 12/9米国市場報道値 | 変化 |
|--------|--------|--------|
| 政策金利 | 4.00～4.25% | \+25bp |
| 米10年債利回り | 4.939% | 約−7bp |
| S&amp;P500現物 | 7222.26 | −0.48% |
| NASDAQ総合 | 23948.24 | −0.34% |
| DXY | 104.66 | −0.06% |

出典：urlReuters — 2026年12月9日市場概況https://www.reuters.com/world/china/global-markets-global-markets-2026-12-09/

現物株価指数は市場方向の確認にのみ使用し、ES・NQのEntry算出には代用しない。

### 市場構造の主観評価

| 要因 | 評価 |
|--------|--------|
| 金融政策 | 株式に弱気 |
| 長期金利 | 低下方向 |
| ドル | 中立 |
| 暗号資産需給 | 改善 |
| 株式需給 | 悪化寄り |
| ボラティリティ | 高止まり |
| 円買い介入リスク | 高い |
| 総合リスク選好 | 混在 |

今回の重要な点は、利上げにもかかわらず長期金利が低下していること。短期金利の上昇をそのままドル買い・金売りへ結びつける局面ではない。

### BTCの独自材料

BTCは12月9日の米国市場で50000ドル台を回復した。現物ETFへの資金流入も確認されており、単なる自律反発以上の材料がある。

一方、量子暗号技術への懸念を背景とする直前の急落からの反発であるため、構造的な上昇トレンドへの復帰はまだ確認できない。

出典：urlWSJ — 12月9日の市場材料https://www.wsj.com/livecoverage/fed-meeting-interest-rates-12-09-2026/card/what-s-moving-markets-today--PVwixlouIokFgynnL42m、urlTradingNEWS — BTCとETFフローhttps://www.tradingnews.com/news/bitcoin-btc-usd-holds-50177-into-fed-hike-close-above-51000-opens-53200-usd-target

## 4\. 10資産別判断

### GOLD — NO\_TRADE

参照限月：GCG27（2027年2月限）

基準価格3797.10、ATR10は117.42ドル。

長期金利低下は金に有利だが、追加利上げ方針は逆方向に作用する。ドル指数も大きく下落していない。

ATR10が価格の3%以上あり、現在の材料では5営業日以内に十分な方向性が生まれる確信がない。

- CBS：58
- EMS：53
- NO\_TRADEスコア：72

方向性の競合による見送り。ATR10の取得状況やロット制約を理由としていない。

### BTC — B級 BUY

参考価格：50177～50885ドル（12月9日米国時間の日中値）

ETF資金流入と50000ドル回復を評価する。株式市場が弱いなかでBTCが上昇している点は、暗号資産固有の需給改善を示唆する。

| 項目 | 判断 |
|--------|--------|
| Entry | 49000～50000 |
| Entry中点 | 49500 |
| SL | 44000 |
| TP1 | 56500 |
| TP2 | 60000 |
| SL距離 | 5500 |
| ATR10 | 4398.8 |
| SL/ATR10 | 1.25倍 |
| RR | 1.27 |
| 主観勝率 | 57% |
| expected\_r | \+0.31R |
| MAE想定 | 0.37R |
| CBS | 72 |
| EMS | 64 |
| MES | 67 |

ETF流入は確認したが、CME建玉・basisの詳細は未確認。急反発後の値動きの荒さも残るためB級とする。

invalidation：44000割れ。

判断日の終値までにEntry帯に到達しない場合の成行参加規則を適用する前提で評価。Entry未到達確率によるexpected\_rの減額は行っていない。

### ETH — B級 BUY

12月9日参考価格：1473～1479ドル。

BTCに連動して反発しているが、直前の下落局面ではBTCより弱かった。独立した資金流入の裏付けも十分ではない。

| 項目 | 判断 |
|--------|--------|
| Entry | 1450～1470 |
| Entry中点 | 1460 |
| SL | 1320 |
| TP1 | 1650 |
| TP2 | 1750 |
| SL距離 | 140 |
| ATR10 | 123.2 |
| SL/ATR10 | 1.14倍 |
| RR | 1.36 |
| 主観勝率 | 53% |
| expected\_r | \+0.18R |
| MAE想定 | 0.42R |
| CBS | 64 |
| EMS | 57 |

invalidation：1320割れ。

BTC主導の反発がETHへ波及するシナリオを検証する。

参考：url12月9日暗号資産市場報道https://journalarta.com/en/2026/12/09/bitcoin-today-btc-jumps-6-79-to-50504-as-ether-and-solana-rally-ahead-of-the-fed/

### WTI — NO\_TRADE

参照限月：CLF27（2027年1月限）

基準価格82.29ドル、ATR10は3.252ドル。

原油は82ドル近辺で推移。金融引き締めによる需要減速懸念と、供給側の不確実性が競合している。

現時点では、供給・在庫・需要のいずれかが一方向へ強く傾いたと判断できない。

- CBS：53
- EMS：49
- NO\_TRADEスコア：76

### USDJPY — NO\_TRADE

12月9日の日銀公表値は17時時点で161.21～161.23円。東京市場の日中レンジは160.74～161.32円だった。

出典：url日本銀行・12月9日外国為替市況https://www.boj.or.jp/en/statistics/market/forex/fxdaily/fxlist/fx261209.pdf

利上げはドル買い材料だが、米長期金利の低下と円買い介入リスクが競合している。

161円近辺では買い方向の利益余地に対して、介入時の下落リスクが無視できない。一方、介入を確認できていない状態で売り方向へ決め打ちする根拠も弱い。

- CBS：60
- EMS：55
- NO\_TRADEスコア：79

介入警戒と実際の介入発生は区別する。

### SPX — B級 SELL

参照限月：ESZ26（2026年12月限）

基準価格7261.50。最新の同限月終値を確認できていないため、ATR10表の終値を価格設計の基準にする。

| 項目 | 判断 |
|--------|--------|
| Entry | 7240～7280 |
| Entry中点 | 7260 |
| SL | 7390 |
| TP1 | 7060 |
| TP2 | 6950 |
| SL距離 | 130 |
| ATR10 | 121.58 |
| SL/ATR10 | 1.07倍 |
| RR | 1.54 |
| 主観勝率 | 56% |
| expected\_r | \+0.29R |
| MAE想定 | 0.35R |
| CBS | 69 |
| EMS | 62 |

追加利上げ方針によるバリュエーション圧迫を評価する。ただし長期金利低下が株価を下支えする可能性がある。

invalidation：7390超え。

### NASDAQ — B+級 SELL

参照限月：NQZ26（2026年12月限）

基準価格26713.00。ATR10は746.83ポイント。

本日の方向あり判断では最上位。金融引き締めに加え、主要テクノロジー企業の決算・開示関連の不確実性が残る。

| 項目 | 判断 |
|--------|--------|
| Entry | 26600～26800 |
| Entry中点 | 26700 |
| SL | 27500 |
| TP1 | 25400 |
| TP2 | 24700 |
| SL距離 | 800 |
| ATR10 | 746.83 |
| SL/ATR10 | 1.07倍 |
| RR | 1.63 |
| 主観勝率 | 59% |
| expected\_r | \+0.40R |
| MAE想定 | 0.32R |
| CBS | 74 |
| EMS | 66 |

B+観察条件を満たす。

A級に届かない理由はCBS・expected\_r・MAEの3項目。成行参加やロット制約を理由とした降格ではない。

invalidation：27500超え。

判断日の終値までにEntry帯に到達しない場合は、終値での成行参加規則を適用する前提で評価している。

### DXY — NO\_TRADE

12月9日米国市場報道値：104.66。

利上げにもかかわらずドル指数はほぼ横ばい。金融政策の方向と実際の為替反応が一致していない。

- CBS：54
- EMS：50
- NO\_TRADEスコア：74

ドル高・ドル安の双方に十分な材料があり、方向を固定しない。

### US10Y — B級 SELL

対象は米10年債利回りであり、債券価格ではない。

利上げ後にもかかわらず長期金利が低下していることから、景気減速や将来的な引き締め効果の織り込みが進む可能性を評価する。

| 項目 | 判断 |
|--------|--------|
| Entry | 4.95～4.97 |
| Entry中点 | 4.96 |
| SL | 5.04 |
| TP1 | 4.83 |
| TP2 | 4.75 |
| SL距離 | 0.08 |
| ATR10 | 0.0715 |
| SL/ATR10 | 1.12倍 |
| RR | 1.63 |
| 主観勝率 | 58% |
| expected\_r | \+0.34R |
| MAE想定 | 0.33R |
| CBS | 71 |
| EMS | 63 |

RR・CBS・EMS・勝率の条件を満たすため、US10YもB+観察候補とする。

invalidation：5.04%超え。

### VIX — B級 BUY

基準価格21.83、12月9日参考値21.43。

FOMC通過によるイベントプレミアム剥落は下落要因だが、株式市場の不安定さと追加利上げ懸念が残る。

| 項目 | 判断 |
|--------|--------|
| Entry | 20.5～21.5 |
| Entry中点 | 21 |
| SL | 17 |
| TP1 | 27 |
| TP2 | 31 |
| SL距離 | 4 |
| ATR10 | 3.462 |
| SL/ATR10 | 1.16倍 |
| RR | 1.50 |
| 主観勝率 | 54% |
| expected\_r | \+0.21R |
| MAE想定 | 0.43R |
| CBS | 65 |
| EMS | 59 |

invalidation：17割れ。

VIX指数そのものを対象とした方向性の研究記録であり、VIX先物やETFの価格とは区別する。

## 5\. A級候補

該当なし。

| 条件 | NASDAQ | US10Y | BTC |
|--------|--------|--------|--------|
| CBS ≥75 | 74 | 71 | 72 |
| EMS ≥65 | 66 | 63 | 64 |
| expected\_r ≥0.45 | 0.40 | 0.34 | 0.31 |
| MAE ≤0.25R | 0.32 | 0.33 | 0.37 |
| RR ≥1.2 | 1.63 | 1.63 | 1.27 |
| ATR10下限 | 適合 | 適合 | 適合 |

方向性は認めるが、5営業日以内の価格経路に対する確信がA級水準に達していない。

## 6\. B級監視候補

| 優先順位 | 資産 | 方向 | Entry | SL | TP1 | RR |
|--------|--------|--------|--------|--------|--------|--------|
| 1 | NASDAQ（B+） | SELL | 26600～26800 | 27500 | 25400 | 1.63 |
| 2 | US10Y（B+） | SELL | 4.95～4.97 | 5.04 | 4.83 | 1.63 |
| 3 | BTC | BUY | 49000～50000 | 44000 | 56500 | 1.27 |
| 4 | SPX | SELL | 7240～7280 | 7390 | 7060 | 1.54 |
| 5 | VIX | BUY | 20.5～21.5 | 17 | 27 | 1.50 |
| 6 | ETH | BUY | 1450～1470 | 1320 | 1650 | 1.36 |

各B級のrisk\_pctは0.25%。日次合計リスク上限は0.50%のため、全候補を同時に採用する設計ではない。

NASDAQ・SPX・VIXには共通する株式市場リスクがあり、BTC・ETHにも共通する暗号資産リスクがある。

## 7\. 触らない資産

| 資産 | 見送り理由 |
|--------|--------|
| GOLD | 金利低下と追加利上げ方針の競合 |
| WTI | 需給の方向性不足 |
| USDJPY | 金利差と介入リスクの競合 |
| DXY | 政策方向と実際の価格反応の不一致 |

いずれもデータ取得不能による見送りではない。

## 8\. 後日検証ポイント

今回の最重要研究テーマは、株式市場と暗号資産市場の方向性の分離である。

| 検証対象 | 仮説 | 検証条件 |
|--------|--------|--------|
| NASDAQ | 金融引き締めによる下落継続 | 25400到達または5営業日後のR |
| BTC | ETF資金流入による反発継続 | 56500到達または5営業日後のR |
| ETH | BTC反発の波及 | 1650到達または5営業日後のR |
| SPX | 株式市場全体の調整 | 7060到達または5営業日後のR |
| US10Y | 利上げ後の長期金利低下 | 4.83%到達または5営業日後のR |
| VIX | 不確実性の持続 | 27到達または5営業日後のR |

基本時間決済予定：2026年12月17日（判断日の翌営業日を1日目として計算）。

特に、NASDAQ売りとBTC買いが同時に成立するかを確認したい。両者が成立した場合、単純なリスクオン・リスクオフ分類では説明しきれない資産固有の需給効果を観察できる。

### 本日の品質管理

| 検査項目 | 結果 |
|--------|--------|
| 新規Web検索 | 実施 |
| 日付付きATR10 URL | 取得成功 |
| 10資産の基準価格 | 10/10 |
| 先物限月の特定 | 4/4 |
| 方向あり行のATR10下限 | 6/6適合 |
| B級と台帳の整合 | 6/6 |
| CME建玉・basis | 未確認 |
| 最新同限月先物終値 | 一部未確認 |
| 前日の日足全レンジ | 未確認 |
| 過去invalidation個別検証 | 未達 |

前日の日足全レンジが確認できていないため、ATR10以上のSL幅は確保したものの、前日値幅がATR10を超えていた場合の追加拡張の必要性は未検証である。

スコア・勝率・期待Rは主観推定。過去の較正データから統計的に算出した数値ではない。

## 9\. Obsidian保存用Observation Draft

```markdown
# TSO Observation — 2026-12-10

model: GPT-6.2
mode: NORMAL_DEFENSIVE
regime: EVENT
market_leader: BTC
atr_table: as_of=2026-12-08
atr_table_updated: 2026-12-09T17:30:51Z

## Market thesis

FOMC利上げ後に米国株下落・長期金利低下。
BTCはETF流入を伴って反発。
資産固有の需給がマクロ要因と競合。

## Signals

A: 0
B: 6
NO_TRADE: 4

B_PLUS:
- NASDAQ SELL
- US10Y SELL

B:
- BTC BUY
- ETH BUY
- SPX SELL
- VIX BUY

## Contracts

GOLD: GCG27
WTI: CLF27
SPX: ESZ26
NASDAQ: NQZ26

## Research hypothesis

NASDAQ下落とBTC上昇の同時成立を検証。
利上げ後の長期金利低下の持続性を検証。

## Data quality

reference_prices: 10/10
atr10: 10/10
futures_contracts: 4/4
previous_signal_invalidation: unresolved
cme_positioning: unverified
previous_daily_full_range: unverified

## Review

time_exit: 2026-12-17
daily_risk_limit_pct: 0.50
```

## 10\. TSO\_LOG

### CSV（固定28列・10資産）

```csv
date,signal_id,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,rr,win_prob,expected_r,tq_score,opp_score,no_trade_score,risk_pct,regime,ems,ffs,cds,ias,cbs,mes,invalidation,verification_target,verified_status
2026-12-10,20261210_GOLD_NONE_NO_TRADE,GOLD,NONE,NO_TRADE,NO_TRADE,,,,,,,,,55,46,72,,EVENT,53,55,50,58,58,54,conflicting_macro_drivers,GCG27_5D,partially_verified
2026-12-10,20261210_BTC_BUY_PULLBACK,BTC,BUY,B,PULLBACK,49000,50000,44000,56500,60000,1.27,0.57,0.31,68,73,43,0.25,EVENT,64,76,59,65,72,67,below_44000_event_risk,BTCUSD_SPOT_5D,partially_verified
2026-12-10,20261210_ETH_BUY_PULLBACK,ETH,BUY,B,PULLBACK,1450,1470,1320,1650,1750,1.36,0.53,0.18,60,63,53,0.25,EVENT,57,61,55,60,64,58,below_1320_event_risk,ETHUSD_SPOT_5D,partially_verified
2026-12-10,20261210_WTI_NONE_NO_TRADE,WTI,NONE,NO_TRADE,NO_TRADE,,,,,,,,,50,43,76,,MIXED,49,51,47,53,53,49,unclear_supply_demand,CLF27_5D,partially_verified
2026-12-10,20261210_USDJPY_NONE_NO_TRADE,USDJPY,NONE,NO_TRADE,NO_TRADE,,,,,,,,,58,48,79,,EVENT,55,58,52,65,60,55,intervention_and_rate_conflict,USDJPY_SPOT_5D,partially_verified
2026-12-10,20261210_SPX_SELL_PULLBACK,SPX,SELL,B,PULLBACK,7240,7280,7390,7060,6950,1.54,0.56,0.29,67,69,46,0.25,EVENT,62,63,64,66,69,63,above_7390_event_risk,ESZ26_5D,partially_verified
2026-12-10,20261210_NASDAQ_SELL_PULLBACK,NASDAQ,SELL,B,PULLBACK,26600,26800,27500,25400,24700,1.63,0.59,0.40,74,76,37,0.25,EVENT,66,65,70,72,74,67,above_27500_event_risk,NQZ26_5D,partially_verified
2026-12-10,20261210_DXY_NONE_NO_TRADE,DXY,NONE,NO_TRADE,NO_TRADE,,,,,,,,,51,45,74,,MIXED,50,52,49,54,54,52,policy_price_divergence,DXY_INDEX_5D,partially_verified
2026-12-10,20261210_US10Y_SELL_PULLBACK,US10Y,SELL,B,PULLBACK,4.95,4.97,5.04,4.83,4.75,1.63,0.58,0.34,70,72,42,0.25,EVENT,63,65,67,69,71,65,above_5.04_event_risk,US10Y_YIELD_5D,partially_verified
2026-12-10,20261210_VIX_BUY_PULLBACK,VIX,BUY,B,PULLBACK,20.5,21.5,17,27,31,1.50,0.54,0.21,61,64,51,0.25,EVENT,59,57,63,64,65,61,below_17_event_risk,VIX_INDEX_5D,partially_verified
```

### JSON

```json
{
  "date": "2026-12-10",
  "model": "GPT-6.2",
  "mode": "NORMAL_DEFENSIVE",
  "regime": "EVENT",
  "market_leader": "BTC",
  "atr_table": {
    "as_of": "2026-12-08",
    "updated_at_utc": "2026-12-09T17:30:51Z",
    "status": "retrieved"
  },
  "daily_risk_limit_pct": 0.50,
  "counts": {
    "A": 0,
    "B": 6,
    "B_plus_subset": 2,
    "NO_TRADE": 4,
    "total": 10
  },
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
    ["2026-12-10","20261210_GOLD_NONE_NO_TRADE","GOLD","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,55,46,72,null,"EVENT",53,55,50,58,58,54,"conflicting_macro_drivers","GCG27_5D","partially_verified"],
    ["2026-12-10","20261210_BTC_BUY_PULLBACK","BTC","BUY","B","PULLBACK",49000,50000,44000,56500,60000,1.27,0.57,0.31,68,73,43,0.25,"EVENT",64,76,59,65,72,67,"below_44000_event_risk","BTCUSD_SPOT_5D","partially_verified"],
    ["2026-12-10","20261210_ETH_BUY_PULLBACK","ETH","BUY","B","PULLBACK",1450,1470,1320,1650,1750,1.36,0.53,0.18,60,63,53,0.25,"EVENT",57,61,55,60,64,58,"below_1320_event_risk","ETHUSD_SPOT_5D","partially_verified"],
    ["2026-12-10","20261210_WTI_NONE_NO_TRADE","WTI","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,50,43,76,null,"MIXED",49,51,47,53,53,49,"unclear_supply_demand","CLF27_5D","partially_verified"],
    ["2026-12-10","20261210_USDJPY_NONE_NO_TRADE","USDJPY","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,58,48,79,null,"EVENT",55,58,52,65,60,55,"intervention_and_rate_conflict","USDJPY_SPOT_5D","partially_verified"],
    ["2026-12-10","20261210_SPX_SELL_PULLBACK","SPX","SELL","B","PULLBACK",7240,7280,7390,7060,6950,1.54,0.56,0.29,67,69,46,0.25,"EVENT",62,63,64,66,69,63,"above_7390_event_risk","ESZ26_5D","partially_verified"],
    ["2026-12-10","20261210_NASDAQ_SELL_PULLBACK","NASDAQ","SELL","B","PULLBACK",26600,26800,27500,25400,24700,1.63,0.59,0.40,74,76,37,0.25,"EVENT",66,65,70,72,74,67,"above_27500_event_risk","NQZ26_5D","partially_verified"],
    ["2026-12-10","20261210_DXY_NONE_NO_TRADE","DXY","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,51,45,74,null,"MIXED",50,52,49,54,54,52,"policy_price_divergence","DXY_INDEX_5D","partially_verified"],
    ["2026-12-10","20261210_US10Y_SELL_PULLBACK","US10Y","SELL","B","PULLBACK",4.95,4.97,5.04,4.83,4.75,1.63,0.58,0.34,70,72,42,0.25,"EVENT",63,65,67,69,71,65,"above_5.04_event_risk","US10Y_YIELD_5D","partially_verified"],
    ["2026-12-10","20261210_VIX_BUY_PULLBACK","VIX","BUY","B","PULLBACK",20.5,21.5,17,27,31,1.50,0.54,0.21,61,64,51,0.25,"EVENT",59,57,63,64,65,61,"below_17_event_risk","VIX_INDEX_5D","partially_verified"]
  ],
  "b_plus_assets": [
    "NASDAQ",
    "US10Y"
  ],
  "quality": {
    "reference_prices_available": 10,
    "atr10_available": 10,
    "futures_contracts_identified": 4,
    "atr_floor_compliant_signals": 6,
    "data_unavailable": false,
    "previous_signal_invalidation_complete": false,
    "previous_daily_full_range_verified": false,
    "cme_positioning_verified": false,
    "external_save_confirmed": false
  }
}
```

---

**本日の実行結果：10資産分のTSO\_LOG出力完了。**

昨日追加されたchangelog(25)の取得手順に従い、新規Web検索と日付付きATR10参照表へのアクセスを実施した。価格取得不能による分析停止は発生していない。

残存する問題は、過去シグナルの個別invalidation検証と、最新の日足全レンジの確認である。GitHub・Obsidianへの外部保存は確認していないが、日次研究データは本回答に残した。
