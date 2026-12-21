<!-- source: ChatGPT会話「TSO Daily Signal Log v2」定時実行 2026-12-22 07:00 JST -->
<!-- transport: read_thread truncated at 20000 chars; remaining visible text from ChatGPT browser, table formatting reconstructed, original Markdown incomplete -->
<!-- archived_at: 2026-12-21T23:00:26Z / chars: 20323 / 値は無修正 -->

# Tactical Swing OS｜2026年12月22日（火）

実行モデル：GPT-6.2 Sol
適用仕様：changelog(25)
運用モード：通常寄り防御
市場レジーム：MIXED
本日の市場の主役：US10Y

atr\_table: as\_of=2026-12-18
atr\_table\_updated: 2026-12-21T13:29:22Z

**本日はGitHubからATR10参照表の直接取得に成功した。10資産すべてのATR10および先物4資産の指定限月を確認済み。** 従来のraw URL経由では取得できなかったが、GitHub接続経由で原本を取得できた。

## 1\. 本日の結論

米国株の買い戻しが続く一方、暗号資産の下落が加速している。米10年債利回りは5%付近まで上昇しており、株式市場の反発と金融環境の引き締まりが併存する。

本日はGOLDの戻り売りを最上位に変更する。NASDAQ・SPXの買い方向は維持するが、ETHは昨日の買い判断から売り方向へ転換する。

| 資産 | 方向 | 判定 | 主観勝率 | 期待R |
|--------|--------|--------|--------|--------|
| GOLD | SELL | A | 65% | \+0.59 |
| BTC | NONE | NO\_TRADE | — | — |
| ETH | SELL | B+ | 59% | \+0.41 |
| WTI | NONE | NO\_TRADE | — | — |
| USDJPY | SELL | B+ | 57% | \+0.36 |
| SPX | BUY | B+ | 58% | \+0.36 |
| NASDAQ | BUY | B+ | 61% | \+0.47 |
| DXY | BUY | B+ | 55% | \+0.28 |
| US10Y | BUY | B+ | 61% | \+0.48 |
| VIX | NONE | NO\_TRADE | — | — |

- **A級：1件**
- B級：6件（B+観察候補6件）
- NO\_TRADE：3件
- 最大日次リスク：0.50%

優先順位はGOLD、US10Y、NASDAQ、ETH。

GOLDを本日の第一候補とする。株式市場の反発に対して金が下落を続けていること、金利上昇との整合性が高いことを評価した。

私は金融アドバイザーではありません。以下はTSOの研究・検証用判断であり、勝率や期待Rはモデルの主観推定である。

## 2\. 前回判断の簡易検証

12月21日の方向あり判断8件と、継続検証対象のWTIを確認する。

| 資産 | 前回方向 | 無効化水準 | 確認価格 | 判定 |
|--------|--------|--------|--------|--------|
| GOLD | SELL | 3820超 | 3662.60 | unknown |
| ETH | BUY | 1370割れ | 1490.14 | unknown |
| WTI | SELL（12/17） | 84.50超 | 旧限月未確認 | unknown |
| USDJPY | SELL | 163.30超 | 161.50～161.82 | unknown |
| SPX | BUY | 7100割れ | 7404 | unknown |
| NASDAQ | BUY | 26800割れ | 夜間安値27988.75 | unknown |
| DXY | BUY | 105.15割れ | 106.18 | unknown |
| US10Y | BUY | 4.85割れ | 4.997 | unknown |
| VIX | SELL | 24.50超 | 17.34～17.71 | unknown |

NASDAQについては指定限月の夜間安値まで取得できたが、その後の全セッションの高安値は未確認。その他の資産も観測価格では無効化水準への到達は確認されていないものの、全期間の価格経路が不足しているためunknownとする。

invalidation\_check: 20261221\_GOLD\_SELL\_RALLY=unknown, 20261221\_ETH\_BUY\_PULLBACK=unknown, 20261217\_WTI\_SELL\_RALLY=unknown, 20261221\_USDJPY\_SELL\_REVERSAL=unknown, 20261221\_SPX\_BUY\_PULLBACK=unknown, 20261221\_NASDAQ\_BUY\_PULLBACK=unknown, 20261221\_DXY\_BUY\_PULLBACK=unknown, 20261221\_US10Y\_BUY\_PULLBACK=unknown, 20261221\_VIX\_SELL\_RALLY=unknown

