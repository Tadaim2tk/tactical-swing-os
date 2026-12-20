<!-- source: ChatGPT会話「TSO Daily Signal Log v2」定時実行 2026-12-21 07:00 JST -->
<!-- transport: ChatGPT read_thread -> tools/archive_gpt_prose.py -->
<!-- archived_at: 2026-12-20T23:06:17Z / chars: 19493 / 値は無修正 -->

# Tactical Swing OS — 2026年12月21日（月）

実行モデル：GPT-6.2 Sol
適用仕様：changelog(25)
運用モード：通常寄り防御
市場レジーム：MIXED
本日の市場の主役：NASDAQ

atr\_table: unavailable

## 1\. 本日の結論

**NASDAQ・SPXの買い方向、GOLDの売り方向を維持する。暗号資産は週末の反発が一服しており、ETHの押し目買いを継続観察する。**

本日は新規市場データの取得に成功した。特に、昨日未確認だったNASDAQの2027年3月限清算値とSPXの同限月価格をCMEから取得できたため、株価指数先物のEntry帯を更新する。

一方、ATR10参照表は日付付きURL・日付なしURLともに取得できなかった。昨日の記録に残るATR10を参考に、SL幅を推定する。

| 資産 | 方向 | 判定 | 主観勝率 | 期待R |
|--------|--------|--------|--------|--------|
| GOLD | SELL | B+参考 | 62% | \+0.48 |
| BTC | NONE | NO\_TRADE | — | — |
| ETH | BUY | B | 56% | \+0.31 |
| WTI | NONE | NO\_TRADE | — | — |
| USDJPY | SELL | B+参考 | 56% | \+0.31 |
| SPX | BUY | B+参考 | 60% | \+0.44 |
| NASDAQ | BUY | B+参考 | 64% | \+0.56 |
| DXY | BUY | B+参考 | 58% | \+0.38 |
| US10Y | BUY | B+参考 | 57% | \+0.34 |
| VIX | SELL | B | 53% | \+0.17 |

A級：0件
B級：8件
B+参考候補：6件（B級の内数）
NO\_TRADE：2件

優先順位はNASDAQ、GOLD、SPX、ETHとする。

私は金融アドバイザーではありません。以下の勝率・期待R・価格目標はTSO研究モデルによる主観推定であり、統計的に保証された数値ではない。

## 2\. 前回判断の簡易検証

昨日12月20日のTSO\_LOGを基準に、資産ごとの最新方向あり判断を確認する。

| 資産 | 判断日 | 方向 | 無効化水準 | 判定 |
|--------|--------|--------|--------|--------|
| GOLD | 12/20 | SELL | 3830超え | not\_fired |
| ETH | 12/20 | BUY | 1380割れ | not\_fired |
| WTI | 12/17 | SELL | 84.50超え | unknown |
| USDJPY | 12/20 | SELL | 163.40超え | not\_fired |
| SPX | 12/20 | BUY | 7060割れ | not\_fired |
| NASDAQ | 12/20 | BUY | 26400割れ | not\_fired |
| DXY | 12/20 | BUY | 105.15割れ | not\_fired |
| US10Y | 12/20 | BUY | 4.85割れ | not\_fired |
| VIX | 12/20 | SELL | 24.50超え | not\_fired |

ETHは12月20日の複数の価格履歴において、安値が1510ドル台以上に維持されている。1380ドルの無効化水準には到達していない。citeturn479667search7turn479667search8turn479667search10

通常市場については、昨日の判断以降に新たな通常取引セッションがないためnot\_firedとした。

BTCの12月11日判断は検証期間終了として対象から除外する。WTIは旧限月CLF27の価格経路が未確認のためunknownを維持する。

invalidation\_check: 20261220\_GOLD\_SELL\_RALLY=not\_fired, 20261220\_ETH\_BUY\_PULLBACK=not\_fired, 20261217\_WTI\_SELL\_RALLY=unknown, 20261220\_USDJPY\_SELL\_REVERSAL=not\_fired, 20261220\_SPX\_BUY\_PULLBACK=not\_fired, 20261220\_NASDAQ\_BUY\_PULLBACK=not\_fired, 20261220\_DXY\_BUY\_PULLBACK=not\_fired, 20261220\_US10Y\_BUY\_PULLBACK=not\_fired, 20261220\_VIX\_SELL\_RALLY=not\_fired

