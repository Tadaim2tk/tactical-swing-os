<!-- source: ChatGPT会話「TSO Daily Signal Log v2」定時実行 2026-12-31 07:00 JST -->
<!-- transport: read_thread truncated at 20000 chars; remaining visible text from ChatGPT browser, fence, heading and table formatting reconstructed, original Markdown incomplete; 判断時点 06:55 JST -->
<!-- archived_at: 2026-12-30T23:02:28Z / chars: 20536 / 値は無修正 -->

# Tactical Swing OS｜2026年12月31日（木）

実行モデル：GPT-6.2 Sol
判断時点：06:55 JST
運用モード：通常寄り防御
市場レジーム：RISK\_OFF
本日の市場の主役：WTI
基本保有期間：5営業日

## 1\. 本日の結論

**本日はWTIの売りを最上位に引き上げる。GOLD・NASDAQの売り方向も継続する。**

FOMC議事要旨が公表され、2027年の追加利上げに前向きな姿勢が確認された。昨日までの金融引き締めを中心とする市場仮説は維持されている。

さらに原油市場では、米原油在庫が市場予想に反して大幅に増加した。WTIには金融政策とは別の、原油固有の売り材料が加わっている。

**運用上の重要な改善として、本日はGitHubへの直接アクセスによってATR10原本の取得に成功した。** 10資産すべてのATR10と、先物4資産の指定限月を確認できている。

| 優先 | 資産 | 方向 | 判定 | 主観勝率 | 期待R |
|--------|--------|--------|--------|--------|--------|
| 1 | WTI | SELL | A | 65% | \+0.54 |
| 2 | GOLD | SELL | A | 64% | \+0.50 |
| 3 | NASDAQ | SELL | A | 63% | \+0.47 |
| 4 | SPX | SELL | B+ | 60% | \+0.38 |
| 5 | DXY | BUY | B+ | 60% | \+0.36 |
| 6 | ETH | SELL | B | 57% | \+0.25 |
| 7 | USDJPY | BUY | B | 53% | \+0.13 |
| 8 | US10Y | BUY | B | 54% | \+0.16 |
| 9 | BTC | NONE | NO\_TRADE | — | — |
| 10 | VIX | NONE | NO\_TRADE | — | — |

A級3件、B級5件、NO\_TRADE2件。

A級は独立した候補評価であり、3件同時参加を意味しない。日次リスク上限0.50%を維持する。

私は金融アドバイザーではありません。以下の勝率・期待Rは研究モデルによる主観評価であり、実測勝率ではない。

## 2\. 前回判断の簡易検証

昨日の上位3候補は、すべて基準価格比較で予測方向に進んだ。

| 資産 | 昨日の方向 | 昨日参考値 | 今回参考値 | 変化率 | 方向評価 |
|--------|--------|--------|--------|--------|--------|
| GOLD | SELL | 3564.20 | 3533.60 | \-0.86% | 一致 |
| WTI | SELL | 78.93 | 76.36 | \-3.26% | 一致 |
| NASDAQ | SELL | 28013.50 | 27806.75 | \-0.74% | 一致 |
| SPX | SELL | 7454.50 | 7366.75 | \-1.18% | 一致 |
| DXY | BUY | 106.789 | 106.92 | \+0.12% | 一致 |
| USDJPY | BUY | 162.71 | 162.28 | \-0.26% | 不一致 |
| US10Y | BUY | 5.06 | 5.05 | \-1bp | 不一致 |
| ETH | SELL | 1532.63 | 未更新 | — | 未確定 |

確認可能な7件中5件が方向一致。

ただし、これは判断時参考価格の比較であり、約定後の勝敗ではない。

NASDAQは昨日のEntry帯28000～28200に対し、12月30日の日足高値28195.75、安値27633.75を記録している。帯への到達は確認できるが、正確な約定価格や約定後のMAEは未確定である。

### 無効化判定

| 資産 | 前回無効化水準 | 確認値 | 判定 |
|--------|--------|--------|--------|
| NASDAQ | 29100超 | 高値28195.75 | not\_fired |
| SPX | 7660超 | 確認高値7472 | unknown |
| GOLD | 3700超 | 清算値3533.60 | unknown |
| WTI | 84超 | 清算値76.36 | unknown |
| ETH | 1680超 | 最新高値未確認 | unknown |
| USDJPY | 161.50割れ | 参考値162.28 | unknown |
| DXY | 105.70割れ | 参考値106.92 | unknown |
| US10Y | 4.96割れ | 参考値5.05 | unknown |
| VIX | 前回判断継続 | 最新高安未確認 | unknown |

