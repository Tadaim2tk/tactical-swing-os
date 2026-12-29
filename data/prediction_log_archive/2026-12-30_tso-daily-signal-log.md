<!-- source: ChatGPT会話「TSO Daily Signal Log v2」定時実行 2026-12-30 07:00 JST -->
<!-- transport: ChatGPT read_thread complete; 判断時点 06:58 JST -->
<!-- archived_at: 2026-12-29T23:05:33Z / chars: 18576 / 値は無修正 -->

# Tactical Swing OS｜2026年12月30日（水）

実行モデル：GPT-6.2 Sol
判断時点：06:58 JST
運用モード：通常寄り防御
市場レジーム：RISK\_OFF / EVENT
本日の市場の主役：US10Y
基本保有期間：5営業日

## 1\. 本日の結論

**昨日のNASDAQ・GOLD・WTIの売り方向を維持する。ただし、本日は米長期金利の上昇が市場を動かす中心的な要因になっている。**

米10年債利回りは一時5.10%に到達。ドル高、金価格下落、ハイテク株下落、暗号資産下落という市場間の整合性が引き続き認められる。

日本時間明日午前4時のFOMC議事要旨を控え、新規A級は見送るが、方向性のある判断はB級として記帳する。

| 優先 | 資産 | 方向 | 判定 | 主観勝率 | 期待R |
|--------|--------|--------|--------|--------|--------|
| 1 | GOLD | SELL | B+ | 64% | \+0.48 |
| 2 | NASDAQ | SELL | B+ | 62% | \+0.43 |
| 3 | WTI | SELL | B+ | 61% | \+0.40 |
| 4 | DXY | BUY | B+ | 60% | \+0.37 |
| 5 | ETH | SELL | B | 58% | \+0.31 |
| 6 | US10Y | BUY | B | 58% | \+0.30 |
| 7 | USDJPY | BUY | B | 57% | \+0.26 |
| 8 | SPX | SELL | B | 55% | \+0.20 |
| 9 | BTC | NONE | NO\_TRADE | — | — |
| 10 | VIX | NONE | NO\_TRADE | — | — |

A級0件、B級8件、NO\_TRADE2件。

私は金融アドバイザーではありません。勝率・期待RはTSOの研究用主観評価であり、実測された勝率ではない。

## 2\. 前回判断の簡易検証

昨日はNASDAQ売りをA級、GOLD・WTI売りをB級上位とした。

| 資産 | 昨日の方向 | 昨日基準 | 今回参考値 | 方向評価 |
|--------|--------|--------|--------|--------|
| GOLD | SELL | 3597.80 | 3564.20 | 一致 |
| WTI | SELL | 79.89 | 78.93 | 一致 |
| NASDAQ | SELL | 27979 | 28013.50 | 不一致 |
| SPX | SELL | 7461 | 7454.50 | 一致 |
| DXY | BUY | 106.40 | 106.789 | 一致 |
| USDJPY | BUY | 162.86 | 162.71 | 不一致 |
| VIX | BUY | 約17.00 | 未確認 | 未確定 |

NASDAQについては、昨日の判断時参考価格との比較ではわずかに逆行しているが、12月29日の正式な市場セッションではNQH27が約0.61%下落している。

この違いは、判断時点の価格と前日清算値の違いによる。方向評価と約定後損益は区別する。

### 無効化判定

今回取得できた日足高値から、GOLD・NASDAQ・SPXについては昨日の無効化水準に到達していないと判断する。

| 資産 | 無効化水準 | 確認高値 | 判定 |
|--------|--------|--------|--------|
| GOLD | 3740超 | 3637.10 | not\_fired |
| NASDAQ | 29100超 | 28262.25 | not\_fired |
| SPX | 7680超 | 7488.00 | not\_fired |

出典：urlGOLD日足https://www.investing.com/commodities/gold-historical-data?cid=1178342、urlNASDAQ先物https://www.investing.com/indices/nq-100-futures-contracts/、urlSPX先物日足https://finance.yahoo.com/quote/ES%3DF/history/?frequency=1d。

