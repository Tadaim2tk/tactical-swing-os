<!-- source: ChatGPT会話「TSO Daily Signal Log v2」定時実行 2026-12-28 07:00 JST -->
<!-- transport: read_thread truncated at 20000 chars; remaining visible text from ChatGPT browser, table formatting reconstructed, original Markdown incomplete; 判断時点 06:57 JST -->
<!-- archived_at: 2026-12-27T23:04:55Z / chars: 20368 / 値は無修正 -->

# Tactical Swing OS｜2026年12月28日（月）

実行モデル：GPT-6.2 Sol
判断時点：06:57 JST
評価期間：5営業日
運用モード：通常寄り防御
市場レジーム：RISK\_ON
本日の市場の主役：SPX

## 1\. 本日の結論

**本日の優先候補はSPXの押し目買い、WTIの戻り売り、ETHの押し目買い。**

昨日までの判断に対し、本日はCMEの限月別清算価格を新規取得した。米国株式先物の上昇、VIXの低下、原油の下落を確認できている。

暗号資産についてもBTCが50000ドルを回復し、ETHが1600ドル台を回復した。昨日よりリスク選好が改善している。

| 優先 | 資産 | 方向 | 判定 | 主観勝率 | 期待R |
|--------|--------|--------|--------|--------|--------|
| 1 | SPX | BUY | A | 64% | \+0.49 |
| 2 | WTI | SELL | B+ | 61% | \+0.40 |
| 3 | ETH | BUY | B+ | 59% | \+0.35 |
| 4 | NASDAQ | BUY | B+ | 58% | \+0.33 |
| 5 | US10Y | BUY | B+ | 57% | \+0.28 |
| 6 | USDJPY | BUY | B | 55% | \+0.24 |
| 7 | GOLD | SELL | B | 51% | \+0.12 |
| 8 | BTC | NONE | NO\_TRADE | — | — |
| 9 | DXY | NONE | NO\_TRADE | — | — |
| 10 | VIX | NONE | NO\_TRADE | — | — |

- A級：1件
- B級：6件（B+参考4件を含む）
- NO\_TRADE：3件
- 日次最大リスク：0.50%

SPXの評価を昨日のB級からA級へ引き上げる。ただし、年末の薄商いと寄り付きの価格変動には注意する。

私は金融アドバイザーではありません。以下はTSOの研究・検証用の主観的売買判断である。

## 2\. 前回判断の簡易検証

昨日の方向あり判断7件と、それ以前のDXY・VIXの判断を対象とする。

| 資産 | 最新判断日 | 無効化水準 | 判定 |
|--------|--------|--------|--------|
| GOLD | 12/27 | 3780超 | unknown |
| ETH | 12/27 | 1400割れ | not\_fired |
| WTI | 12/27 | 86.50超 | unknown |
| USDJPY | 12/27 | 160.55割れ | unknown |
| SPX | 12/27 | 7250割れ | unknown |
| NASDAQ | 12/27 | 27050割れ | unknown |
| DXY | 12/24 | 105.25割れ | not\_fired |
| US10Y | 12/27 | 4.94割れ | unknown |
| VIX | 12/23 | 12.80割れ | not\_fired |

invalidation\_check: 20261227\_GOLD\_SELL\_RALLY=unknown, 20261227\_ETH\_BUY\_PULLBACK=not\_fired, 20261227\_WTI\_SELL\_RALLY=unknown, 20261227\_USDJPY\_BUY\_PULLBACK=unknown, 20261227\_SPX\_BUY\_PULLBACK=unknown, 20261227\_NASDAQ\_BUY\_PULLBACK=unknown, 20261224\_DXY\_BUY\_PULLBACK=not\_fired, 20261227\_US10Y\_BUY\_PULLBACK=unknown, 20261223\_VIX\_BUY\_PULLBACK=not\_fired

ETHの12月27日の安値は取得先によって1565～1575ドル付近。1400ドルの無効化水準には到達していない。DXYの12月24日安値は105.97、VIXは14.69である。citeturn540576search10turn540576search1turn177107search8turn174163search2

先物については昨日の判断後に形成された新しい営業日足がないため、unknownとする。

BTCの過去の方向あり判断については最新台帳との照合が未完了であり、対象一覧の完全性は保証できない。

## 3\. 市場全体の前提

### 3.1 最新取得価格

12月25日はクリスマス休場のため、米国市場については12月24日の清算値・終値を採用する。