前回のETH買い判断は無効化発動とは別に、価格構造の悪化を理由として本日売り方向へ変更する。

## 3\. 市場全体の前提

### 3-1. ATR10原本取得結果

取得元：urlGitHub・ATR10参照表https://github.com/Tadaim2tk/tactical-swing-os/blob/main/data/atr10_reference.csv

| 資産 | 表の終値 | ATR10 | ATR比率 | as\_of |
|--------|--------|--------|--------|--------|
| GOLD | 3677.90 | 99.55 | 2.71% | 12/18 |
| BTC | 46406.30 | 2065.30 | 4.45% | 12/20 |
| ETH | 1540.16 | 83.042 | 5.39% | 12/20 |
| WTI | 80.69 | 2.822 | 3.50% | 12/18 |
| USDJPY | 161.496 | 0.840 | 0.52% | 12/18 |
| SPX | 7372.00 | 151.46 | 2.05% | 12/18 |
| NASDAQ | 28118.20 | 766.10 | 2.72% | 12/18 |
| DXY | 106.29 | 0.675 | 0.64% | 12/18 |
| US10Y | 4.979 | 0.0609 | 1.22% | 12/18 |
| VIX | 17.39 | 3.642 | 20.94% | 12/18 |

先物指定限月はGCG27、CLG27、ESH27、NQH27で確定した。

### 3-2. 本日新規取得した市場価格

| 資産 | 観測価格 | 表の終値比 | データ時点 |
|--------|--------|--------|--------|
| GOLD | 3662.60 | \-0.42% | 12/21 米早朝 |
| BTC | 44765 | \-3.54% | 12/21 |
| ETH | 1490.14 | \-3.25% | 12/21 |
| WTI | 80.42 | \-0.33% | 12/21 18:16 JST |
| USDJPY | 161.50 | 0.00% | 12/21 |
| SPX | 7404.00 | \+0.43% | 12/21 06:22 ET |
| NASDAQ | 28277.75 | \+0.57% | 12/21 06:22 ET |
| DXY | 106.18 | \-0.10% | 12/21 |
| US10Y | 4.997 | \+1.8bp | 12/21 米寄り前 |
| VIX | 17.34 | \-0.29% | 12/21 08:31 ET |

GOLDはCMEの2月限価格を採用した。NASDAQ・SPXは3月限を明示する価格情報を採用している。WTIも2月限の観測値を採用した。

出典：urlCME GOLDhttps://www.cmegroup.com/markets/metals/precious/gold/calendar?videoId=6363595760112、urlNQH27・ESH27価格情報https://ponotrading.com/blog/rth-market-prep-december-21-2026-nqh27-held-over-fridays-full-session-high-overnight、urlReuters 為替・BTChttps://www.reuters.com/world/africa/dollar-off-highs-supported-traders-prepare-stand-down-holidays-2026-12-21/、urlVossReport ETHhttps://www.vossreport.com/briefs/2026-12-21-morning-market-brief、url米市場寄り前データhttps://wiseview.ai/news/pre-market-report-2026-12-21。

米国市場12月21日の全資産の確定終値は揃っていない。上記は取得できた時刻付き観測値であり、同一時刻の価格ではない。

### 3-3. 市場テーマ

| テーマ | 強度 | 前日比 |
|--------|--------|--------|
| 米金融引き締め観測 | 86 | 強化 |
| 暗号資産の需給悪化 | 87 | 強化 |
| 米国株買い戻し | 80 | 継続 |
| GOLD売り圧力 | 85 | 強化 |
| 年末流動性低下 | 89 | 強化 |
| 円買い・介入警戒 | 70 | 継続 |
| 原油供給不安 | 76 | 強化 |

米国株は先週末までの3営業日で大幅に反発した。対照的にBTCは45000ドルを割り込む観測値が出ている。

米国では2027年の追加利上げが意識されており、12月23日のPCE物価指数が次の重要材料となる。

出典：urlXTB市場分析 12/21https://www.xtb.com/cy/market-analysis/news-and-research/morning-wrap-the-best-run-on-wall-street-since-april-2025-21-12-2026、urlReuters 12/21https://www.reuters.com/world/africa/dollar-off-highs-supported-traders-prepare-stand-down-holidays-2026-12-21/。

