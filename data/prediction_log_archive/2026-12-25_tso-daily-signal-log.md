<!-- source: ChatGPT会話「TSO Daily Signal Log v2」定時実行 2026-12-25 07:00 JST -->
<!-- transport: ChatGPT read_thread raw Markdown -> tools/archive_gpt_prose.py -->
<!-- archived_at: 2026-12-24T23:05:36Z / chars: 17568 / 値は無修正 -->

# Tactical Swing OS｜2026年12月25日（金）

実行モデル：GPT-6.2 Sol
判断時点：07:00 JST
運用モード：通常寄り防御
市場レジーム：RISK\_ON
本日の市場の主役：BTC

atr\_table: as\_of=2026-12-22
atr\_table\_updated: 2026-12-24T12:45:54Z

## 1\. 本日の結論

**米中貿易休戦の6か月延長を受け、市場はリスクオン方向に傾いている。昨日までの米国株の戻り売り戦略は再評価が必要である。**

米国株は続伸し、BTCも49000ドル台まで回復。一方、原油は供給リスクプレミアムの剥落が続き、米長期金利は5%台を維持している。

本日はクリスマス休場のため、暗号資産市場とその他の市場の流動性に大きな差が生じる。

| 優先 | 資産 | 方向 | 判定 | 主観勝率 | 期待R |
|--------|--------|--------|--------|--------|--------|
| 1 | SPX | BUY | B+参考 | 60% | \+0.40 |
| 2 | WTI | SELL | B+参考 | 59% | \+0.38 |
| 3 | US10Y | BUY | B+参考 | 58% | \+0.33 |
| 4 | ETH | BUY | B+参考 | 57% | \+0.32 |
| 5 | NASDAQ | BUY | B | 55% | \+0.27 |
| 6 | USDJPY | BUY | B | 55% | \+0.25 |
| 7 | GOLD | SELL | B | 53% | \+0.19 |
| 8 | BTC | NONE | NO\_TRADE | — | — |
| 9 | DXY | NONE | NO\_TRADE | — | — |
| 10 | VIX | NONE | NO\_TRADE | — | — |

A級：0件
B級：7件
B+参考候補：4件（B級の内数）
NO\_TRADE：3件

**昨日からの重要な変更は、NASDAQとUSDJPYの方向転換、SPXの買い判断への移行である。**

休場を理由に方向性のある判断の記帳を停止しない。ただし、休場銘柄の発注可能時間は取引業者の営業日程に従う。

私は金融アドバイザーではありません。以下の数値はTSOによる研究・検証用の主観的予測である。

## 2\. 前回判断の簡易検証

昨日までの会話内記録から、資産ごとの最新方向あり判断を抽出した。

| 資産 | 最新判断日 | 方向 | 無効化水準 | 判定 |
|--------|--------|--------|--------|--------|
| GOLD | 12/24 | SELL | 3760超 | not\_fired |
| ETH | 12/24 | BUY | 1370割れ | unknown |
| WTI | 12/24 | SELL | 87.50超 | unknown |
| USDJPY | 12/24 | SELL | 162.80超 | unknown |
| SPX | 12/23 | SELL | 7620超 | unknown |
| NASDAQ | 12/24 | SELL | 29100超 | unknown |
| DXY | 12/24 | BUY | 105.25割れ | unknown |
| US10Y | 12/24 | BUY | 4.92割れ | unknown |
| VIX | 12/23 | BUY | 12.80割れ | unknown |

invalidation\_check: 20261224\_GOLD\_SELL\_RALLY=not\_fired, 20261224\_ETH\_BUY\_PULLBACK=unknown, 20261224\_WTI\_SELL\_RALLY=unknown, 20261224\_USDJPY\_SELL\_REVERSAL=unknown, 20261223\_SPX\_SELL\_RALLY=unknown, 20261224\_NASDAQ\_SELL\_RALLY=unknown, 20261224\_DXY\_BUY\_PULLBACK=unknown, 20261224\_US10Y\_BUY\_PULLBACK=unknown, 20261223\_VIX\_BUY\_PULLBACK=unknown

GOLDについては、指定限月GCG27の12月24日高値3677.50を確認した。無効化水準3760には到達していない。

その他の資産については価格の一部を取得できたものの、判断日以降の全期間の高安値を確認できていないため、無効化判定は保留する。

