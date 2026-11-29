<!-- source: ChatGPT会話「TSO Daily Signal Log v2」定時実行 2026-11-30 07:00 JST -->
<!-- transport: Complete original read_thread message 17e025b4-9350-465c-9b64-b853f8b48585; raw markdown -->
<!-- archived_at: 2026-11-29T23:00:14Z / chars: 16845 / 値は無修正 -->

# Tactical Swing OS｜2026年11月30日（月）

実行モデル：GPT-6.2
判断時点：2026-11-30 07:00 JST
運用モード：通常寄り防御
評価期間：5営業日
本日の市場の主役：NASDAQ

`atr_table: as_of=2026-11-25`

## 1\. 本日の結論

米国株の反発、金の上昇、暗号資産の相対的な弱さが現在の市場の特徴である。米長期金利とドルも上昇しており、全面的なリスクオンへの転換とは判断しない。

本日は、NASDAQの反発継続、GOLDの買い需要、WTIの戻り売りを重点的に観察する。

| 資産 | 判断 | ランク | 主観勝率 | 期待R |
|--------|--------|--------|--------|--------|
| GOLD | BUY | B+ | 59% | \+0.40 |
| BTC | NONE | NO\_TRADE | — | — |
| ETH | SELL | B | 54% | \+0.18 |
| WTI | SELL | B | 57% | \+0.29 |
| USDJPY | NONE | NO\_TRADE | — | — |
| SPX | BUY | B | 56% | \+0.24 |
| NASDAQ | BUY | B+ | 60% | \+0.42 |
| DXY | BUY | B | 57% | \+0.30 |
| US10Y | NONE | NO\_TRADE | — | — |
| VIX | NONE | NO\_TRADE | — | — |

- A級：0件
- B+級：2件
- B級：4件
- NO\_TRADE：4件
- 日次最大リスク：0.50%
- 優先順位：NASDAQ → GOLD → DXY → WTI → SPX → ETH

B+は本文上の分類であり、台帳にはrank=Bとして記録する。

## 2\. 前回判断の簡易検証

11月29日の方向あり判断はGOLD、ETH、USDJPY、SPX、NASDAQの5資産だった。

| 資産 | 前回方向 | 無効化水準 | 本日の方向 |
|--------|--------|--------|--------|
| GOLD | BUY | 3480未満 | BUY継続 |
| ETH | BUY | 1520未満 | SELLへ変更 |
| USDJPY | BUY | 158.20未満 | 中立化 |
| SPX | BUY | 7000未満 | BUY継続 |
| NASDAQ | BUY | 25000未満 | BUY継続 |

ETHについては、米国株が大幅に反発した一方で暗号資産の反発が弱く、相対強度を重視して方向を変更する。

USDJPYは159円台後半に達しており、日米金利差による上昇圧力と日銀・介入リスクの非対称性が大きくなっている。

前回判断以降の完全な高値・安値系列、および前回の正確なsignal\_idを取得できていないため、invalidation\_checkの個別IDによる出力は未完了。推定IDや推定価格によるfired判定は行わない。

## 3\. 市場全体の前提

### 市場データ

米国市場は11月27日の短縮取引、暗号資産は11月29日の取得値を中心に使用する。

| 資産 | 基準価格 | ATR10 | ATR比率 | 価格時点 |
|--------|--------|--------|--------|--------|
| GOLD | 3639.60 | 126.37 | 3.57% | 11/27 |
| BTC | 60045 | 3376.10 | 5.64% | 11/29 |
| ETH | 1663.21 | 108.55 | 6.53% | 11/29 |
| WTI | 83.08 | 3.346 | 4.00% | 11/27 |
| USDJPY | 159.54 | 0.7278 | 0.46% | 11/27 |
| SPX | 7247.75 | 208.97 | 2.90% | 11/27途中 |
| NASDAQ | 26389.75 | 1152.40 | 4.42% | 11/27途中 |
| DXY | 104.01 | 0.497 | 0.48% | 11/27 |
| US10Y | 4.936 | 0.0797 | 1.64% | 11/27 |
| VIX | 23.81 | 7.427 | 27.71% | 11/27 |