今回、GitHub台帳原本の再取得は完了していない。昨日の会話内記録を利用したため、台帳への取り込み状況は未確認である。

## 3\. 市場全体の前提

### 3-1. 基準価格・ATR10

| 資産 | 基準価格 | 参考ATR10 | 参照系列 |
|--------|--------|--------|--------|
| GOLD | 3677.90 | 107.33 | GCG27 |
| BTC | 46407.48 | 2525.30 | BTC/USD |
| ETH | 1543.97 | 90.279 | ETH/USD |
| WTI | 80.50 | 2.936 | CLG27 |
| USDJPY | 161.68 | 0.7716 | USDJPY |
| SPX | 7372.00 | 159.65 | ESH27 |
| NASDAQ | 28118.25 | 828.62 | NQH27 |
| DXY | 106.29 | 0.675 | DXY |
| US10Y | 4.98 | 0.0669 | 米10年債利回り |
| VIX | 17.39 | 3.634 | VIX現物 |

価格基準は10資産すべて確保した。

ATR10は昨日の記録から引用した参考値であり、本日取得した正式な参照表ではない。先物の限月も昨日確認された指定限月を継続使用する。

### 3-2. 本日の新規取得データ

| 資産 | 新規確認内容 | データ時点 |
|--------|--------|--------|
| NASDAQ | 3月限清算値28118.25 | 12/18 |
| NASDAQ | 高値28153.25・安値27371 | 12/18 |
| SPX | 3月限NY終盤基準値7372 | 12/18 |
| GOLD | 2月限3677.90 | 12/18 |
| WTI | 2月限80.50 | 12/18途中 |
| BTC | 46407.48 | 12/20 12:15 UTC |
| ETH | 1543.97 | 12/20 18:13 UTC |
| VIX | 17.39 | 12/18終値 |

NASDAQの指定限月価格はCMEの清算値、SPXはCMEのNY16時基準値であり、SPXの正式清算値とは区別する。citeturn479667search1turn479667search11

暗号資産については、実行時刻と完全に一致する価格ではなく、12月20日の時刻付き観測値を採用した。citeturn479667search4turn479667search8

### 3-3. 市場テーマ

| テーマ | 強度 | 影響 |
|--------|--------|--------|
| 米国株の買い戻し | 85 | NASDAQ・SPX上昇 |
| 米追加利上げ観測 | 78 | GOLD下落・DXY上昇 |
| 年末流動性低下 | 85 | 急変・逆行リスク |
| 日銀追加利上げ観測 | 68 | USDJPY下落 |
| 暗号資産の反発一服 | 73 | BTC・ETHの上値抑制 |
| 原油供給不安 | 72 | WTI方向不安定 |
| VIX低下 | 76 | 株式市場を支援 |

12月18日の米国株式市場では主要3指数が1%以上上昇し、NASDAQ総合は3営業日で7.7%上昇した。一方、米国の追加金融引き締め観測は残っている。citeturn941218news34

現在の市場は、金融緩和による全面的なリスクオンというより、売られすぎた株式の買い戻しと高金利が併存する状態と判断する。

### 3-4. クロスアセット評価

| 組み合わせ | 整合性 | 解釈 |
|--------|--------|--------|
| NASDAQ上昇・VIX低下 | 高い | 株式買い戻し継続 |
| GOLD下落・DXY上昇 | 高い | 金融引き締め観測 |
| US10Y上昇・GOLD下落 | 高い | 金の保有機会費用上昇 |
| USDJPY下落・DXY上昇 | 中程度 | 日銀固有要因 |
| BTC下落・NASDAQ上昇 | 低い | 暗号資産固有の需給悪化 |

特に最後の組み合わせが重要である。株式市場の回復だけではBTCの持続的上昇を説明できない。

## 4\. 10資産別判断

### GOLD — B+参考 SELL\_RALLY

金先物は戻り売りを継続する。米金利の高止まりとドル高が同時に作用しており、現在の10資産の中では方向性の説明が比較的明確である。