invalidation\_check: 20261229\_GOLD\_SELL\_RALLY=not\_fired, 20261228\_ETH\_BUY\_PULLBACK=unknown, 20261229\_WTI\_SELL\_RALLY=unknown, 20261229\_USDJPY\_BUY\_PULLBACK=unknown, 20261229\_SPX\_SELL\_RALLY=not\_fired, 20261229\_NASDAQ\_SELL\_RALLY=not\_fired, 20261229\_DXY\_BUY\_PULLBACK=unknown, 20261228\_US10Y\_BUY\_PULLBACK=unknown, 20261229\_VIX\_BUY\_PULLBACK=unknown

BTCの最新方向あり判断IDは照合できていない。上記は直近の会話記録から特定できた9件であり、GitHub台帳との完全照合は未実施。

## 3\. 市場全体の前提

### 3.1 新規取得市場価格

| 資産 | 今回基準価格 | 参照系列 | データ状態 |
|--------|--------|--------|--------|
| GOLD | 3564.20 | GCG27 | 清算値報道 |
| BTC | 47875.88 | BTC/USD現物 | 遅延値 |
| ETH | 1532.63 | ETH/USD現物 | 遅延値 |
| WTI | 78.93 | CLG27 | 終値報道 |
| USDJPY | 162.71 | USDJPY | 日中値 |
| SPX | 7454.50 | ESH27 | 遅延値 |
| NASDAQ | 28013.50 | NQH27 | 遅延値 |
| DXY | 106.789 | ドル指数 | 遅延値 |
| US10Y | 5.06% | 米10年債利回り | 終値付近 |
| VIX | 未確認 | VIX指数 | 欠損 |

9資産の新規参考価格を取得。昨日取得できなかったETHについても、本日は新規取得に成功した。

価格は12月29日の米国市場を中心とする。BTC・ETH・DXYは20:53 UTC時点、ES・NQは16:06 ET時点の値を採用した。

### 3.2 市場の主要材料

| テーマ | 強度 | 方向への影響 |
|--------|--------|--------|
| 米長期金利上昇 | 94 | GOLD・NASDAQ売り |
| 米追加利上げ観測 | 91 | DXY買い |
| AI半導体輸出規制 | 83 | NASDAQ売り |
| FOMC議事要旨 | 92 | 全資産の変動リスク |
| 年末流動性低下 | 90 | スプレッド・変動拡大 |
| 中東原油供給リスク | 85 | WTI急反発リスク |
| 円買い介入警戒 | 87 | USDJPY急落リスク |

米国市場ではS&amp;P500が約0.3%、NASDAQ総合が約0.6%下落した。これらの現物指数は市場環境の確認にのみ使用し、TSOの売買水準にはES・NQ先物を使用している。

市場では1月の25bp追加利上げ確率が85%前後まで高まっているとの報道がある。

GOLDは2月限が3564.20ドルで清算。WTIは78.93ドルまで下落した。

**昨日の地政学主導のリスクオフから、金融引き締め・金利上昇主導のリスクオフへと重点が移っている。**

主な情報源：

- urlReuters：12月29日の世界市場https://www.reuters.com/world/china/global-markets-global-markets-2026-12-29/
- urlReuters：金価格と追加利上げ観測https://www.reuters.com/world/india/gold-inches-higher-investors-await-fed-minutes-rate-clues-2026-12-29/
- urlWSJ：原油市場https://www.wsj.com/finance/commodities-futures/oil-rises-amid-diminished-prospects-of-u-s-iran-talks-to-end-conflict-d03b22ff
- url株価指数先物・限月別価格https://www.insiderfinance.io/stock-futures
- url暗号資産・ドル指数https://j.gold/brief/
- urlLibella：限月別商品価格・為替https://libella-group.com/morning/2026-12-29/

### 3.3 ATR10取得状況

atr\_table: unavailable

