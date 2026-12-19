<!-- source: ChatGPT会話「TSO Daily Signal Log v2」定時実行 2026-12-20 07:00 JST -->
<!-- transport: read_thread truncated at 20000 chars; remaining visible text from ChatGPT browser, table formatting reconstructed, original Markdown incomplete -->
<!-- archived_at: 2026-12-19T23:01:28Z / chars: 20313 / 値は無修正 -->

# Tactical Swing OS — 2026年12月20日（日）

実行モデル：GPT-6.2 Sol
適用仕様：changelog(25)
運用モード：通常寄り防御
市場レジーム：RISK\_ON
本日の市場の主役：ETH

atr\_table: as\_of=2026-12-17

atr\_table\_updated: 2026-12-19T10:58:42Z

## 1\. 本日の結論

**株価指数先物の限月更新を確認したため、SPX・NASDAQの方向あり判断を再開する。また、ETHは週末の価格構造の変化を受け、売りから買いへ転換する。**

昨日からの重要な変化は以下の4点。

- BTCが47000ドル台まで回復。ショートポジションの解消が進行。
- ETHが1580ドルを突破し、昨日の売り判断が無効化された。
- SPX・NASDAQ・WTIのATR10参照限月が更新された。
- VIXの金曜日終値は17.40。昨日使用した途中観測値20.82より大幅に低い。

暗号資産の反発は、単なる株式市場への遅行から、独自のショートカバーを伴う局面へ移行している。ただし、中期的な下落トレンドの終了までは確認できていない。

| 資産 | 方向 | 判定 | 主観勝率 | 期待R |
|--------|--------|--------|--------|--------|
| GOLD | SELL | B+ | 61% | \+0.46 |
| BTC | NONE | NO\_TRADE | — | — |
| ETH | BUY | B+ | 58% | \+0.39 |
| WTI | NONE | NO\_TRADE | — | — |
| USDJPY | SELL | B+ | 57% | \+0.35 |
| SPX | BUY | B+ | 59% | \+0.40 |
| NASDAQ | BUY | B+ | 62% | \+0.51 |
| DXY | BUY | B+ | 58% | \+0.38 |
| US10Y | BUY | B+ | 57% | \+0.34 |
| VIX | SELL | B | 54% | \+0.20 |

| 集計 | 件数 |
|--------|--------|
| A級 | 0 |
| B級 | 8 |
| B+参考候補 | 7 |
| NO\_TRADE | 2 |
| 合計 | 10 |

最優先観察候補はNASDAQ、GOLD、ETH。

私は金融アドバイザーではありません。以下はTSO研究モデルによる主観評価であり、勝率・期待Rは実測された統計的確率ではない。

## 2\. 前回判断の簡易検証

### 台帳取得結果

urlGitHubシグナル台帳https://github.com/Tadaim2tk/tactical-swing-os/blob/main/data/signal_log.csvを今回新規取得した。

**12月19日分の10資産すべてが登録されていることを確認した。**

昨日の出力は台帳への取り込みまで正常に完了している。

### Invalidation確認

| 資産 | 最新方向判断 | 無効化水準 | 判定 |
|--------|--------|--------|--------|
| GOLD | 12/19 SELL | 3830超え | not\_fired |
| BTC | 12/11 BUY | 44000割れ | fired |
| ETH | 12/19 SELL | 1580超え | fired |
| WTI | 12/17 SELL | 84.50超え | unknown |
| USDJPY | 12/19 SELL | 163.40超え | not\_fired |
| SPX | 12/15 SELL | 7200超え | unknown |
| NASDAQ | 12/17 SELL | 27200超え | fired |
| DXY | 12/19 BUY | 105.15割れ | not\_fired |
| US10Y | 12/19 BUY | 4.85割れ | not\_fired |
| VIX | 12/19 SELL | 27超え | not\_fired |

ETHは12月19日の高値1582.73ドルをYahoo Finance、1588.87ドルをInvesting.comで確認した。いずれも1580ドルを超えているためfiredとする。

BTCについても12月16日の安値42477.92ドルを新規取得した価格履歴で確認した。

12月19日に判断した通常市場の5資産については、判断後に新たな通常取引セッションがないためnot\_firedとする。週末の業者独自価格は判定に使用しない。