| 項目 | 設定 |
|--------|--------|
| 指定限月 | GCG27 |
| 基準価格 | 3677.90 |
| Entry | 3680～3700 |
| SL | 3820 |
| TP1 | 3480 |
| TP2 | 3390 |
| RR | 1.62 |
| 中点SL幅 | 130 |
| 参考ATR10 | 107.33 |
| 主観勝率 | 62% |
| expected\_r | \+0.48 |
| 想定MAE | 0.29R |
| CBS / EMS | 79 / 73 |

無効化：3820超え。

昨日よりEntry・SL・TPを10ドルずつ引き下げた。SL幅の縮小は行っていない。

### BTC — NO\_TRADE

12月19日には47000ドル台を回復したものの、20日には46400ドル付近まで押し戻されている。

| 項目 | 評価 |
|--------|--------|
| 基準価格 | 46407.48 |
| 12/19高値 | 47420.43 |
| 12/20観測安値 | 46272.17 |
| CBS | 62 |
| EMS | 55 |
| MES | 54 |

短期反発の構造自体は残っているが、ETF資金流出と米国市場での需要の弱さが懸念材料となる。citeturn941218news7

CME建玉・basisの十分な確認ができていないため、BTC固有の見送り規則を適用する。

### ETH — B BUY\_PULLBACK

昨日の買い方向への転換を維持する。ただし、1580ドル台で上値が抑えられているため、勝率・期待Rを引き下げる。

| 項目 | 設定 |
|--------|--------|
| 基準価格 | 1543.97 |
| Entry | 1500～1520 |
| SL | 1370 |
| TP1 | 1720 |
| TP2 | 1830 |
| RR | 1.50 |
| 中点SL幅 | 140 |
| 参考ATR10 | 90.279 |
| 主観勝率 | 56% |
| expected\_r | \+0.31 |
| 想定MAE | 0.36R |
| CBS / EMS | 69 / 64 |

無効化：1370割れ。

12月18日の値幅120.79ドルを引き続き考慮し、Entry帯の下端からでも130ドルのSL幅を確保する。

### WTI — NO\_TRADE

CLG27の12月18日観測値80.50ドルを取得した。

供給不安が価格を支える一方、米国原油価格の上昇継続は確認できていない。供給ショックに対する追随買いは避ける。

| 項目 | 評価 |
|--------|--------|
| CBS | 56 |
| EMS | 52 |
| MES | 55 |
| NO\_TRADEスコア | 73 |

供給リスクの後退と需要要因のどちらが支配的になるかを確認する。

### USDJPY — B+参考 SELL\_REVERSAL

日銀利上げの遅延効果を観察する。日銀発表後には一時160.75円まで円高が進んだが、その後161.68円付近まで戻した。citeturn941218news34

| 項目 | 設定 |
|--------|--------|
| 基準価格 | 161.68 |
| Entry | 161.80～162.10 |
| SL | 163.30 |
| TP1 | 159.80 |
| TP2 | 158.40 |
| RR | 1.59 |
| 中点SL幅 | 1.35 |
| 参考ATR10 | 0.7716 |
| 主観勝率 | 56% |
| expected\_r | \+0.31 |
| 想定MAE | 0.37R |
| CBS / EMS | 71 / 64 |

無効化：163.30超え。

前営業日の参考値幅1.093円に対して、Entry帯上端から1.20円のSL幅を確保した。

Entry未到達による不参加確率はexpected\_rから控除していない。

### SPX — B+参考 BUY\_PULLBACK

CMEの3月限NY終盤基準値7372を確認したため、昨日の旧基準価格7260.75からEntry帯を引き上げる。

| 項目 | 設定 |
|--------|--------|
| 指定限月 | ESH27 |
| 基準価格 | 7372 |
| Entry | 7300～7340 |
| SL | 7100 |
| TP1 | 7650 |
| TP2 | 7800 |
| RR | 1.50 |
| 中点SL幅 | 220 |
| 参考ATR10 | 159.65 |
| 主観勝率 | 60% |
| expected\_r | \+0.44 |
| 想定MAE | 0.30R |
| CBS / EMS | 77 / 71 |

無効化：7100割れ。