終値や途中時点の価格だけでは、無効化水準への一時的な到達を否定できないため、全期間の高安を確認できていないものはunknownとする。

invalidation\_check: 20261230\_GOLD\_SELL\_RALLY=unknown, 20261230\_ETH\_SELL\_RALLY=unknown, 20261230\_WTI\_SELL\_RALLY=unknown, 20261230\_USDJPY\_BUY\_PULLBACK=unknown, 20261230\_SPX\_SELL\_RALLY=unknown, 20261230\_NASDAQ\_SELL\_RALLY=not\_fired, 20261230\_DXY\_BUY\_PULLBACK=unknown, 20261230\_US10Y\_BUY\_PULLBACK=unknown, 20261229\_VIX\_BUY\_PULLBACK=unknown

BTCの最新方向あり判断IDは未特定。過去台帳との完全照合は引き続き未完了。

## 3\. 市場全体の前提

### 3.1 市場価格・ATR10

atr\_table: as\_of=2026-12-29

atr\_table\_updated: 2026-12-30T17:34:15Z

urlATR10原本・GitHubhttps://github.com/Tadaim2tk/tactical-swing-os/blob/main/data/atr10_reference.csv

| 資産 | ATR表終値 | 今回参考価格 | ATR10 | ATR比率 |
|--------|--------|--------|--------|--------|
| GOLD | 3564.20 | 3533.60 | 78.56 | 2.20% |
| BTC | 48033.10 | 約49000 | 2109.70 | 4.39% |
| ETH | 1536.23 | 1536.23※ | 70.588 | 4.59% |
| WTI | 78.93 | 76.36 | 2.711 | 3.43% |
| USDJPY | 162.583 | 162.28 | 0.7378 | 0.45% |
| SPX | 7455.00 | 7366.75 | 117.97 | 1.58% |
| NASDAQ | 28020.80 | 27806.75 | 624.18 | 2.23% |
| DXY | 106.81 | 106.92 | 0.526 | 0.49% |
| US10Y | 5.064 | 5.05 | 0.0446 | 0.88% |
| VIX | 15.55 | 15.55※ | 2.093 | 13.46% |

※ETH・VIXは12月29日のATR表終値を採用。12月30日の更新価格は未確認。

GOLD・WTIは12月30日清算値。NASDAQは遅延日足データ、SPXは米国時間15:10時点。その他は12月30日の市場報道による参考値。

### 指定限月

| 資産 | 契約符号 | 限月 |
|--------|--------|--------|
| GOLD | GCG27 | 2027年2月 |
| WTI | CLG27 | 2027年2月 |
| SPX | ESH27 | 2027年3月 |
| NASDAQ | NQH27 | 2027年3月 |

4資産すべて原本指定と一致。

### ATR取得経路

| 試行 | 経路 | 結果 |
|--------|--------|--------|
| 1 | raw.githubusercontent.com・日付付きURL | アクセス不可 |
| 2 | raw.githubusercontent.com・通常URL | アクセス不可 |
| 3 | GitHubファイル閲覧ページ | アクセス不可 |
| 4 | GitHub接続経由のファイル直接取得 | 成功 |

取得ファイルのSHA：

`e8565677ad7a21aac4807bf00d824a54b8ea24da`

これまで推定していたATR10を、本日は原本の実数に置き換える。

### 3.2 FOMC議事要旨

12月31日午前4時（日本時間）に公表された議事要旨では、ほぼすべての政策当局者が2027年の追加利上げを適切と考えていることが報じられた。

市場の織り込みは以下のとおり。

| 項目 | 市場参考値 |
|--------|--------|
| 1月25bp利上げ確率 | 約85% |
| 2027年の追加引き締め織り込み | 約60bp |
| 米10年債利回り | 5.05% |
| DXY | 106.92 |

追加利上げ観測はGOLDと株式に逆風となる。ただし、長期金利自体は昨日よりわずかに低下しており、金利上昇が加速しているわけではない。

出典：urlReuters・FOMC議事要旨後の為替市場https://www.reuters.com/world/africa/dollar-perched-near-22-month-high-ahead-fed-minutes-2026-12-30/

### 3.3 原油市場の需給変化

今回最も重要な新規材料。

| 米原油在庫 | 数量 |
|--------|--------|
| 市場予想 | \-210万バレル |
| EIA発表 | \+500万バレル |
| 予想との差 | \+710万バレル |
| 現在の在庫 | 4億2830万バレル |