GOLDはCOMEX2026年12月限（GCZ26）、WTIは2027年1月限、SPX・NASDAQは2026年12月限を基準とする。

金の中心限月は既に翌年2月限へ移行している。2月限3668.50と12月限3639.60を混同しない。

ES・NQについては11月27日の取引途中の先物価格を取得したが、同日の確定清算値は未確認。現物指数の終値で代用していない。

ATR10は指定の参照表から全10資産分を取得した。ATR比率は参照表作成時の価格に基づく。

### 市場レジーム

| 評価項目 | 主観評価 |
|--------|--------|
| 総合レジーム | MIXED |
| 米国株 | 短期反発 |
| ドル | 上昇優勢 |
| 米長期金利 | 上昇圧力 |
| 金 | 買い需要回復 |
| 原油 | 下落優勢 |
| 暗号資産 | 相対的弱気 |
| ボラティリティ | 高水準から低下 |

11月27日の米国市場では、S&amp;P500現物が1.60%、NASDAQ100現物が2.61%、半導体指数が4.69%上昇した。一方、米10年債利回りは4.936%まで上昇している。

株高と金利上昇の同時進行は、株式の反発が金融緩和期待だけによるものではないことを示唆する。ただし、月末のポジション調整やショートカバーの可能性も残る。

### イベントリスク

11月30日は月末フローに加え、日銀総裁発言、中国PMIを警戒する。今週は米国経済指標による金利再評価にも注意が必要である。

特にドル円は159円台後半という価格水準自体がイベントリスクを増幅する。

### データ取得元

- urlTSO指定ATR10参照表https://raw.githubusercontent.com/Tadaim2tk/tactical-swing-os/main/data/atr10_reference.csv
- url11月27日市場概況・Reutershttps://www.reuters.com/world/china/global-markets-global-markets-2026-11-27/
- url11月27日市場終値・限月別清算値https://ase-bot.live/resources/friday-close-november-27-2026
- url11月27日ES・NQ先物取引途中価格https://thetradesignal.com/brief/2026-11-27/premarket
- url11月29日暗号資産・為替データhttps://www.marketalleys.com/post/marketalleys-week-ahead-2026-11-30
- url11月30日以降の経済指標https://faircurve.io/insights/global-pulse/global-market-pulse-2026-11-30

## 4\. 10資産別判断

### GOLD — B+ BUY

12月限の基準価格：3639.60

金利とドルの上昇にもかかわらず、金が同一限月比較で約2.94%上昇している点を評価する。通常のドル安主導とは異なる買い需要が存在する可能性がある。

| 項目 | 判断 |
|--------|--------|
| Entry | 3600–3630 |
| SL | 3460 |
| TP1 | 3860 |
| TP2 | 3970 |
| SL距離 | 155 |
| ATR倍率 | 1.23 |
| RR | 1.58 |
| 主観勝率 | 59% |
| expected\_r | \+0.40 |
| MAE想定 | 0.29R |
| CBS | 74 |
| EMS | 66 |

A級に届かない理由は、急反発後の押し戻しリスクと期待R不足。ATR不足ではない。

無効化条件：3460割れ。

### BTC — NO\_TRADE

基準価格：60045

米国株の大幅反発に対してBTCの反応は弱い。60000付近では下落継続と短期的な売られ過ぎ反発の双方が考えられる。

ETFフロー、CME建玉、basisの確認が不足しており、MESは46と評価する。

方向の優位性を確定できないため見送り。

### ETH — B SELL

基準価格：1663.21

BTCに対する相対的な弱さと、米国株反発への追随不足を重視する。前回の反発狙いから戻り売りへ変更する。

| 項目 | 判断 |
|--------|--------|
| Entry | 1670–1700 |
| SL | 1820 |
| TP1 | 1490 |
| TP2 | 1400 |
| SL距離 | 135 |
| ATR倍率 | 1.24 |
| RR | 1.44 |
| 主観勝率 | 54% |
| expected\_r | \+0.18 |
| MAE想定 | 0.40R |
| CBS | 63 |
| EMS | 57 |

