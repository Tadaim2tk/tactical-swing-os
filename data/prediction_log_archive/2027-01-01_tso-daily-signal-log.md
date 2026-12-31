<!-- source: ChatGPT会話「TSO Daily Signal Log v2」定時実行 2027-01-01 07:00 JST -->
<!-- transport: ChatGPT read_thread complete; 暫定・未検証（新規Web検索・ATR10参照なし） -->
<!-- archived_at: 2026-12-31T23:05:00Z / chars: 14785 / 値は無修正 -->

# Tactical Swing OS｜2027-01-01（金）

実行モデル：GPT-6.2 Sol

運用モード：通常寄り防御・年始休場

本日の市場の主役：BTC

atr\_table: unavailable

**実行上の不備：今回、新規Web検索およびATR10参照表の閲覧を実行できていません。** 取得先の障害が確認されたという意味ではありません。以下は過去の参照価格と市場判断を利用した低信頼度の暫定分析です。全10資産の記帳は継続します。

## 1\. 本日の結論

本日は元日であり、伝統的金融市場の休場と暗号資産市場の継続稼働が重なる特殊な日です。

| 項目 | 判定 |
|--------|--------|
| 市場レジーム | EVENT |
| A級 | 0件 |
| B級 | 7件 |
| B+観察候補 | 2件 |
| NO\_TRADE | 3件 |
| 日次最大リスク | 0.50% |
| データ蓄積 | 継続 |
| 価格検証 | 未完了 |

研究上の方向判断と、休場に伴う執行上の制約は分離します。休場だけを理由に方向あり判断をNO\_TRADEには変更しません。

私は金融アドバイザーではありません。特に本日の水準は最新価格との照合が済んでいないため、発注前の確認が必要です。

## 2\. 前回判断の簡易検証

前回の方向判断として確認できる内容は以下のとおりです。

| 資産 | 12月31日の方向 | 前回ランク |
|--------|--------|--------|
| GOLD | SELL | A |
| WTI | SELL | A |
| NASDAQ | SELL | A |
| SPX | SELL | B+ |
| DXY | BUY | B+ |
| USDJPY | BUY | B |
| ETH | SELL | B |

前回の正確なsignal\_id、無効化水準および判断後の高値・安値を取得できていません。そのため、12月31日分のinvalidation\_checkは完成していません。IDを推測して検証済みの記録を作ることは避けます。

以下は12月27日分として確認できる方向判断の補助的な追跡記録です。最新判断を対象とする正式な検証の代替にはなりません。

invalidation\_check: 20261227\_GOLD\_SELL\_RALLY=unknown, 20261227\_ETH\_BUY\_PULLBACK=unknown, 20261227\_WTI\_SELL\_RALLY=unknown, 20261227\_USDJPY\_BUY\_PULLBACK=unknown, 20261227\_SPX\_BUY\_PULLBACK=unknown, 20261227\_NASDAQ\_BUY\_PULLBACK=unknown, 20261227\_US10Y\_BUY\_PULLBACK=unknown

## 3\. 市場全体の前提

| 評価項目 | 本日の評価 |
|--------|--------|
| 米金融政策 | 新規材料未確認 |
| 米長期金利 | 高金利継続を仮定 |
| ドル | 相対的な強さを仮定 |
| 株式 | 年初の調整リスク |
| 原油 | 需給材料の再確認が必要 |
| 暗号資産 | 流動性低下に注意 |
| ETFフロー | unverified |
| CME建玉・basis | unverified |
| 地政学 | 新規材料未確認 |

本日の中心仮説は、ドルの相対的な強さと高金利がリスク資産の上値を抑制するというものです。ただし、これは新規ニュースで確認した事実ではありません。

1月4日の市場再開時には、休場中の材料を一括して織り込む可能性があります。

## 4\. 10資産別判断

### 基準価格・推定ATR10