GitHubの全シグナル台帳との照合は未完了。BTCを含め、会話内に存在しない最新判断がある可能性は残る。

## 3\. 市場全体の前提

### 12月24日米国市場

| 指標 | 終値・参考値 | 変化 |
|--------|--------|--------|
| NYダウ | 50539.15 | \+0.86% |
| S&amp;P500現物 | 7430.92 | \+0.71% |
| NASDAQ総合 | 25187.15 | \+0.63% |
| 米10年債利回り | 5.031% | 7営業日連続上昇 |
| BTC | 49000超 | 約+5.2% |
| GOLD | 上昇 | 約+0.8% |

出典：urlReuters・12月24日米国市場https://www.reuters.com/world/china/us-stock-futures-edge-higher-us-china-trade-truce-lifts-sentiment-2026-12-24/、urlWSJ・世界市場https://www.wsj.com/finance/stocks/u-s-stocks-climb-as-santa-rally-window-opens-1151efde、urlWSJ・米国債利回りhttps://www.wsj.com/finance/jgbs-edge-lower-tracking-declines-in-u-s-treasurys-11192d65

### 本日の主要テーマ

| テーマ | 強度（主観） | 影響 |
|--------|--------|--------|
| 米中貿易休戦延長 | 84 | 株式・暗号資産にプラス |
| 米国のインフレ長期化 | 80 | 金利・ドルの上昇圧力 |
| 原油供給リスク後退 | 75 | WTIにマイナス |
| 年末株式買い需要 | 72 | SPXにプラス |
| BTC大型オプション満期 | 81 | 暗号資産の変動拡大 |
| クリスマス低流動性 | 90 | ギャップ・急変リスク |

米国株については、高金利にもかかわらず買いが継続している。金利だけを根拠に株価下落を予測することの妥当性が低下している。

また、12月25日17時JSTには約92.6億ドル規模と報じられるBTCオプション満期が控える。暗号資産の価格形成では重要なイベントとなる。

出典：urlCapital Street FX・12月24日市場分析https://www.capitalstreetfx.com/market-analysis/daily-markets-report-24-dec-2026/、urlCharles Schwab・市場概況https://www.schwab.com/learn/story/stock-market-update-open

### ATR10参照表

本日更新された原本をGitHubから取得した。

| 資産 | 表の終値 | ATR10 | ATR比率 | 限月 |
|--------|--------|--------|--------|--------|
| GOLD | 3618.60 | 93.30 | 2.58% | GCG27 |
| BTC | 46998.80 | 2515.90 | 5.35% | 現物 |
| ETH | 1524.11 | 99.163 | 6.51% | 現物 |
| WTI | 81.29 | 3.039 | 3.74% | CLG27 |
| USDJPY | 161.609 | 0.7294 | 0.45% | 現物 |
| SPX | 7441.50 | 157.68 | 2.12% | ESH27 |
| NASDAQ | 28142.50 | 805.71 | 2.86% | NQH27 |
| DXY | 106.37 | 0.646 | 0.61% | 指数 |
| US10Y | 5.011 | 0.061 | 1.22% | 利回り |
| VIX | 15.68 | 3.205 | 20.44% | 指数 |

urlATR10参照表原本https://github.com/Tadaim2tk/tactical-swing-os/blob/main/data/atr10_reference.csv

US10Yのみ12月22日足まで、それ以外は12月23日足までの計算値。

### 本日の価格設計基準

| 資産 | 基準価格 | データ時点・種類 |
|--------|--------|--------|
| GOLD | 3651.50 | 12/24 GCG27終値 |
| BTC | 49000超 | 12/24報道値 |
| ETH | 1542.23 | 12/24 07:16 UTC |
| WTI | 80.93 | 12/24 CLG27清算値 |
| USDJPY | 161.93 | 12/24 NY時間参考値 |
| SPX | 7458.50 | 12/24 ESH27 06:25 ET |
| NASDAQ | 28226.75 | 12/24 NQH27 06:25 ET |
| DXY | 106.16 | 12/24米国市場開始前 |
| US10Y | 5.031 | 12/24報道値 |
| VIX | 15.43 | 12/24米国市場開始前 |