WTIは5営業日連続の下落となり、76.36ドルまで下落した。

地政学的な供給懸念が残っているにもかかわらず、実際の在庫増加が価格を押し下げている。

これは昨日までのWTI売り仮説を補強する独立した材料である。

出典：urlReuters・米原油在庫と原油価格https://www.reuters.com/business/energy/oil-prices-dip-despite-fresh-houthi-strikes-saudi-energy-facilities-2026-12-30/

### 3.4 市場テーマスコア

| テーマ | 強度 | 主な影響 |
|--------|--------|--------|
| 原油在庫増加 | 94 | WTI売り |
| FRB追加利上げ観測 | 91 | GOLD・株式売り |
| 年末流動性低下 | 90 | 全資産の変動リスク |
| ハイテク株の調整 | 85 | NASDAQ売り |
| ドル高 | 83 | DXY買い |
| 円買い介入警戒 | 82 | USDJPY買いの阻害 |
| 地政学的供給リスク | 80 | WTI売りの阻害 |
| 暗号資産ETF需給の不透明さ | 72 | BTC判断の阻害 |

## 4\. 10資産別判断

### 売買水準一覧

| 資産 | 方向 | Entry帯 | SL | TP1 | TP2 | RR |
|--------|--------|--------|--------|--------|--------|--------|
| GOLD | SELL | 3550–3570 | 3660 | 3400 | 3330 | 1.60 |
| BTC | NONE | — | — | — | — | — |
| ETH | SELL | 1545–1565 | 1650 | 1410 | 1330 | 1.53 |
| WTI | SELL | 77.20–78.00 | 81.00 | 72.00 | 69.50 | 1.65 |
| USDJPY | BUY | 161.90–162.20 | 161.00 | 163.65 | 164.40 | 1.52 |
| SPX | SELL | 7390–7420 | 7550 | 7180 | 7070 | 1.55 |
| NASDAQ | SELL | 27800–28000 | 28700 | 26600 | 25800 | 1.63 |
| DXY | BUY | 106.50–106.70 | 105.90 | 107.65 | 108.30 | 1.50 |
| US10Y | BUY | 5.02–5.04 | 4.97 | 5.12 | 5.18 | 1.50 |
| VIX | NONE | — | — | — | — | — |

### 4.1 GOLD — A SELL\_RALLY

基準価格：3533.60
ATR10：78.56

| 評価項目 | 数値 |
|--------|--------|
| CBS | 86 |
| EMS | 80 |
| MES | 84 |
| 主観勝率 | 64% |
| 期待R | \+0.50 |
| 想定MAE | 0.23R |

2月限金先物は3533.60ドルで清算された。追加利上げ観測とドル高が継続し、金価格は約5週間ぶりの安値圏にある。

FOMC議事要旨という主要イベントを通過したため、昨日のB級からA級へ引き上げる。

一方、3450ドル付近には支持帯が存在すると考えられる。TP1の3400到達には、この支持帯の下抜けが必要となる。

無効化：3660超。

出典：urlReuters・金先物清算値https://www.reuters.com/world/india/gold-holds-steady-markets-await-fed-minutes-rate-clues-2026-12-30/

### 4.2 BTC — NO\_TRADE

基準価格：約49000
ATR10：2109.70

| 評価項目 | 数値 |
|--------|--------|
| CBS | 58 |
| EMS | 55 |
| MES | 48 |

株式市場の弱さに対してBTCはやや反発している。

ETFフローについては資金流入・流出の双方の報道が存在する。集計期間を統一した照合とCME建玉・basisの確認ができていない。

昨日の単純な下落継続仮説は弱まっている。BTC固有のMES条件に従い見送る。

### 4.3 ETH — B SELL\_RALLY

基準価格：1536.23（12月29日）
ATR10：70.588

| 評価項目 | 数値 |
|--------|--------|
| CBS | 66 |
| EMS | 62 |
| MES | 58 |
| 主観勝率 | 57% |
| 期待R | \+0.25 |
| 想定MAE | 0.39R |

最新価格は更新できていないが、ATR原本から信頼できる基準価格を取得した。

米金融引き締めと株式市場の下落を背景に売り方向を維持する。ただし、BTCの反発がETHにも波及する可能性があるため、確信度は昨日より若干低下。

無効化：1650超。

### 4.4 WTI — A SELL\_RALLY

**本日の最上位候補。**

基準価格：76.36
ATR10：2.711