以下の価格とATRは12月27日の過去レポートに残された参考値です。現在価格および正式なATR10として再確認できていません。

| 資産 | 参照系列 | 参考価格 | 推定ATR10 |
|--------|--------|--------|--------|
| GOLD | GCG27 | 3618.60 | 93.30 |
| BTC | BTC/USD | 49365 | 2515.90 |
| ETH | ETH/USD | 1560 | 99.16 |
| WTI | CLG27 | 81.29 | 3.039 |
| USDJPY | USD/JPY | 161.81 | 0.7294 |
| SPX | ESH27 | 7441.50 | 157.68 |
| NASDAQ | NQH27 | 28142.50 | 805.71 |
| DXY | ドル指数 | 106.37 | 0.646 |
| US10Y | 米10年債利回り | 5.03 | 0.061 |
| VIX | VIX指数 | 15.68 | 3.205 |

### 売買シグナル一覧

| 資産 | 方向 | ランク | Entry帯 | SL | TP1 | TP2 |
|--------|--------|--------|--------|--------|--------|--------|
| GOLD | SELL | B | 3640–3670 | 3770 | 3480 | 3400 |
| BTC | NONE | NO\_TRADE | — | — | — | — |
| ETH | SELL | B | 1590–1620 | 1730 | 1420 | 1340 |
| WTI | SELL | B+ | 82–83 | 86.2 | 76.5 | 73 |
| USDJPY | BUY | B | 161.30–161.60 | 160.45 | 163.00 | 163.80 |
| SPX | SELL | B | 7480–7520 | 7690 | 7210 | 7050 |
| NASDAQ | SELL | B | 28300–28500 | 29400 | 26900 | 26100 |
| DXY | BUY | B+ | 106.10–106.30 | 105.40 | 107.60 | 108.20 |
| US10Y | NONE | NO\_TRADE | — | — | — | — |
| VIX | NONE | NO\_TRADE | — | — | — | — |

### 品質評価

| 資産 | RR | 勝率推定 | expected\_r | MAE想定 | CBS | EMS |
|--------|--------|--------|--------|--------|--------|--------|
| GOLD | 1.52 | 54% | \+0.26R | 0.38R | 69 | 59 |
| ETH | 1.48 | 51% | \+0.15R | 0.48R | 63 | 55 |
| WTI | 1.62 | 56% | \+0.35R | 0.34R | 73 | 63 |
| USDJPY | 1.55 | 53% | \+0.24R | 0.40R | 67 | 59 |
| SPX | 1.53 | 53% | \+0.23R | 0.39R | 68 | 58 |
| NASDAQ | 1.50 | 54% | \+0.27R | 0.42R | 69 | 59 |
| DXY | 1.75 | 55% | \+0.34R | 0.32R | 72 | 62 |

勝率・期待値・MAEは主観推定です。期待値には時間決済や休場明けの価格変動を考慮しています。

### GOLD：B・戻り売り

ドル高と高金利の継続を前提に、反発局面での売りを想定します。地政学的な材料や安全資産需要による急反発が反証要因です。

SL距離：115ドル、推定ATR比1.23倍。

### BTC：NO\_TRADE

ETFフロー、CME建玉、現物市場の最新価格を確認できていません。MESは43と推定します。

休場中の市場間連動性の低下もあり、方向を固定できるだけの根拠がありません。

### ETH：B・戻り売り

リスク資産の調整継続を仮説とします。BTCに対する相対強度が改善した場合には、売り仮説の信頼度が低下します。

SL距離：125ドル、推定ATR比1.26倍。

### WTI：B+・戻り売り

前日の売り方向を継続観察します。ただし、供給ショックや新規需給材料は確認できていません。

SL距離：3.70ドル、推定ATR比1.22倍。

### USDJPY：B・押し目買い

日米金利差を背景とするドル優位を仮定します。円買い介入や米金利低下が主要な反証要因です。

SL距離：1.00円、推定ATR比1.37倍。

