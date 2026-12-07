<!-- source: ChatGPT会話「TSO Daily Signal Log v2」定時実行 2026-12-04 07:00 JST -->
<!-- transport: ChatGPT read_thread original markdown; thread 6ac17b59-89a4-83ee-9275-1718e089940d; message 092cd7bf-abd1-4835-8a0f-6ae812c980c4; complete -->
<!-- archived_at: 2026-12-03T22:58:32Z / chars: 13550 / 値は無修正 -->

# Tactical Swing OS｜2026年12月4日（金）

実行モデル：GPT-6.2
運用モード：通常寄り防御
評価期間：今後5営業日
本日の市場の主役：BTC

`atr_table: as_of=2026-12-01`

## 1\. 本日の結論

**本日は暗号資産市場の急落と、米国株式市場の底堅さの乖離を重視する。**

BTCは12月3日の取引中に大幅下落。CoinGeckoを参照した市況報告では、BTCが13.45%安、ETHが10.14%安となった。一方、米国株式市場は下落から持ち直している。

全面的なリスクオフというより、暗号資産固有のリスクが強く意識される相場と判断する。

| 資産 | 方向 | 判定 | 主観勝率 | 期待値 |
|--------|--------|--------|--------|--------|
| GOLD | ― | NO\_TRADE | ― | ― |
| BTC | SELL | B | 58% | \+0.32R |
| ETH | SELL | B+ | 61% | \+0.42R |
| WTI | ― | NO\_TRADE | ― | ― |
| USDJPY | BUY | B | 55% | \+0.23R |
| SPX | ― | NO\_TRADE | ― | ― |
| NASDAQ | ― | NO\_TRADE | ― | ― |
| DXY | BUY | B | 54% | \+0.19R |
| US10Y | BUY | B | 56% | \+0.26R |
| VIX | ― | NO\_TRADE | ― | ― |

- A級：0件
- B級：5件（うちB+：1件）
- NO\_TRADE：5件
- 最大日次リスク：0.50%
- 優先順位：ETH → BTC → US10Y → USDJPY → DXY

ETHとBTCは同一のリスク要因を共有する。USDJPY・DXY・US10Yについても相関を考慮し、独立した5つの機会とは扱わない。

なお、私は金融アドバイザーではない。本レポートはTSOの研究・検証用の主観的判断である。

## 2\. 前回判断の簡易検証

前回までの判断台帳の取得を試みたが、参照先から取得できなかった。

そのため、過去のsignal\_idとinvalidation水準を特定できていない。架空のsignal\_idを生成して検証済みとはしない。

`invalidation_check:`

**今回の未達事項：** 上記は対象なしという意味ではない。過去判断の個別検証が未完了であり、台帳との照合が必要である。

市場価格については新規取得に成功しているため、本日分の分析と10資産の記帳は継続する。

## 3\. 市場全体の前提

### 市場データとATR10

指定されたATR10参照表の取得に成功した。全10資産についてATR10を確認済み。

| 資産 | ATR表基準終値 | ATR10 | ATR比率 |
|--------|--------|--------|--------|
| GOLD | 3627.7 | 132.48 | 3.65% |
| BTC | 59621.6 | 2657.5 | 4.46% |
| ETH | 1661.65 | 80.74 | 4.86% |
| WTI | 86.41 | 3.453 | 4.00% |
| USDJPY | 159.611 | 0.7282 | 0.46% |
| SPX | 7415.25 | 196.05 | 2.64% |
| NASDAQ | 27563.2 | 1085.0 | 3.94% |
| DXY | 104.72 | 0.569 | 0.54% |
| US10Y | 5.054 | 0.0851 | 1.68% |
| VIX | 19.26 | 6.956 | 36.12% |

出典：urlTSO ATR10 Reference CSVhttps://raw.githubusercontent.com/Tadaim2tk/tactical-swing-os/main/data/atr10_reference.csv

### 最新取得価格