| 評価項目 | 数値 |
|--------|--------|
| CBS | 89 |
| EMS | 84 |
| MES | 87 |
| 主観勝率 | 65% |
| 期待R | \+0.54 |
| 想定MAE | 0.24R |

昨日までの売り判断に、EIA原油在庫の大幅増加という新しい根拠が加わった。

ただし、現在価格は直近安値圏にあり、76ドル付近から反発する可能性がある。77.20～78.00への戻りを想定する。

供給ショック直後のmomentum追随ではなく、需給悪化を根拠とした戻り売りである。

無効化：81.00超。中東の供給停止報道にも注意する。

### 4.5 USDJPY — B BUY\_PULLBACK

基準価格：162.28
ATR10：0.7378

| 評価項目 | 数値 |
|--------|--------|
| CBS | 62 |
| EMS | 58 |
| MES | 65 |
| 主観勝率 | 53% |
| 期待R | \+0.13 |
| 想定MAE | 0.48R |

DXYが上昇する一方で、円は対ドルで上昇した。

これはドル円固有の円買い圧力が存在する可能性を示している。米金融政策は引き続き買い材料だが、介入警戒と日米金利差の変化が買い判断を阻害する。

昨日より評価を引き下げるが、方向あり判断としてB級を維持する。

無効化：161.00割れ。

Entry未到達を理由とした期待Rの減額は行っていない。

### 4.6 SPX — B SELL\_RALLY

基準価格：7366.75
ATR10：117.97

| 評価項目 | 数値 |
|--------|--------|
| CBS | 74 |
| EMS | 69 |
| MES | 76 |
| 主観勝率 | 60% |
| 期待R | \+0.38 |
| 想定MAE | 0.30R |

昨日はNASDAQに比べて下落圧力が弱かったが、本日は市場全体に売りが広がっている。

昨日の参考支持帯を下回っており、売り判断の確信度を引き上げる。

無効化：7550超。

出典：urlESH27・NQH27限月別価格https://www.insiderfinance.io/stock-futures

### 4.7 NASDAQ — A SELL\_RALLY

基準価格：27806.75
ATR10：624.18

| 評価項目 | 数値 |
|--------|--------|
| CBS | 84 |
| EMS | 78 |
| MES | 82 |
| 主観勝率 | 63% |
| 期待R | \+0.47 |
| 想定MAE | 0.24R |

昨日の売り判断を維持し、FOMC議事要旨通過に伴いA級へ戻す。

12月30日のNQH27日足値幅は562ポイント。ATR10の624.18ポイントを下回っている。

SLはEntry中点から800ポイント、Entry帯上端からも700ポイント確保する。

無効化：28700超。

Entry未到達時の終値参加規則を維持する。

出典：urlNQH27日足データhttps://uk.investing.com/indices/nq-100-futures-historical-data

### 4.8 DXY — B BUY\_PULLBACK

基準価格：106.92
ATR10：0.526

| 評価項目 | 数値 |
|--------|--------|
| CBS | 80 |
| EMS | 72 |
| MES | 81 |
| 主観勝率 | 60% |
| 期待R | \+0.36 |
| 想定MAE | 0.32R |

ドル指数は約22カ月ぶりの高値圏にある。

金融引き締めと安全資産需要の両方がドルを支えている。ただし、追加利上げ観測は相当に織り込まれており、新規材料による上昇余地はGOLDやWTIの下落余地ほど大きくないと評価する。

無効化：105.90割れ。

### 4.9 US10Y — B BUY\_PULLBACK

基準価格：5.05%
ATR10：0.0446ポイント

| 評価項目 | 数値 |
|--------|--------|
| CBS | 67 |
| EMS | 63 |
| MES | 70 |
| 主観勝率 | 54% |
| 期待R | \+0.16 |
| 想定MAE | 0.43R |

FOMC議事要旨がタカ派的だったにもかかわらず、長期金利は小幅低下した。

政策金利の上昇期待と長期金利の上昇は必ずしも一致しない。景気減速観測や安全資産需要による国債買いが金利上昇を抑える可能性もある。

方向は維持するが、昨日より確信度を引き下げる。

無効化：4.97%割れ。

### 4.10 VIX — NO\_TRADE

基準価格：15.55（12月29日）
ATR10：2.093

| 評価項目 | 数値 |
|--------|--------|
| CBS | 55 |
| EMS | 53 |
| MES | 63 |

ATR原本から基準価格は取得できた。

株式市場の下落による上昇圧力は考えられるが、主要イベント通過によるボラティリティ低下圧力も存在する。