### 3-4. クロスアセットの方向性

| 資産 | 下落圧力 | 上昇圧力 | 優勢方向 |
|--------|--------|--------|--------|
| GOLD | 85 | 32 | SELL |
| BTC | 83 | 38 | SELL寄り |
| ETH | 80 | 40 | SELL |
| WTI | 57 | 62 | 拮抗 |
| USDJPY | 70 | 60 | SELL |
| SPX | 43 | 76 | BUY |
| NASDAQ | 46 | 82 | BUY |
| DXY | 48 | 69 | BUY |
| US10Y | 35 | 83 | BUY |
| VIX | 59 | 56 | 拮抗 |

数値は市場情報からの主観スコアであり、実測確率ではない。

## 4\. 10資産別判断

### GOLD — A｜SELL\_RALLY

本日の第一候補。

金利上昇と金価格下落の関係が継続している。ドル指数が小幅下落しているにもかかわらず金が弱いことから、ドル高以外の売り圧力も強いと判断する。

WSJは12月21日に金先物の続落を報じている。ただし同記事の12月限価格は今回のEntry設定には使用しない。

| 項目 | 設定 |
|--------|--------|
| 指定限月 | GCG27 |
| 基準価格 | 3662.60 |
| Entry | 3660～3680 |
| SL | 3790 |
| TP1 | 3470 |
| TP2 | 3370 |
| RR | 1.67 |
| ATR10 | 99.55 |
| 最短SL幅 | 110 |
| 主観勝率 | 65% |
| expected\_r | \+0.59 |
| 想定MAE | 0.24R |
| CBS / EMS | 85 / 80 |
| risk\_pct | 0.50% |

無効化：3790超え。

米PCE発表前に保有状況を再評価する。金利低下を伴う金価格の急反発は警戒材料となる。

### BTC — NO\_TRADE

BTCは昨日の46400ドル付近から44765ドルまで下落した。株価指数先物の反発に追随できていない。

ETF資金流出が報じられている一方、最新のCME建玉・basisについては十分な確認ができていない。

| 項目 | 評価 |
|--------|--------|
| 基準価格 | 44765 |
| ATR10 | 2065.30 |
| CBS | 69 |
| EMS | 64 |
| MES | 46 |
| NO\_TRADEスコア | 76 |

方向の偏りは下向きだが、BTC固有のMES条件を適用して見送る。

出典：urlBTC資金流出・価格動向https://www.tradingnews.com/news/bitcoin-price-forecast-btc-usd-slides-4-to-45080-as-quantum-fear-bites-51500-usd-target-in-play。

### ETH — B+｜SELL\_RALLY

**昨日のBUYからSELLへ変更する。**

昨日の買い判断は反発後の押し目形成を想定していた。しかし、1540ドル付近から1490ドルまで下落し、1500ドルを下回る観測値が出た。

短期反発の継続より、戻り売りが優勢になる可能性を高く評価する。

| 項目 | 設定 |
|--------|--------|
| 基準価格 | 1490.14 |
| Entry | 1510～1530 |
| SL | 1640 |
| TP1 | 1330 |
| TP2 | 1230 |
| RR | 1.58 |
| ATR10 | 83.042 |
| 最短SL幅 | 110 |
| 主観勝率 | 59% |
| expected\_r | \+0.41 |
| 想定MAE | 0.32R |
| CBS / EMS | 75 / 70 |
| risk\_pct | 0.25% |

無効化：1640超え。

昨日の買い判断がSLに到達したと認定したわけではない。新規判断として価格構造の変化を記録する。

### WTI — NO\_TRADE

原油供給に関する地政学的リスクが残る。2月限の価格は80ドル台だが、持続的な上昇トレンドを判断する材料が不足している。

| 項目 | 評価 |
|--------|--------|
| 指定限月 | CLG27 |
| 基準価格 | 80.42 |
| ATR10 | 2.822 |
| CBS | 59 |
| EMS | 56 |
| MES | 58 |
| NO\_TRADEスコア | 71 |

供給ショック直後のmomentum追随は避ける。供給懸念が価格上昇として定着するかを観察する。

### USDJPY — B+｜SELL\_REVERSAL

日銀の金融引き締めと円買い介入への警戒が円安の進行を抑える可能性がある。