| 資産 | 取得価格 | データ時点・補足 |
|--------|--------|--------|
| GOLD | 3627.7 | 12/1 ATR表・限月要照合 |
| BTC | 51828 | 12/3 21:30 JST |
| ETH | 1508.99 | 12/3 21:30 JST |
| WTI | 85.78 | 12/3 市況報告 |
| USDJPY | 160.588 | 12/3 早朝の観測値 |
| SPX | 7362.00 | 12/3 ES先物 |
| NASDAQ | 27220.50 | 12/3 NQ先物 |
| DXY | 104.9 | 12/3 市況報告 |
| US10Y | 5.08% | 12/3 市況報告 |
| VIX | 19.9 | 12/3 市況報告 |

価格は同一時刻のスナップショットではない。特に暗号資産の急変後の価格、株価指数先物の米国市場終了時点の価格は再確認を要する。

参照資料：

- urlMarketAlleys：12月3日米国市場プレマーケットhttps://www.marketalleys.com/post/marketalleys-premarket-brief-2026-12-03
- urlみずほ銀行：12月3日 Customer Desk Reporthttps://www.mizuhobank.co.jp/market/pdf/daily/Newreport20261203.pdf
- urlProfitabul：12月3日 ES・NQ先物価格https://www.profitabul.com/levels
- urlLast Guard Finance：12月3日市場概況https://finance.lastguardbot.com/brief
- urlAP通信：12月3日米国株式市場https://apnews.com/article/0db2db40f8cd6c091c4a099bd5dea407

### マクロ環境

| 評価項目 | 判断 |
|--------|--------|
| 市場レジーム | MIXED |
| 米国金利 | 高止まり・上昇方向 |
| ドル | やや強い |
| 株式 | 暗号資産に対して相対的に強い |
| 暗号資産 | 強い売り圧力 |
| コモディティ | 方向不一致 |
| イベントリスク | 高め |
| 週末持ち越しリスク | 高め |

米10年債利回りは11月30日の4.93%付近から5.08%付近まで上昇している。金融環境の引き締まりは暗号資産や高バリュエーション株にとって逆風となる。

ただし、12月3日の米国株式現物市場は安値から回復しており、株式の売り判断まで一律に拡大する根拠は弱い。

次回FOMCは12月9日と報じられている。今回の5営業日評価期間に含まれるため、金利関連ポジションはイベントによる方向反転を想定する。

## 4\. 10資産別判断

### GOLD｜NO\_TRADE

基準限月：COMEX 2026年12月限（GCZ26）。

金先物には上昇を示す報道があるが、取得できた主要な市況報告には2027年2月限が含まれている。12月限と混同しないため、当日の方向判断には採用しない。

- ATR10：132.48
- CBS：58
- EMS：49
- NO\_TRADEスコア：77

金利上昇と安全資産需要が競合していることもあり、同一限月の価格構造を確認するまで方向を設定しない。

### BTC｜B級 SELL

暗号資産固有の売り圧力が強い。12月1日のATR表基準価格59621.6から51828まで約13.1%下落している。

通常のATR10を大幅に超える変動であり、SLはATR10より広く設定する。

| 項目 | 判断 |
|--------|--------|
| Entry下限 | 54000 |
| Entry上限 | 55000 |
| Entry中点 | 54500 |
| SL | 62500 |
| TP1 | 44000 |
| TP2 | 40000 |
| SL距離 | 8000 |
| RR | 1.3125 |
| 主観勝率 | 0.58 |
| expected\_r | \+0.32 |
| MAE想定 | 0.42R |
| CBS / EMS / MES | 73 / 64 / 46 |
| リスク | 0.25% |

SL距離はATR10の約3.01倍。急落後の反発リスクを織り込む。

ETFフロー・CME建玉・basisの最新値は未確認。MES46であるため、NO\_TRADE優先規則を考慮し、A級にはしない。ただし方向性が明確なためB級観察行は残す。

Entry未到達による不参加確率はexpected\_rから控除していない。

### ETH｜B+級 SELL

BTCと同様の売り圧力がある。価格が1500付近まで下落しており、反発局面での戻り売りを想定する。