invalidation\_check: 20261219\_GOLD\_SELL\_RALLY=not\_fired, 20261211\_BTC\_BUY\_PULLBACK=fired, 20261219\_ETH\_SELL\_RALLY=fired, 20261217\_WTI\_SELL\_RALLY=unknown, 20261219\_USDJPY\_SELL\_REVERSAL=not\_fired, 20261215\_SPX\_SELL\_RALLY=unknown, 20261217\_NASDAQ\_SELL\_RALLY=fired, 20261219\_DXY\_BUY\_PULLBACK=not\_fired, 20261219\_US10Y\_BUY\_PULLBACK=not\_fired, 20261219\_VIX\_SELL\_RALLY=not\_fired

NASDAQのfiredは前回確認記録を引き継いだものであり、今回は旧限月の高安値を再取得できていない。

価格履歴：

- urlETH/USD — Yahoo Financehttps://finance.yahoo.com/quote/ETH-USD/history/
- urlETH/USD — Investing.comhttps://ca.investing.com/crypto/ethereum/historical-data
- urlBTC/USD — StatMusehttps://www.statmuse.com/money/ask/bitcoin-price-chart-december-2026

## 3\. 市場全体の前提

### 3-1. ATR10参照表

日付付きRaw URL、日付なしRaw URLの順に取得を試みた。双方ともInternal Errorとなったが、GitHub連携から原本の直接取得に成功した。

urlATR10参照表原本https://github.com/Tadaim2tk/tactical-swing-os/blob/main/data/atr10_reference.csv

| 資産 | as\_of | 参照終値 | ATR10 | 指定限月 |
|--------|--------|--------|--------|--------|
| GOLD | 12/17 | 3734.60 | 107.33 | GCG27 |
| BTC | 12/18 | 45702.80 | 2525.30 | — |
| ETH | 12/18 | 1514.79 | 90.279 | — |
| WTI | 12/17 | 80.91 | 2.936 | CLG27 |
| USDJPY | 12/17 | 162.144 | 0.7716 | — |
| SPX | 12/17 | 7260.75 | 159.65 | ESH27 |
| NASDAQ | 12/17 | 27668.00 | 828.62 | NQH27 |
| DXY | 12/17 | 106.05 | 0.675 | — |
| US10Y | 12/17 | 4.971 | 0.0669 | — |
| VIX | 12/17 | 20.38 | 3.634 | — |

### 3-2. 限月更新確認

| 資産 | 旧限月 | 新限月 | 状態 |
|--------|--------|--------|--------|
| WTI | CLF27 | CLG27 | 更新済み |
| SPX | ESZ26 | ESH27 | 更新済み |
| NASDAQ | NQZ26 | NQH27 | 更新済み |

昨日の株価指数先物の検証系列に関する問題は解消された。

ただし、限月更新後もATR10の数値が旧限月時点と同一である。今回は指定表の値を採用するが、ATR計算処理自体が新限月の日足に切り替わっているかは別途確認すべき項目として残す。

### 3-3. 最新参考価格

| 資産 | 分析基準価格 | データ時点 |
|--------|--------|--------|
| GOLD | 3677.90 | 12/18指定限月清算値 |
| BTC | 47322 | 12/19米国時間 |
| ETH | 1567.34 | 12/19観測値 |
| WTI | 80.91 | 12/17指定限月終値 |
| USDJPY | 161.805 | 12/18終盤 |
| SPX | 7260.75 | 12/17指定限月終値 |
| NASDAQ | 27668.00 | 12/17指定限月終値 |
| DXY | 106.44 | 12/18終盤 |
| US10Y | 4.985 | 12/18終盤 |
| VIX | 17.40 | 12/18終値 |

暗号資産は今回取得できた最新報道・価格履歴の観測値であり、実行時刻と完全に一致するリアルタイム値ではない。

WTI・SPX・NASDAQは12月18日の指定限月確定終値を確認できていないため、参照表の終値を基準とする。現物指数や別限月の価格は代入していない。

### 3-4. 市場の主要テーマ

| テーマ | 強度 | 判断 |
|--------|--------|--------|
| 米国株の買い戻し | 85 | 上昇継続寄り |
| 暗号資産ショートカバー | 82 | 短期上昇 |
| 米金融引き締め観測 | 76 | 金の下押し |
| ドル高 | 73 | 継続寄り |
| 原油供給リスク | 71 | 方向不安定 |
| ボラティリティ低下 | 75 | 株式市場を支援 |
| 年末流動性低下 | 80 | 急変リスク |