参照先：urlGOLD指定限月https://jp.investing.com/commodities/gold-historical-data?cid=1239550、urlWTI指定限月清算値https://www.aa-trading.com/reports/r_penerg.htm、urlES・NQ指定限月https://ponotrading.com/blog/rth-market-prep-december-24-2026-nqh27-reclaimed-wednesdays-cash-high-overnight-and-held-over-it、url為替・暗号資産https://forexr.com/analysis/newyork-session-forex-brief-2026-12-24、url市場開始前データhttps://www.theclosingprint.net/2026/12/pre-market-summary-2026-12-24/

全10資産について価格基準を確保した。ただし一部は前日途中の参考値であり、全資産の最新終値が揃っているわけではない。

## 4\. 10資産別判断

### 売買水準一覧

| 資産 | 方向 | Entry帯 | SL | TP1 | TP2 | RR |
|--------|--------|--------|--------|--------|--------|--------|
| GOLD | SELL | 3660–3680 | 3780 | 3490 | 3400 | 1.64 |
| BTC | NONE | — | — | — | — | — |
| ETH | BUY | 1520–1550 | 1410 | 1735 | 1840 | 1.60 |
| WTI | SELL | 81.5–82.5 | 86.5 | 75.0 | 72.0 | 1.56 |
| USDJPY | BUY | 161.50–161.75 | 160.65 | 163.15 | 164.00 | 1.56 |
| SPX | BUY | 7420–7460 | 7250 | 7740 | 7900 | 1.58 |
| NASDAQ | BUY | 27900–28200 | 27050 | 29650 | 30500 | 1.60 |
| DXY | NONE | — | — | — | — | — |
| US10Y | BUY | 5.01–5.03 | 4.94 | 5.15 | 5.23 | 1.63 |
| VIX | NONE | — | — | — | — | — |

### GOLD — B SELL\_RALLY

| 評価項目 | 数値 |
|--------|--------|
| CBS | 65 |
| EMS | 60 |
| MES | 65 |
| 想定MAE | 0.43R |
| 主観勝率 | 53% |
| 期待R | \+0.19 |

高金利とリスクオン環境は金の売り材料だが、金価格は2営業日連続で上昇している。

GCG27の12月24日高値3677.50付近を戻り売りの観察帯とする。昨日のB+参考から通常Bへ格下げする。

### BTC — NO\_TRADE

| 評価項目 | 数値 |
|--------|--------|
| CBS | 65 |
| EMS | 53 |
| MES | 48 |

49000ドル台への回復は明確な強気材料である。昨日までの弱い反発という評価を上方修正する。

ただし大型オプション満期を控え、最新ETFフロー・CME建玉・basisの裏付けを取得できていない。BTC固有のMES条件に従い、見送りとする。

### ETH — B+参考 BUY\_PULLBACK

| 評価項目 | 数値 |
|--------|--------|
| CBS | 73 |
| EMS | 64 |
| MES | 65 |
| 想定MAE | 0.38R |
| 主観勝率 | 57% |
| 期待R | \+0.32 |

昨日の買い仮説を維持し、確信度を引き上げる。

BTCの反発と株式市場のリスクオンが支援材料。ATR10は約99ドルと大きいため、SLを1410に置き、通常の変動に耐えられる設計とする。

BTCオプション満期に伴う連動下落には注意する。

### WTI — B+参考 SELL\_RALLY

| 評価項目 | 数値 |
|--------|--------|
| CBS | 78 |
| EMS | 70 |
| MES | 73 |
| 想定MAE | 0.32R |
| 主観勝率 | 59% |
| 期待R | \+0.38 |

昨日の売り仮説を維持する。

CLG27は12月22日の84.34から80.93まで下落した。イランを巡る差し迫った軍事行動への懸念後退が背景にある。

下落への追随ではなく、81.50～82.50への反発を観察する。地政学的リスクの再燃が主要な反証材料となる。

### USDJPY — B BUY\_PULLBACK

| 評価項目 | 数値 |
|--------|--------|
| CBS | 67 |
| EMS | 62 |
| MES | 65 |
| 想定MAE | 0.39R |
| 主観勝率 | 55% |
| 期待R | \+0.25 |

**昨日のSELLからBUYへ変更する。**

日銀の金融引き締めは円高材料だが、米長期金利が7営業日連続で上昇し、ドル円も161円台後半を維持している。