今回は指定URLに加え、2つの代替経路を実際に開いた。

```text
atr_fetch_attempts:
1. https://raw.githubusercontent.com/Tadaim2tk/tactical-swing-os/main/data/atr10_reference.csv?d=20261230
   result: URL is not accessible via this tool

2. https://raw.githubusercontent.com/Tadaim2tk/tactical-swing-os/main/data/atr10_reference.csv
   result: URL is not accessible via this tool

3. https://github.com/Tadaim2tk/tactical-swing-os/blob/main/data/atr10_reference.csv
   result: URL is not accessible via this tool
```

昨日と異なり、指定された2回の再試行を実施した。

ATR原本は取得できなかったため、前回の推定値を引き継ぎ、取得できた日足値幅も考慮してSLを設計する。

| 資産 | 推定ATR10 | 基準系列 |
|--------|--------|--------|
| GOLD | 93.30 | GCG27 |
| BTC | 2515.90 | BTC/USD |
| ETH | 99.163 | ETH/USD |
| WTI | 3.039 | CLG27 |
| USDJPY | 0.7294 | USDJPY |
| SPX | 157.68 | ESH27 |
| NASDAQ | 805.71 | NQH27 |
| DXY | 0.646 | DXY |
| US10Y | 0.061 | US10Y |
| VIX | 3.205 | VIX指数 |

先物4資産の基準限月は、前回の指定と現在の中心限月が一致していることを確認した。

参照：url先物限月情報https://waypointquant.com/tools/futures-symbol-converter

## 4\. 10資産別判断

### 売買水準一覧

| 資産 | 方向 | Entry帯 | SL | TP1 | TP2 | RR |
|--------|--------|--------|--------|--------|--------|--------|
| GOLD | SELL | 3575–3595 | 3700 | 3400 | 3300 | 1.61 |
| BTC | NONE | — | — | — | — | — |
| ETH | SELL | 1550–1570 | 1680 | 1380 | 1280 | 1.50 |
| WTI | SELL | 79.50–80.50 | 84.00 | 74.00 | 71.50 | 1.50 |
| USDJPY | BUY | 162.30–162.50 | 161.50 | 163.75 | 164.50 | 1.50 |
| SPX | SELL | 7460–7490 | 7660 | 7200 | 7080 | 1.49 |
| NASDAQ | SELL | 28000–28200 | 29100 | 26400 | 25500 | 1.70 |
| DXY | BUY | 106.40–106.60 | 105.70 | 107.70 | 108.40 | 1.50 |
| US10Y | BUY | 5.03–5.05 | 4.96 | 5.16 | 5.22 | 1.50 |
| VIX | NONE | — | — | — | — | — |

### 4.1 GOLD — B SELL\_RALLY

**本日の最上位候補。**

| 評価項目 | 数値 |
|--------|--------|
| CBS | 85 |
| EMS | 79 |
| MES | 83 |
| 主観勝率 | 64% |
| 期待R | \+0.48 |
| 想定MAE | 0.23R |

金価格は昨日に続いて下落した。

重要なのは、ドル高だけでなく、米長期金利上昇も同時に進んでいることである。地政学的な安全資産需要が存在するにもかかわらず、金価格は上昇を維持できていない。

昨日のEntry帯3615～3635から、本日は3575～3595へ引き下げる。

無効化：3700超。

モデル上のA級数値条件には適合するが、FOMC議事要旨前のためB級に留める。

### 4.2 BTC — NO\_TRADE

| 評価項目 | 数値 |
|--------|--------|
| CBS | 68 |
| EMS | 62 |
| MES | 46 |

47875.88ドル。米金利上昇、ドル高、ハイテク株下落と整合する弱い値動きが続いている。

方向としては下落優位だが、最新ETFフロー、CME建玉、basisを十分確認できていない。

MES50未満のBTC固有ルールを適用する。

### 4.3 ETH — B SELL\_RALLY