無効化条件：1820超え。

### WTI — B SELL

基準価格：83.08

11月27日の清算値は下落。供給不安が残る一方、原油市場の上値追随は弱い。

供給ショック直後の成行追随ではなく、戻り売りを選択する。

| 項目 | 判断 |
|--------|--------|
| Entry | 84.00–85.00 |
| SL | 88.50 |
| TP1 | 78.50 |
| TP2 | 75.50 |
| SL距離 | 4.00 |
| ATR倍率 | 1.20 |
| RR | 1.50 |
| 主観勝率 | 57% |
| expected\_r | \+0.29 |
| MAE想定 | 0.34R |
| CBS | 69 |
| EMS | 62 |

無効化条件：88.50超え。地政学的な供給ショックにも注意する。

### USDJPY — NO\_TRADE

基準価格：159.54

米長期金利上昇はドル円の上昇を支持する。しかし159円台後半では、日銀の政策発言や為替介入による急落リスクに対して、上方向の利益余地が不明瞭である。

成行参加規則を理由に見送るのではなく、価格構造と上下のリスク非対称性から方向なしと判断する。

### SPX — B BUY

参照価格：ES先物7247.75（11月27日取引途中）

株式市場全体の反発とVIX低下を評価する。ただし、短縮取引で形成された反発の持続性は未確認。

| 項目 | 判断 |
|--------|--------|
| Entry | 7250–7300 |
| SL | 7025 |
| TP1 | 7650 |
| TP2 | 7800 |
| SL距離 | 250 |
| ATR倍率 | 1.20 |
| RR | 1.50 |
| 主観勝率 | 56% |
| expected\_r | \+0.24 |
| MAE想定 | 0.36R |
| CBS | 68 |
| EMS | 63 |

無効化条件：7025割れ。

### NASDAQ — B+ BUY

参照価格：NQ先物26389.75（11月27日取引途中）

本日の最優先候補。

半導体株の反発が株式市場全体を上回っており、直近の売り圧力が短期的に後退した可能性がある。

ただし、米長期金利上昇とAI関連銘柄の評価修正リスクは残っている。

| 項目 | 判断 |
|--------|--------|
| Entry | 26300–26700 |
| SL | 25100 |
| TP1 | 28700 |
| TP2 | 29800 |
| SL距離 | 1400 |
| ATR倍率 | 1.21 |
| RR | 1.57 |
| 主観勝率 | 60% |
| expected\_r | \+0.42 |
| MAE想定 | 0.28R |
| CBS | 74 |
| EMS | 68 |

期待Rの算定ではEntry未到達による不参加確率を控除していない。

判断日の終値までにEntry帯へ到達しない場合は、既定の終値成行参加規則を適用する。ただし実際の約定価格に対するSL距離とRRの再確認が必要。

無効化条件：25100割れ。

### DXY — B BUY

基準価格：104.01

米長期金利の上昇とドルの底堅さが整合している。株高でもドルが崩れていない点を評価する。

| 項目 | 判断 |
|--------|--------|
| Entry | 103.85–104.05 |
| SL | 103.25 |
| TP1 | 105.00 |
| TP2 | 105.60 |
| SL距離 | 0.70 |
| ATR倍率 | 1.41 |
| RR | 1.50 |
| 主観勝率 | 57% |
| expected\_r | \+0.30 |
| MAE想定 | 0.31R |
| CBS | 69 |
| EMS | 64 |

無効化条件：103.25割れ。

### US10Y — NO\_TRADE

基準利回り：4.936%

金利上昇圧力は確認できるが、4.90～5.00%近辺では経済指標による再評価が起こりやすい。

また、株式反発が金利上昇を伴っているため、単純なリスクオン・リスクオフによる方向判定は困難。

### VIX — NO\_TRADE

基準値：23.81

前回値26.80から大きく低下したものの、ATR10は7.427と極めて大きい。

ボラティリティ低下が持続するか、短縮取引による一時的な低下かを区別する必要がある。