現時点では円高転換を先回りするより、金利差を背景とした上昇継続の方が優位と判断する。

為替介入リスクは引き続き存在する。

### SPX — B+参考 BUY\_PULLBACK

| 評価項目 | 数値 |
|--------|--------|
| CBS | 80 |
| EMS | 73 |
| MES | 78 |
| 想定MAE | 0.30R |
| 主観勝率 | 60% |
| 期待R | \+0.40 |

**本日の最優先候補。**

米中貿易休戦の延長に加え、上昇が大型テクノロジー株だけに限定されていない点を評価する。

ESH27は12月23日の高値7455を翌日の時間外取引で上回った。高値更新後の押し目を対象とする。

A級にしない理由は、連続上昇後の反動リスクと想定MAEであり、ATR10やロット制約ではない。

### NASDAQ — B BUY\_PULLBACK

| 評価項目 | 数値 |
|--------|--------|
| CBS | 69 |
| EMS | 63 |
| MES | 67 |
| 想定MAE | 0.40R |
| 主観勝率 | 55% |
| 期待R | \+0.27 |

**昨日のSELLからBUYへ変更する。**

NQH27は前日の現物取引時間帯の高値28165.75を回復し、その上で推移した。

半導体輸出規制の不確実性が残るため、SPXよりも確信度は低い。ただし価格構造は戻り売りよりも押し目買いを支持する。

判断日の終値までにEntry帯へ到達しない場合の成行参加規則は維持する。休場で終値が形成されない場合は、次の取引可能セッションとの対応を検証時に区別する。

### DXY — NO\_TRADE

| 評価項目 | 数値 |
|--------|--------|
| CBS | 59 |
| EMS | 56 |
| MES | 61 |

米金利上昇はドル高材料だが、米中貿易摩擦緩和とリスクオンはドルの安全資産需要を弱める。

昨日の買い判断から中立に変更する。

### US10Y — B+参考 BUY\_PULLBACK

| 評価項目 | 数値 |
|--------|--------|
| CBS | 77 |
| EMS | 71 |
| MES | 74 |
| 想定MAE | 0.34R |
| 主観勝率 | 58% |
| 期待R | \+0.33 |

米10年債利回りは5.031%まで上昇。1月の追加利上げ確率は市場で約85%と報じられている。

利回り上昇の仮説を維持する。ただし7営業日連続上昇後であるため、短期的な反落を考慮した押し目設計とする。

BUYは債券価格ではなく利回りの上昇を意味する。

### VIX — NO\_TRADE

| 評価項目 | 数値 |
|--------|--------|
| CBS | 55 |
| EMS | 50 |
| MES | 54 |

株式市場のリスクオンによって低下圧力が強い一方、休場中の突発的ニュースへの感応度は高い。

VIXのATR10は3.205と現在水準に対して大きく、方向性と値幅の両面から優位性が不足する。

## 5\. A級候補

該当なし。

SPXが最もA級に近い。

| 条件 | A級基準 | SPX | 適合 |
|--------|--------|--------|--------|
| CBS | 75以上 | 80 | ○ |
| EMS | 65以上 | 73 | ○ |
| RR | 1.20以上 | 1.58 | ○ |
| 期待R | 0.45以上 | 0.40 | × |
| 想定MAE | 0.25R以下 | 0.30R | × |

休場を除いても、現段階ではA級条件に達していない。

## 6\. B級監視候補

| 資産 | 方向 | 分類 | リスク |
|--------|--------|--------|--------|
| SPX | BUY | B+参考 | 0.25% |
| WTI | SELL | B+参考 | 0.25% |
| US10Y | BUY | B+参考 | 0.25% |
| ETH | BUY | B+参考 | 0.25% |
| NASDAQ | BUY | B | 0.25% |
| USDJPY | BUY | B | 0.25% |
| GOLD | SELL | B | 0.25% |

B+参考候補はCBS・EMS・RR・生の主観勝率の条件を満たしている。最新較正係数が未確認のため、正式な較正後判定とは区別する。

日次リスク上限は0.50%。7件すべてに同時参加する設計ではない。

相関を考慮した場合、SPXとWTIの組み合わせは、SPXとNASDAQを同時に買う場合よりも異なる価格形成要因を観察できる。

## 7\. 触らない資産

