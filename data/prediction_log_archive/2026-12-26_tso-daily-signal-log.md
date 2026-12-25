<!-- source: ChatGPT会話「TSO Daily Signal Log v2」定時実行 2026-12-26 07:00 JST -->
<!-- transport: ChatGPT read_thread raw Markdown (判断時点 06:55 JST) -> tools/archive_gpt_prose.py -->
<!-- archived_at: 2026-12-25T22:59:34Z / chars: 16982 / 値は無修正 -->

# Tactical Swing OS｜2026年12月26日（土）

実行モデル：GPT-6.2 Sol
判断時点：06:55 JST
運用モード：通常寄り防御
市場レジーム：MIXED
本日の市場の主役：BTC

atr\_table: unavailable

## 1\. 本日の結論

**暗号資産の大型オプション満期を通過。BTCは一時50000ドルを回復したが、その後49410ドル付近まで反落している。**

昨日までのリスクオン方向の判断を基本的に維持する。ただし、BTCの上昇が持続的な資金流入によるものなのか、ショートポジションの清算による一時的な反発なのかは、まだ判別できない。

株式・原油・金利についてはクリスマス前の価格構造を引き継ぎ、週明けの取引再開を想定した判断を記帳する。

| 優先 | 資産 | 方向 | 判定 | 主観勝率 | 期待R |
|--------|--------|--------|--------|--------|--------|
| 1 | SPX | BUY | B | 60% | \+0.40 |
| 2 | WTI | SELL | B | 58% | \+0.34 |
| 3 | ETH | BUY | B | 57% | \+0.32 |
| 4 | US10Y | BUY | B | 58% | \+0.31 |
| 5 | NASDAQ | BUY | B | 55% | \+0.27 |
| 6 | USDJPY | BUY | B | 53% | \+0.19 |
| 7 | GOLD | SELL | B | 52% | \+0.15 |
| 8 | BTC | NONE | NO\_TRADE | — | — |
| 9 | DXY | NONE | NO\_TRADE | — | — |
| 10 | VIX | NONE | NO\_TRADE | — | — |

- A級：0件
- B級：7件
- B+条件適合参考候補：4件
- NO\_TRADE：3件
- 最大日次リスク：0.50%

昨日からの最大の変化は、暗号資産の大型満期通過と、ドル円の162円台における上値抵抗の再確認である。

私は金融アドバイザーではありません。以下はTSOの研究・検証用の主観的判断である。

## 2\. 前回判断の簡易検証

昨日までの会話内の最新方向あり判断を対象とする。

| 資産 | 判断日 | 方向 | 無効化水準 | 判定 |
|--------|--------|--------|--------|--------|
| GOLD | 12/25 | SELL | 3780超 | unknown |
| ETH | 12/25 | BUY | 1410割れ | unknown |
| WTI | 12/25 | SELL | 86.50超 | unknown |
| USDJPY | 12/25 | BUY | 160.65割れ | unknown |
| SPX | 12/25 | BUY | 7250割れ | unknown |
| NASDAQ | 12/25 | BUY | 27050割れ | unknown |
| DXY | 12/24 | BUY | 105.25割れ | unknown |
| US10Y | 12/25 | BUY | 4.94割れ | unknown |
| VIX | 12/23 | BUY | 12.80割れ | unknown |

invalidation\_check: 20261225\_GOLD\_SELL\_RALLY=unknown, 20261225\_ETH\_BUY\_PULLBACK=unknown, 20261225\_WTI\_SELL\_RALLY=unknown, 20261225\_USDJPY\_BUY\_PULLBACK=unknown, 20261225\_SPX\_BUY\_PULLBACK=unknown, 20261225\_NASDAQ\_BUY\_PULLBACK=unknown, 20261224\_DXY\_BUY\_PULLBACK=unknown, 20261225\_US10Y\_BUY\_PULLBACK=unknown, 20261223\_VIX\_BUY\_PULLBACK=unknown

ETHは12月25日の取得価格では無効化水準を上回っているが、判断時点以降の全期間の安値を確認できていない。