株式市場の買い戻しが一部の大型テクノロジー株だけに集中していない点を評価する。

### NASDAQ — B+参考 BUY\_PULLBACK

**本日の最優先観察候補。**

昨日まで未確認だったNQH27の12月18日清算値28118.25をCMEから取得した。

同日の高安値幅は782.25ポイントで、昨日の参考ATR10である828.62を下回る。

| 項目 | 設定 |
|--------|--------|
| 指定限月 | NQH27 |
| 基準価格 | 28118.25 |
| Entry | 27800～28000 |
| SL | 26800 |
| TP1 | 29600 |
| TP2 | 30500 |
| RR | 1.55 |
| 中点SL幅 | 1100 |
| 参考ATR10 | 828.62 |
| 主観勝率 | 64% |
| expected\_r | \+0.56 |
| 想定MAE | 0.28R |
| CBS / EMS | 84 / 78 |

無効化：26800割れ。

昨日のEntry帯から400ポイント引き上げた。これは現物NASDAQ指数との混同ではなく、指定限月の清算値取得に伴う修正である。

成行参加規則を適用する前提で期待Rを評価した。

### DXY — B+参考 BUY\_PULLBACK

ドル指数は106.29付近。米国の追加利上げ観測とドル高基調を評価する。

| 項目 | 設定 |
|--------|--------|
| Entry | 106.00～106.20 |
| SL | 105.15 |
| TP1 | 107.55 |
| TP2 | 108.10 |
| RR | 1.53 |
| 中点SL幅 | 0.95 |
| 参考ATR10 | 0.675 |
| 主観勝率 | 58% |
| expected\_r | \+0.38 |
| 想定MAE | 0.34R |
| CBS / EMS | 74 / 68 |

無効化：105.15割れ。

### US10Y — B+参考 BUY\_PULLBACK

米10年債利回りの5%突破を観察する。

| 項目 | 設定 |
|--------|--------|
| 基準価格 | 4.98 |
| Entry | 4.94～4.96 |
| SL | 4.85 |
| TP1 | 5.11 |
| TP2 | 5.20 |
| RR | 1.60 |
| 中点SL幅 | 0.10 |
| 参考ATR10 | 0.0669 |
| 主観勝率 | 57% |
| expected\_r | \+0.34 |
| 想定MAE | 0.35R |
| CBS / EMS | 73 / 67 |

無効化：4.85%割れ。

BUYは債券価格ではなく、利回り上昇方向を意味する。

### VIX — B SELL\_RALLY

12月18日の終値17.39を新規確認した。

すでに大幅なボラティリティ低下が発生しているため、現在値からの追加下落より、一時的な上昇後の再低下を観察する。

| 項目 | 設定 |
|--------|--------|
| Entry | 19.50～20.50 |
| SL | 24.50 |
| TP1 | 14.00 |
| TP2 | 12.50 |
| RR | 1.33 |
| 中点SL幅 | 4.50 |
| 参考ATR10 | 3.634 |
| 主観勝率 | 53% |
| expected\_r | \+0.17 |
| 想定MAE | 0.42R |
| CBS / EMS | 64 / 60 |

無効化：24.50超え。

## 5\. A級候補

該当なし。

NASDAQ・GOLDがA級に近い。

| A級条件 | NASDAQ | GOLD |
|--------|--------|--------|
| CBS ≥75 | 84 | 79 |
| EMS ≥65 | 78 | 73 |
| expected\_r ≥0.45 | 0.56 | 0.48 |
| RR ≥1.2 | 1.55 | 1.62 |
| MAE ≤0.25R | 0.28R | 0.29R |
| 最終判定 | B | B |

A級にしない主な理由は想定MAEである。ATR10参照表の取得失敗だけを理由とした格下げではない。

## 6\. B級監視候補