| 評価項目 | 数値 |
|--------|--------|
| CBS | 68 |
| EMS | 64 |
| MES | 61 |
| 主観勝率 | 58% |
| 期待R | \+0.31 |
| 想定MAE | 0.36R |

昨日は価格取得不足で見送ったが、本日は1532.63ドルを取得した。

BTCの弱さに加え、金融引き締め観測によるリスク資産からの資金流出が継続する可能性を評価する。

1550～1570への反発を売り方向で観察する。

無効化：1680超。

### 4.4 WTI — B SELL\_RALLY

| 評価項目 | 数値 |
|--------|--------|
| CBS | 82 |
| EMS | 74 |
| MES | 78 |
| 主観勝率 | 61% |
| 期待R | \+0.40 |
| 想定MAE | 0.31R |

WTIは78.93ドル。昨日から売り判断を維持する。

中東情勢の悪化で一時上昇しても、代替輸送経路や供給継続が価格上昇を抑えているとの報道がある。

供給懸念が存在するにもかかわらず、原油価格が上昇を維持できないことを重視する。

無効化：84.00超。

### 4.5 USDJPY — B BUY\_PULLBACK

| 評価項目 | 数値 |
|--------|--------|
| CBS | 72 |
| EMS | 65 |
| MES | 70 |
| 主観勝率 | 57% |
| 期待R | \+0.26 |
| 想定MAE | 0.40R |

米金利上昇はドル円の買い材料である。

ただし、163円付近では介入警戒が強く、DXY買いと比較して価格の非連続的な下落リスクが大きい。

本日19時には日本の外国為替介入実績の公表予定もある。

無効化：161.50割れ。

Entry未到達による期待Rの減額は行わない。

### 4.6 SPX — B SELL\_RALLY

| 評価項目 | 数値 |
|--------|--------|
| CBS | 65 |
| EMS | 61 |
| MES | 65 |
| 主観勝率 | 55% |
| 期待R | \+0.20 |
| 想定MAE | 0.40R |

ESH27は7454.50。

NASDAQほどの弱さはなく、株式市場全体の売り判断には相対的に低い確信度を設定する。

ESH27の200日移動平均は約7433との分析があり、現在価格はその近辺にある。支持帯から反発する可能性を考慮する。

無効化：7660超。

### 4.7 NASDAQ — B SELL\_RALLY

| 評価項目 | 数値 |
|--------|--------|
| CBS | 83 |
| EMS | 77 |
| MES | 81 |
| 主観勝率 | 62% |
| 期待R | \+0.43 |
| 想定MAE | 0.27R |

昨日の売り方向を維持する。

NQH27は28013.50。前営業日比約0.61%下落した。米長期金利上昇とAI関連銘柄への売り圧力が引き続き重荷となっている。

NQH27の200日移動平均は約28485との分析があり、現在はこれを下回っている。

昨日の売買水準は引き続き有効と判断し、変更しない。

無効化：29100超。

Entry未到達による期待Rの減額は行わない。

### 4.8 DXY — B BUY\_PULLBACK

| 評価項目 | 数値 |
|--------|--------|
| CBS | 81 |
| EMS | 73 |
| MES | 80 |
| 主観勝率 | 60% |
| 期待R | \+0.37 |
| 想定MAE | 0.30R |

DXYは106.789。

米追加利上げ観測と長期金利上昇がドル高を支えている。GOLD・ETH・NASDAQの売り判断とも整合する。

USDJPYと比較すると、日本当局の直接的な為替介入リスクへの依存度が低い。

無効化：105.70割れ。

### 4.9 US10Y — B BUY\_PULLBACK

| 評価項目 | 数値 |
|--------|--------|
| CBS | 78 |
| EMS | 71 |
| MES | 81 |
| 主観勝率 | 58% |
| 期待R | \+0.30 |
| 想定MAE | 0.34R |

昨日の見送りから利回り上昇判断へ変更する。

米10年債利回りは一時5.10%に到達。追加利上げ観測、国債需給、インフレ懸念が金利上昇を支えている。