GitHubのデータディレクトリへの接続には成功したが、シグナル台帳本体の内容取得と照合は完了していない。BTCの過去の方向あり判断についても照合が必要である。

## 3\. 市場全体の前提

### 本日新規取得した市場情報

| 指標 | 取得値 | 時点 |
|--------|--------|--------|
| BTC/USD | 49410 | 12/25 13:00 ET |
| ETH/USD | 1595 | 12/25 09:55 UTC |
| USDJPY | 161.81 | 12/24 NY引け |
| WTI期近 | 80.93 | 12/24 |
| COMEX金期近 | 3646.70 | 12/24 |
| S&amp;P500現物 | 7430.93 | 12/24 |
| 米10年債利回り | 約5.03% | 12/24 |
| 暗号資産Fear &amp; Greed | 15 | 12/25 |
| BTC RSI（日足） | 48 | 12/25 |

出典：urlCoinLabhttps://coinlab.info/en/、urlCryptoTickerhttps://cryptoticker.io/en/crypto-market-december-25-2026/、url株探https://s.kabutan.jp/news/n202612250113/、urlザイFX・フィスコhttps://zai.diamond.jp/articles/-/501403、urlSUNX市場レポートhttps://support.sunx.vip/hc/en-001/articles/18898619600271-SUNX-Daily-Market-Watch-December-25-2026

### 主要テーマ

| テーマ | 強度（主観） | 影響 |
|--------|--------|--------|
| BTC大型満期通過 | 88 | 暗号資産の需給変化 |
| 米中貿易休戦延長 | 80 | 株式にプラス |
| 米国インフレ高止まり | 79 | 金利上昇圧力 |
| 原油供給懸念後退 | 74 | WTIにマイナス |
| 年末株式買い需要 | 70 | SPXにプラス |
| 円買い介入警戒 | 77 | USDJPYの上値抑制 |
| 年末低流動性 | 89 | ギャップ・急変リスク |

### 暗号資産の資金流入に変化

12月24日の米国現物ETFについて、以下の純流入が報じられている。

| ETF | 純流入額 |
|--------|--------|
| BTC現物ETF全体 | 281.71百万ドル |
| Fidelity FBTC | 140.80百万ドル |
| BlackRock IBIT | 135.67百万ドル |
| ETH現物ETF全体 | 36.41百万ドル |

BTCのショート清算額も約105百万ドルと報じられている。

出典：urlEconomic Times・12月25日https://m.economictimes.com/world/business/bitcoin-price-today-btc-usd-reclaims-50000-as-blackrock-fidelity-etf-inflows-hit-281-million-and-short-liquidations-surge-to-105-million-will-its-christmas-rally-hit-55000-next/articleshow/137048833.cms

ETF流入は昨日より強気に評価できる材料である。一方、CMEの12月25日の価格フィキシングは休場により空欄であり、最新建玉・basisは確認できていない。

urlCME公式価格フィキシングhttps://www.cmegroup.com/markets/fixing-prices

### ATR10と参照系列

本日、指定の日付付きURLと日付なしURLを実際に開いたが、いずれもアクセスエラーとなった。代替のGitHub APIではデータディレクトリとATR10ファイルの存在を確認できたものの、CSV本文の取得までは完了していない。

したがって、昨日のレポートに記録されたATR10を参考値として使用する。今日取得した原本の値ではないため、SLは暫定設計とする。

| 資産 | 基準価格 | 参考ATR10 | 参照系列 |
|--------|--------|--------|--------|
| GOLD | 3618.60 | 93.30 | GCG27 |
| BTC | 49410 | 2515.90 | BTC/USD |
| ETH | 1595 | 99.163 | ETH/USD |
| WTI | 81.29 | 3.039 | CLG27 |
| USDJPY | 161.81 | 0.7294 | USDJPY |
| SPX | 7441.50 | 157.68 | ESH27 |
| NASDAQ | 28142.50 | 805.71 | NQH27 |
| DXY | 106.37 | 0.646 | DXY |
| US10Y | 5.03 | 0.061 | 利回り |
| VIX | 15.68 | 3.205 | VIX指数 |