VIX指数そのものを参照し、VIX先物や関連ETFの価格で代用しない。

## 5\. A級候補

該当なし。

最もA級に近いNASDAQとGOLDについて、期待RとMAEの条件が未達である。いずれもB+として記帳し、方向判断自体は残す。

## 6\. B級監視候補

| 優先 | 資産 | 方向 | Entry | SL | TP1 | RR |
|--------|--------|--------|--------|--------|--------|--------|
| 1 | NASDAQ | BUY | 26300–26700 | 25100 | 28700 | 1.57 |
| 2 | GOLD | BUY | 3600–3630 | 3460 | 3860 | 1.58 |
| 3 | DXY | BUY | 103.85–104.05 | 103.25 | 105.00 | 1.50 |
| 4 | WTI | SELL | 84.00–85.00 | 88.50 | 78.50 | 1.50 |
| 5 | SPX | BUY | 7250–7300 | 7025 | 7650 | 1.50 |
| 6 | ETH | SELL | 1670–1700 | 1820 | 1490 | 1.44 |

B+観察候補：NASDAQ、GOLD。

各候補のリスク配分は0.25%。日次合計0.50%の制約を維持する。6件すべてへの同時参加を意味しない。

NASDAQとSPXは相関が高いため、同方向のリスク重複にも注意する。

## 7\. 触らない資産

| 資産 | 見送り理由 |
|--------|--------|
| BTC | MES不足・反発と下落継続の競合 |
| USDJPY | 介入・政策リスクと上値余地の非対称性 |
| US10Y | 5%近辺でのイベント感応度 |
| VIX | 高ボラティリティと方向持続性不足 |

## 8\. 後日検証ポイント

今回の重要な研究テーマは、株式・金・ドル・金利の同時上昇が持続可能な市場構造なのか、それとも月末のポジション調整なのかという点である。

| 検証対象 | 仮説 |
|--------|--------|
| NASDAQ | 半導体主導の反発が5営業日以内に継続する |
| GOLD | ドル高・金利高でも独立した買い需要が持続する |
| ETH | 株式市場に対する相対的弱さが継続する |
| WTI | 戻り売りが供給不安による買いを上回る |
| DXY | 米金利上昇との整合性が維持される |
| ATR10 | 1ATR以上のSLが方向判断の検証に有効か |

今回の全6方向あり判断について、SL幅は取得済みATR10の1倍以上を確保している。

ただし、全資産の直前営業日の完全な日足高安は未取得であり、前日値幅による追加拡張の必要性については検証余地が残る。

## 9\. Obsidian保存用Observation Draft

```markdown
---
date: 2026-11-30
model: GPT-6.2
system: Tactical Swing OS
regime: MIXED
market_leader: NASDAQ
atr_table_as_of: 2026-11-25
a_count: 0
b_count: 6
b_plus_count: 2
no_trade_count: 4
daily_risk_limit_pct: 0.50
verification_status: partially_verified
---

# Daily Observation

## Market structure
米国株・金・ドル・長期金利が同時上昇。
暗号資産は相対的に弱い。
月末調整と持続的な反発を区別する必要がある。

## Primary candidates
NASDAQ BUY
GOLD BUY

## Secondary candidates
DXY BUY
WTI SELL
SPX BUY
ETH SELL

## Research hypotheses
半導体主導の反発継続。
金の独立した買い需要。
ETHの相対的弱さ。
ATR10以上のSLによる方向検証。

## Data quality
ATR10参照表取得成功。
10資産の価格基準値取得成功。
ES/NQ確定清算値未確認。
ETFフロー・CME建玉・basis未確認。
過去signal_id照合未完了。
invalidation個別検証未完了。

## Execution
5営業日の時間決済を基本とする。
TP1/TP2は参考目標。
日次最大リスク0.50%。
```

## 10\. TSO\_LOG

### CSV