### SPX：B・戻り売り

年初のポジション調整と金利上昇への警戒を背景に、上値の重さを想定します。

SL距離：190ポイント、推定ATR比1.20倍。

### NASDAQ：B・戻り売り

高金利環境における成長株のバリュエーション調整を仮説とします。

SL距離：1000ポイント、推定ATR比1.24倍。

### DXY：B+・押し目買い

ドルの相対的優位が継続するシナリオです。米金利の急低下や年初の資金移動が反証要因になります。

SL距離：0.80ポイント、推定ATR比1.24倍。

### US10Y：NO\_TRADE

金利上昇の継続と年初の債券買い戻しの両方が考えられます。独立した方向判断は保留します。

### VIX：NO\_TRADE

株式の調整を想定する一方、VIX上昇のタイミングを特定できません。休場明けの株式市場と同時に再評価します。

## 5\. A級候補

該当なし。

今回の推定ではCBS75、EMS65、expected\_r 0.45、MAE 0.25R以下を同時に満たす資産はありません。

休場だけを理由にA級から除外したわけではありません。

## 6\. B級監視候補

| 優先順位 | 資産 | 方向 | 評価 | リスク |
|--------|--------|--------|--------|--------|
| 1 | WTI | SELL | B+ | 0.25% |
| 2 | DXY | BUY | B+ | 0.25% |
| 3 | NASDAQ | SELL | B | 0.25% |
| 4 | GOLD | SELL | B | 0.25% |
| 5 | USDJPY | BUY | B | 0.25% |
| 6 | SPX | SELL | B | 0.25% |
| 7 | ETH | SELL | B | 0.25% |

各行のリスクは個別評価です。同時に7件のリスクを取るという意味ではなく、日次合計0.50%を上限とします。

B+判定には上方較正を使用せず、生の主観勝率を用いています。

## 7\. 触らない資産

| 資産 | 理由 | NO\_TRADEスコア |
|--------|--------|--------|
| BTC | ETF・CME根拠不足、MES低位 | 81 |
| US10Y | 金利方向の確信不足 | 74 |
| VIX | 上昇タイミングの特定困難 | 79 |

## 8\. 後日検証ポイント

今回の研究では、年末年始の市場構造変化を通常営業日と区別して評価することが重要です。

- 1月4日の始値ギャップとEntry帯の位置関係。
- 休場中のBTC・ETHの値動きが、再開後のNASDAQ・SPXの方向に先行するか。
- ドル高と金・株式下落の市場間相関が維持されるか。
- WTIの固有需給材料がドル主導の値動きを上回るか。
- 推定ATRと正式ATRの差がSL到達率に与える影響。
- 通常営業日と年末年始のMAE・MFE・5営業日決済成績の差。

NASDAQ・USDJPYについては既存の終値参加規則を維持します。ただし、休場日は実際の終値と約定可能性を確認できないため、架空の約定を記録しません。

## 9\. Obsidian保存用Observation Draft

```markdown
# TSO Observation 2027-01-01

model: GPT-6.2 Sol
regime: EVENT
market_leader: BTC
mode: defensive_normal
daily_risk_cap_pct: 0.50

A_count: 0
B_count: 7
B_plus_count: 2
NO_TRADE_count: 3

B_plus:
  - WTI SELL
  - DXY BUY

hypothesis:
  - USD relative strength persists
  - Elevated yields constrain risk assets
  - Holiday liquidity distorts price discovery
  - Crypto may lead post-holiday repricing

atr_table: unavailable
reference_snapshot: 2026-12-27
fresh_web_search: not_executed
verification: unverified
previous_signal_validation: incomplete
execution_constraint: New Year holiday

research_focus:
  - Holiday gap risk
  - Cross-market lead-lag
  - ATR estimation error
  - Five-session realized R

permanent_rule_change: none
log_rows: 10
external_save: not_executed
```