先物4資産の基準価格は、限月の取り違えを避けるため、昨日報告されたATR表の終値を使用する。DXY・VIXも前回の参考値であり、本日独立して再確認できた価格ではない。

urlATR10参照表https://github.com/Tadaim2tk/tactical-swing-os/blob/main/data/atr10_reference.csv

## 4\. 10資産別判断

### 売買水準一覧

| 資産 | 方向 | Entry帯 | SL | TP1 | TP2 | RR |
|--------|--------|--------|--------|--------|--------|--------|
| GOLD | SELL | 3660–3680 | 3780 | 3490 | 3400 | 1.64 |
| BTC | NONE | — | — | — | — | — |
| ETH | BUY | 1540–1570 | 1430 | 1755 | 1860 | 1.60 |
| WTI | SELL | 81.5–82.5 | 86.5 | 75.0 | 72.0 | 1.56 |
| USDJPY | BUY | 161.40–161.65 | 160.55 | 163.05 | 163.80 | 1.56 |
| SPX | BUY | 7420–7460 | 7250 | 7740 | 7900 | 1.58 |
| NASDAQ | BUY | 27900–28200 | 27050 | 29650 | 30500 | 1.60 |
| DXY | NONE | — | — | — | — | — |
| US10Y | BUY | 5.01–5.03 | 4.94 | 5.15 | 5.23 | 1.63 |
| VIX | NONE | — | — | — | — | — |

### GOLD — B SELL\_RALLY

| 評価項目 | 数値 |
|--------|--------|
| CBS | 63 |
| EMS | 58 |
| MES | 63 |
| 主観勝率 | 52% |
| 期待R | \+0.15 |
| 想定MAE | 0.45R |

戻り売り仮説を維持するが、確信度は低下。

米長期金利の高止まりは売り材料である一方、12月24日のCOMEX金期近は28.1ドル上昇した。高金利だけでは金の下落を十分に説明できていない。

週明けに金利上昇と金価格上昇が共存する場合、売り仮説を再評価する。

### BTC — NO\_TRADE

| 評価項目 | 数値 |
|--------|--------|
| CBS | 70 |
| EMS | 59 |
| MES | 58 |

昨日から最も評価を引き上げた資産。

12月25日は一時50705ドルに到達したと報じられたが、米国時間午後には49410ドル付近まで反落した。

ETF純流入の改善によってMESは50を超えたと推定する。ただし、CME建玉・basisの確認が不足し、50000ドル突破後の定着にも失敗している。

BTC固有の需給確認条件に従い、本日は方向あり判断を見送る。

### ETH — B BUY\_PULLBACK

| 評価項目 | 数値 |
|--------|--------|
| CBS | 74 |
| EMS | 65 |
| MES | 68 |
| 主観勝率 | 57% |
| 期待R | \+0.32 |
| 想定MAE | 0.36R |

昨日の買い仮説を維持し、Entry帯を20ドル引き上げる。

1595ドル付近までの反発とETF純流入改善を評価する。大型満期が終了したことで、満期前のヘッジ取引とは異なる資金の動きを観察できる段階に入った。

ただし、BTCが50000ドルを維持できなかったことはETHにもマイナス材料である。

### WTI — B SELL\_RALLY

| 評価項目 | 数値 |
|--------|--------|
| CBS | 76 |
| EMS | 68 |
| MES | 71 |
| 主観勝率 | 58% |
| 期待R | \+0.34 |
| 想定MAE | 0.35R |

売り仮説を維持する。

米国による対イラン軍事行動への懸念後退など、供給リスクプレミアムの縮小が引き続き主要材料となる。

一方、ホルムズ海峡周辺や中東情勢には不確実性が残る。週明けの価格ギャップに注意する。

### USDJPY — B BUY\_PULLBACK

| 評価項目 | 数値 |
|--------|--------|
| CBS | 64 |
| EMS | 59 |
| MES | 63 |
| 主観勝率 | 53% |
| 期待R | \+0.19 |
| 想定MAE | 0.44R |