最新VIX指数を確認できておらず、両者の優劣を判断できないため見送る。

## 5\. A級候補

| 条件 | WTI | GOLD | NASDAQ |
|--------|--------|--------|--------|
| CBS ≥75 | 89 | 86 | 84 |
| EMS ≥65 | 84 | 80 | 78 |
| 期待R ≥0.45 | 0.54 | 0.50 | 0.47 |
| MAE ≤0.25R | 0.24 | 0.23 | 0.24 |
| RR ≥1.20 | 1.65 | 1.60 | 1.63 |
| ATR10下限 | 適合 | 適合 | 適合 |
| 総合判定 | A | A | A |

### リスク配分

| 運用案 | 配分 | 日次合計 |
|--------|--------|--------|
| 単独集中 | WTI 0.50% | 0.50% |
| 2資産分散 | WTI 0.25%＋GOLD 0.25% | 0.50% |
| 2資産分散 | WTI 0.25%＋NASDAQ 0.25% | 0.50% |

本日の優先はWTI。

GOLDとNASDAQは米金融政策への依存度が高いため、両者を組み合わせるより、原油在庫という独立した材料を持つWTIとの組み合わせを上位とする。

ただし、年末年始の休場をまたぐため、設定SLを超える価格で決済されるギャップリスクがある。0.50%は設定上のリスクであり、実際の最大損失を保証するものではない。

## 6\. B級監視候補

| 資産 | 方向 | CBS | EMS | RR | 勝率 | 期待R |
|--------|--------|--------|--------|--------|--------|--------|
| SPX | SELL | 74 | 69 | 1.55 | 60% | 0.38 |
| DXY | BUY | 80 | 72 | 1.50 | 60% | 0.36 |
| ETH | SELL | 66 | 62 | 1.53 | 57% | 0.25 |
| US10Y | BUY | 67 | 63 | 1.50 | 54% | 0.16 |
| USDJPY | BUY | 62 | 58 | 1.52 | 53% | 0.13 |

B+観察候補：SPX、DXY。

較正後勝率の原本は未確認であるため、生の主観勝率を使用した参考B+分類とする。CSV上はrank=Bで記帳する。

## 7\. 触らない資産

| 資産 | 見送り理由 |
|--------|--------|
| BTC | MES48、ETFフローの集計不整合、CME需給未確認 |
| VIX | 最新指数未確認、イベント通過後の方向性不明瞭 |

## 8\. 後日検証ポイント

### 8.1 ATR10・RR検算

本日は推定ATRではなく、取得した原本のATR10を使用する。

Entry帯のSLに最も近い側からも、1×ATR10以上の距離を確保した。

| 資産 | ATR10 | 最短SL幅 | 中点SL幅 | TP1距離 | RR |
|--------|--------|--------|--------|--------|--------|
| GOLD | 78.56 | 90 | 100 | 160 | 1.60 |
| ETH | 70.588 | 85 | 95 | 145 | 1.53 |
| WTI | 2.711 | 3.00 | 3.40 | 5.60 | 1.65 |
| USDJPY | 0.7378 | 0.90 | 1.05 | 1.60 | 1.52 |
| SPX | 117.97 | 130 | 145 | 225 | 1.55 |
| NASDAQ | 624.18 | 700 | 800 | 1300 | 1.63 |
| DXY | 0.526 | 0.60 | 0.70 | 1.05 | 1.50 |
| US10Y | 0.0446 | 0.05 | 0.06 | 0.09 | 1.50 |

ATR10下限適合：8/8件。

NASDAQについては前日の日足値幅も確認済み。SPXは途中時点の値幅を確認した。その他の資産については前日全セッションの高安を完全には取得できていないため、前日値幅がATR10を上回った場合の追加検討には未確認部分が残る。

### 8.2 昨日までの推定ATRと原本の差

| 資産 | 昨日の推定 | 本日の原本 | 差 |
|--------|--------|--------|--------|
| GOLD | 93.30 | 78.56 | \-15.8% |
| BTC | 2515.90 | 2109.70 | \-16.1% |
| ETH | 99.163 | 70.588 | \-28.8% |
| WTI | 3.039 | 2.711 | \-10.8% |
| USDJPY | 0.7294 | 0.7378 | \+1.2% |
| SPX | 157.68 | 117.97 | \-25.2% |
| NASDAQ | 805.71 | 624.18 | \-22.5% |
| DXY | 0.646 | 0.526 | \-18.6% |
| US10Y | 0.061 | 0.0446 | \-26.9% |
| VIX | 3.205 | 2.093 | \-34.7% |