ただし、米国金利の上昇はドル円の下落を妨げるため、強い売り判断にはしない。

| 項目 | 設定 |
|--------|--------|
| 基準価格 | 161.50 |
| Entry | 161.70～162.00 |
| SL | 163.20 |
| TP1 | 159.70 |
| TP2 | 158.30 |
| RR | 1.59 |
| ATR10 | 0.840 |
| 最短SL幅 | 1.20 |
| 主観勝率 | 57% |
| expected\_r | \+0.36 |
| 想定MAE | 0.34R |
| CBS / EMS | 72 / 65 |
| risk\_pct | 0.25% |

無効化：163.20超え。

Entry未到達による不参加確率はexpected\_rから控除していない。

### SPX — B+｜BUY\_PULLBACK

3月限ESH27は前営業日の高値7383.75を上回る価格を記録した。買い戻しの継続を評価する。

一方で米金利5%接近とPCE発表が上昇継続の障害になる。

| 項目 | 設定 |
|--------|--------|
| 指定限月 | ESH27 |
| 基準価格 | 7404 |
| Entry | 7340～7380 |
| SL | 7150 |
| TP1 | 7680 |
| TP2 | 7850 |
| RR | 1.52 |
| ATR10 | 151.46 |
| 最短SL幅 | 190 |
| 主観勝率 | 58% |
| expected\_r | \+0.36 |
| 想定MAE | 0.33R |
| CBS / EMS | 75 / 68 |
| risk\_pct | 0.25% |

無効化：7150割れ。

### NASDAQ — B+｜BUY\_PULLBACK

NQH27は前営業日の高値28153.25を突破し、夜間高値28342.25を記録した。

昨日の買い方向を維持する。ただし、米金利上昇と対中AI半導体輸出規制を巡る政策リスクを考慮し、勝率を64%から61%へ引き下げる。

| 項目 | 設定 |
|--------|--------|
| 指定限月 | NQH27 |
| 基準価格 | 28277.75 |
| Entry | 28000～28200 |
| SL | 27000 |
| TP1 | 29800 |
| TP2 | 30700 |
| RR | 1.55 |
| ATR10 | 766.10 |
| 最短SL幅 | 1000 |
| 主観勝率 | 61% |
| expected\_r | \+0.47 |
| 想定MAE | 0.29R |
| CBS / EMS | 82 / 75 |
| risk\_pct | 0.25% |

無効化：27000割れ。

成行参加規則を適用した期待Rであり、Entry未到達による不参加控除は行っていない。

### DXY — B+｜BUY\_PULLBACK

短期的にはドルの利益確定売りが発生している。しかし米国の追加利上げ観測が残るため、押し目買い方向を維持する。

| 項目 | 設定 |
|--------|--------|
| 基準価格 | 106.18 |
| Entry | 105.90～106.10 |
| SL | 105.05 |
| TP1 | 107.45 |
| TP2 | 108.00 |
| RR | 1.53 |
| ATR10 | 0.675 |
| 最短SL幅 | 0.85 |
| 主観勝率 | 55% |
| expected\_r | \+0.28 |
| 想定MAE | 0.39R |
| CBS / EMS | 70 / 63 |
| risk\_pct | 0.25% |

無効化：105.05割れ。

### US10Y — B+｜BUY\_PULLBACK

本日の市場の主役。

米10年債利回りは5%付近まで上昇している。金、ドル、株式の方向性を左右する中心変数として評価する。

| 項目 | 設定 |
|--------|--------|
| 基準価格 | 4.997 |
| Entry | 4.96～4.98 |
| SL | 4.87 |
| TP1 | 5.13 |
| TP2 | 5.22 |
| RR | 1.60 |
| ATR10 | 0.0609 |
| 最短SL幅 | 0.09 |
| 主観勝率 | 61% |
| expected\_r | \+0.48 |
| 想定MAE | 0.28R |
| CBS / EMS | 81 / 77 |
| risk\_pct | 0.25% |

無効化：4.87%割れ。

BUYは債券価格の上昇ではなく、利回り上昇方向を示す。

### VIX — NO\_TRADE

昨日の戻り売り判断を解除する。

株式市場が反発している一方、PCE発表前のヘッジ需要や年末の流動性低下がある。17台からの下落余地に対して上昇リスクが相対的に大きく、方向優位性が低下した。