Reutersの12月18日報道では、米国株の主要3指数が1%以上上昇。NASDAQ総合は3営業日で7.7%上昇した。

一方、米追加利上げ観測は残っている。株式の買い戻しと金融引き締め観測が併存する市場であり、全面的な金融緩和型リスクオンではない。

暗号資産ではBTC・ETHのショート解消が進行。BTC現物ETFについては連続流出が途切れたとの報道もあるが、直近数営業日の累積流出は依然大きい。

主要情報源：

- urlReuters — 12月18日世界市場https://www.reuters.com/world/china/global-markets-global-markets-2026-12-18/
- urlCoinDesk — 12月19日暗号資産反発https://www.coindesk.com/markets/2026/12/19/bitcoin-tops-usd47-000-in-6-jump-as-crypto-rally-wipes-out-usd313m-in-btc-eth-shorts
- urlBitcoin.com — 12月19日ETF・ショートカバーhttps://news.bitcoin.com/market-updates/bitcoins-weekend-price-rally-above-47k-masks-mounting-christmas-selling-pressure/
- urlKabutowire — 12月18日米国市場終値https://kabutowire.com/en/news/us-close-2026-12-18
- urlCME — 金先物清算値https://www.cmegroup.com/markets/metals/precious/gold/settlements?videoId=6374147095112

## 4\. 10資産別判断

### GOLD — B+ SELL\_RALLY

昨日の戻り売り仮説を維持する。

CMEの2月限清算値3677.90ドル、高値3731.80ドル、安値3644.20ドルを確認した。

金曜日の値幅87.60ドルはATR10の107.33ドルを下回る。SLを追加拡張する必要はない。

| 項目 | 設定 |
|--------|--------|
| 限月 | GCG27 |
| Entry | 3690～3710 |
| SL | 3830 |
| TP1 | 3490 |
| TP2 | 3400 |
| RR | 1.62 |
| ATR10 | 107.33 |
| 主観勝率 | 61% |
| expected\_r | \+0.46 |
| 想定MAE | 0.31R |
| CBS / EMS | 78 / 72 |

金利上昇とドル高が継続する限り、下落方向を優先する。

無効化：3830超え。

### BTC — NO\_TRADE

前回から方向評価を改善する。

12月18日の終値45702.83ドルから、19日は47000ドル台まで回復した。

直近の重要水準である46400ドル台を突破しており、短期的には上昇方向が優勢になった。

ただし、ETFの資金流入が持続的なものかは未確認。CME建玉・basisの裏付けも不足している。

| 評価項目 | スコア |
|--------|--------|
| CBS | 65 |
| EMS | 58 |
| MES | 57 |
| NO\_TRADEスコア | 67 |

MESは前回48から57へ改善したが、BTC固有のETF・CME根拠条件を考慮してNO\_TRADEを維持する。

成行参加規則を理由とした見送りではない。

### ETH — B+ BUY\_PULLBACK

**本日最大の方向転換。**

昨日の売り判断の無効化に加え、1500ドル台を回復し、1540ドル付近の抵抗帯も突破した。

ETF資金フローはBTCより相対的に良好。ショートカバーだけでなく、ETH固有の相対強度改善も観察される。

12月18日の高安値幅は120.79ドル。ATR10の90.279ドルを超えているため、今回は120.79ドル以上のSL幅を確保する。

| 項目 | 設定 |
|--------|--------|
| Entry | 1510～1530 |
| SL | 1380 |
| TP1 | 1740 |
| TP2 | 1850 |
| RR | 1.57 |
| ATR10 | 90.279 |
| 中点SL幅 | 140 |
| 主観勝率 | 58% |
| expected\_r | \+0.39 |
| 想定MAE | 0.35R |
| CBS / EMS | 74 / 67 |

短期的な上昇構造への転換を採用するが、中期トレンドの反転までは想定しない。

無効化：1380割れ。

### WTI — NO\_TRADE

参照限月はCLG27へ更新された。

指定限月基準価格は80.91ドル。中東の供給不安と世界需要の不確実性が競合している。

金曜日の報道価格には限月の違いによる不整合があり、単純な前日比比較は適切ではない。