| 項目 | 判断 |
|--------|--------|
| Entry下限 | 1560 |
| Entry上限 | 1600 |
| Entry中点 | 1580 |
| SL | 1760 |
| TP1 | 1310 |
| TP2 | 1200 |
| SL距離 | 180 |
| RR | 1.50 |
| 主観勝率 | 0.61 |
| expected\_r | \+0.42 |
| MAE想定 | 0.35R |
| CBS / EMS / MES | 76 / 67 / 57 |
| リスク | 0.25% |

SL距離はATR10の約2.23倍。

A級条件のうちCBS・EMS・RRは満たすが、expected\_rとMAE条件が未達。

本日の最上位観察候補とする。ただし、ETHがBTCより強く売られているという判断ではない。設定した価格帯と損益比率を含めた総合評価である。

### WTI｜NO\_TRADE

12月初旬に急上昇した後、85ドル台まで反落している。

- ATR10：3.453
- CBS：52
- EMS：48
- NO\_TRADEスコア：78

供給関連材料の詳細と最新在庫情報を確認できておらず、上昇継続と反落継続の両方が成立する価格構造。方向を設定しない。

### USDJPY｜B級 BUY

米国金利の上昇がドル円を支える一方、日本国債利回りも上昇している。

160円台の高値圏であることから、日銀関連報道や介入警戒が上値を制約する可能性がある。

| 項目 | 判断 |
|--------|--------|
| Entry下限 | 160.30 |
| Entry上限 | 160.60 |
| Entry中点 | 160.45 |
| SL | 159.20 |
| TP1 | 162.20 |
| TP2 | 163.00 |
| SL距離 | 1.25 |
| RR | 1.40 |
| 主観勝率 | 0.55 |
| expected\_r | \+0.23 |
| MAE想定 | 0.34R |
| CBS / EMS / MES | 69 / 62 / 63 |
| リスク | 0.25% |

SL距離はATR10の約1.72倍。12月2日に確認された日中値幅1.04円も上回る。

Entry未到達による不参加確率はexpected\_rから控除していない。

### SPX｜NO\_TRADE

参照系列：ES先物。

12月2日のES終値7414に対し、12月3日の時間外安値は7353。その後、現物株式市場は下落から回復している。

- ATR10：196.05
- CBS：55
- EMS：53
- NO\_TRADEスコア：71

売りの継続性と買いの回復力が競合。現物指数の回復だけでESの買いを設定することも避ける。

### NASDAQ｜NO\_TRADE

参照系列：NQ先物。

12月2日の終値27415.75。12月3日の時間外では27177～27610.75の範囲を確認した。

- ATR10：1085
- CBS：59
- EMS：54
- NO\_TRADEスコア：68

金利上昇と半導体関連の不確実性は逆風だが、米国株式市場の回復力も無視できない。

方向判断を見送る理由は価格構造の競合であり、成行参加や追随への警戒ではない。

### DXY｜B級 BUY

米国金利の高止まりを背景にドル買いを想定する。ただし、ドル指数自体の上昇はまだ限定的。

| 項目 | 判断 |
|--------|--------|
| Entry下限 | 104.65 |
| Entry上限 | 104.85 |
| Entry中点 | 104.75 |
| SL | 104.05 |
| TP1 | 105.70 |
| TP2 | 106.20 |
| SL距離 | 0.70 |
| RR | 1.3571 |
| 主観勝率 | 0.54 |
| expected\_r | \+0.19 |
| MAE想定 | 0.36R |
| CBS / EMS / MES | 66 / 59 / 62 |
| リスク | 0.25% |

SL距離はATR10の約1.23倍。

### US10Y｜B級 BUY

米10年債利回りの上昇継続を観察する。

BUYは債券価格の上昇ではなく、利回りの上昇を意味する。

| 項目 | 判断 |
|--------|--------|
| Entry下限 | 5.04 |
| Entry上限 | 5.08 |
| Entry中点 | 5.06 |
| SL | 4.95 |
| TP1 | 5.22 |
| TP2 | 5.30 |
| SL距離 | 0.11 |
| RR | 1.4545 |
| 主観勝率 | 0.56 |
| expected\_r | \+0.26 |
| MAE想定 | 0.33R |
| CBS / EMS / MES | 71 / 63 / 68 |
| リスク | 0.25% |