| 優先 | 資産 | 方向 | Entry | SL | TP1 |
|--------|--------|--------|--------|--------|--------|
| 1 | NASDAQ | BUY | 27800～28000 | 26800 | 29600 |
| 2 | GOLD | SELL | 3680～3700 | 3820 | 3480 |
| 3 | SPX | BUY | 7300～7340 | 7100 | 7650 |
| 4 | ETH | BUY | 1500～1520 | 1370 | 1720 |
| 5 | DXY | BUY | 106.00～106.20 | 105.15 | 107.55 |
| 6 | USDJPY | SELL | 161.80～162.10 | 163.30 | 159.80 |
| 7 | US10Y | BUY | 4.94～4.96 | 4.85 | 5.11 |
| 8 | VIX | SELL | 19.50～20.50 | 24.50 | 14.00 |

B+参考条件を満たすのはNASDAQ、GOLD、SPX、DXY、USDJPY、US10Yの6資産。最新較正係数が未確認のため、生の主観勝率を用いた参考分類とする。

各B級候補のrisk\_pctは0.25%。日次合計上限は0.50%。

NASDAQとSPXは相関が高く、GOLDの売りとDXY・US10Yの買いにも共通の金利要因がある。シグナル数と独立した取引機会の数は区別する。

## 7\. 触らない資産

| 資産 | 見送り理由 | 再評価条件 |
|--------|--------|--------|
| BTC | ETF・CME根拠不足 | 現物需要と価格上昇の整合 |
| WTI | 供給・需要要因の競合 | 指定限月の方向確立 |

ロット制約や損失金額を理由とした見送りは行っていない。

## 8\. 後日検証ポイント

### SL幅・RR確認

| 資産 | 参考ATR10 | 最短SL幅 | 中点SL幅 | TP1距離 | RR |
|--------|--------|--------|--------|--------|--------|
| GOLD | 107.33 | 120 | 130 | 210 | 1.62 |
| ETH | 90.279 | 130 | 140 | 210 | 1.50 |
| USDJPY | 0.7716 | 1.20 | 1.35 | 2.15 | 1.59 |
| SPX | 159.65 | 200 | 220 | 330 | 1.50 |
| NASDAQ | 828.62 | 1000 | 1100 | 1700 | 1.55 |
| DXY | 0.675 | 0.85 | 0.95 | 1.45 | 1.53 |
| US10Y | 0.0669 | 0.09 | 0.10 | 0.16 | 1.60 |
| VIX | 3.634 | 4.00 | 4.50 | 6.00 | 1.33 |

8件すべてについて昨日の参考ATR10以上のSL幅を確保した。ただし、本日更新された正式ATR10との適合は未確認である。

### 今週のイベントリスク

| 日付 | イベント・要因 | 影響資産 |
|--------|--------|--------|
| 12/21 | 週明けのポジション調整 | 全資産 |
| 12/23 | 米GDP・PCE関連指標の予定 | 株式・金利・ドル・金 |
| 12/24 | クリスマス前の短縮取引 | 通常市場 |
| 12/25 | クリスマス休場 | 通常市場 |
| 年末 | 暗号資産オプション満期 | BTC・ETH |

米経済指標については市場レポートの予定情報に基づくもので、公式発表カレンダーとの照合は未完了。citeturn941218search13turn941218news0

### 研究上の検証仮説

本日は特に、NASDAQの上昇が暗号資産へ波及するか、それとも両者の乖離が継続するかを重視する。

| 仮説 | 検証対象 |
|--------|--------|
| 株式買い戻し継続 | NQH27の29600方向 |
| 株高の広がり | ESH27の7650方向 |
| 高金利による金下落 | GCG27の3480方向 |
| ETHの相対強度維持 | ETH/USDの1720方向 |
| 日銀利上げの遅延効果 | USDJPYの159.80方向 |

時間決済は5営業日を基本とする。通常市場では12月25日の休場を考慮し、12月28日を参考決済日とする。

### データ取得記録

| 取得先 | 結果 |
|--------|--------|
| url日付付きATR10 CSVhttps://raw.githubusercontent.com/Tadaim2tk/tactical-swing-os/main/data/atr10_reference.csv?d=20261221 | Internal Error |
| url日付なしATR10 CSVhttps://raw.githubusercontent.com/Tadaim2tk/tactical-swing-os/main/data/atr10_reference.csv | Internal Error |
| GitHub直接取得手段の探索 | 該当取得機能を特定できず |
| 市場横断Web検索 | 成功 |
| 暗号資産価格履歴の追加検索 | 成功 |
| 指定限月先物の追加検索 | 成功 |