供給ショック直後の上昇追随を避けるという既存規則を適用する。方向性の優位は確認できない。

### USDJPY — B+ SELL\_REVERSAL

日銀利上げ後の円高反応は限定的だったが、日米金利差縮小の遅延効果を引き続き観察する。

金曜日終盤の161.805円を参考とする。

| 項目 | 設定 |
|--------|--------|
| Entry | 161.90～162.20 |
| SL | 163.40 |
| TP1 | 159.90 |
| TP2 | 158.50 |
| RR | 1.59 |
| ATR10 | 0.7716 |
| 主観勝率 | 57% |
| expected\_r | \+0.35 |
| 想定MAE | 0.36R |
| CBS / EMS | 72 / 65 |

米金利の高止まりが円高方向への反対材料である。

無効化：163.40超え。

日曜日のため通常市場の約定は想定しない。終値成行参加規則は次の取引可能セッションを対象とし、金曜日の価格への遡及約定は行わない。

### SPX — B+ BUY\_PULLBACK

ESH27への限月更新により判断を再開する。

米国株の全面的な反発を受け、従来の売り優勢から買い優勢へ変更する。

| 項目 | 設定 |
|--------|--------|
| 限月 | ESH27 |
| Entry | 7240～7280 |
| SL | 7060 |
| TP1 | 7560 |
| TP2 | 7700 |
| RR | 1.50 |
| ATR10 | 159.65 |
| 中点SL幅 | 200 |
| 主観勝率 | 59% |
| expected\_r | \+0.40 |
| 想定MAE | 0.32R |
| CBS / EMS | 76 / 69 |

指定限月の12月18日確定終値は未確認であるため、12月17日の7260.75を基準に水準を設定した。

無効化：7060割れ。

### NASDAQ — B+ BUY\_PULLBACK

**通常市場における最優先観察候補。**

NQH27への限月更新を確認した。

半導体株を中心とした買い戻しが継続しており、以前の下落方向への確信は維持できない。

| 項目 | 設定 |
|--------|--------|
| 限月 | NQH27 |
| Entry | 27400～27600 |
| SL | 26400 |
| TP1 | 29200 |
| TP2 | 30100 |
| RR | 1.55 |
| ATR10 | 828.62 |
| 中点SL幅 | 1100 |
| 主観勝率 | 62% |
| expected\_r | \+0.51 |
| 想定MAE | 0.30R |
| CBS / EMS | 82 / 75 |

A級条件のうちMAE条件のみ未達。急反発後の利益確定による逆行を0.30Rと見積もる。

Entry未到達による不参加確率はexpected\_rから控除していない。

無効化：26400割れ。

### DXY — B+ BUY\_PULLBACK

金曜日終盤の106.44を確認した。

ドル指数は8週連続上昇との報道があり、米追加利上げ観測も下支えとなる。

| 項目 | 設定 |
|--------|--------|
| Entry | 106.00～106.20 |
| SL | 105.15 |
| TP1 | 107.55 |
| TP2 | 108.10 |
| RR | 1.53 |
| ATR10 | 0.675 |
| 主観勝率 | 58% |
| expected\_r | \+0.38 |
| 想定MAE | 0.34R |
| CBS / EMS | 74 / 68 |

ECB・日銀も引き締め方向であるため、ドル高の加速より継続を想定する。

無効化：105.15割れ。

### US10Y — B+ BUY\_PULLBACK

米10年債利回りは4.985%。

5%付近の抵抗を突破する可能性を引き続き観察する。ただし、金曜日終盤の利回りは前日比でほぼ横ばいであり、上昇加速を確認したわけではない。

| 項目 | 設定 |
|--------|--------|
| Entry | 4.94～4.96 |
| SL | 4.85 |
| TP1 | 5.11 |
| TP2 | 5.20 |
| RR | 1.60 |
| ATR10 | 0.0669 |
| 主観勝率 | 57% |
| expected\_r | \+0.34 |
| 想定MAE | 0.35R |
| CBS / EMS | 73 / 67 |

BUYは債券価格ではなく利回り上昇の判断。

無効化：4.85%割れ。

### VIX — B SELL\_RALLY

金曜日の確定終値17.40を確認した。

昨日使用した20.82は取引途中の観測値だったため、今回の基準価格を修正する。

ボラティリティ低下方向を維持するが、すでに大幅に低下しているため、追加下落の期待値は低下した。