| 資産 | 基準価格 | 前日比・参考 | データ日 |
|--------|--------|--------|--------|
| GOLD | 3646.70 | \+0.78% | 12/24 |
| BTC | 50235.10 | \+1.82% | 12/27 |
| ETH | 1607.45 | \+1.78% | 12/27 |
| WTI | 80.93 | \-0.44% | 12/24 |
| USDJPY | 161.93 | \-0.01% | 12/25 |
| SPX | 7494.25 | \+0.71% | 12/24 |
| NASDAQ | 28272.50 | \+0.46% | 12/24 |
| DXY | 106.06 | \-0.28% | 12/24 |
| US10Y | 5.03% | — | 12/24 |
| VIX | 14.82 | \-5.48% | 12/24 |

先物4資産はCMEの限月別清算値を使用。暗号資産は12月27日UTCの日中値であり、確定日足ではない。

取得元：

- CME：urlGOLDhttps://www.cmegroup.com/markets/metals/precious/gold/settlements、urlWTIhttps://www.cmegroup.com/markets/energy/crude-oil/light-sweet-crude/settlements、urlSPXhttps://www.cmegroup.com/markets/equities/sp/e-mini-sandp500/settlements、urlNASDAQhttps://www.cmegroup.com/markets/equities/nasdaq/e-mini-nasdaq-100/settlements
- Investing.com：urlBTChttps://www.investing.com/crypto/bitcoin/historical-data、urlETHhttps://www.investing.com/crypto/ethereum/historical-data、urlUSDJPYhttps://jp.investing.com/currencies/usd-jpy-historical-data、urlDXYhttps://jp.investing.com/indices/usdollar-historical-data
- urlVIX・Yahoo Financehttps://finance.yahoo.com/quote/%5EVIX/history/
- urlReuters・12月24日世界市場https://www.reuters.com/world/china/global-markets-update-1-2026-12-24/

### 3.2 本日の市場テーマ

| テーマ | 強度 | 影響 |
|--------|--------|--------|
| 米中貿易休戦延長 | 84 | 株式にプラス |
| 年末リスク選好改善 | 81 | 株式・暗号資産にプラス |
| AI半導体輸出規制 | 78 | NASDAQの上値抑制 |
| 米長期金利5%台 | 82 | GOLD・成長株の重荷 |
| 原油供給懸念の緩和 | 79 | WTIにマイナス |
| 円買い介入警戒 | 77 | USDJPYの上値抑制 |
| 年末低流動性 | 89 | 全資産の急変リスク |

米中の関税抑制を伴う貿易休戦が延長され、米国株式市場には追い風となっている。一方、米国の対中AI半導体輸出規制強化と中国側の対抗措置の可能性は残る。citeturn177107news48

この組み合わせから、NASDAQよりSPXの方向性を高く評価する。

### 3.3 BTC・ETHの需給変化

| 日付 | BTC/USD | ETH/USD |
|--------|--------|--------|
| 12/21 | 45018 | 1487 |
| 12/22 | 48039 | 1547 |
| 12/23 | 47043 | 1526 |
| 12/24 | 49214 | 1561 |
| 12/25 | 49887 | 1589 |
| 12/26 | 49336 | 1579 |
| 12/27 | 50235 | 1607 |

12月21日からの上昇率：

| 資産 | 上昇率 |
|--------|--------|
| BTC | \+11.59% |
| ETH | \+8.09% |

citeturn720212search10turn540576search0

BTCの50000ドル回復は昨日からの明確な改善点。ただし、51000ドル付近までの上値抵抗は残っている。

12月24日のBTC現物ETFへの約2.82億ドルの資金流入も新規報道で確認したが、週間累計の資金流入は限定的だった。citeturn720212news9

また、12月27日にはBTCのマイニング難易度が5.9%低下した。マイナーの収益環境悪化を示す材料であり、中期的な供給構造の変化にも注意する。citeturn720212news2

### 3.4 ATR10取得結果

atr\_table: unavailable

本日は指定URLを実際に開き、以下の3経路を試行した。

| 順序 | 取得先 | 結果 |
|--------|--------|--------|
| 1 | raw CSV・`?d=20261228`付き | URL not accessible via this tool |
| 2 | raw CSV・パラメータなし | URL not accessible via this tool |
| 3 | GitHub上のCSVファイルページ | URL not accessible via this tool |