今回の原本取得によって、昨日までの推定ATRが10資産中9資産で今回の原本値より大きかったことが判明した。

算出時点の違いもあるため、すべてが推定誤差とは断定できない。ただし、過大なSL幅がRRや期待Rを悪化させていた可能性については検証する価値がある。

恒久的なルール変更は行わない。

### 8.3 反証可能な研究仮説

| 仮説 | 5営業日以内の観察条件 |
|--------|--------|
| 原油在庫増加による下落継続 | CLG27が72へ接近するか |
| 金融引き締めによる金価格下落 | GCG27が3450を下抜けるか |
| ハイテク株の調整継続 | NQH27が26600へ接近するか |
| 株式全体への売り波及 | ESH27が7180へ接近するか |
| ドル高継続 | DXYが107.65へ到達するか |
| 円固有の買い圧力 | DXY上昇時にもUSDJPYが下落するか |
| 長期金利の反応鈍化 | US10Yが5.10を突破できるか |

### 8.4 イベントリスク

| 日付 | イベント | 重要度 |
|--------|--------|--------|
| 12/31 | FOMC議事要旨公表済み | 高 |
| 12/31 | 中国製造業PMI | 中 |
| 12/31 | 年末ポジション調整 | 高 |
| 1/1 | 元日・主要市場休場 | 高 |
| 1/4 | 年初取引・資金再配分 | 高 |

個別取引所の短縮取引時刻、経済指標の正確な発表時刻は未照合。

5営業日決済は維持し、休場日は取引営業日として数えない。

## 9\. Obsidian保存用Observation Draft

```markdown
# TSO Observation — 2026-12-31

model: GPT-6.2 Sol
time_jst: 06:55
mode: NORMAL_DEFENSIVE
regime: RISK_OFF
market_leader: WTI
event_overlay: YEAR_END_LIQUIDITY

A_count: 3
B_count: 5
B_plus_reference_count: 2
NO_TRADE_count: 2

## ATR reference

atr_table: as_of=2026-12-29
atr_table_updated: 2026-12-30T17:34:15Z
atr_table_available: true
atr_fetch_attempt_count: 4
atr_fetch_method: github_connector
atr_verified_assets: 10
atr_blob_sha: e8565677ad7a21aac4807bf00d824a54b8ea24da

GOLD: 78.56
BTC: 2109.7
ETH: 70.588
WTI: 2.711
USDJPY: 0.7378
SPX: 117.97
NASDAQ: 624.18
DXY: 0.526
US10Y: 0.0446
VIX: 2.093

## Reference prices

GCG27: 3533.60
BTCUSD: 49000_approx
ETHUSD: 1536.23_as_of_20261229
CLG27: 76.36
USDJPY: 162.28
ESH27: 7366.75
NQH27: 27806.75
DXY: 106.92
US10Y: 5.05
VIX: 15.55_as_of_20261229

## Signal changes

GOLD: B_SELL_to_A_SELL
BTC: unchanged_NO_TRADE
ETH: unchanged_B_SELL
WTI: B_SELL_to_A_SELL
USDJPY: BUY_confidence_downgrade
SPX: SELL_confidence_upgrade
NASDAQ: B_SELL_to_A_SELL
DXY: unchanged_B_BUY
US10Y: BUY_confidence_downgrade
VIX: unchanged_NO_TRADE

## Research observations

EIA_crude_inventory_actual_million: 5.0
EIA_crude_inventory_expected_million: -2.1
EIA_inventory_surprise_million: 7.1

FOMC_minutes: hawkish
January_rate_hike_probability: 0.85

previous_direction_confirmed: 5
previous_direction_disconfirmed: 2
previous_direction_unresolved: 1

## Research focus

- Independent oil inventory shock
- Post-FOMC continuation
- Gold downside support breakdown
- Broadening equity weakness
- USDJPY divergence from DXY
- Estimated ATR versus original ATR
- Year-end liquidity and holiday gaps

## Quality

fresh_web_search: true
fresh_reference_prices: 8
fallback_reference_prices: 2
reference_prices_available: 10
atr_original_verified: true
atr_floor_compliant: 8
contract_mapping_verified: true
ledger_verified: false
invalidation_ids_identified: 9
invalidation_not_fired: 1
invalidation_unknown: 8
calibration_verified: false
external_write: false

daily_risk_cap_pct: 0.50
holding_period_business_days: 5
permanent_rule_change: false
```