## 10\. TSO\_LOG

### CSV

```csv
date,signal_id,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,rr,win_prob,expected_r,tq_score,opp_score,no_trade_score,risk_pct,regime,ems,ffs,cds,ias,cbs,mes,invalidation,verification_target,verified_status
2027-01-01,20270101_GOLD_SELL_RALLY,GOLD,SELL,B,RALLY,3640,3670,3770,3480,3400,1.52,0.54,0.26,64,66,43,0.25,EVENT,59,65,63,58,69,57,price_above_3770_holiday_gap,GCG27_5D,unverified
2027-01-01,20270101_BTC_NONE_NO_TRADE,BTC,NONE,NO_TRADE,NO_TRADE,,,,,,,,,37,32,81,,EVENT,42,39,43,38,45,43,ETF_CME_evidence_missing,BTCUSD_5D,unverified
2027-01-01,20270101_ETH_SELL_RALLY,ETH,SELL,B,RALLY,1590,1620,1730,1420,1340,1.48,0.51,0.15,58,60,51,0.25,EVENT,55,52,59,50,63,48,price_above_1730_holiday_liquidity,ETHUSD_5D,unverified
2027-01-01,20270101_WTI_SELL_RALLY,WTI,SELL,B,RALLY,82,83,86.2,76.5,73,1.62,0.56,0.35,71,74,36,0.25,EVENT,63,70,68,62,73,61,price_above_86.2_supply_shock_risk,CLG27_5D,unverified
2027-01-01,20270101_USDJPY_BUY_PULLBACK,USDJPY,BUY,B,PULLBACK,161.30,161.60,160.45,163.00,163.80,1.55,0.53,0.24,63,65,45,0.25,EVENT,59,64,62,56,67,56,price_below_160.45_intervention_risk,USDJPY_5D,unverified
2027-01-01,20270101_SPX_SELL_RALLY,SPX,SELL,B,RALLY,7480,7520,7690,7210,7050,1.53,0.53,0.23,63,65,45,0.25,EVENT,58,61,64,56,68,55,price_above_7690_holiday_gap,ESH27_5D,unverified
2027-01-01,20270101_NASDAQ_SELL_RALLY,NASDAQ,SELL,B,RALLY,28300,28500,29400,26900,26100,1.50,0.54,0.27,65,68,43,0.25,EVENT,59,63,65,57,69,56,price_above_29400_holiday_gap,NQH27_5D,unverified
2027-01-01,20270101_DXY_BUY_PULLBACK,DXY,BUY,B,PULLBACK,106.10,106.30,105.40,107.60,108.20,1.75,0.55,0.34,70,73,37,0.25,EVENT,62,68,67,61,72,60,price_below_105.40_yield_reversal,DXY_5D,unverified
2027-01-01,20270101_US10Y_NONE_NO_TRADE,US10Y,NONE,NO_TRADE,NO_TRADE,,,,,,,,,43,38,74,,EVENT,45,48,46,41,48,46,yield_direction_unclear,US10Y_5D,unverified
2027-01-01,20270101_VIX_NONE_NO_TRADE,VIX,NONE,NO_TRADE,NO_TRADE,,,,,,,,,39,35,79,,EVENT,43,41,44,39,46,42,volatility_timing_unclear,VIX_index_5D,unverified
```

### JSON