ただし、FOMC議事要旨の内容次第では急低下する可能性もある。

無効化：4.96%割れ。

BUYは債券価格の上昇ではなく、利回りの上昇を意味する。

### 4.10 VIX — NO\_TRADE

| 評価項目 | 数値 |
|--------|--------|
| CBS | 54 |
| EMS | 50 |
| MES | 61 |

株価下落とイベントリスクからボラティリティ上昇圧力は残っている。

一方、最新のVIX現物指数を数値として確認できておらず、キューバ情勢への市場反応も昨日より限定的になっている。

価格水準と方向性の両方に不確実性があるため、新規判断は見送る。昨日の方向あり判断は無効化確認対象として維持する。

## 5\. A級候補

本日のA級：0件。

GOLDはモデル上の数値条件を満たしている。

| A級条件 | 必須値 | GOLD |
|--------|--------|--------|
| CBS | 75以上 | 85 |
| EMS | 65以上 | 79 |
| expected\_r | 0.45以上 | 0.48 |
| MAE | 0.25R以下 | 0.23R |
| RR | 1.20以上 | 1.61 |

A級を付与しない理由はFOMC議事要旨前のイベントリスクであり、ロット制約やATR原本の欠損だけを理由としたものではない。

## 6\. B級監視候補

| 優先 | 資産 | 方向 | RR | 勝率 | 期待R |
|--------|--------|--------|--------|--------|--------|
| 1 | GOLD | SELL | 1.61 | 64% | 0.48 |
| 2 | NASDAQ | SELL | 1.70 | 62% | 0.43 |
| 3 | WTI | SELL | 1.50 | 61% | 0.40 |
| 4 | DXY | BUY | 1.50 | 60% | 0.37 |
| 5 | ETH | SELL | 1.50 | 58% | 0.31 |
| 6 | US10Y | BUY | 1.50 | 58% | 0.30 |
| 7 | USDJPY | BUY | 1.50 | 57% | 0.26 |
| 8 | SPX | SELL | 1.49 | 55% | 0.20 |

B+観察候補：GOLD、NASDAQ、WTI、DXY。

USDJPY・US10YもCBS・EMS・RRの条件を満たすが、較正後勝率の原本を確認できていない。本日のB+表記は未較正の参考分類であり、正式な較正結果ではない。

### リスク配分

| 組み合わせ | 合計リスク | 評価 |
|--------|--------|--------|
| GOLD＋WTI | 0.50% | 優先 |
| NASDAQ＋WTI | 0.50% | 次点 |
| GOLD＋NASDAQ | 0.50% | 金利要因が重複 |
| DXY＋USDJPY | 0.50% | ドル要因が重複 |

GOLD・NASDAQ・DXYは別資産でも、実質的には米金利上昇という共通仮説に依存している。

分散を考慮する場合、原油固有の需給要因を持つWTIとの組み合わせの方が合理的である。

## 7\. 触らない資産

| 資産 | 理由 |
|--------|--------|
| BTC | MES46・ETF/CME需給根拠不足 |
| VIX | 最新価格未確認・地政学リスクの再評価 |

## 8\. 後日検証ポイント

### 8.1 SL・RR検算

Entry帯の最もSLに近い価格からも、推定ATR10以上の距離を確保した。

| 資産 | 推定ATR10 | 最短SL幅 | 中点SL幅 | TP1距離 | RR |
|--------|--------|--------|--------|--------|--------|
| GOLD | 93.30 | 105 | 115 | 185 | 1.61 |
| ETH | 99.163 | 110 | 120 | 180 | 1.50 |
| WTI | 3.039 | 3.50 | 4.00 | 6.00 | 1.50 |
| USDJPY | 0.7294 | 0.80 | 0.90 | 1.35 | 1.50 |
| SPX | 157.68 | 170 | 185 | 275 | 1.49 |
| NASDAQ | 805.71 | 900 | 1000 | 1700 | 1.70 |
| DXY | 0.646 | 0.70 | 0.80 | 1.20 | 1.50 |
| US10Y | 0.061 | 0.07 | 0.08 | 0.12 | 1.50 |