| 資産 | 理由 |
|--------|--------|
| BTC | MES不足・大型満期・需給根拠不足 |
| DXY | 金利上昇とリスクオンの方向性が拮抗 |
| VIX | 低下余地と突発的上昇リスクの不均衡 |

BTCについては価格反発を評価しており、弱気判断による見送りではない。

## 8\. 後日検証ポイント

### SL・RR検算

| 資産 | ATR10 | 最短SL幅 | 中点SL幅 | TP1距離 | RR |
|--------|--------|--------|--------|--------|--------|
| GOLD | 93.30 | 100 | 110 | 180 | 1.64 |
| ETH | 99.163 | 110 | 125 | 200 | 1.60 |
| WTI | 3.039 | 4.00 | 4.50 | 7.00 | 1.56 |
| USDJPY | 0.7294 | 0.85 | 0.975 | 1.525 | 1.56 |
| SPX | 157.68 | 170 | 190 | 300 | 1.58 |
| NASDAQ | 805.71 | 850 | 1000 | 1600 | 1.60 |
| US10Y | 0.061 | 0.07 | 0.08 | 0.13 | 1.63 |

ATR10下限適合：7/7件。

Entry帯の中点だけでなく、SLに最も近い端からも1×ATR10以上を確保している。

GOLDの12月24日値幅56ドルはATR10を下回る。WTIは12月23日に3.86ドルの値幅を記録しており、これも考慮して最短SL幅を4ドルとした。その他の全資産の前日高安値については完全取得できていない。

### 研究上の重要観察項目

今回の中心課題は、**金利上昇局面でも株式市場が上昇を続けるレジームを適切に認識できるか**である。

| 仮説 | 検証内容 |
|--------|--------|
| 株式の方向転換 | NASDAQのSELL→BUYが適切だったか |
| 金利と株価の共存 | US10YとSPXが同時上昇するか |
| 原油リスク剥落 | WTIが75方向へ進むか |
| 為替方向転換 | USDJPYのBUYが昨日のSELLより有効か |
| 暗号資産満期 | BTC・ETHの満期前後のMAE拡大 |
| 休場効果 | 通常時と比較したギャップ・SL到達率 |

5営業日の参考評価日は、12月25日と1月1日の米国休場を除外し、2027年1月4日とする。暗号資産の実際の経過日数と、共通営業日ベースの評価日は区別して記録する。

## 9\. Obsidian保存用Observation Draft

```markdown
# TSO Observation — 2026-12-25

model: GPT-6.2 Sol
execution: DAILY
regime: RISK_ON
market_leader: BTC

atr_table: as_of=2026-12-22
atr_table_updated: 2026-12-24T12:45:54Z
atr_source: github_direct
atr_sha: edaa0e771b56488d17b07bd69728d77f0d22acdb

A_count: 0
B_count: 7
B_plus_reference_count: 4
NO_TRADE_count: 3

## Direction changes
SPX: NONE to BUY
NASDAQ: SELL to BUY
USDJPY: SELL to BUY
DXY: BUY to NONE

## Confidence changes
GOLD: downgrade
ETH: upgrade
WTI: maintain
US10Y: maintain

## Market themes
US-China trade truce extension
Equity risk-on despite rising yields
Oil geopolitical premium compression
BTC options expiration
Christmas holiday liquidity

## Data quality
fresh_web_search: success
github_raw_dated: inaccessible
github_raw_plain: inaccessible
github_web_page: inaccessible
github_direct_fetch: success
atr_coverage: 10/10
price_reference_coverage: 10/10
atr_floor_compliant: 7/7
latest_OHLC_complete: false
invalidation_verification_complete: false
calibration_verified: false
external_write: false

## Research hypothesis
金利上昇を株式下落へ機械的に結び付ける
判断の妥当性を再検証する。

SPXとNASDAQの買い方向への転換、
USDJPYの方向転換を独立して評価する。

## Holiday
US Christmas closure
BTC options expiry: 2026-12-25 08:00 UTC
Reference evaluation date: 2027-01-04
```

## 10\. TSO\_LOG

### CSV