主要情報源：

- urlCME — NASDAQ先物清算値https://www.cmegroup.com/markets/equities/nasdaq/e-mini-nasdaq-100/settlements?videoId=6374964850112
- urlCME — 株価指数先物基準価格https://www.cmegroup.com/markets/fixing-price?tabs=20
- urlReuters — 12月18日世界市場https://www.reuters.com/world/china/global-markets-global-markets-2026-12-18/
- urlYahoo Finance — BTC価格履歴https://finance.yahoo.com/quote/BTC-USD/history/
- urlChartExchange — ETH価格履歴https://chartexchange.com/symbol/crypto-ethusd/historical
- url12月18日市場集計https://digest.quantmarketsresearch.com/markets-daily-digest-2026-12-18/

## 9\. Obsidian保存用Observation Draft

```markdown
# TSO Observation — 2026-12-21

model: GPT-6.2 Sol
mode: NORMAL_DEFENSIVE
regime: MIXED
market_leader: NASDAQ

atr_table: unavailable
atr_fallback: previous_observation
atr_reference_date: 2026-12-17

A_count: 0
B_count: 8
B_plus_reference_count: 6
NO_TRADE_count: 2
daily_risk_limit_pct: 0.50

## Priority
NASDAQ BUY
GOLD SELL
SPX BUY
ETH BUY

## Market observations
NQH27 settlement: 28118.25
NQH27 daily range: 782.25
ESH27 NY fixing: 7372
GCG27 settlement: 3677.90
BTC observed: 46407.48
ETH observed: 1543.97
VIX Friday close: 17.39
US10Y: 4.98
DXY: 106.29

## Changes
NASDAQ entry midpoint: 27500 to 27900
SPX entry midpoint: 7260 to 7320
ETH conviction: reduced
GOLD conviction: increased
BTC: NO_TRADE maintained

## Infrastructure
fresh_web_search: success
github_raw_dated: failed
github_raw_plain: failed
github_direct: not_completed
ledger_retrieval: not_completed
previous_chat_log: available
external_write: false

## Quality
reference_price_coverage: 10/10
fresh_atr_coverage: 0/10
fallback_atr_coverage: 10/10
directional_signals: 8
fallback_atr_floor_compliant: 8/8
invalidation_targets: 9
invalidation_unknown: 1
calibration_verified: false

## Research
株式買い戻しと暗号資産の乖離。
指定限月の価格取得によるEntry帯修正。
高金利と株高の併存。
クリスマス前の流動性低下とMAE拡大。
```

## 10\. TSO\_LOG

### CSV