推定ATR下限適合：8/8件。

GOLDの前日取得値幅83.70、NASDAQの299.50、SPXの50.00については、いずれも採用した推定ATR10を下回っている。

### 8.2 本日の反証可能な研究仮説

| 仮説 | 5営業日以内の観察条件 |
|--------|--------|
| 金利上昇主導のGOLD下落 | GCG27が3400へ接近するか |
| NASDAQの相対的弱さ | NQの騰落率がESを下回るか |
| 原油の供給懸念耐性 | CLG27が74へ接近するか |
| ドル高継続 | DXYが107.70へ到達するか |
| ETHの下落継続 | ETHが1380へ接近するか |
| 米金利上昇継続 | US10Yが5.16%へ到達するか |

特に今回は、金利上昇とGOLD下落の関係が、FOMC議事要旨通過後にも維持されるかを検証する。

### 8.3 主要イベント

日本時間。

| 日時 | イベント | 重要度 |
|--------|--------|--------|
| 12/30 19:00 | 日本・外国為替介入実績 | 高 |
| 12/30 23:45 | 米シカゴPMI | 中 |
| 12/31 04:00 | FOMC議事要旨 | 最重要 |
| 12/31 10:30 | 中国製造業PMI | 中 |
| 12/31 22:30 | 米新規失業保険申請件数 | 中 |
| 1/1 | 元日・主要市場休場 | 高 |

出典：url松井証券・年末年始のマーケットイベントhttps://finance.matsui.co.jp/news/653225/index

年末年始の休場を含むため、5営業日の評価窓は通常より暦日ベースで長くなる。

## 9\. Obsidian保存用Observation Draft