```csv
date,signal_id,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,rr,win_prob,expected_r,tq_score,opp_score,no_trade_score,risk_pct,regime,ems,ffs,cds,ias,cbs,mes,invalidation,verification_target,verified_status
2026-12-25,20261225_GOLD_SELL_RALLY,GOLD,SELL,B,RALLY,3660,3680,3780,3490,3400,1.64,0.53,0.19,64,65,56,0.25,MIXED,60,64,62,59,65,65,above_3780_gold_recovery,GCG27_5D,partially_verified
2026-12-25,20261225_BTC_NONE_NO_TRADE,BTC,NONE,NO_TRADE,NO_TRADE,,,,,,,,,61,60,77,,EVENT,53,45,65,72,65,48,ETF_CME_unconfirmed_options_expiry,BTCUSD_SPOT_5D,partially_verified
2026-12-25,20261225_ETH_BUY_PULLBACK,ETH,BUY,B,PULLBACK,1520,1550,1410,1735,1840,1.60,0.57,0.32,71,73,45,0.25,RISK_ON,64,62,72,68,73,65,below_1410_crypto_expiry_selloff,ETHUSD_SPOT_5D,partially_verified
2026-12-25,20261225_WTI_SELL_RALLY,WTI,SELL,B,RALLY,81.5,82.5,86.5,75,72,1.56,0.59,0.38,76,78,37,0.25,EVENT,70,72,76,73,78,73,above_86.5_supply_risk_return,CLG27_5D,partially_verified
2026-12-25,20261225_USDJPY_BUY_PULLBACK,USDJPY,BUY,B,PULLBACK,161.5,161.75,160.65,163.15,164,1.56,0.55,0.25,66,67,51,0.25,MIXED,62,64,65,63,67,65,below_160.65_yen_reversal_intervention,USDJPY_SPOT_5D,partially_verified
2026-12-25,20261225_SPX_BUY_PULLBACK,SPX,BUY,B,PULLBACK,7420,7460,7250,7740,7900,1.58,0.60,0.40,79,81,34,0.25,RISK_ON,73,76,79,72,80,78,below_7250_trade_truce_rally_failure,ESH27_5D,partially_verified
2026-12-25,20261225_NASDAQ_BUY_PULLBACK,NASDAQ,BUY,B,PULLBACK,27900,28200,27050,29650,30500,1.60,0.55,0.27,68,70,49,0.25,RISK_ON,63,66,69,62,69,67,below_27050_chip_rally_failure,NQH27_5D,partially_verified
2026-12-25,20261225_DXY_NONE_NO_TRADE,DXY,NONE,NO_TRADE,NO_TRADE,,,,,,,,,58,55,72,,MIXED,56,59,57,55,59,61,yield_risk_on_direction_conflict,DXY_INDEX_5D,partially_verified
2026-12-25,20261225_US10Y_BUY_PULLBACK,US10Y,BUY,B,PULLBACK,5.01,5.03,4.94,5.15,5.23,1.63,0.58,0.33,75,77,40,0.25,MIXED,71,74,76,68,77,74,below_4.94_rate_hike_repricing,US10Y_YIELD_5D,partially_verified
2026-12-25,20261225_VIX_NONE_NO_TRADE,VIX,NONE,NO_TRADE,NO_TRADE,,,,,,,,,53,51,76,,EVENT,50,52,55,57,55,54,low_volatility_holiday_gap_conflict,VIX_INDEX_5D,partially_verified
```

### JSON