買い方向を維持するが、昨日より確信度を引き下げる。

12月25日に発表された東京都区部コアコアCPIは前年比2.6%。前月の2.5%を上回ったものの、市場予想の2.7%には届かなかった。

米国の高金利はドル買いを支えるが、162円台では円買い介入警戒が強い。昨日よりEntry帯を低く設定する。

出典：url外為どっとコム・12月25日https://www.gaitame.com/media/entry/2026/12/25/091908

### SPX — B BUY\_PULLBACK

| 評価項目 | 数値 |
|--------|--------|
| CBS | 80 |
| EMS | 73 |
| MES | 77 |
| 主観勝率 | 60% |
| 期待R | \+0.40 |
| 想定MAE | 0.30R |

**引き続き最優先候補。**

12月24日はS&amp;P500の全11セクターが上昇したと報じられている。特定の大型株だけではなく、市場全体に買いが広がっている点を評価する。

高金利環境下でも株式への買い需要が維持される仮説を継続する。

出典：urlInvestor's Business Dailyhttps://www.investors.com/market-trend/stock-market-today/dow-jones-sp500-nasdaq-santa-claus-rally-anthropic-spacex/

### NASDAQ — B BUY\_PULLBACK

| 評価項目 | 数値 |
|--------|--------|
| CBS | 69 |
| EMS | 63 |
| MES | 66 |
| 主観勝率 | 55% |
| 期待R | \+0.27 |
| 想定MAE | 0.40R |

買い方向を維持する。

株式全体のリスクオンは支援材料だが、半導体輸出規制と米中間の摩擦は残る。SPXに比べ、個別テーマへの依存度が高い。

expected\_rにはEntry未到達による不参加ペナルティを含めていない。

### DXY — NO\_TRADE

| 評価項目 | 数値 |
|--------|--------|
| CBS | 58 |
| EMS | 55 |
| MES | 60 |

米長期金利上昇によるドル高圧力と、リスク選好によるドル売り圧力が拮抗する。

ユーロ・ドルが12月24日に上昇したことも考慮し、中立判断を維持する。

### US10Y — B BUY\_PULLBACK

| 評価項目 | 数値 |
|--------|--------|
| CBS | 76 |
| EMS | 70 |
| MES | 73 |
| 主観勝率 | 58% |
| 期待R | \+0.31 |
| 想定MAE | 0.35R |

利回り上昇仮説を維持する。

11月米PCEは前年比3.8%、コアPCEは3.4%と報じられており、インフレ圧力は依然強い。

ただし連続上昇後であるため、短期的な反落を織り込む。

BUYは米国債価格ではなく、米10年債利回りの上昇を意味する。

### VIX — NO\_TRADE

| 評価項目 | 数値 |
|--------|--------|
| CBS | 54 |
| EMS | 50 |
| MES | 53 |

株式市場の上昇はVIXの低下材料だが、年末の薄商いと突発的ニュースによる上昇リスクが残る。

方向性の優位性が不足するため見送り。

## 5\. A級候補

該当なし。

SPXが最もA級に近い。

| 条件 | 基準 | SPX |
|--------|--------|--------|
| CBS | 75以上 | 80 |
| EMS | 65以上 | 73 |
| RR | 1.20以上 | 1.58 |
| 期待R | 0.45以上 | 0.40 |
| 想定MAE | 0.25R以下 | 0.30R |

期待RとMAEが未達。ATR取得経路の問題やロット制約をA級不採用の理由にはしていない。

## 6\. B級監視候補

| 優先 | 資産 | 方向 | 分類 | リスク |
|--------|--------|--------|--------|--------|
| 1 | SPX | BUY | B+参考 | 0.25% |
| 2 | WTI | SELL | B+参考 | 0.25% |
| 3 | ETH | BUY | B+参考 | 0.25% |
| 4 | US10Y | BUY | B+参考 | 0.25% |
| 5 | NASDAQ | BUY | B | 0.25% |
| 6 | USDJPY | BUY | B | 0.25% |
| 7 | GOLD | SELL | B | 0.25% |