| 項目 | 設定 |
|--------|--------|
| Entry | 19.50～20.50 |
| SL | 24.50 |
| TP1 | 14.00 |
| TP2 | 12.50 |
| RR | 1.33 |
| ATR10 | 3.634 |
| 主観勝率 | 54% |
| expected\_r | \+0.20 |
| 想定MAE | 0.40R |
| CBS / EMS | 65 / 61 |

VIX現物指数を検証対象とする。

無効化：24.50超え。

## 5\. A級候補

該当なし。

NASDAQとGOLDがA級に最も近い。

| 条件 | NASDAQ | GOLD |
|--------|--------|--------|
| CBS ≥75 | 82 | 78 |
| EMS ≥65 | 75 | 72 |
| expected\_r ≥0.45 | 0.51 | 0.46 |
| RR ≥1.2 | 1.55 | 1.62 |
| MAE ≤0.25R | 0.30R | 0.31R |
| 判定 | B+ | B+ |

両資産とも想定MAEが基準を超えている。方向性の確信度は高いが、短期的な逆行を無視してA級へ昇格させない。

## 6\. B級監視候補

| 優先 | 資産 | 方向 | Entry | SL | TP1 | RR |
|--------|--------|--------|--------|--------|--------|--------|
| 1 | NASDAQ B+ | BUY | 27400～27600 | 26400 | 29200 | 1.55 |
| 2 | GOLD B+ | SELL | 3690～3710 | 3830 | 3490 | 1.62 |
| 3 | ETH B+ | BUY | 1510～1530 | 1380 | 1740 | 1.57 |
| 4 | SPX B+ | BUY | 7240～7280 | 7060 | 7560 | 1.50 |
| 5 | DXY B+ | BUY | 106.00～106.20 | 105.15 | 107.55 | 1.53 |
| 6 | USDJPY B+ | SELL | 161.90～162.20 | 163.40 | 159.90 | 1.59 |
| 7 | US10Y B+ | BUY | 4.94～4.96 | 4.85 | 5.11 | 1.60 |
| 8 | VIX | SELL | 19.50～20.50 | 24.50 | 14.00 | 1.33 |

B+は最新較正係数が未確認のため、生の主観勝率による参考分類。

### 相関リスク

NASDAQ・SPX・VIXは株式リスクオンという共通テーマを持つ。

GOLD・DXY・US10Yは米金融引き締めという共通テーマを持つ。

8件のシグナルは8件の独立した投資機会を意味しない。各候補のrisk\_pctは0.25%、日次合計上限は0.50%を維持する。

## 7\. 触らない資産

| 資産 | 理由 | 再評価条件 |
|--------|--------|--------|
| BTC | ETF需要の持続性・CME根拠不足 | 資金流入と価格上昇の整合 |
| WTI | 供給リスクと需要要因の競合 | 新限月の価格構造安定 |

前回NO\_TRADEだったSPX・NASDAQについては、今回B級へ復帰させた。

## 8\. 後日検証ポイント

### ATR10・RR確認

| 資産 | ATR10 | 最短SL幅 | 中点SL幅 | TP1距離 | RR |
|--------|--------|--------|--------|--------|--------|
| GOLD | 107.33 | 120 | 130 | 210 | 1.62 |
| ETH | 90.279 | 130 | 140 | 220 | 1.57 |
| USDJPY | 0.7716 | 1.20 | 1.35 | 2.15 | 1.59 |
| SPX | 159.65 | 180 | 200 | 300 | 1.50 |
| NASDAQ | 828.62 | 1000 | 1100 | 1700 | 1.55 |
| DXY | 0.675 | 0.85 | 0.95 | 1.45 | 1.53 |
| US10Y | 0.0669 | 0.09 | 0.10 | 0.16 | 1.60 |
| VIX | 3.634 | 4.00 | 4.50 | 6.00 | 1.33 |

8件すべてについてEntry帯のSLに近い端からでも1×ATR10以上を確保した。

ETHは12月18日の値幅120.79ドルもSLに反映済み。

GOLD・ETH以外の全資産について、前営業日の確定高安値との比較は完了していない。

### 研究仮説