SL距離はATR10の約1.29倍。

12月9日のFOMCが5営業日の観察期間に含まれる。政策金利の織り込み変化による反転に注意する。

### VIX｜NO\_TRADE

12月2日の18.38に対し、12月3日の市況報告では19.9まで上昇している。

- ATR10：6.956
- CBS：51
- EMS：45
- NO\_TRADEスコア：80

暗号資産の急落に対し、株式市場全体のボラティリティ上昇は限定的。VIX自体の方向を設定するより、他資産のレジーム判定に利用する。

## 5\. A級候補

該当なし。

ETHが最もA級に近いが、急変後の逆行幅を0.25R以内と想定する根拠が不足している。expected\_rも0.42Rで基準の0.45Rに届かない。

ATR10を取得できなかったことや、ロット制約を理由とした降格は行っていない。

## 6\. B級監視候補

| 優先 | 資産 | 方向 | Entry | SL | TP1 | RR |
|--------|--------|--------|--------|--------|--------|--------|
| 1 | ETH（B+） | SELL | 1560–1600 | 1760 | 1310 | 1.50 |
| 2 | BTC | SELL | 54000–55000 | 62500 | 44000 | 1.31 |
| 3 | US10Y | BUY | 5.04–5.08 | 4.95 | 5.22 | 1.45 |
| 4 | USDJPY | BUY | 160.30–160.60 | 159.20 | 162.20 | 1.40 |
| 5 | DXY | BUY | 104.65–104.85 | 104.05 | 105.70 | 1.36 |

ETHはB+条件をすべて満たす。勝率の上方補正は今回適用していない。

5件すべてをTSO\_LOGにB級として記帳する。

## 7\. 触らない資産

| 資産 | 見送り理由 |
|--------|--------|
| GOLD | 基準限月の最新価格未確認・金利と安全資産需要の競合 |
| WTI | 急上昇後の反落・供給材料の不確実性 |
| SPX | 下落後の回復による方向競合 |
| NASDAQ | 金利上昇と株式市場の回復力の競合 |
| VIX | 株式市場全体へのリスク波及が不明確 |

## 8\. 後日検証ポイント

今回の重点研究テーマは、暗号資産固有の急落が株式市場へ波及するかどうかである。

| 検証項目 | 判定条件 |
|--------|--------|
| ETH売り継続 | 5営業日以内に1310到達 |
| BTC売り継続 | 5営業日以内に44000到達 |
| 暗号資産の急反発 | BTC62500またはETH1760突破 |
| 金利上昇継続 | US10Yが5.22%到達 |
| ドル高継続 | DXYが105.70到達 |
| 円安継続 | USDJPYが162.20到達 |
| 株式への波及 | ES・NQの5営業日リターンがともに負 |
| SL幅の妥当性 | MAE・MFE・時間決済Rを比較 |

特にBTC・ETHについては、ATR10を超える急変時にSLを拡張した判断が、単純な1ATR10設定より有効だったかを検証したい。

BTCの当日観測値間の下落幅はATR10を大幅に超えている。今回のSL拡張はその変動を考慮したモデル判断であり、前日の日足高値・安値を完全取得して計算したものではない。

## 9\. Obsidian保存用 Observation Draft

```yaml
date: 2026-12-04
model: GPT-6.2
system: Tactical Swing OS
mode: normal_defensive
regime: MIXED
market_leader: BTC
atr_table_as_of: 2026-12-01
atr_table_status: available
asset_count: 10
rank_a_count: 0
rank_b_count: 5
rank_b_plus_count: 1
no_trade_count: 5
max_daily_risk_pct: 0.50
primary_candidate: ETH
primary_direction: SELL
holding_period_business_days: 5
historical_validation: incomplete
data_status: partially_verified
```

### Observation