| 項目 | 評価 |
|--------|--------|
| 基準価格 | 17.34 |
| ATR10 | 3.642 |
| CBS | 56 |
| EMS | 53 |
| NO\_TRADEスコア | 74 |

## 5\. A級候補

### GOLD：戻り売り

| A級条件 | 基準 | 評価 | 合否 |
|--------|--------|--------|--------|
| CBS | 75以上 | 85 | ○ |
| EMS | 65以上 | 80 | ○ |
| expected\_r | 0.45以上 | 0.59 | ○ |
| MAE | 0.25R以下 | 0.24R | ○ |
| RR | 1.2以上 | 1.67 | ○ |
| SL幅 | ATR10以上 | 120 / 99.55 | ○ |

| 発注参考項目 | 設定 |
|--------|--------|
| 方向 | SELL |
| Entry帯 | 3660～3680 |
| Entry中点 | 3670 |
| SL | 3790 |
| TP1 | 3470 |
| TP2 | 3370 |
| リスク配分 | 0.50% |

GOLDはCOMEXの2027年2月限を基準とする。XM等の現物連動CFDとは価格差が生じるため、発注時には同時刻の価格差を確認する必要がある。

なお、想定MAEは主観評価であり、直近全日足の経路から統計的に算出したものではない。

## 6\. B級監視候補

| 優先 | 資産 | 方向 | Entry | SL | TP1 |
|--------|--------|--------|--------|--------|--------|
| 1 | US10Y | BUY | 4.96～4.98 | 4.87 | 5.13 |
| 2 | NASDAQ | BUY | 28000～28200 | 27000 | 29800 |
| 3 | ETH | SELL | 1510～1530 | 1640 | 1330 |
| 4 | USDJPY | SELL | 161.70～162.00 | 163.20 | 159.70 |
| 5 | SPX | BUY | 7340～7380 | 7150 | 7680 |
| 6 | DXY | BUY | 105.90～106.10 | 105.05 | 107.45 |

6件すべてB+観察候補の参考条件を満たす。較正係数の最新値は未確認のため、今回は上方補正なしの生の主観勝率を参考値として使用した。

GOLDに0.50%のリスクを配分した場合、日次リスク枠を使い切る。B級の記帳は独立して継続する。

## 7\. 触らない資産

| 資産 | 理由 | 再評価条件 |
|--------|--------|--------|
| BTC | MES46・CME根拠不足 | ETF需給と価格構造の改善 |
| WTI | 供給ショックと需要要因の競合 | 指定限月の方向確立 |
| VIX | 下落余地と急騰リスクの非対称性 | イベント通過後の構造確認 |

ロット制約・損失金額を理由とした見送りはない。

## 8\. 後日検証ポイント

### SL幅・RR検算

| 資産 | ATR10 | 最短SL幅 | 中点SL幅 | TP1距離 | RR |
|--------|--------|--------|--------|--------|--------|
| GOLD | 99.55 | 110 | 120 | 200 | 1.67 |
| ETH | 83.042 | 110 | 120 | 190 | 1.58 |
| USDJPY | 0.840 | 1.20 | 1.35 | 2.15 | 1.59 |
| SPX | 151.46 | 190 | 210 | 320 | 1.52 |
| NASDAQ | 766.10 | 1000 | 1100 | 1700 | 1.55 |
| DXY | 0.675 | 0.85 | 0.95 | 1.45 | 1.53 |
| US10Y | 0.0609 | 0.09 | 0.10 | 0.16 | 1.60 |

正式ATR10下限への適合：7/7件。

Entry帯の中点だけでなく、SLに最も近い帯の端からもATR10以上の距離を確保した。ただし、12月21日の全日足高安値は揃っていないため、前日値幅がATR10を上回る場合の追加確認は未完了である。

### イベントリスク

| 日付 | イベント | 重要度 |
|--------|--------|--------|
| 12/22 | 米消費者信頼感関連指標 | 中 |
| 12/23 | 米PCE物価指数 | 高 |
| 12/24 | クリスマス前短縮取引 | 高 |
| 12/25 | クリスマス休場 | 高 |
| 年末 | 暗号資産デリバティブ満期 | 高 |

出典：url12月21日週の市場展望https://www.theclosingprint.net/2026/12/sunday-night-stock-futures-2026-12-20/。