```csv
date,signal_id,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,rr,win_prob,expected_r,tq_score,opp_score,no_trade_score,risk_pct,regime,ems,ffs,cds,ias,cbs,mes,invalidation,verification_target,verified_status
2026-11-30,20261130_GOLD_BUY_PULLBACK,GOLD,BUY,B,PULLBACK,3600,3630,3460,3860,3970,1.58,0.59,0.40,73,76,38,0.25,MIXED,66,72,68,65,74,69,below_3460,GCZ26_5session,partially_verified
2026-11-30,20261130_BTC_NONE_NO_TRADE,BTC,NONE,NO_TRADE,NO_TRADE,,,,,,,,,43,44,76,,MIXED,46,42,48,45,47,46,ETF_CME_evidence_insufficient,BTCUSD_spot,partially_verified
2026-11-30,20261130_ETH_SELL_PULLBACK,ETH,SELL,B,PULLBACK,1670,1700,1820,1490,1400,1.44,0.54,0.18,62,64,48,0.25,MIXED,57,56,62,58,63,55,above_1820,ETHUSD_spot_5session,partially_verified
2026-11-30,20261130_WTI_SELL_PULLBACK,WTI,SELL,B,PULLBACK,84,85,88.5,78.5,75.5,1.50,0.57,0.29,68,70,42,0.25,MIXED,62,64,67,60,69,63,above_88.5_supply_shock,CLF27_5session,partially_verified
2026-11-30,20261130_USDJPY_NONE_NO_TRADE,USDJPY,NONE,NO_TRADE,NO_TRADE,,,,,,,,,52,48,79,,EVENT,51,63,48,35,53,58,BOJ_intervention_asymmetry,USDJPY_spot,partially_verified
2026-11-30,20261130_SPX_BUY_PULLBACK,SPX,BUY,B,PULLBACK,7250,7300,7025,7650,7800,1.50,0.56,0.24,67,69,43,0.25,MIXED,63,65,66,60,68,64,below_7025,ESZ26_5session,partially_verified
2026-11-30,20261130_NASDAQ_BUY_PULLBACK,NASDAQ,BUY,B,PULLBACK,26300,26700,25100,28700,29800,1.57,0.60,0.42,75,78,35,0.25,MIXED,68,73,70,64,74,68,below_25100,NQZ26_5session,partially_verified
2026-11-30,20261130_DXY_BUY_PULLBACK,DXY,BUY,B,PULLBACK,103.85,104.05,103.25,105,105.6,1.50,0.57,0.30,69,71,40,0.25,MIXED,64,68,65,61,69,67,below_103.25,DXY_index_5session,partially_verified
2026-11-30,20261130_US10Y_NONE_NO_TRADE,US10Y,NONE,NO_TRADE,NO_TRADE,,,,,,,,,54,49,72,,EVENT,53,59,51,44,54,56,macro_event_sensitivity,US10Y_yield_pct,partially_verified
2026-11-30,20261130_VIX_NONE_NO_TRADE,VIX,NONE,NO_TRADE,NO_TRADE,,,,,,,,,42,39,81,,MIXED,45,43,46,40,44,47,volatility_regime_uncertain,VIX_index,partially_verified
```

### JSON