```json
[
  {
    "date":"2027-01-01",
    "signal_id":"20270101_GOLD_SELL_RALLY",
    "asset":"GOLD",
    "side":"SELL",
    "rank":"B",
    "type":"RALLY",
    "entry_low":3640,
    "entry_high":3670,
    "sl":3770,
    "tp1":3480,
    "tp2":3400,
    "rr":1.52,
    "win_prob":0.54,
    "expected_r":0.26,
    "tq_score":64,
    "opp_score":66,
    "no_trade_score":43,
    "risk_pct":0.25,
    "regime":"EVENT",
    "ems":59,
    "ffs":65,
    "cds":63,
    "ias":58,
    "cbs":69,
    "mes":57,
    "invalidation":"price_above_3770_holiday_gap",
    "verification_target":"GCG27_5D",
    "verified_status":"unverified"
  },
  {
    "date":"2027-01-01",
    "signal_id":"20270101_BTC_NONE_NO_TRADE",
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
    "tq_score":37,
    "opp_score":32,
    "no_trade_score":81,
    "risk_pct":null,
    "regime":"EVENT",
    "ems":42,
    "ffs":39,
    "cds":43,
    "ias":38,
    "cbs":45,
    "mes":43,
    "invalidation":"ETF_CME_evidence_missing",
    "verification_target":"BTCUSD_5D",
    "verified_status":"unverified"
  },
  {
    "date":"2027-01-01",
    "signal_id":"20270101_ETH_SELL_RALLY",
    "asset":"ETH",
    "side":"SELL",
    "rank":"B",
    "type":"RALLY",
    "entry_low":1590,
    "entry_high":1620,
    "sl":1730,
    "tp1":1420,
    "tp2":1340,
    "rr":1.48,
    "win_prob":0.51,
    "expected_r":0.15,
    "tq_score":58,
    "opp_score":60,
    "no_trade_score":51,
    "risk_pct":0.25,
    "regime":"EVENT",
    "ems":55,
    "ffs":52,
    "cds":59,
    "ias":50,
    "cbs":63,
    "mes":48,
    "invalidation":"price_above_1730_holiday_liquidity",
    "verification_target":"ETHUSD_5D",
    "verified_status":"unverified"
  },
  {
    "date":"2027-01-01",
    "signal_id":"20270101_WTI_SELL_RALLY",
    "asset":"WTI",
    "side":"SELL",
    "rank":"B",
    "type":"RALLY",
    "entry_low":82,
    "entry_high":83,
    "sl":86.2,
    "tp1":76.5,
    "tp2":73,
    "rr":1.62,
    "win_prob":0.56,
    "expected_r":0.35,
    "tq_score":71,
    "opp_score":74,
    "no_trade_score":36,
    "risk_pct":0.25,
    "regime":"EVENT",
    "ems":63,
    "ffs":70,
    "cds":68,
    "ias":62,
    "cbs":73,
    "mes":61,
    "invalidation":"price_above_86.2_supply_shock_risk",
    "verification_target":"CLG27_5D",
    "verified_status":"unverified"
  },
  {
    "date":"2027-01-01",
    "signal_id":"20270101_USDJPY_BUY_PULLBACK",
    "asset":"USDJPY",
    "side":"BUY",
    "rank":"B",
    "type":"PULLBACK",
    "entry_low":161.30,
    "entry_high":161.60,
    "sl":160.45,
    "tp1":163.00,
    "tp2":163.80,
    "rr":1.55,
    "win_prob":0.53,
    "expected_r":0.24,
    "tq_score":63,
    "opp_score":65,
    "no_trade_score":45,
    "risk_pct":0.25,
    "regime":"EVENT",
    "ems":59,
    "ffs":64,
    "cds":62,
    "ias":56,
    "cbs":67,
    "mes":56,
    "invalidation":"price_below_160.45_intervention_risk",
    "verification_target":"USDJPY_5D",
    "verified_status":"unverified"
  },
  {
    "date":"2027-01-01",
    "signal_id":"20270101_SPX_SELL_RALLY",
    "asset":"SPX",
    "side":"SELL",
    "rank":"B",
    "type":"RALLY",
    "entry_low":7480,
    "entry_high":7520,
    "sl":7690,
    "tp1":7210,
    "tp2":7050,
    "rr":1.53,
    "win_prob":0.53,
    "expected_r":0.23,
    "tq_score":63,
    "opp_score":65,
    "no_trade_score":45,
    "risk_pct":0.25,
    "regime":"EVENT",
    "ems":58,
    "ffs":61,
    "cds":64,
    "ias":56,
    "cbs":68,
    "mes":55,
    "invalidation":"price_above_7690_holiday_gap",
    "verification_target":"ESH27_5D",
    "verified_status":"unverified"
  },
  {
    "date":"2027-01-01",
    "signal_id":"20270101_NASDAQ_SELL_RALLY",
    "asset":"NASDAQ",
    "side":"SELL",
    "rank":"B",
    "type":"RALLY",
    "entry_low":28300,
    "entry_high":28500,
    "sl":29400,
    "tp1":26900,
    "tp2":26100,
    "rr":1.50,
    "win_prob":0.54,
    "expected_r":0.27,
    "tq_score":65,
    "opp_score":68,
    "no_trade_score":43,
    "risk_pct":0.25,
    "regime":"EVENT",
    "ems":59,
    "ffs":63,
    "cds":65,
    "ias":57,
    "cbs":69,
    "mes":56,
    "invalidation":"price_above_29400_holiday_gap",
    "verification_target":"NQH27_5D",
    "verified_status":"unverified"
  },
  {
    "date":"2027-01-01",
    "signal_id":"20270101_DXY_BUY_PULLBACK",
    "asset":"DXY",
    "side":"BUY",
    "rank":"B",
    "type":"PULLBACK",
    "entry_low":106.10,
    "entry_high":106.30,
    "sl":105.40,
    "tp1":107.60,
    "tp2":108.20,
    "rr":1.75,
    "win_prob":0.55,
    "expected_r":0.34,
    "tq_score":70,
    "opp_score":73,
    "no_trade_score":37,
    "risk_pct":0.25,
    "regime":"EVENT",
    "ems":62,
    "ffs":68,
    "cds":67,
    "ias":61,
    "cbs":72,
    "mes":60,
    "invalidation":"price_below_105.40_yield_reversal",
    "verification_target":"DXY_5D",
    "verified_status":"unverified"
  },
  {
    "date":"2027-01-01",
    "signal_id":"20270101_US10Y_NONE_NO_TRADE",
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
    "tq_score":43,
    "opp_score":38,
    "no_trade_score":74,
    "risk_pct":null,
    "regime":"EVENT",
    "ems":45,
    "ffs":48,
    "cds":46,
    "ias":41,
    "cbs":48,
    "mes":46,
    "invalidation":"yield_direction_unclear",
    "verification_target":"US10Y_5D",
    "verified_status":"unverified"
  },
  {
    "date":"2027-01-01",
    "signal_id":"20270101_VIX_NONE_NO_TRADE",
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
    "tq_score":39,
    "opp_score":35,
    "no_trade_score":79,
    "risk_pct":null,
    "regime":"EVENT",
    "ems":43,
    "ffs":41,
    "cds":44,
    "ias":39,
    "cbs":46,
    "mes":42,
    "invalidation":"volatility_timing_unclear",
    "verification_target":"VIX_index_5D",
    "verified_status":"unverified"
  }
]
```

---

### 実行監査

| 監査項目 | 結果 |
|--------|--------|
| 対象資産 | 10/10 |
| CSV・JSON出力 | 完了 |
| A・B・NO\_TRADEの整合 | 完了 |
| RR中点再計算 | 完了 |
| 推定ATR以上のSL幅 | 7/7 |
| 正式ATR表の閲覧 | 未実行 |
| 新規Web検索 | 未実行 |
| 最新価格の確認 | 未完了 |
| 最新invalidation\_check | 未完了 |
| GitHub・Obsidianへの保存 | 未実行 |
| 恒久的なルール変更 | なし |

**総合実行状態：PARTIAL\_COMPLETE**

10資産分の記録は維持しましたが、新規データ取得の必須条件を満たしていません。本日のログは未検証の暫定判断として扱い、通常の検証済みログと区別する必要があります。