暗号資産市場の急落と米国株式市場の回復が併存。全面的なリスクオフではなく、暗号資産固有の売り圧力を主テーマとした。

ETH・BTCの戻り売り、US10Y・USDJPY・DXYの上昇をB級として記帳。ETHのみB+。

ATR10参照表を取得し、方向あり5資産すべてのSL距離がATR10以上となるよう設定した。

### Data limitations

暗号資産の最新終値、各資産の前日完全OHLC、ETFフロー、CME建玉、basis、GOLD12月限最新価格、過去判断台帳が未確認。

スコア・確率・期待値・MAEは主観推定。外部台帳への書き込みは実施していない。

## 10\. TSO\_LOG

### CSV

```csv
date,signal_id,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,rr,win_prob,expected_r,tq_score,opp_score,no_trade_score,risk_pct,regime,ems,ffs,cds,ias,cbs,mes,invalidation,verification_target,verified_status
2026-12-04,20261204_GOLD_NONE_NO_TRADE,GOLD,NONE,NO_TRADE,NO_TRADE,,,,,,,,,51,44,77,,MIXED,49,56,53,45,58,54,GCZ26_price_unconfirmed,GCZ26,partially_verified
2026-12-04,20261204_BTC_SELL_PULLBACK,BTC,SELL,B,PULLBACK,54000,55000,62500,44000,40000,1.3125,0.58,0.32,68,73,61,0.25,MIXED,64,45,72,66,73,46,high_above_62500,BTCUSD_spot,partially_verified
2026-12-04,20261204_ETH_SELL_PULLBACK,ETH,SELL,B,PULLBACK,1560,1600,1760,1310,1200,1.5,0.61,0.42,73,78,48,0.25,MIXED,67,53,76,70,76,57,high_above_1760,ETHUSD_spot,partially_verified
2026-12-04,20261204_WTI_NONE_NO_TRADE,WTI,NONE,NO_TRADE,NO_TRADE,,,,,,,,,48,42,78,,MIXED,48,50,46,53,52,49,supply_direction_unclear,CLF27,partially_verified
2026-12-04,20261204_USDJPY_BUY_PULLBACK,USDJPY,BUY,B,PULLBACK,160.30,160.60,159.20,162.20,163.00,1.4,0.55,0.23,64,66,54,0.25,MIXED,62,63,65,59,69,63,low_below_159.20_BOJ_risk,USDJPY_spot,partially_verified
2026-12-04,20261204_SPX_NONE_NO_TRADE,SPX,NONE,NO_TRADE,NO_TRADE,,,,,,,,,54,48,71,,MIXED,53,55,52,54,55,53,recovery_conflicts_with_selloff,ESZ26,partially_verified
2026-12-04,20261204_NASDAQ_NONE_NO_TRADE,NASDAQ,NONE,NO_TRADE,NO_TRADE,,,,,,,,,57,51,68,,MIXED,54,53,56,58,59,52,direction_conflict,NQZ26,partially_verified
2026-12-04,20261204_DXY_BUY_PULLBACK,DXY,BUY,B,PULLBACK,104.65,104.85,104.05,105.70,106.20,1.3571,0.54,0.19,61,63,57,0.25,MIXED,59,61,64,57,66,62,low_below_104.05_FOMC_risk,DXY_index,partially_verified
2026-12-04,20261204_US10Y_BUY_PULLBACK,US10Y,BUY,B,PULLBACK,5.04,5.08,4.95,5.22,5.30,1.4545,0.56,0.26,67,69,52,0.25,MIXED,63,68,67,62,71,68,low_below_4.95_FOMC_risk,US10Y_yield,partially_verified
2026-12-04,20261204_VIX_NONE_NO_TRADE,VIX,NONE,NO_TRADE,NO_TRADE,,,,,,,,,43,37,80,,MIXED,45,48,47,46,51,48,equity_contagion_unconfirmed,VIX_index,partially_verified
```

### JSON

CSVと同じ28列の順序を使用する。空欄はnullで表現する。