```json
[
  {
    "date":"2026-11-30",
    "signal_id":"20261130_GOLD_BUY_PULLBACK",
    "asset":"GOLD",
    "side":"BUY",
    "rank":"B",
    "type":"PULLBACK",
    "entry_low":3600,
    "entry_high":3630,
    "sl":3460,
    "tp1":3860,
    "tp2":3970,
    "rr":1.58,
    "win_prob":0.59,
    "expected_r":0.40,
    "tq_score":73,
    "opp_score":76,
    "no_trade_score":38,
    "risk_pct":0.25,
    "regime":"MIXED",
    "ems":66,
    "ffs":72,
    "cds":68,
    "ias":65,
    "cbs":74,
    "mes":69,
    "invalidation":"below_3460",
    "verification_target":"GCZ26_5session",
    "verified_status":"partially_verified"
  },
  {
    "date":"2026-11-30",
    "signal_id":"20261130_BTC_NONE_NO_TRADE",
    "asset":"BTC",
    "side":"NONE",
    "rank":"NO_TRADE",
    "type":"NO_TRADE",
    "entry_low":null,
    "entry_high":null,
    "sl":null,
    "tp1":null,
    "tp2":null,
    "rr":null,
    "win_prob":null,
    "expected_r":null,
    "tq_score":43,
    "opp_score":44,
    "no_trade_score":76,
    "risk_pct":null,
    "regime":"MIXED",
    "ems":46,
    "ffs":42,
    "cds":48,
    "ias":45,
    "cbs":47,
    "mes":46,
    "invalidation":"ETF_CME_evidence_insufficient",
    "verification_target":"BTCUSD_spot",
    "verified_status":"partially_verified"
  },
  {
    "date":"2026-11-30",
    "signal_id":"20261130_ETH_SELL_PULLBACK",
    "asset":"ETH",
    "side":"SELL",
    "rank":"B",
    "type":"PULLBACK",
    "entry_low":1670,
    "entry_high":1700,
    "sl":1820,
    "tp1":1490,
    "tp2":1400,
    "rr":1.44,
    "win_prob":0.54,
    "expected_r":0.18,
    "tq_score":62,
    "opp_score":64,
    "no_trade_score":48,
    "risk_pct":0.25,
    "regime":"MIXED",
    "ems":57,
    "ffs":56,
    "cds":62,
    "ias":58,
    "cbs":63,
    "mes":55,
    "invalidation":"above_1820",
    "verification_target":"ETHUSD_spot_5session",
    "verified_status":"partially_verified"
  },
  {
    "date":"2026-11-30",
    "signal_id":"20261130_WTI_SELL_PULLBACK",
    "asset":"WTI",
    "side":"SELL",
    "rank":"B",
    "type":"PULLBACK",
    "entry_low":84,
    "entry_high":85,
    "sl":88.5,
    "tp1":78.5,
    "tp2":75.5,
    "rr":1.50,
    "win_prob":0.57,
    "expected_r":0.29,
    "tq_score":68,
    "opp_score":70,
    "no_trade_score":42,
    "risk_pct":0.25,
    "regime":"MIXED",
    "ems":62,
    "ffs":64,
    "cds":67,
    "ias":60,
    "cbs":69,
    "mes":63,
    "invalidation":"above_88.5_supply_shock",
    "verification_target":"CLF27_5session",
    "verified_status":"partially_verified"
  },
  {
    "date":"2026-11-30",
    "signal_id":"20261130_USDJPY_NONE_NO_TRADE",
    "asset":"USDJPY",
    "side":"NONE",
    "rank":"NO_TRADE",
    "type":"NO_TRADE",
    "entry_low":null,
    "entry_high":null,
    "sl":null,
    "tp1":null,
    "tp2":null,
    "rr":null,
    "win_prob":null,
    "expected_r":null,
    "tq_score":52,
    "opp_score":48,
    "no_trade_score":79,
    "risk_pct":null,
    "regime":"EVENT",
    "ems":51,
    "ffs":63,
    "cds":48,
    "ias":35,
    "cbs":53,
    "mes":58,
    "invalidation":"BOJ_intervention_asymmetry",
    "verification_target":"USDJPY_spot",
    "verified_status":"partially_verified"
  },
  {
    "date":"2026-11-30",
    "signal_id":"20261130_SPX_BUY_PULLBACK",
    "asset":"SPX",
    "side":"BUY",
    "rank":"B",
    "type":"PULLBACK",
    "entry_low":7250,
    "entry_high":7300,
    "sl":7025,
    "tp1":7650,
    "tp2":7800,
    "rr":1.50,
    "win_prob":0.56,
    "expected_r":0.24,
    "tq_score":67,
    "opp_score":69,
    "no_trade_score":43,
    "risk_pct":0.25,
    "regime":"MIXED",
    "ems":63,
    "ffs":65,
    "cds":66,
    "ias":60,
    "cbs":68,
    "mes":64,
    "invalidation":"below_7025",
    "verification_target":"ESZ26_5session",
    "verified_status":"partially_verified"
  },
  {
    "date":"2026-11-30",
    "signal_id":"20261130_NASDAQ_BUY_PULLBACK",
    "asset":"NASDAQ",
    "side":"BUY",
    "rank":"B",
    "type":"PULLBACK",
    "entry_low":26300,
    "entry_high":26700,
    "sl":25100,
    "tp1":28700,
    "tp2":29800,
    "rr":1.57,
    "win_prob":0.60,
    "expected_r":0.42,
    "tq_score":75,
    "opp_score":78,
    "no_trade_score":35,
    "risk_pct":0.25,
    "regime":"MIXED",
    "ems":68,
    "ffs":73,
    "cds":70,
    "ias":64,
    "cbs":74,
    "mes":68,
    "invalidation":"below_25100",
    "verification_target":"NQZ26_5session",
    "verified_status":"partially_verified"
  },
  {
    "date":"2026-11-30",
    "signal_id":"20261130_DXY_BUY_PULLBACK",
    "asset":"DXY",
    "side":"BUY",
    "rank":"B",
    "type":"PULLBACK",
    "entry_low":103.85,
    "entry_high":104.05,
    "sl":103.25,
    "tp1":105,
    "tp2":105.6,
    "rr":1.50,
    "win_prob":0.57,
    "expected_r":0.30,
    "tq_score":69,
    "opp_score":71,
    "no_trade_score":40,
    "risk_pct":0.25,
    "regime":"MIXED",
    "ems":64,
    "ffs":68,
    "cds":65,
    "ias":61,
    "cbs":69,
    "mes":67,
    "invalidation":"below_103.25",
    "verification_target":"DXY_index_5session",
    "verified_status":"partially_verified"
  },
  {
    "date":"2026-11-30",
    "signal_id":"20261130_US10Y_NONE_NO_TRADE",
    "asset":"US10Y",
    "side":"NONE",
    "rank":"NO_TRADE",
    "type":"NO_TRADE",
    "entry_low":null,
    "entry_high":null,
    "sl":null,
    "tp1":null,
    "tp2":null,
    "rr":null,
    "win_prob":null,
    "expected_r":null,
    "tq_score":54,
    "opp_score":49,
    "no_trade_score":72,
    "risk_pct":null,
    "regime":"EVENT",
    "ems":53,
    "ffs":59,
    "cds":51,
    "ias":44,
    "cbs":54,
    "mes":56,
    "invalidation":"macro_event_sensitivity",
    "verification_target":"US10Y_yield_pct",
    "verified_status":"partially_verified"
  },
  {
    "date":"2026-11-30",
    "signal_id":"20261130_VIX_NONE_NO_TRADE",
    "asset":"VIX",
    "side":"NONE",
    "rank":"NO_TRADE",
    "type":"NO_TRADE",
    "entry_low":null,
    "entry_high":null,
    "sl":null,
    "tp1":null,
    "tp2":null,
    "rr":null,
    "win_prob":null,
    "expected_r":null,
    "tq_score":42,
    "opp_score":39,
    "no_trade_score":81,
    "risk_pct":null,
    "regime":"MIXED",
    "ems":45,
    "ffs":43,
    "cds":46,
    "ias":40,
    "cbs":44,
    "mes":47,
    "invalidation":"volatility_regime_uncertain",
    "verification_target":"VIX_index",
    "verified_status":"partially_verified"
  }
]
```

### 出力監査

| 監査項目 | 結果 |
|--------|--------|
| 対象資産 | 10/10 |
| CSVデータ行 | 10 |
| 固定列数 | 28 |
| ATR参照表取得 | 10/10 |
| SLのATR10下限 | 6/6適合 |
| RR再計算 | 6/6一致 |
| B級監視候補の記帳 | 6/6 |
| DATA\_UNAVAILABLE | 非該当 |
| 過去invalidation個別照合 | 未完了 |
| 日次ログ出力 | 完了 |

本日の重点観察はNASDAQとGOLD。特にNASDAQについては、短縮取引後の通常取引で半導体主導の反発が維持されるかが、今週の方向判断を左右する。