```markdown
# TSO Observation — 2026-12-30

model: GPT-6.2 Sol
time_jst: 06:58
mode: NORMAL_DEFENSIVE
regime: RISK_OFF
event_overlay: FOMC_MINUTES
market_leader: US10Y

A_count: 0
B_count: 8
B_plus_reference_count: 4
NO_TRADE_count: 2

atr_table: unavailable
atr_fetch_attempt_count: 3
atr_retry_complete: true
atr_reference: previous_report_estimate

## Reference prices

GOLD_GCG27: 3564.20
BTCUSD: 47875.88
ETHUSD: 1532.63
WTI_CLG27: 78.93
USDJPY: 162.71
SPX_ESH27: 7454.50
NASDAQ_NQH27: 28013.50
DXY: 106.789
US10Y: 5.06
VIX: null

## Signal changes

GOLD: SELL_confidence_upgrade
BTC: unchanged_NO_TRADE
ETH: NO_TRADE_to_SELL
WTI: unchanged_SELL
USDJPY: BUY_confidence_downgrade
SPX: unchanged_SELL
NASDAQ: A_SELL_to_B_SELL
DXY: BUY_confidence_upgrade
US10Y: NO_TRADE_to_BUY
VIX: BUY_to_NO_TRADE

## Research focus

- Yield-driven risk-off regime
- Gold sensitivity to higher yields
- NASDAQ relative weakness
- Oil resilience to geopolitical supply risks
- FOMC minutes event response
- Year-end liquidity distortion

## Data quality

fresh_web_search: true
fresh_reference_prices: 9
atr_original_verified: false
atr_retry_complete: true
front_contract_mapping_confirmed: true
ledger_verified: false
invalidation_ids_identified: 9
invalidation_not_fired: 3
invalidation_unknown: 6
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
2026-12-30,20261230_GOLD_SELL_RALLY,GOLD,SELL,B,RALLY,3575,3595,3700,3400,3300,1.61,0.64,0.48,85,87,29,0.25,EVENT,79,80,85,78,85,83,above_3700_FOMC_reversal,GCG27_5D,partially_verified
2026-12-30,20261230_BTC_NONE_NO_TRADE,BTC,NONE,NO_TRADE,NO_TRADE,,,,,,,,,63,65,79,,RISK_OFF,62,46,66,59,68,46,MES_below_50_ETF_CME_unconfirmed,BTCUSD_SPOT_5D,partially_verified
2026-12-30,20261230_ETH_SELL_RALLY,ETH,SELL,B,RALLY,1550,1570,1680,1380,1280,1.50,0.58,0.31,67,70,46,0.25,RISK_OFF,64,58,68,63,68,61,above_1680_FOMC_reversal,ETHUSD_SPOT_5D,partially_verified
2026-12-30,20261230_WTI_SELL_RALLY,WTI,SELL,B,RALLY,79.5,80.5,84,74,71.5,1.50,0.61,0.40,81,83,34,0.25,EVENT,74,78,81,75,82,78,above_84_supply_disruption,CLG27_5D,partially_verified
2026-12-30,20261230_USDJPY_BUY_PULLBACK,USDJPY,BUY,B,PULLBACK,162.3,162.5,161.5,163.75,164.5,1.50,0.57,0.26,71,72,49,0.25,EVENT,65,70,72,63,72,70,below_161.5_intervention_FOMC,USDJPY_SPOT_5D,partially_verified
2026-12-30,20261230_SPX_SELL_RALLY,SPX,SELL,B,RALLY,7460,7490,7660,7200,7080,1.49,0.55,0.20,64,66,54,0.25,RISK_OFF,61,63,65,60,65,65,above_7660_FOMC_reversal,ESH27_5D,partially_verified
2026-12-30,20261230_NASDAQ_SELL_RALLY,NASDAQ,SELL,B,RALLY,28000,28200,29100,26400,25500,1.70,0.62,0.43,82,84,32,0.25,EVENT,77,79,83,76,83,81,above_29100_FOMC_reversal,NQH27_5D,partially_verified
2026-12-30,20261230_DXY_BUY_PULLBACK,DXY,BUY,B,PULLBACK,106.4,106.6,105.7,107.7,108.4,1.50,0.60,0.37,80,82,37,0.25,EVENT,73,78,81,73,81,80,below_105.7_FOMC_reversal,DXY_INDEX_5D,partially_verified
2026-12-30,20261230_US10Y_BUY_PULLBACK,US10Y,BUY,B,PULLBACK,5.03,5.05,4.96,5.16,5.22,1.50,0.58,0.30,77,79,44,0.25,EVENT,71,75,78,70,78,81,below_4.96_FOMC_reversal,US10Y_YIELD_5D,partially_verified
2026-12-30,20261230_VIX_NONE_NO_TRADE,VIX,NONE,NO_TRADE,NO_TRADE,,,,,,,,,48,49,78,,EVENT,50,52,54,49,54,61,latest_index_price_unconfirmed,VIX_INDEX_5D,unverified
```

### JSON