```csv
date,signal_id,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,rr,win_prob,expected_r,tq_score,opp_score,no_trade_score,risk_pct,regime,ems,ffs,cds,ias,cbs,mes,invalidation,verification_target,verified_status
2026-12-21,20261221_GOLD_SELL_RALLY,GOLD,SELL,B,RALLY,3680,3700,3820,3480,3390,1.62,0.62,0.48,79,82,30,0.25,MIXED,73,76,79,70,79,72,above_3820_rates_reversal,GCG27_5D,partially_verified
2026-12-21,20261221_BTC_NONE_NO_TRADE,BTC,NONE,NO_TRADE,NO_TRADE,,,,,,,,,60,57,71,,MIXED,55,50,62,58,62,54,ETF_CME_confirmation_insufficient,BTCUSD_SPOT_5D,partially_verified
2026-12-21,20261221_ETH_BUY_PULLBACK,ETH,BUY,B,PULLBACK,1500,1520,1370,1720,1830,1.50,0.56,0.31,69,72,43,0.25,MIXED,64,65,70,65,69,64,below_1370_recovery_failure,ETHUSD_SPOT_5D,partially_verified
2026-12-21,20261221_WTI_NONE_NO_TRADE,WTI,NONE,NO_TRADE,NO_TRADE,,,,,,,,,54,50,73,,MIXED,52,55,52,50,56,55,supply_demand_conflict,CLG27_5D,partially_verified
2026-12-21,20261221_USDJPY_SELL_REVERSAL,USDJPY,SELL,B,REVERSAL,161.8,162.1,163.3,159.8,158.4,1.59,0.56,0.31,71,72,44,0.25,MIXED,64,63,70,72,71,66,above_163.3_post_BOJ_reversal,USDJPY_SPOT_5D,partially_verified
2026-12-21,20261221_SPX_BUY_PULLBACK,SPX,BUY,B,PULLBACK,7300,7340,7100,7650,7800,1.50,0.60,0.44,77,80,32,0.25,RISK_ON,71,70,79,72,77,74,below_7100_holiday_liquidity,ESH27_5D,partially_verified
2026-12-21,20261221_NASDAQ_BUY_PULLBACK,NASDAQ,BUY,B,PULLBACK,27800,28000,26800,29600,30500,1.55,0.64,0.56,84,87,25,0.25,RISK_ON,78,75,85,78,84,79,below_26800_tech_reversal,NQH27_5D,partially_verified
2026-12-21,20261221_DXY_BUY_PULLBACK,DXY,BUY,B,PULLBACK,106,106.2,105.15,107.55,108.1,1.53,0.58,0.38,74,76,38,0.25,MIXED,68,71,73,66,74,69,below_105.15_policy_repricing,DXY_INDEX_5D,partially_verified
2026-12-21,20261221_US10Y_BUY_PULLBACK,US10Y,BUY,B,PULLBACK,4.94,4.96,4.85,5.11,5.2,1.60,0.57,0.34,72,74,40,0.25,MIXED,67,71,72,66,73,68,below_4.85_yield_reversal,US10Y_YIELD_5D,partially_verified
2026-12-21,20261221_VIX_SELL_RALLY,VIX,SELL,B,RALLY,19.5,20.5,24.5,14,12.5,1.33,0.53,0.17,63,64,51,0.25,RISK_ON,60,61,66,62,64,63,above_24.5_volatility_reversal,VIX_INDEX_5D,partially_verified
```

### JSON