経済指標の正確な発表時刻および商品別の短縮取引時刻は公式カレンダーとの照合が未完了。

### 本日の重要検証仮説

| 仮説 | 検証対象 |
|--------|--------|
| 高金利が金の下落を主導する | GCG27の3470方向 |
| ETHの反発構造が崩れた | ETH/USDの1330方向 |
| 株式と暗号資産の乖離が継続する | NQH27上昇・ETH下落 |
| 米10年債利回りが5%を突破する | US10Yの5.13方向 |
| 年末の薄商いがMAEを拡大させる | 全方向あり判断 |

5営業日の時間決済を基本とし、通常市場の参考決済日は12月29日とする。

### データ取得経路の改善

| 取得経路 | 本日の結果 |
|--------|--------|
| 日付付きraw CSV | Internal Error |
| 日付なしraw CSV | Internal Error |
| GitHubブラウザ表示URL | Internal Error |
| GitHub接続によるファイル直接取得 | **成功** |
| 新規Web市場検索 | 成功 |
| 指定限月の確認 | 4/4 |
| ATR10原本取得 | 10/10 |

GitHub直接取得時のファイルSHA：

`a4731d0d7eb8e3a961ee343bfc58274db2283c52`

今回、ATR10参照表の取得障害を代替経路で回避できた。恒久的なタスク設定変更は行っていない。

## 9\. Obsidian保存用Observation Draft

```markdown
# TSO Observation — 2026-12-22

model: GPT-6.2 Sol
mode: NORMAL_DEFENSIVE
regime: MIXED
market_leader: US10Y

atr_table: as_of=2026-12-18
atr_table_updated: 2026-12-21T13:29:22Z
atr_source: github_direct
atr_sha: a4731d0d7eb8e3a961ee343bfc58274db2283c52

A_count: 1
B_count: 6
B_plus_reference_count: 6
NO_TRADE_count: 3
daily_risk_limit_pct: 0.50

## Priority
GOLD SELL A
US10Y BUY B
NASDAQ BUY B
ETH SELL B

## Market observations
GCG27 observed: 3662.60
CLG27 observed: 80.42
ESH27 observed: 7404
NQH27 observed: 28277.75
BTC observed: 44765
ETH observed: 1490.14
USDJPY observed: 161.50
DXY observed: 106.18
US10Y observed: 4.997
VIX observed: 17.34

## Changes
GOLD: B to A
ETH: BUY to SELL
VIX: SELL to NO_TRADE
NASDAQ: BUY maintained
SPX: BUY maintained
BTC: NO_TRADE maintained

## Infrastructure
fresh_web_search: success
github_raw_dated: failed
github_raw_plain: failed
github_browser_url: failed
github_direct_fetch: success
atr_original_available: true
contract_verification: 4/4
ledger_retrieval: not_completed
external_write: false

## Quality
reference_price_coverage: 10/10
atr_reference_coverage: 10/10
directional_signals: 7
atr_floor_compliant: 7/7
invalidation_targets: 9
invalidation_unknown: 9
previous_day_range_complete: false
calibration_verified: false

## Research
米金利5%接近と金価格下落の整合性。
株価指数と暗号資産の方向乖離。
ETH買い判断から売り判断への転換。
年末流動性低下とMAEの関係。
GitHub直接取得によるATR参照経路の復旧。
```

## 10\. TSO\_LOG

### CSV