```json
{
  "date": "2026-12-30",
  "model": "GPT-6.2 Sol",
  "market_leader": "US10Y",
  "regime": "RISK_OFF",
  "event_overlay": "FOMC_MINUTES",
  "counts": {
    "A": 0,
    "B": 8,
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
    ["2026-12-30","20261230_GOLD_SELL_RALLY","GOLD","SELL","B","RALLY",3575,3595,3700,3400,3300,1.61,0.64,0.48,85,87,29,0.25,"EVENT",79,80,85,78,85,83,"above_3700_FOMC_reversal","GCG27_5D","partially_verified"],
    ["2026-12-30","20261230_BTC_NONE_NO_TRADE","BTC","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,63,65,79,null,"RISK_OFF",62,46,66,59,68,46,"MES_below_50_ETF_CME_unconfirmed","BTCUSD_SPOT_5D","partially_verified"],
    ["2026-12-30","20261230_ETH_SELL_RALLY","ETH","SELL","B","RALLY",1550,1570,1680,1380,1280,1.50,0.58,0.31,67,70,46,0.25,"RISK_OFF",64,58,68,63,68,61,"above_1680_FOMC_reversal","ETHUSD_SPOT_5D","partially_verified"],
    ["2026-12-30","20261230_WTI_SELL_RALLY","WTI","SELL","B","RALLY",79.5,80.5,84,74,71.5,1.50,0.61,0.40,81,83,34,0.25,"EVENT",74,78,81,75,82,78,"above_84_supply_disruption","CLG27_5D","partially_verified"],
    ["2026-12-30","20261230_USDJPY_BUY_PULLBACK","USDJPY","BUY","B","PULLBACK",162.3,162.5,161.5,163.75,164.5,1.50,0.57,0.26,71,72,49,0.25,"EVENT",65,70,72,63,72,70,"below_161.5_intervention_FOMC","USDJPY_SPOT_5D","partially_verified"],
    ["2026-12-30","20261230_SPX_SELL_RALLY","SPX","SELL","B","RALLY",7460,7490,7660,7200,7080,1.49,0.55,0.20,64,66,54,0.25,"RISK_OFF",61,63,65,60,65,65,"above_7660_FOMC_reversal","ESH27_5D","partially_verified"],
    ["2026-12-30","20261230_NASDAQ_SELL_RALLY","NASDAQ","SELL","B","RALLY",28000,28200,29100,26400,25500,1.70,0.62,0.43,82,84,32,0.25,"EVENT",77,79,83,76,83,81,"above_29100_FOMC_reversal","NQH27_5D","partially_verified"],
    ["2026-12-30","20261230_DXY_BUY_PULLBACK","DXY","BUY","B","PULLBACK",106.4,106.6,105.7,107.7,108.4,1.50,0.60,0.37,80,82,37,0.25,"EVENT",73,78,81,73,81,80,"below_105.7_FOMC_reversal","DXY_INDEX_5D","partially_verified"],
    ["2026-12-30","20261230_US10Y_BUY_PULLBACK","US10Y","BUY","B","PULLBACK",5.03,5.05,4.96,5.16,5.22,1.50,0.58,0.30,77,79,44,0.25,"EVENT",71,75,78,70,78,81,"below_4.96_FOMC_reversal","US10Y_YIELD_5D","partially_verified"],
    ["2026-12-30","20261230_VIX_NONE_NO_TRADE","VIX","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,48,49,78,null,"EVENT",50,52,54,49,54,61,"latest_index_price_unconfirmed","VIX_INDEX_5D","unverified"]
  ],
  "quality": {
    "fresh_web_search": true,
    "fresh_reference_prices": 9,
    "atr_fetch_attempt_count": 3,
    "atr_retry_complete": true,
    "atr_table_available": false,
    "directional_signals": 8,
    "estimated_atr_floor_compliant": 8,
    "front_contract_mapping_confirmed": true,
    "ledger_verified": false,
    "invalidation_ids_identified": 9,
    "invalidation_not_fired": 3,
    "invalidation_unknown": 6,
    "calibration_verified": false,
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
| 新規参考価格取得 | 9/10 |
| ATR原本アクセス | 3経路試行・取得失敗 |
| ATR再試行規則 | 履行 |
| 先物中心限月確認 | 4/4 |
| 過去判断ID特定 | 9件 |
| 無効化価格判定 | 3件 |
| ETF・CME需給確認 | 不十分 |
| RR算術検算 | 8/8 |
| 推定ATR下限適合 | 8/8 |
| TSO\_LOG | 10資産・28列 |
| 恒久的ルール変更 | なし |
| 外部保存 | 未実施 |

残存する問題はATR原本へのアクセス、VIX最新価格、過去台帳の完全照合、較正値の確認である。ATRについては今回は指定の再試行を完了したが、原本取得には至らなかった。

**本日の優先順位はGOLD売り、NASDAQ売り、WTI売り。** 昨日よりGOLDの優位性が高まったと評価する。FOMC議事要旨前であることを考慮しつつ、方向あり判断8件を研究台帳用に残す。