| 仮説 | 検証対象 |
|--------|--------|
| 暗号資産の反転初動 | ETHの1740到達方向 |
| 株式買い戻しの持続 | NQH27の29200方向 |
| 株高の広がり | ESH27の7560方向 |
| 金融引き締め型株高 | 株高・ドル高・金安の併存 |
| 日銀利上げの遅延効果 | USDJPYの159.90方向 |
| 年末ボラティリティ正常化 | VIXの14方向 |

### 来週のイベントリスク

12月21日以降はクリスマス前の短縮取引・休場・流動性低下を考慮する。

通常市場の次の取引可能日は12月21日。12月25日の休場を考慮した5営業日目の参考日は12月28日となる。ただし、資産ごとの取引カレンダーによって異なる。

NASDAQ・USDJPYの休日中の成行参加規則については、次の取引可能セッションへ繰り越すという暫定解釈を採用した。これは今回の休日処理上の判断であり、恒久的な規則変更ではない。

## 9\. Obsidian保存用Observation Draft

```markdown
# TSO Observation — 2026-12-20

model: GPT-6.2 Sol
mode: NORMAL_DEFENSIVE
regime: RISK_ON
market_leader: ETH

atr_table: as_of=2026-12-17
atr_table_updated: 2026-12-19T10:58:42Z
atr_source: github_direct

A_count: 0
B_count: 8
B_plus_reference_count: 7
NO_TRADE_count: 2
daily_risk_limit_pct: 0.50

## Priority
NASDAQ BUY
GOLD SELL
ETH BUY
SPX BUY

## Direction changes
ETH: SELL to BUY
SPX: NONE to BUY
NASDAQ: NONE to BUY

## Invalidation
ETH_previous_sell: fired
BTC_previous_buy: fired
NASDAQ_previous_sell: fired

## Contract rollover
WTI: CLF27 to CLG27
SPX: ESZ26 to ESH27
NASDAQ: NQZ26 to NQH27
rollover_reference_pending: false
atr_rollover_calculation_verified: false

## Market observations
BTC: 47000 recovery
ETH: 1580 resistance breached
VIX: 17.40 Friday close
Gold: 3677.90 GCG27 settlement
US10Y: 4.985
DXY: 106.44

## Infrastructure
web_search: success
github_raw_dated: failed
github_raw_plain: failed
github_direct: success
ledger_latest_date: 2026-12-19
previous_day_rows: 10
ledger_missing_dates: 2026-12-16,2026-12-18

## Quality
atr_coverage: 10/10
reference_price_coverage: 10/10
directional_signals: 8
atr_floor_compliant: 8/8
rr_arithmetic_checked: 8/8
invalidation_complete: false
friday_contract_close_complete: false
external_write: false

## Research
暗号資産のショートカバーからトレンド反転への移行。
ETHのBTCに対する相対強度改善。
新限月における株価指数先物の反発継続性。
金融引き締め型リスクオンの持続性。
年末流動性低下によるMAEの拡大。
```

## 10\. TSO\_LOG

### CSV