url指定ATR10原本https://raw.githubusercontent.com/Tadaim2tk/tactical-swing-os/main/data/atr10_reference.csv?d=20261228

今回はアクセスを実施したうえでの取得不能である。市場価格については取得に成功しているため、DATA\_UNAVAILABLEにはしない。

SLの設計には前回報告の参考ATR10を基礎とした推定値を使用する。

| 資産 | 参考ATR10 | 最新確認日足値幅 | 基準系列 |
|--------|--------|--------|--------|
| GOLD | 93.30 | 56.20 | GCG27 |
| BTC | 2515.90 | 1156.10 | BTC/USD |
| ETH | 99.163 | 41.70 | ETH/USD |
| WTI | 3.039 | 1.19 | CLG27 |
| USDJPY | 0.7294 | 0.24 | USDJPY |
| SPX | 157.68 | 59.75 | ESH27 |
| NASDAQ | 805.71 | 331.75 | NQH27 |
| DXY | 0.646 | 0.39 | DXY |
| US10Y | 0.061 | 未確認 | 米10年債利回り |
| VIX | 3.205 | 1.00 | VIX指数 |

BTC・ETHの12月27日の日足値幅は取得時点までの値。

先物の限月はCMEで確認できた中心限月を採用した。ATR原本のcontract列との一致は未確認だが、昨日の報告と同一限月である。

## 4\. 10資産別判断

### 売買水準一覧

| 資産 | 方向 | Entry帯 | SL | TP1 | TP2 | RR |
|--------|--------|--------|--------|--------|--------|--------|
| GOLD | SELL | 3670–3690 | 3790 | 3500 | 3400 | 1.64 |
| BTC | NONE | — | — | — | — | — |
| ETH | BUY | 1550–1580 | 1440 | 1760 | 1840 | 1.56 |
| WTI | SELL | 80.80–81.80 | 85.50 | 74.80 | 72.00 | 1.55 |
| USDJPY | BUY | 161.50–161.80 | 160.65 | 163.20 | 164.00 | 1.55 |
| SPX | BUY | 7450–7480 | 7280 | 7760 | 7900 | 1.59 |
| NASDAQ | BUY | 28000–28300 | 27150 | 29750 | 30500 | 1.60 |
| DXY | NONE | — | — | — | — | — |
| US10Y | BUY | 5.01–5.03 | 4.94 | 5.15 | 5.23 | 1.63 |
| VIX | NONE | — | — | — | — | — |

### 4.1 GOLD — B SELL\_RALLY

| 評価項目 | 数値 |
|--------|--------|
| 基準価格 | 3646.70 |
| CBS | 61 |
| EMS | 56 |
| MES | 61 |
| 主観勝率 | 51% |
| 期待R | \+0.12 |
| 想定MAE | 0.47R |

GOLDは米長期金利が5%台にあるにもかかわらず上昇している。戻り売りの方向は維持するが、金利以外の買い需要を軽視できない。

12月24日のGCG27高値は3677.60。Entry帯をこの高値周辺に設定する。

- Entry：3670–3690
- SL：3790
- TP1：3500
- TP2：3400
- 無効化：3790超

金利と金価格が同時に上昇する構造が継続する場合、売り仮説を再評価する。

### 4.2 BTC — NO\_TRADE

| 評価項目 | 数値 |
|--------|--------|
| 基準価格 | 50235 |
| CBS | 67 |
| EMS | 58 |
| MES | 56 |
| 昨日のMES | 49 |

BTCの短期価格構造は改善している。

| 水準 | 意味 |
|--------|--------|
| 52000 | 上昇加速の確認候補 |
| 51000 | 次の上値抵抗 |
| 50660 | クリスマスの高値付近 |
| 50235 | 最新参考価格 |
| 49145 | 12/27安値付近 |
| 48700 | 直近支持候補 |

MESは50を回復したものの、最新のCME固有建玉・basisの確認ができていない。ETF市場再開後の現物需要もまだ観測できない。

50000ドル回復だけでは反発の持続性を十分に判断できないため、現行のBTC固有ルールに従って見送る。

### 4.3 ETH — B BUY\_PULLBACK

| 評価項目 | 数値 |
|--------|--------|
| 基準価格 | 1607.45 |
| CBS | 73 |
| EMS | 66 |
| MES | 65 |
| 主観勝率 | 59% |
| 期待R | \+0.35 |
| 想定MAE | 0.34R |