## 10\. TSO\_LOG

### CSV

```csv
date,signal_id,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,rr,win_prob,expected_r,tq_score,opp_score,no_trade_score,risk_pct,regime,ems,ffs,cds,ias,cbs,mes,invalidation,verification_target,verified_status
2026-12-31,20261231_GOLD_SELL_RALLY,GOLD,SELL,A,RALLY,3550,3570,3660,3400,3330,1.60,0.64,0.50,86,88,25,0.50,RISK_OFF,80,81,86,79,86,84,above_3660_year_end_gap,GCG27_5D,partially_verified
2026-12-31,20261231_BTC_NONE_NO_TRADE,BTC,NONE,NO_TRADE,NO_TRADE,,,,,,,,,55,58,77,,MIXED,55,48,57,54,58,48,MES_below_50_ETF_CME_unresolved,BTCUSD_SPOT_5D,partially_verified
2026-12-31,20261231_ETH_SELL_RALLY,ETH,SELL,B,RALLY,1545,1565,1650,1410,1330,1.53,0.57,0.25,65,67,49,0.25,RISK_OFF,62,55,66,60,66,58,above_1650_crypto_rebound,ETHUSD_SPOT_5D,partially_verified
2026-12-31,20261231_WTI_SELL_RALLY,WTI,SELL,A,RALLY,77.2,78,81,72,69.5,1.65,0.65,0.54,89,91,23,0.50,RISK_OFF,84,88,89,83,89,87,above_81_supply_disruption,CLG27_5D,partially_verified
2026-12-31,20261231_USDJPY_BUY_PULLBACK,USDJPY,BUY,B,PULLBACK,161.9,162.2,161,163.65,164.4,1.52,0.53,0.13,60,61,59,0.25,MIXED,58,64,62,55,62,65,below_161_intervention,USDJPY_SPOT_5D,partially_verified
2026-12-31,20261231_SPX_SELL_RALLY,SPX,SELL,B,RALLY,7390,7420,7550,7180,7070,1.55,0.60,0.38,74,76,38,0.25,RISK_OFF,69,72,75,68,74,76,above_7550_equity_reversal,ESH27_5D,partially_verified
2026-12-31,20261231_NASDAQ_SELL_RALLY,NASDAQ,SELL,A,RALLY,27800,28000,28700,26600,25800,1.63,0.63,0.47,84,86,28,0.50,RISK_OFF,78,80,84,77,84,82,above_28700_year_end_gap,NQH27_5D,partially_verified
2026-12-31,20261231_DXY_BUY_PULLBACK,DXY,BUY,B,PULLBACK,106.5,106.7,105.9,107.65,108.3,1.50,0.60,0.36,79,81,37,0.25,RISK_OFF,72,79,80,72,80,81,below_105.9_dollar_reversal,DXY_INDEX_5D,partially_verified
2026-12-31,20261231_US10Y_BUY_PULLBACK,US10Y,BUY,B,PULLBACK,5.02,5.04,4.97,5.12,5.18,1.50,0.54,0.16,66,68,55,0.25,MIXED,63,68,67,60,67,70,below_4.97_bond_rally,US10Y_YIELD_5D,partially_verified
2026-12-31,20261231_VIX_NONE_NO_TRADE,VIX,NONE,NO_TRADE,NO_TRADE,,,,,,,,,52,53,75,,MIXED,53,55,55,51,55,63,latest_index_unconfirmed_event_decay,VIX_INDEX_5D,partially_verified
```

### JSON