```json
{
  "date": "2026-12-21",
  "model": "GPT-6.2 Sol",
  "mode": "NORMAL_DEFENSIVE",
  "regime": "MIXED",
  "market_leader": "NASDAQ",
  "atr_table": {
    "status": "unavailable",
    "fallback": "previous_observation",
    "fallback_as_of": "2026-12-17"
  },
  "counts": {
    "A": 0,
    "B": 8,
    "B_plus_reference_subset": 6,
    "NO_TRADE": 2,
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
    ["2026-12-21","20261221_GOLD_SELL_RALLY","GOLD","SELL","B","RALLY",3680,3700,3820,3480,3390,1.62,0.62,0.48,79,82,30,0.25,"MIXED",73,76,79,70,79,72,"above_3820_rates_reversal","GCG27_5D","partially_verified"],
    ["2026-12-21","20261221_BTC_NONE_NO_TRADE","BTC","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,60,57,71,null,"MIXED",55,50,62,58,62,54,"ETF_CME_confirmation_insufficient","BTCUSD_SPOT_5D","partially_verified"],
    ["2026-12-21","20261221_ETH_BUY_PULLBACK","ETH","BUY","B","PULLBACK",1500,1520,1370,1720,1830,1.50,0.56,0.31,69,72,43,0.25,"MIXED",64,65,70,65,69,64,"below_1370_recovery_failure","ETHUSD_SPOT_5D","partially_verified"],
    ["2026-12-21","20261221_WTI_NONE_NO_TRADE","WTI","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,54,50,73,null,"MIXED",52,55,52,50,56,55,"supply_demand_conflict","CLG27_5D","partially_verified"],
    ["2026-12-21","20261221_USDJPY_SELL_REVERSAL","USDJPY","SELL","B","REVERSAL",161.8,162.1,163.3,159.8,158.4,1.59,0.56,0.31,71,72,44,0.25,"MIXED",64,63,70,72,71,66,"above_163.3_post_BOJ_reversal","USDJPY_SPOT_5D","partially_verified"],
    ["2026-12-21","20261221_SPX_BUY_PULLBACK","SPX","BUY","B","PULLBACK",7300,7340,7100,7650,7800,1.50,0.60,0.44,77,80,32,0.25,"RISK_ON",71,70,79,72,77,74,"below_7100_holiday_liquidity","ESH27_5D","partially_verified"],
    ["2026-12-21","20261221_NASDAQ_BUY_PULLBACK","NASDAQ","BUY","B","PULLBACK",27800,28000,26800,29600,30500,1.55,0.64,0.56,84,87,25,0.25,"RISK_ON",78,75,85,78,84,79,"below_26800_tech_reversal","NQH27_5D","partially_verified"],
    ["2026-12-21","20261221_DXY_BUY_PULLBACK","DXY","BUY","B","PULLBACK",106,106.2,105.15,107.55,108.1,1.53,0.58,0.38,74,76,38,0.25,"MIXED",68,71,73,66,74,69,"below_105.15_policy_repricing","DXY_INDEX_5D","partially_verified"],
    ["2026-12-21","20261221_US10Y_BUY_PULLBACK","US10Y","BUY","B","PULLBACK",4.94,4.96,4.85,5.11,5.2,1.60,0.57,0.34,72,74,40,0.25,"MIXED",67,71,72,66,73,68,"below_4.85_yield_reversal","US10Y_YIELD_5D","partially_verified"],
    ["2026-12-21","20261221_VIX_SELL_RALLY","VIX","SELL","B","RALLY",19.5,20.5,24.5,14,12.5,1.33,0.53,0.17,63,64,51,0.25,"RISK_ON",60,61,66,62,64,63,"above_24.5_volatility_reversal","VIX_INDEX_5D","partially_verified"]
  ],
  "invalidation_check": {
    "20261220_GOLD_SELL_RALLY": "not_fired",
    "20261220_ETH_BUY_PULLBACK": "not_fired",
    "20261217_WTI_SELL_RALLY": "unknown",
    "20261220_USDJPY_SELL_REVERSAL": "not_fired",
    "20261220_SPX_BUY_PULLBACK": "not_fired",
    "20261220_NASDAQ_BUY_PULLBACK": "not_fired",
    "20261220_DXY_BUY_PULLBACK": "not_fired",
    "20261220_US10Y_BUY_PULLBACK": "not_fired",
    "20261220_VIX_SELL_RALLY": "not_fired"
  },
  "b_plus_reference_assets": [
    "NASDAQ",
    "GOLD",
    "SPX",
    "DXY",
    "USDJPY",
    "US10Y"
  ],
  "quality": {
    "fresh_web_search": true,
    "github_raw_dated_success": false,
    "github_raw_plain_success": false,
    "github_direct_fetch_success": false,
    "signal_ledger_retrieved": false,
    "previous_chat_log_available": true,
    "reference_prices_available": 10,
    "fresh_atr10_available": 0,
    "fallback_atr10_available": 10,
    "directional_signals": 8,
    "rr_arithmetic_checked": 8,
    "fallback_atr_floor_compliant": 8,
    "previous_day_range_complete": false,
    "invalidation_complete": false,
    "calibration_verified": false,
    "external_write": false,
    "log_rows": 10,
    "columns_per_row": 28
  }
}
```

---

## 実行結果・残存課題

| 項目 | 結果 |
|--------|--------|
| 新規Web検索 | 成功 |
| 基準価格取得 | 10/10 |
| 最新ATR10取得 | 失敗 |
| 前回ATR10による代替 | 10/10 |
| NASDAQ指定限月清算値 | 取得成功 |
| SPX指定限月NY基準値 | 取得成功 |
| 方向あり判断 | 8件 |
| 参考ATR10下限適合 | 8/8 |
| TSO\_LOG | 10資産出力 |
| CSV列数 | 28列・目視確認 |
| GitHub台帳再取得 | 未完了 |
| 外部保存 | 未実施 |

本日はATR10原本の取得ができなかったため、昨日の参考ATR10を推定SLの基礎として利用した。GitHub台帳の再取得、全資産の前営業日高安値確認、旧WTI限月の無効化判定、最新較正係数の確認も未完了である。RR・CSV列数は手計算と目視による確認で、プログラム検算は実施していない。

**市場データの部分欠損による出力停止は行わず、10資産分のTSO\_LOGを継続記録した。恒久的な運用ルール変更は行っていない。**