昨日より評価を引き上げる。12月26日の下落後に1600ドル台を回復し、短期的な安値切り上げが確認できる。

- Entry：1550–1580
- SL：1440
- TP1：1760
- TP2：1840
- 無効化：1440割れ

昨日との変更：

| 項目 | 昨日 | 本日 |
|--------|--------|--------|
| Entry中点 | 1525 | 1565 |
| SL | 1400 | 1440 |
| TP1 | 1725 | 1760 |
| 主観勝率 | 54% | 59% |
| 期待R | \+0.22 | \+0.35 |

上昇を反映してEntry帯を40ドル引き上げた。SL幅は縮小していない。

### 4.4 WTI — B SELL\_RALLY

| 評価項目 | 数値 |
|--------|--------|
| 基準価格 | 80.93 |
| CBS | 80 |
| EMS | 72 |
| MES | 75 |
| 主観勝率 | 61% |
| 期待R | \+0.40 |
| 想定MAE | 0.32R |

**本日の売り方向では最優先候補。**

米国によるイランへの即時軍事行動の可能性が後退し、供給途絶懸念が緩和されている。また、米原油在庫は市場予想に反して増加した。

一方、中東のエネルギー施設やタンカーへの攻撃に関する報道は続いており、供給リスクは完全には解消していない。citeturn177107news49

- Entry：80.80–81.80
- SL：85.50
- TP1：74.80
- TP2：72.00
- 無効化：85.50超、または重大な供給途絶による仮説崩壊

供給ショック直後のmomentum追随ではなく、戻り売りとして記帳する。

### 4.5 USDJPY — B BUY\_PULLBACK

| 評価項目 | 数値 |
|--------|--------|
| 基準価格 | 161.93 |
| CBS | 66 |
| EMS | 61 |
| MES | 64 |
| 主観勝率 | 55% |
| 期待R | \+0.24 |
| 想定MAE | 0.40R |

米長期金利の高止まりによるドル買い圧力を評価する。

一方、162円付近での上値抵抗と円買い介入のリスクがある。日本銀行公表の12月24日17時時点のドル円は161.91～161.93円だった。citeturn174163search48

- Entry：161.50–161.80
- SL：160.65
- TP1：163.20
- TP2：164.00
- 無効化：160.65割れ

Entry未到達時の判断日終値での成行参加規則を維持する。未到達による期待Rの減額は行っていない。

### 4.6 SPX — A BUY\_PULLBACK

| 評価項目 | 数値 |
|--------|--------|
| 基準価格 | 7494.25 |
| CBS | 85 |
| EMS | 79 |
| MES | 83 |
| 主観勝率 | 64% |
| 期待R | \+0.49 |
| 想定MAE | 0.24R |

**本日の最優先候補。**

米中貿易休戦延長、VIXの低下、株式先物の上昇が同時に確認できる。

ESH27の12月24日高値は7499.75、安値は7440.00、清算値は7494.25。日中レンジの上部で取引を終えている。citeturn177107search6

- Entry：7450–7480
- SL：7280
- TP1：7760
- TP2：7900
- 無効化：7280割れ
- リスク：0.50%

高値圏の買いとなるため、寄り付き直後の上昇を無条件に追うのではなく、Entry帯への押しを対象とする。

### 4.7 NASDAQ — B BUY\_PULLBACK

| 評価項目 | 数値 |
|--------|--------|
| 基準価格 | 28272.50 |
| CBS | 74 |
| EMS | 67 |
| MES | 71 |
| 主観勝率 | 58% |
| 期待R | \+0.33 |
| 想定MAE | 0.36R |

株式全体のリスク選好改善は追い風。ただし、AI半導体の対中輸出規制と米長期金利5%台が相対的な弱材料となる。

- Entry：28000–28300
- SL：27150
- TP1：29750
- TP2：30500
- 無効化：27150割れ

SPXと同方向だが、独立した2つの収益機会としては扱わない。

Entry未到達による期待Rの減額は行っていない。

### 4.8 DXY — NO\_TRADE

| 評価項目 | 数値 |
|--------|--------|
| 基準価格 | 106.06 |
| CBS | 56 |
| EMS | 53 |
| MES | 57 |

12月24日は106.36から105.97までのレンジで推移し、106.06で終了した。

米金利が高止まりする一方、ドル指数は下落している。金利とドルの方向が一致していないため、新規方向判断を見送る。