```json
{
  "columns": [
    "date", "signal_id", "asset", "side", "rank", "type",
    "entry_low", "entry_high", "sl", "tp1", "tp2", "rr",
    "win_prob", "expected_r", "tq_score", "opp_score",
    "no_trade_score", "risk_pct", "regime", "ems", "ffs",
    "cds", "ias", "cbs", "mes", "invalidation",
    "verification_target", "verified_status"
  ],
  "rows": [
    ["2026-12-04","20261204_GOLD_NONE_NO_TRADE","GOLD","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,51,44,77,null,"MIXED",49,56,53,45,58,54,"GCZ26_price_unconfirmed","GCZ26","partially_verified"],
    ["2026-12-04","20261204_BTC_SELL_PULLBACK","BTC","SELL","B","PULLBACK",54000,55000,62500,44000,40000,1.3125,0.58,0.32,68,73,61,0.25,"MIXED",64,45,72,66,73,46,"high_above_62500","BTCUSD_spot","partially_verified"],
    ["2026-12-04","20261204_ETH_SELL_PULLBACK","ETH","SELL","B","PULLBACK",1560,1600,1760,1310,1200,1.5,0.61,0.42,73,78,48,0.25,"MIXED",67,53,76,70,76,57,"high_above_1760","ETHUSD_spot","partially_verified"],
    ["2026-12-04","20261204_WTI_NONE_NO_TRADE","WTI","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,48,42,78,null,"MIXED",48,50,46,53,52,49,"supply_direction_unclear","CLF27","partially_verified"],
    ["2026-12-04","20261204_USDJPY_BUY_PULLBACK","USDJPY","BUY","B","PULLBACK",160.30,160.60,159.20,162.20,163.00,1.4,0.55,0.23,64,66,54,0.25,"MIXED",62,63,65,59,69,63,"low_below_159.20_BOJ_risk","USDJPY_spot","partially_verified"],
    ["2026-12-04","20261204_SPX_NONE_NO_TRADE","SPX","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,54,48,71,null,"MIXED",53,55,52,54,55,53,"recovery_conflicts_with_selloff","ESZ26","partially_verified"],
    ["2026-12-04","20261204_NASDAQ_NONE_NO_TRADE","NASDAQ","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,57,51,68,null,"MIXED",54,53,56,58,59,52,"direction_conflict","NQZ26","partially_verified"],
    ["2026-12-04","20261204_DXY_BUY_PULLBACK","DXY","BUY","B","PULLBACK",104.65,104.85,104.05,105.70,106.20,1.3571,0.54,0.19,61,63,57,0.25,"MIXED",59,61,64,57,66,62,"low_below_104.05_FOMC_risk","DXY_index","partially_verified"],
    ["2026-12-04","20261204_US10Y_BUY_PULLBACK","US10Y","BUY","B","PULLBACK",5.04,5.08,4.95,5.22,5.30,1.4545,0.56,0.26,67,69,52,0.25,"MIXED",63,68,67,62,71,68,"low_below_4.95_FOMC_risk","US10Y_yield","partially_verified"],
    ["2026-12-04","20261204_VIX_NONE_NO_TRADE","VIX","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,43,37,80,null,"MIXED",45,48,47,46,51,48,"equity_contagion_unconfirmed","VIX_index","partially_verified"]
  ]
}
```

### 出力監査

| 監査項目 | 結果 |
|--------|--------|
| 固定10資産 | PASS |
| 固定28列 | PASS（構造上の確認） |
| CSV・JSON内容一致 | PASS（目視確認） |
| B級候補の記帳 | 5/5 |
| NO\_TRADE空欄規則 | PASS |
| ATR10参照表取得 | PASS |
| SL距離1ATR10以上 | 5/5 |
| RR再計算 | 5/5 |
| regime許可語 | PASS |
| 過去invalidation個別検証 | 未完了 |
| 最新価格の完全確認 | 部分取得 |
| 外部台帳への保存 | 未実施 |

**本日分のTSO\_LOG：10/10資産出力完了。**

過去判断の個別検証には未達が残る。日次ログの出力は継続し、運用ルールおよび定期実行の停止・変更は行わない。