B+参考の4件はCBS・EMS・RR・生の主観勝率が条件を満たす。較正後勝率は未確認のため、正式なB+判定とは区別する。

週明けの優先順位はSPX、WTI、ETH。SPXとNASDAQの同時参加は相関リスクを考慮する。日次合計リスクは0.50%を上限とする。

## 7\. 触らない資産

| 資産 | 見送り理由 |
|--------|--------|
| BTC | 50000ドル定着失敗・CME需給未確認 |
| DXY | 金利とリスク選好の方向性が拮抗 |
| VIX | 低下圧力と急上昇リスクが拮抗 |

BTCについては、昨日より明確に強気材料が増加している。見送り判断と市場評価の改善を区別して記録する。

## 8\. 後日検証ポイント

### SL・RR検算

| 資産 | 参考ATR10 | 最短SL幅 | 中点SL幅 | TP1距離 | RR |
|--------|--------|--------|--------|--------|--------|
| GOLD | 93.30 | 100 | 110 | 180 | 1.64 |
| ETH | 99.163 | 110 | 125 | 200 | 1.60 |
| WTI | 3.039 | 4.00 | 4.50 | 7.00 | 1.56 |
| USDJPY | 0.7294 | 0.85 | 0.975 | 1.525 | 1.56 |
| SPX | 157.68 | 170 | 190 | 300 | 1.58 |
| NASDAQ | 805.71 | 850 | 1000 | 1600 | 1.60 |
| US10Y | 0.061 | 0.07 | 0.08 | 0.13 | 1.63 |

前回参考ATR10に対する下限適合：7/7件。本日のATR原本および前営業日の全高安値に対する適合は未確認。

### 研究上の観察項目

| 仮説 | 検証内容 |
|--------|--------|
| BTC満期通過 | 満期後に50000ドルを回復・維持できるか |
| ETF資金流入 | ショート清算後も上昇が持続するか |
| ETH買い仮説 | BTCに対する相対強度が改善するか |
| SPX買い仮説 | 年末の上昇が市場全体に継続するか |
| WTI売り仮説 | 供給リスクプレミアムの縮小が続くか |
| USDJPY | 162円台の抵抗と介入警戒の影響 |
| GOLD | 高金利でも上昇する価格構造の持続性 |

今回の研究で特に重要なのは、BTCのETF資金流入とショート清算を区別することである。

短期的な上昇率だけを見れば買い判断を出しやすい局面だが、持続的な現物需要と強制的な買い戻しでは、翌週の期待値が異なる。

## 9\. Obsidian保存用Observation Draft

```markdown
# TSO Observation — 2026-12-26

model: GPT-6.2 Sol
execution: DAILY
regime: MIXED
market_leader: BTC

atr_table: unavailable
atr_reference: previous_report
atr_file_existence_confirmed: true
atr_file_content_retrieved: false

A_count: 0
B_count: 7
B_plus_reference_count: 4
NO_TRADE_count: 3

## Direction changes
None

## Confidence changes
BTC: upgrade
ETH: moderate_upgrade
GOLD: downgrade
USDJPY: downgrade
WTI: moderate_downgrade
SPX: maintain
NASDAQ: maintain
US10Y: maintain

## Market themes
BTC quarterly options expiry completed
BTC failed to hold 50000
BTC spot ETF inflows improved
ETH spot ETF inflows improved
US equity broad-based rally
Tokyo core-core CPI below consensus
Year-end liquidity risk

## Research hypothesis
BTCの上昇が現物需要による持続的なものか、
ショート清算による一時的な反発かを区別する。

## Data quality
fresh_web_search: success
github_directory_access: success
atr_csv_content: unavailable
previous_atr_reference_coverage: 10/10
latest_OHLC_complete: false
ledger_content_verified: false
invalidation_verification_complete: false
calibration_verified: false
external_write: false

## Execution
Daily risk cap: 0.50%
B risk: 0.25%
Reference holding period: 5 business days
Weekend signals retained
```

## 10\. TSO\_LOG

### CSV