### 4.9 US10Y — B BUY\_PULLBACK

| 評価項目 | 数値 |
|--------|--------|
| 基準利回り | 5.03% |
| CBS | 74 |
| EMS | 68 |
| MES | 72 |
| 主観勝率 | 57% |
| 期待R | \+0.28 |
| 想定MAE | 0.37R |

米インフレの高止まりを背景とした利回り上昇仮説を維持する。

- Entry：5.01–5.03%
- SL：4.94%
- TP1：5.15%
- TP2：5.23%
- 無効化：4.94%割れ

BUYは米国債価格の上昇ではなく、利回りの上昇を意味する。

### 4.10 VIX — NO\_TRADE

| 評価項目 | 数値 |
|--------|--------|
| 基準価格 | 14.82 |
| CBS | 57 |
| EMS | 52 |
| MES | 56 |

VIXの推移：

| 日付 | 終値 |
|--------|--------|
| 12/14 | 24.61 |
| 12/15 | 25.40 |
| 12/16 | 23.77 |
| 12/17 | 20.38 |
| 12/18 | 17.39 |
| 12/21 | 17.00 |
| 12/22 | 17.35 |
| 12/23 | 15.68 |
| 12/24 | 14.82 |

citeturn174163search3

12月15日から約42%低下している。

株式買い判断を支持する材料だが、VIX自体についてはさらなる低下余地と急反発リスクが競合しており、明確な方向優位性を認めない。

## 5\. A級候補

### SPX — BUY\_PULLBACK

| 条件 | 必須値 | 本日 | 判定 |
|--------|--------|--------|--------|
| CBS | 75以上 | 85 | 適合 |
| EMS | 65以上 | 79 | 適合 |
| 期待R | 0.45以上 | 0.49 | 適合 |
| 想定MAE | 0.25R以下 | 0.24R | 適合 |
| RR | 1.20以上 | 1.59 | 適合 |
| 最短SL幅 | 参考ATR10以上 | 170 | 適合 |
| SL距離/TP1距離 | 2.0以下 | 0.63 | 適合 |

注文設計：

| 項目 | 数値 |
|--------|--------|
| Entry下限 | 7450 |
| Entry上限 | 7480 |
| Entry中点 | 7465 |
| SL | 7280 |
| TP1 | 7760 |
| TP2 | 7900 |
| RR | 1.59 |
| 主観勝率 | 64% |
| 期待R | \+0.49 |
| リスク | 0.50% |
| 基準限月 | ESH27 |

ATR原本を取得できていないため、SL幅の適合は推定値に基づく。A級判定は暫定的なモデル評価であり、最新ATRによる適合を保証するものではない。

XM等で発注する際は、ESH27と取引対象CFDとの価格差に注意する。

## 6\. B級監視候補

| 優先 | 資産 | 方向 | CBS | EMS | RR | 勝率 | 期待R |
|--------|--------|--------|--------|--------|--------|--------|--------|
| 1 | WTI | SELL | 80 | 72 | 1.55 | 61% | 0.40 |
| 2 | ETH | BUY | 73 | 66 | 1.56 | 59% | 0.35 |
| 3 | NASDAQ | BUY | 74 | 67 | 1.60 | 58% | 0.33 |
| 4 | US10Y | BUY | 74 | 68 | 1.63 | 57% | 0.28 |
| 5 | USDJPY | BUY | 66 | 61 | 1.55 | 55% | 0.24 |
| 6 | GOLD | SELL | 61 | 56 | 1.64 | 51% | 0.12 |

B+観察候補（参考）：WTI、ETH、NASDAQ、US10Y。

較正後勝率の正式な確認はできていないため、生の主観勝率を用いた参考分類とする。TSO\_LOGにはすべてrank=Bで記帳する。

### 日次リスク配分案

| 組み合わせ | リスク合計 |
|--------|--------|
| SPX単独 | 0.50% |
| WTI＋ETH | 0.50% |
| WTI＋NASDAQ | 0.50% |

SPXとNASDAQの同時参加は株式市場へのリスク集中になる。A級のSPXに0.50%を配分する場合、他の新規参加余力はない。

## 7\. 触らない資産

| 資産 | 見送り理由 | 再評価条件 |
|--------|--------|--------|
| BTC | CME需給根拠不足 | 51000突破・現物需要確認 |
| DXY | 金利とドルの方向不一致 | 106.50回復または105.90割れ |
| VIX | 低下余地と反発リスクの競合 | 株式との相関構造変化 |