```csv
date,signal_id,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,rr,win_prob,expected_r,tq_score,opp_score,no_trade_score,risk_pct,regime,ems,ffs,cds,ias,cbs,mes,invalidation,verification_target,verified_status
2026-12-20,20261220_GOLD_SELL_RALLY,GOLD,SELL,B,RALLY,3690,3710,3830,3490,3400,1.62,0.61,0.46,78,81,31,0.25,RISK_ON,72,75,78,69,78,71,above_3830_rates_reversal,GCG27_5D,partially_verified
2026-12-20,20261220_BTC_NONE_NO_TRADE,BTC,NONE,NO_TRADE,NO_TRADE,,,,,,,,,63,61,67,,MIXED,58,53,66,60,65,57,ETF_sustainability_CME_unverified,BTCUSD_SPOT_5D,partially_verified
2026-12-20,20261220_ETH_BUY_PULLBACK,ETH,BUY,B,PULLBACK,1510,1530,1380,1740,1850,1.57,0.58,0.39,73,76,37,0.25,RISK_ON,67,70,74,68,74,68,below_1380_short_cover_failure,ETHUSD_SPOT_5D,partially_verified
2026-12-20,20261220_WTI_NONE_NO_TRADE,WTI,NONE,NO_TRADE,NO_TRADE,,,,,,,,,53,49,74,,MIXED,52,55,51,49,56,54,supply_demand_conflict_rollover,CLG27_5D,partially_verified
2026-12-20,20261220_USDJPY_SELL_REVERSAL,USDJPY,SELL,B,REVERSAL,161.9,162.2,163.4,159.9,158.5,1.59,0.57,0.35,72,74,42,0.25,MIXED,65,64,71,72,72,67,above_163.4_post_BOJ_reversal,USDJPY_SPOT_5D,partially_verified
2026-12-20,20261220_SPX_BUY_PULLBACK,SPX,BUY,B,PULLBACK,7240,7280,7060,7560,7700,1.5,0.59,0.4,75,78,34,0.25,RISK_ON,69,68,77,71,76,72,below_7060_holiday_liquidity,ESH27_5D,partially_verified
2026-12-20,20261220_NASDAQ_BUY_PULLBACK,NASDAQ,BUY,B,PULLBACK,27400,27600,26400,29200,30100,1.55,0.62,0.51,81,85,27,0.25,RISK_ON,75,73,83,76,82,77,below_26400_tech_reversal,NQH27_5D,partially_verified
2026-12-20,20261220_DXY_BUY_PULLBACK,DXY,BUY,B,PULLBACK,106,106.2,105.15,107.55,108.1,1.53,0.58,0.38,74,76,38,0.25,MIXED,68,71,73,66,74,69,below_105.15_policy_repricing,DXY_INDEX_5D,partially_verified
2026-12-20,20261220_US10Y_BUY_PULLBACK,US10Y,BUY,B,PULLBACK,4.94,4.96,4.85,5.11,5.2,1.6,0.57,0.34,72,74,40,0.25,MIXED,67,71,72,66,73,68,below_4.85_yield_reversal,US10Y_YIELD_5D,partially_verified
2026-12-20,20261220_VIX_SELL_RALLY,VIX,SELL,B,RALLY,19.5,20.5,24.5,14,12.5,1.33,0.54,0.2,64,65,49,0.25,RISK_ON,61,62,67,63,65,64,above_24.5_volatility_reversal,VIX_INDEX_5D,partially_verified
```

### JSON