```csv
date,signal_id,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,rr,win_prob,expected_r,tq_score,opp_score,no_trade_score,risk_pct,regime,ems,ffs,cds,ias,cbs,mes,invalidation,verification_target,verified_status
2026-12-26,20261226_GOLD_SELL_RALLY,GOLD,SELL,B,RALLY,3660,3680,3780,3490,3400,1.64,0.52,0.15,62,63,59,0.25,MIXED,58,62,60,58,63,63,above_3780_gold_strength,GCG27_5D,partially_verified
2026-12-26,20261226_BTC_NONE_NO_TRADE,BTC,NONE,NO_TRADE,NO_TRADE,,,,,,,,,66,69,70,,MIXED,59,65,68,72,70,58,CME_basis_unconfirmed_50000_rejection,BTCUSD_SPOT_5D,partially_verified
2026-12-26,20261226_ETH_BUY_PULLBACK,ETH,BUY,B,PULLBACK,1540,1570,1430,1755,1860,1.60,0.57,0.32,73,75,43,0.25,RISK_ON,65,68,73,68,74,68,below_1430_post_expiry_reversal,ETHUSD_SPOT_5D,partially_verified
2026-12-26,20261226_WTI_SELL_RALLY,WTI,SELL,B,RALLY,81.5,82.5,86.5,75,72,1.56,0.58,0.34,74,76,40,0.25,EVENT,68,70,74,71,76,71,above_86.5_supply_risk_return,CLG27_5D,partially_verified
2026-12-26,20261226_USDJPY_BUY_PULLBACK,USDJPY,BUY,B,PULLBACK,161.4,161.65,160.55,163.05,163.8,1.56,0.53,0.19,63,64,56,0.25,MIXED,59,63,62,60,64,63,below_160.55_yen_intervention_reversal,USDJPY_SPOT_5D,partially_verified
2026-12-26,20261226_SPX_BUY_PULLBACK,SPX,BUY,B,PULLBACK,7420,7460,7250,7740,7900,1.58,0.60,0.40,79,81,34,0.25,RISK_ON,73,76,79,72,80,77,below_7250_broad_rally_failure,ESH27_5D,partially_verified
2026-12-26,20261226_NASDAQ_BUY_PULLBACK,NASDAQ,BUY,B,PULLBACK,27900,28200,27050,29650,30500,1.60,0.55,0.27,68,70,49,0.25,RISK_ON,63,65,69,62,69,66,below_27050_chip_rally_failure,NQH27_5D,partially_verified
2026-12-26,20261226_DXY_NONE_NO_TRADE,DXY,NONE,NO_TRADE,NO_TRADE,,,,,,,,,57,54,73,,MIXED,55,58,56,54,58,60,yield_risk_appetite_conflict,DXY_INDEX_5D,unverified
2026-12-26,20261226_US10Y_BUY_PULLBACK,US10Y,BUY,B,PULLBACK,5.01,5.03,4.94,5.15,5.23,1.63,0.58,0.31,74,76,42,0.25,MIXED,70,73,75,67,76,73,below_4.94_inflation_repricing,US10Y_YIELD_5D,partially_verified
2026-12-26,20261226_VIX_NONE_NO_TRADE,VIX,NONE,NO_TRADE,NO_TRADE,,,,,,,,,52,50,77,,EVENT,50,51,54,56,54,53,holiday_gap_direction_conflict,VIX_INDEX_5D,unverified
```

### JSON