## 8\. 後日検証ポイント

### 8.1 SL・RR検算

RRはEntry中点から再計算する。

| 資産 | 参考ATR10 | 最短SL幅 | 中点SL幅 | TP1距離 | RR |
|--------|--------|--------|--------|--------|--------|
| GOLD | 93.30 | 100 | 110 | 180 | 1.64 |
| ETH | 99.163 | 110 | 125 | 195 | 1.56 |
| WTI | 3.039 | 3.70 | 4.20 | 6.50 | 1.55 |
| USDJPY | 0.7294 | 0.85 | 1.00 | 1.55 | 1.55 |
| SPX | 157.68 | 170 | 185 | 295 | 1.59 |
| NASDAQ | 805.71 | 850 | 1000 | 1600 | 1.60 |
| US10Y | 0.061 | 0.07 | 0.08 | 0.13 | 1.63 |

参考ATR10下限適合：7/7件。

最新ATR原本との適合は未確認。

### 8.2 今回の重点研究仮説

**VIXの急速な低下が、株式の上昇継続をどの程度予測できるか。**

今回のSPXのA級判定には、VIXの低下を重要な根拠として使用した。

ただし、VIXの低下には次の2つの解釈がある。

| 仮説 | 予想される結果 |
|--------|--------|
| リスクプレミアムの正常化 | 株式上昇が継続する |
| 楽観の行き過ぎ | 株式上昇が失速しVIXが反発する |

今回の判断を、VIX低下率とその後5営業日の株式リターンを比較するための観測事例として残す。

また、SPXとNASDAQの相対評価についても、半導体規制と金利上昇がNASDAQの相対的な弱さにつながるかを検証する。

### 8.3 今週のイベントリスク

| 日付 | イベント・要因 | 影響 |
|--------|--------|--------|
| 12/28 | 米国市場・ETF取引再開 | 全資産 |
| 12/30前後 | FOMC議事要旨への警戒 | 金利・為替・株式 |
| 12/31 | 年末ポジション調整 | 全資産 |
| 1/1 | 元日休場 | 流動性・持ち越し |

FOMC議事要旨の正式公表日時は今回の検索では確認できていない。確定日程として扱わない。

5営業日の時間決済については、元日の休場を営業日として数えない。

## 9\. Obsidian保存用Observation Draft

```markdown
# TSO Observation — 2026-12-28

model: GPT-6.2 Sol
execution: DAILY
time_jst: 06:57
regime: RISK_ON
market_leader: SPX
mode: NORMAL_DEFENSIVE

atr_table: unavailable
atr_fetch_attempted: true
atr_fetch_attempt_count: 3
atr_reference: previous_report_estimate

A_count: 1
B_count: 6
B_plus_reference_count: 4
NO_TRADE_count: 3

## Reference prices

GOLD_GCG27: 3646.70
BTCUSD: 50235.10
ETHUSD: 1607.45
WTI_CLG27: 80.93
USDJPY: 161.93
SPX_ESH27: 7494.25
NASDAQ_NQH27: 28272.50
DXY: 106.06
US10Y: 5.03
VIX: 14.82

## Changes

SPX: B_to_A
ETH: confidence_upgrade
WTI: confidence_upgrade
NASDAQ: confidence_upgrade
USDJPY: confidence_upgrade
BTC: MES_recovery_49_to_56
GOLD: confidence_downgrade
DXY: unchanged_NO_TRADE
VIX: unchanged_NO_TRADE

## Research hypotheses

1. VIXの急低下とSPXの5営業日上昇継続性。
2. 半導体規制下でのSPX対NASDAQ相対優位性。
3. 原油供給リスク縮小後の戻り売り。
4. BTCの50000回復とETF資金流入の持続性。

## Data quality

fresh_web_search: true
reference_prices_available: 10
CME_contract_prices_available: 4
atr_original_verified: false
latest_CME_BTC_basis_verified: false
ledger_verified: false
invalidation_complete: false
calibration_verified: false
official_event_calendar_verified: false
external_write: false

## Execution

daily_risk_cap_pct: 0.50
A_risk_pct: 0.50
B_risk_pct: 0.25
holding_period_business_days: 5
position_size_constraint_in_signal: false
permanent_rule_change: false
```