```csv
date,signal_id,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,rr,win_prob,expected_r,tq_score,opp_score,no_trade_score,risk_pct,regime,ems,ffs,cds,ias,cbs,mes,invalidation,verification_target,verified_status
2026-12-22,20261222_GOLD_SELL_RALLY,GOLD,SELL,A,RALLY,3660,3680,3790,3470,3370,1.67,0.65,0.59,85,87,23,0.50,MIXED,80,82,86,77,85,80,above_3790_PCE_risk,GCG27_5D,partially_verified
2026-12-22,20261222_BTC_NONE_NO_TRADE,BTC,NONE,NO_TRADE,NO_TRADE,,,,,,,,,65,61,76,,RISK_OFF,64,42,70,60,69,46,MES_below_50_CME_unconfirmed,BTCUSD_SPOT_5D,partially_verified
2026-12-22,20261222_ETH_SELL_RALLY,ETH,SELL,B,RALLY,1510,1530,1640,1330,1230,1.58,0.59,0.41,75,78,36,0.25,RISK_OFF,70,68,78,71,75,66,above_1640_recovery_PCE_risk,ETHUSD_SPOT_5D,partially_verified
2026-12-22,20261222_WTI_NONE_NO_TRADE,WTI,NONE,NO_TRADE,NO_TRADE,,,,,,,,,57,55,71,,MIXED,56,58,55,54,59,58,supply_shock_direction_unclear,CLG27_5D,partially_verified
2026-12-22,20261222_USDJPY_SELL_REVERSAL,USDJPY,SELL,B,REVERSAL,161.7,162,163.2,159.7,158.3,1.59,0.57,0.36,72,74,43,0.25,MIXED,65,64,71,73,72,67,above_163.2_PCE_BOJ_risk,USDJPY_SPOT_5D,partially_verified
2026-12-22,20261222_SPX_BUY_PULLBACK,SPX,BUY,B,PULLBACK,7340,7380,7150,7680,7850,1.52,0.58,0.36,75,77,39,0.25,RISK_ON,68,69,77,70,75,72,below_7150_PCE_risk,ESH27_5D,partially_verified
2026-12-22,20261222_NASDAQ_BUY_PULLBACK,NASDAQ,BUY,B,PULLBACK,28000,28200,27000,29800,30700,1.55,0.61,0.47,82,84,31,0.25,RISK_ON,75,73,83,75,82,76,below_27000_PCE_chip_policy_risk,NQH27_5D,partially_verified
2026-12-22,20261222_DXY_BUY_PULLBACK,DXY,BUY,B,PULLBACK,105.9,106.1,105.05,107.45,108,1.53,0.55,0.28,70,72,46,0.25,MIXED,63,67,70,64,70,65,below_105.05_PCE_risk,DXY_INDEX_5D,partially_verified
2026-12-22,20261222_US10Y_BUY_PULLBACK,US10Y,BUY,B,PULLBACK,4.96,4.98,4.87,5.13,5.22,1.60,0.61,0.48,81,83,30,0.25,MIXED,77,79,81,74,81,78,below_4.87_PCE_risk,US10Y_YIELD_5D,partially_verified
2026-12-22,20261222_VIX_NONE_NO_TRADE,VIX,NONE,NO_TRADE,NO_TRADE,,,,,,,,,55,51,74,,EVENT,53,55,57,52,56,54,holiday_PCE_volatility_asymmetry,VIX_INDEX_5D,partially_verified
```

### JSON