```json
{
  "date": "2026-12-25",
  "model": "GPT-6.2 Sol",
  "market_leader": "BTC",
  "regime": "RISK_ON",
  "atr_table": {
    "as_of": "2026-12-22",
    "updated_at_utc": "2026-12-24T12:45:54Z",
    "source": "github_direct",
    "sha": "edaa0e771b56488d17b07bd69728d77f0d22acdb"
  },
  "counts": {
    "A": 0,
    "B": 7,
    "B_plus_reference_subset": 4,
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
    ["2026-12-25","20261225_GOLD_SELL_RALLY","GOLD","SELL","B","RALLY",3660,3680,3780,3490,3400,1.64,0.53,0.19,64,65,56,0.25,"MIXED",60,64,62,59,65,65,"above_3780_gold_recovery","GCG27_5D","partially_verified"],
    ["2026-12-25","20261225_BTC_NONE_NO_TRADE","BTC","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,61,60,77,null,"EVENT",53,45,65,72,65,48,"ETF_CME_unconfirmed_options_expiry","BTCUSD_SPOT_5D","partially_verified"],
    ["2026-12-25","20261225_ETH_BUY_PULLBACK","ETH","BUY","B","PULLBACK",1520,1550,1410,1735,1840,1.60,0.57,0.32,71,73,45,0.25,"RISK_ON",64,62,72,68,73,65,"below_1410_crypto_expiry_selloff","ETHUSD_SPOT_5D","partially_verified"],
    ["2026-12-25","20261225_WTI_SELL_RALLY","WTI","SELL","B","RALLY",81.5,82.5,86.5,75,72,1.56,0.59,0.38,76,78,37,0.25,"EVENT",70,72,76,73,78,73,"above_86.5_supply_risk_return","CLG27_5D","partially_verified"],
    ["2026-12-25","20261225_USDJPY_BUY_PULLBACK","USDJPY","BUY","B","PULLBACK",161.5,161.75,160.65,163.15,164,1.56,0.55,0.25,66,67,51,0.25,"MIXED",62,64,65,63,67,65,"below_160.65_yen_reversal_intervention","USDJPY_SPOT_5D","partially_verified"],
    ["2026-12-25","20261225_SPX_BUY_PULLBACK","SPX","BUY","B","PULLBACK",7420,7460,7250,7740,7900,1.58,0.60,0.40,79,81,34,0.25,"RISK_ON",73,76,79,72,80,78,"below_7250_trade_truce_rally_failure","ESH27_5D","partially_verified"],
    ["2026-12-25","20261225_NASDAQ_BUY_PULLBACK","NASDAQ","BUY","B","PULLBACK",27900,28200,27050,29650,30500,1.60,0.55,0.27,68,70,49,0.25,"RISK_ON",63,66,69,62,69,67,"below_27050_chip_rally_failure","NQH27_5D","partially_verified"],
    ["2026-12-25","20261225_DXY_NONE_NO_TRADE","DXY","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,58,55,72,null,"MIXED",56,59,57,55,59,61,"yield_risk_on_direction_conflict","DXY_INDEX_5D","partially_verified"],
    ["2026-12-25","20261225_US10Y_BUY_PULLBACK","US10Y","BUY","B","PULLBACK",5.01,5.03,4.94,5.15,5.23,1.63,0.58,0.33,75,77,40,0.25,"MIXED",71,74,76,68,77,74,"below_4.94_rate_hike_repricing","US10Y_YIELD_5D","partially_verified"],
    ["2026-12-25","20261225_VIX_NONE_NO_TRADE","VIX","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,53,51,76,null,"EVENT",50,52,55,57,55,54,"low_volatility_holiday_gap_conflict","VIX_INDEX_5D","partially_verified"]
  ],
  "quality": {
    "fresh_web_search": true,
    "atr_table_available": true,
    "atr10_reference_available": 10,
    "price_reference_available": 10,
    "directional_signals": 7,
    "atr_floor_compliant": 7,
    "latest_OHLC_complete": false,
    "invalidation_verification_complete": false,
    "calibration_verified": false,
    "external_write": false,
    "log_rows": 10,
    "columns_per_row": 28
  }
}
```

---

### 本日の実行品質

| 項目 | 結果 |
|--------|--------|
| 新規Web検索 | 成功 |
| 日付付きATR10 URL | アクセス不可 |
| 日付なしATR10 URL | アクセス不可 |
| GitHub閲覧ページ | アクセス不可 |
| GitHub直接取得 | 成功 |
| ATR10取得 | 10/10 |
| 価格基準確保 | 10/10 |
| 指定限月の整合 | 4/4 |
| ATR10下限適合 | 7/7 |
| TSO\_LOG | 10資産・28列 |
| 全期間の高安値取得 | 未完了 |
| 過去台帳との完全照合 | 未完了 |
| 最新較正係数確認 | 未完了 |
| 外部ファイル保存 | 未実施 |

本日分の記帳を完了。ATR10の取得経路に問題があったが、GitHubからの直接取得によって解消した。

恒久的な運用ルールの変更は行っていない。休場日の評価期間については今回、米国市場の共通営業日を基準とした。

**本日の研究上の重点は、米金利上昇にもかかわらず継続する株式上昇を認識し、昨日の売り判断を適切に修正できたかどうかである。**