## 10\. TSO\_LOG

### CSV

```csv
date,signal_id,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,rr,win_prob,expected_r,tq_score,opp_score,no_trade_score,risk_pct,regime,ems,ffs,cds,ias,cbs,mes,invalidation,verification_target,verified_status
2026-12-28,20261228_GOLD_SELL_RALLY,GOLD,SELL,B,RALLY,3670,3690,3790,3500,3400,1.64,0.51,0.12,60,61,62,0.25,MIXED,56,60,58,57,61,61,above_3790_gold_strength,GCG27_5D,partially_verified
2026-12-28,20261228_BTC_NONE_NO_TRADE,BTC,NONE,NO_TRADE,NO_TRADE,,,,,,,,,64,65,68,,MIXED,58,57,65,65,67,56,CME_basis_unconfirmed_resistance_51000,BTCUSD_SPOT_5D,partially_verified
2026-12-28,20261228_ETH_BUY_PULLBACK,ETH,BUY,B,PULLBACK,1550,1580,1440,1760,1840,1.56,0.59,0.35,72,74,43,0.25,RISK_ON,66,65,73,68,73,65,below_1440_rebound_failure,ETHUSD_SPOT_5D,partially_verified
2026-12-28,20261228_WTI_SELL_RALLY,WTI,SELL,B,RALLY,80.8,81.8,85.5,74.8,72,1.55,0.61,0.40,79,81,34,0.25,EVENT,72,75,78,74,80,75,above_85.5_supply_shock_return,CLG27_5D,partially_verified
2026-12-28,20261228_USDJPY_BUY_PULLBACK,USDJPY,BUY,B,PULLBACK,161.5,161.8,160.65,163.2,164,1.55,0.55,0.24,66,67,52,0.25,MIXED,61,65,64,62,66,64,below_160.65_yen_strength,USDJPY_SPOT_5D,partially_verified
2026-12-28,20261228_SPX_BUY_PULLBACK,SPX,BUY,A,PULLBACK,7450,7480,7280,7760,7900,1.59,0.64,0.49,84,86,25,0.50,RISK_ON,79,80,84,77,85,83,below_7280_broad_rally_failure,ESH27_5D,partially_verified
2026-12-28,20261228_NASDAQ_BUY_PULLBACK,NASDAQ,BUY,B,PULLBACK,28000,28300,27150,29750,30500,1.60,0.58,0.33,73,75,44,0.25,RISK_ON,67,69,74,66,74,71,below_27150_equity_rally_failure,NQH27_5D,partially_verified
2026-12-28,20261228_DXY_NONE_NO_TRADE,DXY,NONE,NO_TRADE,NO_TRADE,,,,,,,,,55,52,75,,MIXED,53,56,54,52,56,57,yield_dollar_divergence,DXY_INDEX_5D,partially_verified
2026-12-28,20261228_US10Y_BUY_PULLBACK,US10Y,BUY,B,PULLBACK,5.01,5.03,4.94,5.15,5.23,1.63,0.57,0.28,72,74,46,0.25,MIXED,68,71,73,66,74,72,below_4.94_yield_reversal,US10Y_YIELD_5D,partially_verified
2026-12-28,20261228_VIX_NONE_NO_TRADE,VIX,NONE,NO_TRADE,NO_TRADE,,,,,,,,,54,52,76,,RISK_ON,52,54,57,58,57,56,compressed_volatility_reversal_risk,VIX_INDEX_5D,partially_verified
```

### JSON