```json
{
  "date": "2026-12-22",
  "model": "GPT-6.2 Sol",
  "mode": "NORMAL_DEFENSIVE",
  "regime": "MIXED",
  "market_leader": "US10Y",
  "atr_table": {
    "status": "available",
    "as_of": "2026-12-18",
    "updated_at_utc": "2026-12-21T13:29:22Z",
    "source": "github_direct",
    "sha": "a4731d0d7eb8e3a961ee343bfc58274db2283c52"
  },
  "counts": {
    "A": 1,
    "B": 6,
    "B_plus_reference_subset": 6,
    "NO_TRADE": 3,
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
    ["2026-12-22","20261222_GOLD_SELL_RALLY","GOLD","SELL","A","RALLY",3660,3680,3790,3470,3370,1.67,0.65,0.59,85,87,23,0.50,"MIXED",80,82,86,77,85,80,"above_3790_PCE_risk","GCG27_5D","partially_verified"],
    ["2026-12-22","20261222_BTC_NONE_NO_TRADE","BTC","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,65,61,76,null,"RISK_OFF",64,42,70,60,69,46,"MES_below_50_CME_unconfirmed","BTCUSD_SPOT_5D","partially_verified"],
    ["2026-12-22","20261222_ETH_SELL_RALLY","ETH","SELL","B","RALLY",1510,1530,1640,1330,1230,1.58,0.59,0.41,75,78,36,0.25,"RISK_OFF",70,68,78,71,75,66,"above_1640_recovery_PCE_risk","ETHUSD_SPOT_5D","partially_verified"],
    ["2026-12-22","20261222_WTI_NONE_NO_TRADE","WTI","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,57,55,71,null,"MIXED",56,58,55,54,59,58,"supply_shock_direction_unclear","CLG27_5D","partially_verified"],
    ["2026-12-22","20261222_USDJPY_SELL_REVERSAL","USDJPY","SELL","B","REVERSAL",161.7,162,163.2,159.7,158.3,1.59,0.57,0.36,72,74,43,0.25,"MIXED",65,64,71,73,72,67,"above_163.2_PCE_BOJ_risk","USDJPY_SPOT_5D","partially_verified"],
    ["2026-12-22","20261222_SPX_BUY_PULLBACK","SPX","BUY","B","PULLBACK",7340,7380,7150,7680,7850,1.52,0.58,0.36,75,77,39,0.25,"RISK_ON",68,69,77,70,75,72,"below_7150_PCE_risk","ESH27_5D","partially_verified"],
    ["2026-12-22","20261222_NASDAQ_BUY_PULLBACK","NASDAQ","BUY","B","PULLBACK",28000,28200,27000,29800,30700,1.55,0.61,0.47,82,84,31,0.25,"RISK_ON",75,73,83,75,82,76,"below_27000_PCE_chip_policy_risk","NQH27_5D","partially_verified"],
    ["2026-12-22","20261222_DXY_BUY_PULLBACK","DXY","BUY","B","PULLBACK",105.9,106.1,105.05,107.45,108,1.53,0.55,0.28,70,72,46,0.25,"MIXED",63,67,70,64,70,65,"below_105.05_PCE_risk","DXY_INDEX_5D","partially_verified"],
    ["2026-12-22","20261222_US10Y_BUY_PULLBACK","US10Y","BUY","B","PULLBACK",4.96,4.98,4.87,5.13,5.22,1.60,0.61,0.48,81,83,30,0.25,"MIXED",77,79,81,74,81,78,"below_4.87_PCE_risk","US10Y_YIELD_5D","partially_verified"],
    ["2026-12-22","20261222_VIX_NONE_NO_TRADE","VIX","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,55,51,74,null,"EVENT",53,55,57,52,56,54,"holiday_PCE_volatility_asymmetry","VIX_INDEX_5D","partially_verified"]
  ],
  "invalidation_check": {
    "20261221_GOLD_SELL_RALLY": "unknown",
    "20261221_ETH_BUY_PULLBACK": "unknown",
    "20261217_WTI_SELL_RALLY": "unknown",
    "20261221_USDJPY_SELL_REVERSAL": "unknown",
    "20261221_SPX_BUY_PULLBACK": "unknown",
    "20261221_NASDAQ_BUY_PULLBACK": "unknown",
    "20261221_DXY_BUY_PULLBACK": "unknown",
    "20261221_US10Y_BUY_PULLBACK": "unknown",
    "20261221_VIX_SELL_RALLY": "unknown"
  },
  "b_plus_reference_assets": [
    "US10Y",
    "NASDAQ",
    "ETH",
    "USDJPY",
    "SPX",
    "DXY"
  ],
  "quality": {
    "fresh_web_search": true,
    "github_raw_dated_success": false,
    "github_raw_plain_success": false,
    "github_direct_fetch_success": true,
    "signal_ledger_retrieved": false,
    "reference_prices_available": 10,
    "atr10_reference_available": 10,
    "futures_contracts_verified": 4,
    "directional_signals": 7,
    "rr_arithmetic_checked": 7,
    "atr_floor_compliant": 7,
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
| 基準価格 | 10/10 |
| ATR10原本 | 10/10 |
| 指定限月確認 | 4/4 |
| A級 | 1件 |
| B級 | 6件 |
| ATR10下限適合 | 7/7 |
| TSO\_LOG | 10資産出力完了 |
| RR・28列確認 | 手計算・目視確認 |
| 全日足高安値確認 | 未完了 |
| GitHub台帳原本再取得 | 未完了 |
| 外部保存 | 未実施 |

今回の重要な改善は、GitHub接続経由でATR10原本を取得できたことである。従来のraw URL取得障害が継続していても、別経路で研究を進められることを確認した。

残存課題は、前営業日の確定高安値、過去シグナル台帳原本、BTCの最新CME需給、最新較正係数の取得である。無効化判定9件は価格経路不足によりunknownとした。RRおよびCSV列数のプログラム検算は未実施。

本日の研究判断：GOLDの売りをA級とし、ETHを買いから売りへ転換。ATR10原本に基づくSL設定を再開し、10資産分の記録を継続した。