```json
{
  "date": "2026-12-26",
  "model": "GPT-6.2 Sol",
  "market_leader": "BTC",
  "regime": "MIXED",
  "atr_table": {
    "status": "unavailable",
    "reference": "previous_report"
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
    ["2026-12-26","20261226_GOLD_SELL_RALLY","GOLD","SELL","B","RALLY",3660,3680,3780,3490,3400,1.64,0.52,0.15,62,63,59,0.25,"MIXED",58,62,60,58,63,63,"above_3780_gold_strength","GCG27_5D","partially_verified"],
    ["2026-12-26","20261226_BTC_NONE_NO_TRADE","BTC","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,66,69,70,null,"MIXED",59,65,68,72,70,58,"CME_basis_unconfirmed_50000_rejection","BTCUSD_SPOT_5D","partially_verified"],
    ["2026-12-26","20261226_ETH_BUY_PULLBACK","ETH","BUY","B","PULLBACK",1540,1570,1430,1755,1860,1.60,0.57,0.32,73,75,43,0.25,"RISK_ON",65,68,73,68,74,68,"below_1430_post_expiry_reversal","ETHUSD_SPOT_5D","partially_verified"],
    ["2026-12-26","20261226_WTI_SELL_RALLY","WTI","SELL","B","RALLY",81.5,82.5,86.5,75,72,1.56,0.58,0.34,74,76,40,0.25,"EVENT",68,70,74,71,76,71,"above_86.5_supply_risk_return","CLG27_5D","partially_verified"],
    ["2026-12-26","20261226_USDJPY_BUY_PULLBACK","USDJPY","BUY","B","PULLBACK",161.4,161.65,160.55,163.05,163.8,1.56,0.53,0.19,63,64,56,0.25,"MIXED",59,63,62,60,64,63,"below_160.55_yen_intervention_reversal","USDJPY_SPOT_5D","partially_verified"],
    ["2026-12-26","20261226_SPX_BUY_PULLBACK","SPX","BUY","B","PULLBACK",7420,7460,7250,7740,7900,1.58,0.60,0.40,79,81,34,0.25,"RISK_ON",73,76,79,72,80,77,"below_7250_broad_rally_failure","ESH27_5D","partially_verified"],
    ["2026-12-26","20261226_NASDAQ_BUY_PULLBACK","NASDAQ","BUY","B","PULLBACK",27900,28200,27050,29650,30500,1.60,0.55,0.27,68,70,49,0.25,"RISK_ON",63,65,69,62,69,66,"below_27050_chip_rally_failure","NQH27_5D","partially_verified"],
    ["2026-12-26","20261226_DXY_NONE_NO_TRADE","DXY","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,57,54,73,null,"MIXED",55,58,56,54,58,60,"yield_risk_appetite_conflict","DXY_INDEX_5D","unverified"],
    ["2026-12-26","20261226_US10Y_BUY_PULLBACK","US10Y","BUY","B","PULLBACK",5.01,5.03,4.94,5.15,5.23,1.63,0.58,0.31,74,76,42,0.25,"MIXED",70,73,75,67,76,73,"below_4.94_inflation_repricing","US10Y_YIELD_5D","partially_verified"],
    ["2026-12-26","20261226_VIX_NONE_NO_TRADE","VIX","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,52,50,77,null,"EVENT",50,51,54,56,54,53,"holiday_gap_direction_conflict","VIX_INDEX_5D","unverified"]
  ],
  "quality": {
    "fresh_web_search": true,
    "github_directory_access": true,
    "atr_table_available": false,
    "previous_atr_reference_available": 10,
    "directional_signals": 7,
    "previous_atr_floor_compliant": 7,
    "latest_OHLC_complete": false,
    "ledger_content_verified": false,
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
| BTC・ETH価格更新 | 成功 |
| ETFフロー情報更新 | 成功 |
| 東京CPI確認 | 成功 |
| CME公式ページ確認 | 成功・休場による空欄 |
| 日付付きATR URL | アクセスエラー |
| 日付なしATR URL | アクセスエラー |
| GitHub API接続 | 成功 |
| ATR原本本文取得 | 未完了 |
| 前回ATR参考値利用 | 10資産 |
| TSO\_LOG記帳 | 10資産・28列 |
| 過去台帳完全照合 | 未完了 |
| 外部保存 | 未実施 |

本日分の10資産の記帳を完了した。

今回の不備は、GitHub APIへの接続に成功しながらATRファイル本文と過去台帳の取得を完了できていない点である。前回参考値を代用して分析を継続したが、最新ATR確認済みとしては扱わない。

恒久的な運用ルールの変更は行っていない。

**週末の最重要観察事項は、BTCが大型満期通過後に50000ドル台へ定着できるかどうかである。**