```json
{
  "date": "2026-12-28",
  "model": "GPT-6.2 Sol",
  "market_leader": "SPX",
  "regime": "RISK_ON",
  "atr_table": {
    "status": "unavailable",
    "fetch_attempted": true,
    "attempt_count": 3,
    "reference": "previous_report_estimate"
  },
  "counts": {
    "A": 1,
    "B": 6,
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
    ["2026-12-28","20261228_GOLD_SELL_RALLY","GOLD","SELL","B","RALLY",3670,3690,3790,3500,3400,1.64,0.51,0.12,60,61,62,0.25,"MIXED",56,60,58,57,61,61,"above_3790_gold_strength","GCG27_5D","partially_verified"],
    ["2026-12-28","20261228_BTC_NONE_NO_TRADE","BTC","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,64,65,68,null,"MIXED",58,57,65,65,67,56,"CME_basis_unconfirmed_resistance_51000","BTCUSD_SPOT_5D","partially_verified"],
    ["2026-12-28","20261228_ETH_BUY_PULLBACK","ETH","BUY","B","PULLBACK",1550,1580,1440,1760,1840,1.56,0.59,0.35,72,74,43,0.25,"RISK_ON",66,65,73,68,73,65,"below_1440_rebound_failure","ETHUSD_SPOT_5D","partially_verified"],
    ["2026-12-28","20261228_WTI_SELL_RALLY","WTI","SELL","B","RALLY",80.8,81.8,85.5,74.8,72,1.55,0.61,0.40,79,81,34,0.25,"EVENT",72,75,78,74,80,75,"above_85.5_supply_shock_return","CLG27_5D","partially_verified"],
    ["2026-12-28","20261228_USDJPY_BUY_PULLBACK","USDJPY","BUY","B","PULLBACK",161.5,161.8,160.65,163.2,164,1.55,0.55,0.24,66,67,52,0.25,"MIXED",61,65,64,62,66,64,"below_160.65_yen_strength","USDJPY_SPOT_5D","partially_verified"],
    ["2026-12-28","20261228_SPX_BUY_PULLBACK","SPX","BUY","A","PULLBACK",7450,7480,7280,7760,7900,1.59,0.64,0.49,84,86,25,0.50,"RISK_ON",79,80,84,77,85,83,"below_7280_broad_rally_failure","ESH27_5D","partially_verified"],
    ["2026-12-28","20261228_NASDAQ_BUY_PULLBACK","NASDAQ","BUY","B","PULLBACK",28000,28300,27150,29750,30500,1.60,0.58,0.33,73,75,44,0.25,"RISK_ON",67,69,74,66,74,71,"below_27150_equity_rally_failure","NQH27_5D","partially_verified"],
    ["2026-12-28","20261228_DXY_NONE_NO_TRADE","DXY","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,55,52,75,null,"MIXED",53,56,54,52,56,57,"yield_dollar_divergence","DXY_INDEX_5D","partially_verified"],
    ["2026-12-28","20261228_US10Y_BUY_PULLBACK","US10Y","BUY","B","PULLBACK",5.01,5.03,4.94,5.15,5.23,1.63,0.57,0.28,72,74,46,0.25,"MIXED",68,71,73,66,74,72,"below_4.94_yield_reversal","US10Y_YIELD_5D","partially_verified"],
    ["2026-12-28","20261228_VIX_NONE_NO_TRADE","VIX","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,54,52,76,null,"RISK_ON",52,54,57,58,57,56,"compressed_volatility_reversal_risk","VIX_INDEX_5D","partially_verified"]
  ],
  "quality": {
    "fresh_web_search": true,
    "reference_prices_available": 10,
    "CME_contract_prices_available": 4,
    "atr_fetch_attempted": true,
    "atr_fetch_attempt_count": 3,
    "atr_table_available": false,
    "directional_signals": 7,
    "estimated_atr_floor_compliant": 7,
    "ledger_content_verified": false,
    "invalidation_verification_complete": false,
    "calibration_verified": false,
    "official_event_calendar_verified": false,
    "external_write": false,
    "log_rows": 10,
    "columns_per_row": 28
  }
}
```

---

## 本日の実行品質

| 項目 | 結果 |
|--------|--------|
| 新規Web検索 | 成功 |
| 10資産の基準価格取得 | 10/10 |
| CME限月別価格取得 | 4/4 |
| ATR原本アクセス試行 | 3回実施 |
| ATR原本取得 | 失敗 |
| ETFフロー確認 | 部分成功 |
| CME暗号資産basis確認 | 未完了 |
| 過去台帳照合 | 未完了 |
| RR算術検算 | 7/7 |
| 参考ATR下限適合 | 7/7 |
| TSO_LOG | 10資産・28列 |
| 外部保存 | 未実施 |
| 恒久的ルール変更 | なし |

本日は昨日と異なり、全10資産の価格基準を新規取得できた。ATR原本についても実際に3経路からアクセスを試みた。

残る問題はATR原本へのアクセス、過去台帳との照合、正式な勝率較正値の確認である。これらの欠損を明示したうえで、分析と日次記帳を継続する。

本日の判断はSPX買いを第一候補、WTI売りを第二候補とする。株式の上昇とVIXの低下が一致している点が、昨日からSPXの評価を引き上げた主な理由である。