```json
{
  "date": "2026-12-20",
  "model": "GPT-6.2 Sol",
  "regime": "RISK_ON",
  "market_leader": "ETH",
  "mode": "NORMAL_DEFENSIVE",
  "atr_table": {
    "status": "available",
    "source": "github_direct",
    "as_of": "2026-12-17",
    "updated_at_utc": "2026-12-19T10:58:42Z"
  },
  "counts": {
    "A": 0,
    "B": 8,
    "B_plus_reference_subset": 7,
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
    ["2026-12-20","20261220_GOLD_SELL_RALLY","GOLD","SELL","B","RALLY",3690,3710,3830,3490,3400,1.62,0.61,0.46,78,81,31,0.25,"RISK_ON",72,75,78,69,78,71,"above_3830_rates_reversal","GCG27_5D","partially_verified"],
    ["2026-12-20","20261220_BTC_NONE_NO_TRADE","BTC","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,63,61,67,null,"MIXED",58,53,66,60,65,57,"ETF_sustainability_CME_unverified","BTCUSD_SPOT_5D","partially_verified"],
    ["2026-12-20","20261220_ETH_BUY_PULLBACK","ETH","BUY","B","PULLBACK",1510,1530,1380,1740,1850,1.57,0.58,0.39,73,76,37,0.25,"RISK_ON",67,70,74,68,74,68,"below_1380_short_cover_failure","ETHUSD_SPOT_5D","partially_verified"],
    ["2026-12-20","20261220_WTI_NONE_NO_TRADE","WTI","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,53,49,74,null,"MIXED",52,55,51,49,56,54,"supply_demand_conflict_rollover","CLG27_5D","partially_verified"],
    ["2026-12-20","20261220_USDJPY_SELL_REVERSAL","USDJPY","SELL","B","REVERSAL",161.9,162.2,163.4,159.9,158.5,1.59,0.57,0.35,72,74,42,0.25,"MIXED",65,64,71,72,72,67,"above_163.4_post_BOJ_reversal","USDJPY_SPOT_5D","partially_verified"],
    ["2026-12-20","20261220_SPX_BUY_PULLBACK","SPX","BUY","B","PULLBACK",7240,7280,7060,7560,7700,1.5,0.59,0.4,75,78,34,0.25,"RISK_ON",69,68,77,71,76,72,"below_7060_holiday_liquidity","ESH27_5D","partially_verified"],
    ["2026-12-20","20261220_NASDAQ_BUY_PULLBACK","NASDAQ","BUY","B","PULLBACK",27400,27600,26400,29200,30100,1.55,0.62,0.51,81,85,27,0.25,"RISK_ON",75,73,83,76,82,77,"below_26400_tech_reversal","NQH27_5D","partially_verified"],
    ["2026-12-20","20261220_DXY_BUY_PULLBACK","DXY","BUY","B","PULLBACK",106,106.2,105.15,107.55,108.1,1.53,0.58,0.38,74,76,38,0.25,"MIXED",68,71,73,66,74,69,"below_105.15_policy_repricing","DXY_INDEX_5D","partially_verified"],
    ["2026-12-20","20261220_US10Y_BUY_PULLBACK","US10Y","BUY","B","PULLBACK",4.94,4.96,4.85,5.11,5.2,1.6,0.57,0.34,72,74,40,0.25,"MIXED",67,71,72,66,73,68,"below_4.85_yield_reversal","US10Y_YIELD_5D","partially_verified"],
    ["2026-12-20","20261220_VIX_SELL_RALLY","VIX","SELL","B","RALLY",19.5,20.5,24.5,14,12.5,1.33,0.54,0.2,64,65,49,0.25,"RISK_ON",61,62,67,63,65,64,"above_24.5_volatility_reversal","VIX_INDEX_5D","partially_verified"]
  ],
  "invalidation_check": {
    "20261219_GOLD_SELL_RALLY": "not_fired",
    "20261211_BTC_BUY_PULLBACK": "fired",
    "20261219_ETH_SELL_RALLY": "fired",
    "20261217_WTI_SELL_RALLY": "unknown",
    "20261219_USDJPY_SELL_REVERSAL": "not_fired",
    "20261215_SPX_SELL_RALLY": "unknown",
    "20261217_NASDAQ_SELL_RALLY": "fired",
    "20261219_DXY_BUY_PULLBACK": "not_fired",
    "20261219_US10Y_BUY_PULLBACK": "not_fired",
    "20261219_VIX_SELL_RALLY": "not_fired"
  },
  "b_plus_reference_assets": [
    "GOLD",
    "ETH",
    "USDJPY",
    "SPX",
    "NASDAQ",
    "DXY",
    "US10Y"
  ],
  "contract_rollover": {
    "status": "reference_updated",
    "WTI": "CLG27",
    "SPX": "ESH27",
    "NASDAQ": "NQH27",
    "atr_recalculation_verified": false
  },
  "quality": {
    "fresh_web_search": true,
    "github_raw_dated_success": false,
    "github_raw_plain_success": false,
    "github_direct_fetch_success": true,
    "signal_ledger_retrieved": true,
    "ledger_latest_date": "2026-12-19",
    "previous_day_rows": 10,
    "ledger_missing_dates": [
      "2026-12-16",
      "2026-12-18"
    ],
    "reference_prices_available": 10,
    "atr10_available": 10,
    "directional_signals": 8,
    "rr_arithmetic_checked": 8,
    "atr_floor_compliant": 8,
    "friday_contract_close_complete": false,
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

## 本日の実行結果・残存課題

| 項目 | 結果 |
|--------|--------|
| 新規Web検索 | 成功 |
| ATR10原本取得 | 成功 |
| ATR10対象資産 | 10/10 |
| GitHub台帳取得 | 成功 |
| 昨日分の台帳登録 | 10/10確認済み |
| 先物参照限月更新 | 確認済み |
| 方向あり判断 | 8件 |
| ATR10下限適合 | 8/8 |
| TSO_LOG | 10資産出力 |
| CSV列構成 | 28列・目視確認 |
| 外部書き込み | 未実施 |

残存課題は、新限月の金曜日確定終値、新限月へのATR計算切り替え、BTCのCME建玉・basis、WTI・SPXの過去判断無効化確認、較正係数の取得である。RRとCSV列数の確認は手計算・目視によるもので、プログラムによる検算は実施していない。

昨日分の台帳登録を確認し、本日も10資産分の記録を出力した。限月更新に伴い株価指数先物の判断を再開しており、システムの停止や恒久的な運用ルール変更は行っていない。