```json
{
  "date": "2026-12-31",
  "model": "GPT-6.2 Sol",
  "market_leader": "WTI",
  "regime": "RISK_OFF",
  "counts": {
    "A": 3,
    "B": 5,
    "NO_TRADE": 2,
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
    ["2026-12-31","20261231_GOLD_SELL_RALLY","GOLD","SELL","A","RALLY",3550,3570,3660,3400,3330,1.60,0.64,0.50,86,88,25,0.50,"RISK_OFF",80,81,86,79,86,84,"above_3660_year_end_gap","GCG27_5D","partially_verified"],
    ["2026-12-31","20261231_BTC_NONE_NO_TRADE","BTC","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,55,58,77,null,"MIXED",55,48,57,54,58,48,"MES_below_50_ETF_CME_unresolved","BTCUSD_SPOT_5D","partially_verified"],
    ["2026-12-31","20261231_ETH_SELL_RALLY","ETH","SELL","B","RALLY",1545,1565,1650,1410,1330,1.53,0.57,0.25,65,67,49,0.25,"RISK_OFF",62,55,66,60,66,58,"above_1650_crypto_rebound","ETHUSD_SPOT_5D","partially_verified"],
    ["2026-12-31","20261231_WTI_SELL_RALLY","WTI","SELL","A","RALLY",77.2,78,81,72,69.5,1.65,0.65,0.54,89,91,23,0.50,"RISK_OFF",84,88,89,83,89,87,"above_81_supply_disruption","CLG27_5D","partially_verified"],
    ["2026-12-31","20261231_USDJPY_BUY_PULLBACK","USDJPY","BUY","B","PULLBACK",161.9,162.2,161,163.65,164.4,1.52,0.53,0.13,60,61,59,0.25,"MIXED",58,64,62,55,62,65,"below_161_intervention","USDJPY_SPOT_5D","partially_verified"],
    ["2026-12-31","20261231_SPX_SELL_RALLY","SPX","SELL","B","RALLY",7390,7420,7550,7180,7070,1.55,0.60,0.38,74,76,38,0.25,"RISK_OFF",69,72,75,68,74,76,"above_7550_equity_reversal","ESH27_5D","partially_verified"],
    ["2026-12-31","20261231_NASDAQ_SELL_RALLY","NASDAQ","SELL","A","RALLY",27800,28000,28700,26600,25800,1.63,0.63,0.47,84,86,28,0.50,"RISK_OFF",78,80,84,77,84,82,"above_28700_year_end_gap","NQH27_5D","partially_verified"],
    ["2026-12-31","20261231_DXY_BUY_PULLBACK","DXY","BUY","B","PULLBACK",106.5,106.7,105.9,107.65,108.3,1.50,0.60,0.36,79,81,37,0.25,"RISK_OFF",72,79,80,72,80,81,"below_105.9_dollar_reversal","DXY_INDEX_5D","partially_verified"],
    ["2026-12-31","20261231_US10Y_BUY_PULLBACK","US10Y","BUY","B","PULLBACK",5.02,5.04,4.97,5.12,5.18,1.50,0.54,0.16,66,68,55,0.25,"MIXED",63,68,67,60,67,70,"below_4.97_bond_rally","US10Y_YIELD_5D","partially_verified"],
    ["2026-12-31","20261231_VIX_NONE_NO_TRADE","VIX","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,52,53,75,null,"MIXED",53,55,55,51,55,63,"latest_index_unconfirmed_event_decay","VIX_INDEX_5D","partially_verified"]
  ],
  "quality": {
    "fresh_web_search": true,
    "fresh_reference_prices": 8,
    "fallback_reference_prices": 2,
    "reference_prices_available": 10,
    "atr_table_available": true,
    "atr_table_as_of": "2026-12-29",
    "atr_table_updated": "2026-12-30T17:34:15Z",
    "atr_fetch_attempt_count": 4,
    "atr_fetch_method": "github_connector",
    "atr_verified_assets": 10,
    "atr_floor_compliant": 8,
    "directional_signals": 8,
    "contract_mapping_verified": true,
    "ledger_verified": false,
    "invalidation_ids_identified": 9,
    "invalidation_not_fired": 1,
    "invalidation_unknown": 8,
    "calibration_verified": false,
    "external_write": false,
    "log_rows": 10,
    "columns_per_row": 28
  }
}
```

## 本日の実行品質

| 項目 | 結果 |
| --- | --- |
| 新規Web検索 | 成功 |
| 新規参考価格 | 8/10 |
| 代替基準価格 | 2/10 |
| ATR原本取得 | 成功 |
| ATR取得資産 | 10/10 |
| 指定限月確認 | 4/4 |
| ATR10下限適合 | 8/8 |
| RR算術検算 | 8/8 |
| 方向あり判断 | 8件 |
| TSO_LOG | 10資産・28列 |
| 恒久的ルール変更 | なし |
| 外部保存 | 未実施 |

残存課題は、ETH・VIXの最新価格、過去台帳との完全照合、無効化判定に必要な全期間高安、較正後勝率、前日値幅の一部確認である。

本日の運用上の最大の進展はATR10原本へのアクセス復旧である。 Web経由で取得できなかった場合も、GitHub接続経由で原本を取得できることが確認された。

売買判断ではWTI売りを最優先とし、GOLD・NASDAQ売りを次点とする。年末年始のギャップリスクを考慮しながら、日次リスク上限0.50%を維持する。
