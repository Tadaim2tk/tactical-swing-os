<!-- source: ChatGPT会話「TSO Daily Signal Log v2」定時実行 2026-11-29 07:00 JST -->
<!-- transport: Complete original read_thread message a2155812-aa16-4cb3-ae7a-235d0a0e4622; raw markdown -->
<!-- archived_at: 2026-11-28T23:05:53Z / chars: 13127 / 値は無修正 -->

# Tactical Swing OS｜2026年11月29日（日）

実行モデル：GPT-6.2
運用モード：通常寄り防御
市場レジーム：MIXED
本日の市場の主役：GOLD

`atr_table: as_of=2026-11-25`

## 1\. 本日の結論

11月27日の米国市場では、株式と金が大幅に反発した一方、ドルと米長期金利も上昇しています。全面的なリスクオンへの転換というより、急落後の買い戻しが主導する相場と判断します。

特にGOLDの反発には注目しています。BTC・ETHは米国株の反発に対して相対的に弱く、資金流入の方向には明確な差があります。

本日はATR10参照表の取得に成功しました。全10資産のATR10を確認できています。

| 分類 | 件数 | 対象 |
|--------|--------|--------|
| A級 | 0 | — |
| B+級 | 1 | GOLD |
| B級 | 4 | USDJPY、ETH、NASDAQ、SPX |
| NO\_TRADE | 5 | BTC、WTI、DXY、US10Y、VIX |
| 合計 | 10 | 全資産記帳 |

最大日次リスクは0.50%。個別候補のリスク配分は0.25%とし、全候補への同時参加を前提としません。

## 2\. 前回判断の簡易検証

11月28日は価格取得不能により全資産がNO\_TRADEでした。本日は価格取得が回復したため、前日の見送りを引き継がず、新規に評価します。

11月27日の方向あり判断については、GOLD買い、ETH買い、USDJPY売りを確認できました。

| 資産 | 前回方向 | 現時点の評価 |
|--------|--------|--------|
| GOLD | BUY | 反発方向と整合 |
| ETH | BUY | 反発の持続性が弱い |
| USDJPY | SELL | 円安方向に逆行 |

判断日以降の全高値・安値を取得できていないため、無効化判定は確定しません。

`invalidation_check: 20261127_GOLD_BUY_PULLBACK=unknown, 20261127_ETH_BUY_PULLBACK=unknown, 20261127_USDJPY_SELL_PULLBACK=unknown`

その他の資産については、検証窓内の最新signal\_idと無効化水準の組み合わせを復元できていません。検証対象が存在しないという意味ではなく、台帳照合の未完了です。

## 3\. 市場全体の前提

### 市場価格・ATR10

ATR10は指定されたurlGitHub参照表https://raw.githubusercontent.com/Tadaim2tk/tactical-swing-os/main/data/atr10_reference.csvから取得しました。

| 資産 | 最新参考価格 | ATR10 | ATR比率 | ATR基準日 |
|--------|--------|--------|--------|--------|
| GOLD | 3668.50 | 126.37 | 3.57% | 11/25 |
| BTC | 59866.40 | 3376.10 | 5.64% | 11/27 |
| ETH | 1661.08 | 108.55 | 6.53% | 11/27 |
| WTI | 83.08 | 3.346 | 4.00% | 11/25 |
| USDJPY | 159.571 | 0.7278 | 0.46% | 11/26 |
| SPX | 7195.75※ | 208.97 | 2.90% | 11/25 |
| NASDAQ | 26100.20※ | 1152.40 | 4.42% | 11/25 |
| DXY | 104.01 | 0.497 | 0.48% | 11/25 |
| US10Y | 4.94% | 0.0797 | 1.64% | 11/25 |
| VIX | 23.81 | 7.427 | 27.71% | 11/26 |

※SPX・NASDAQは指定参照表のES・NQ価格。11月27日の正確な先物終値は未確認です。現物指数の上昇は方向判断の補助材料にのみ使用します。

GOLDの基準限月は2026年12月限。11月27日の12月限遅延価格3695.70も取得していますが、最新参考価格3668.50の限月は独立確認できていません。

### クロスアセットの状況

| 指標 | 直近変化 | 解釈 |
|--------|--------|--------|
| GOLD | \+3.75% | 急落後の反発 |
| S&amp;P500現物 | \+1.60% | 株式の買い戻し |
| NASDAQ100現物 | \+2.61% | ハイテク株の反発 |
| DXY | \+0.33% | ドル高継続 |
| US10Y | \+9bp | 金融環境の引き締まり |
| WTI | \-0.72% | 上昇一服 |
| VIX | 低下 | 恐怖緩和・高水準維持 |

出典：url11月27日市場終値https://strongtoweradvisors.net/market-commentary/2026-11-27、url11月28日市場総括https://www.riotimesonline.com/global-economy-briefing-november-28-2026、url株式市場詳細https://ase-bot.live/resources/friday-close-november-27-2026。

### マクロ環境の主観評価

| 要因 | 評価 |
|--------|--------|
| 株式リスク選好 | 65/100 |
| 金融環境の緩和度 | 30/100 |
| 買い戻しの強度 | 78/100 |
| 上昇トレンドの持続性 | 48/100 |
| 市場全体の方向確信度 | 56/100 |

感謝祭後の短縮取引による流動性低下も考慮します。週明けは米経済指標、雇用関連指標、12月の金融政策観測、日本の為替介入関連発言に注意が必要です。

## 4\. 10資産別判断

### GOLD｜BUY・B+

金利とドルが上昇する中でも金が大きく反発した点を評価します。単純なドル安による上昇ではなく、売られ過ぎの修正やポジション調整が働いている可能性があります。

| 項目 | 評価 |
|--------|--------|
| Entry | 3610–3640 |
| Entry中点 | 3625 |
| SL | 3480 |
| TP1 | 3850 |
| TP2 | 3950 |
| ATR10 | 126.37 |
| SL幅 | 145 |
| SL/ATR10 | 1.15 |
| RR | 1.55 |
| 主観勝率 | 58% |
| expected\_r | \+0.39R |
| MAE想定 | 0.34R |
| CBS | 74 |
| EMS | 66 |

11月27日の報告値幅は約134～138ドル。SL幅はATR10と当日の報告値幅の双方を上回るよう設定しました。

上昇の勢いは強いものの、直近の下落トレンドを完全に否定できていません。A級への昇格には、押し目形成と反発の持続性が必要です。

無効化：3480割れ。

### BTC｜NO\_TRADE

BTCは米国株の反発に十分追随していません。

11月28日付の報道では、米国現物市場のディスカウントは縮小したものの、依然としてマイナスです。11月17日時点のCMEレバレッジファンド建玉も売り越しでした。

| 指標 | 観測値 |
|--------|--------|
| Coinbaseプレミアム | \-0.0982% |
| CMEレバレッジファンド買い | 6264枚 |
| 同売り | 7475枚 |
| ATR10 | 3376.10 |
| MES | 44 |

機関投資家向け取引量は増加していますが、買い越しを意味するものではありません。ETFフローも未確認です。

現時点では下落トレンドの継続と底打ち反発の両方が残っており、方向を固定しません。

出典：url11月28日機関投資家・流動性データhttps://www.tokenpost.com/news/investing/64174。

### ETH｜BUY・B

ETHは高ボラティリティ下での自律反発を観察します。週末の報告価格には1660～1730ドル程度の差があり、最新価格の確度は低めです。

| 項目 | 評価 |
|--------|--------|
| Entry | 1630–1670 |
| SL | 1520 |
| TP1 | 1830 |
| TP2 | 1950 |
| ATR10 | 108.55 |
| SL幅 | 130 |
| SL/ATR10 | 1.20 |
| RR | 1.38 |
| 主観勝率 | 51% |
| expected\_r | \+0.12R |
| MAE想定 | 0.46R |
| CBS | 61 |
| EMS | 54 |

反転狙いであり、上昇トレンドの確立を前提とした判断ではありません。

無効化：1520割れ。

### WTI｜NO\_TRADE

参考価格83.08ドル、ATR10は3.346ドル。

供給不安による上昇圧力と、直近の価格下落が対立しています。地政学的ニュースによる価格変動も大きく、供給ショック直後のmomentum追随を避ける規則を適用します。

供給懸念の後退を確認できていないため、売り方向にも固定しません。

### USDJPY｜BUY・B

米長期金利の再上昇とドル高を受け、短期的には円安方向を優先します。11月27日の売り判断から方向を変更します。

| 項目 | 評価 |
|--------|--------|
| Entry | 159.10–159.40 |
| SL | 158.20 |
| TP1 | 160.50 |
| TP2 | 161.00 |
| ATR10 | 0.7278 |
| SL幅 | 1.05 |
| SL/ATR10 | 1.44 |
| RR | 1.19 |
| 主観勝率 | 57% |
| expected\_r | \+0.19R |
| MAE想定 | 0.38R |
| CBS | 69 |
| EMS | 63 |

方向の根拠は比較的明確ですが、160円近辺の介入警戒が上値を制限します。

RRが1.2を下回るためB級です。週明けの成行参加規則は維持し、Entry未到達確率による期待値の割引は行っていません。

無効化：158.20割れ。為替介入リスクに注意。

### SPX｜BUY・B

11月27日の現物市場では幅広い銘柄に買い戻しが入りました。ただしESの最新終値は未確認であり、指定ATR表の7195.75を価格基準に監視帯を設定します。

| 項目 | 評価 |
|--------|--------|
| Entry | 7220–7260 |
| SL | 7000 |
| TP1 | 7600 |
| TP2 | 7750 |
| ATR10 | 208.97 |
| SL幅 | 240 |
| SL/ATR10 | 1.15 |
| RR | 1.50 |
| 主観勝率 | 54% |
| expected\_r | \+0.25R |
| MAE想定 | 0.40R |
| CBS | 67 |
| EMS | 61 |

金利上昇を伴う株高の持続性が不明確です。週明けにESの価格を照合する必要があります。

無効化：7000割れ。

### NASDAQ｜BUY・B

ハイテク株の買い戻しが強く、株式市場の中では相対的に有力です。一方、ATR10が1152.4ポイントと非常に大きく、通常の押し目でも大幅な逆行が想定されます。

| 項目 | 評価 |
|--------|--------|
| Entry | 26200–26500 |
| SL | 25000 |
| TP1 | 28200 |
| TP2 | 29000 |
| ATR10 | 1152.40 |
| SL幅 | 1350 |
| SL/ATR10 | 1.17 |
| RR | 1.37 |
| 主観勝率 | 57% |
| expected\_r | \+0.30R |
| MAE想定 | 0.42R |
| CBS | 72 |
| EMS | 64 |

NQの価格基準は11月25日の26100.20。11月27日の現物NASDAQ100の上昇率は方向判断にのみ使用しています。

Entry未到達を理由とする期待値の割引は行っていません。

無効化：25000割れ。

### DXY｜NO\_TRADE

参考価格104.01、ATR10は0.497。

米長期金利上昇はドル高を支持しますが、直近高値付近での上値抵抗と利益確定売りも考慮します。ドル高継続をUSDJPYの判断材料には採用する一方、DXY単独の売買方向は固定しません。

### US10Y｜NO\_TRADE

参考利回り4.94%、ATR10は0.0797ポイント（7.97bp）。

直近の金利上昇幅はATR10に相当する規模です。追加上昇の可能性はありますが、5%近辺での反応を確認したい局面です。

株式・金・為替に対する先行指標として監視します。

### VIX｜NO\_TRADE

参考値23.81、ATR10は7.427。

恐怖指数は低下していますが、ATR10が現在値の約31%に相当する不安定な環境です。

株式市場の反発が持続すれば低下が期待される一方、週明けの再上昇リスクも大きく、独立した方向判断は行いません。

## 5\. A級候補

該当なし。

最も近いのはGOLDですが、expected\_rが0.45R未満、MAE想定が0.25R超、CBSが75未満です。

ATR10取得不能やロット制約を理由とした降格はありません。

## 6\. B級監視候補

| 優先 | 資産 | 方向 | RR | 勝率 | 期待値 |
|--------|--------|--------|--------|--------|--------|
| 1 | GOLD（B+） | BUY | 1.55 | 58% | \+0.39R |
| 2 | NASDAQ | BUY | 1.37 | 57% | \+0.30R |
| 3 | SPX | BUY | 1.50 | 54% | \+0.25R |
| 4 | USDJPY | BUY | 1.19 | 57% | \+0.19R |
| 5 | ETH | BUY | 1.38 | 51% | \+0.12R |

GOLDはCBS70以上、EMS60以上、RR1.5以上、主観勝率50%以上を満たすためB+観察候補とします。

NASDAQとSPXは相関が高いため、リスク配分上は独立した機会として扱わない方が適切です。

## 7\. 触らない資産

| 資産 | 見送りの主因 | NO\_TRADEスコア |
|--------|--------|--------|
| BTC | 米国現物需要の弱さ | 77 |
| WTI | 供給ショック・方向対立 | 81 |
| DXY | 高値圏の方向不明瞭 | 65 |
| US10Y | 5%近辺の反応待ち | 72 |
| VIX | 極端に大きい変動幅 | 85 |

## 8\. 後日検証ポイント

今回の重要な検証テーマは、急落後の反発が単なるショートカバーなのか、新たな上昇トレンドの起点なのかという点です。

| 仮説 | 検証条件 |
|--------|--------|
| GOLDの反発継続 | 12月限が3850に到達するか |
| 株式の反発継続 | NQ・ESが週明けも上昇を維持するか |
| 円安継続 | USDJPYが160.50に到達するか |
| ETHの自律反発 | 1520を割らず1830に到達するか |
| BTC見送りの妥当性 | 株式に対する相対的弱さが継続するか |
| ATR10下限の有効性 | SL到達率・MAE・5営業日後のR |

検証期限の目安は12月4日（金）。実際の約定日から5営業日の時間決済を基本とします。

## 9\. Obsidian保存用Observation Draft

```yaml
date: 2026-11-29
model: GPT-6.2
system: Tactical Swing OS
mode: defensive_normal
regime: MIXED
market_leader: GOLD
atr_table_status: available
atr_table_oldest_as_of: 2026-11-25
atr_assets_available: 10
gold_contract: GCZ26
asset_count: 10
rank_a: 0
rank_b: 5
rank_b_plus: 1
no_trade: 5
daily_risk_limit_pct: 0.50
holding_period_business_days: 5
primary_hypothesis: relief_rally
secondary_hypothesis: gold_relative_strength
data_status: partially_verified
prior_invalidation_status: incomplete
```

**Observation**

金・株式の反発とドル・金利の上昇が同時に発生。全面的なリスクオンではなく、急落後の買い戻しを主仮説とする。

暗号資産の相対的弱さが残存。BTCの機関投資家関連指標は改善の兆候を示すが、米国現物需要の強さを確定できない。

ATR10参照表を全10資産分取得。方向あり判断5件すべてについてEntry中点からSLまでの距離がATR10以上になるよう設定した。

今後の研究では、広いSLによるノイズ耐性と、5営業日以内に十分な利益幅を確保できるかを分けて評価する。

## 10\. TSO\_LOG

### CSV

```csv
date,signal_id,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,rr,win_prob,expected_r,tq_score,opp_score,no_trade_score,risk_pct,regime,ems,ffs,cds,ias,cbs,mes,invalidation,verification_target,verified_status
2026-11-29,20261129_GOLD_BUY_PULLBACK,GOLD,BUY,B,PULLBACK,3610,3640,3480,3850,3950,1.55,0.58,0.39,74,76,37,0.25,MIXED,66,68,73,65,74,67,below_3480,GCZ26_5day_R,partially_verified
2026-11-29,20261129_BTC_NONE_NO_TRADE,BTC,NONE,NO_TRADE,NO_TRADE,,,,,,,,,43,40,77,,MIXED,43,39,46,48,45,44,spot_demand_weak,BTCUSD_5day_direction,partially_verified
2026-11-29,20261129_ETH_BUY_REVERSAL,ETH,BUY,B,REVERSAL,1630,1670,1520,1830,1950,1.38,0.51,0.12,57,60,54,0.25,MIXED,54,48,59,53,61,49,below_1520,ETHUSD_5day_R,partially_verified
2026-11-29,20261129_WTI_NONE_NO_TRADE,WTI,NONE,NO_TRADE,NO_TRADE,,,,,,,,,46,43,81,,EVENT,44,48,42,40,46,51,supply_shock_conflict,CL_5day_direction,partially_verified
2026-11-29,20261129_USDJPY_BUY_PULLBACK,USDJPY,BUY,B,PULLBACK,159.10,159.40,158.20,160.50,161.00,1.19,0.57,0.19,69,66,46,0.25,EVENT,63,72,66,60,69,68,below_158.20_intervention_risk,USDJPY_5day_R,partially_verified
2026-11-29,20261129_SPX_BUY_PULLBACK,SPX,BUY,B,PULLBACK,7220,7260,7000,7600,7750,1.50,0.54,0.25,66,67,48,0.25,MIXED,61,58,67,63,67,60,below_7000,ES_5day_R,partially_verified
2026-11-29,20261129_NASDAQ_BUY_PULLBACK,NASDAQ,BUY,B,PULLBACK,26200,26500,25000,28200,29000,1.37,0.57,0.30,71,73,43,0.25,MIXED,64,59,73,64,72,61,below_25000,NQ_5day_R,partially_verified
2026-11-29,20261129_DXY_NONE_NO_TRADE,DXY,NONE,NO_TRADE,NO_TRADE,,,,,,,,,58,51,65,,MIXED,54,65,57,51,58,64,near_resistance,DXY_5day_direction,partially_verified
2026-11-29,20261129_US10Y_NONE_NO_TRADE,US10Y,NONE,NO_TRADE,NO_TRADE,,,,,,,,,54,48,72,,EVENT,51,63,53,49,55,65,yield_resistance,US10Y_5day_direction,partially_verified
2026-11-29,20261129_VIX_NONE_NO_TRADE,VIX,NONE,NO_TRADE,NO_TRADE,,,,,,,,,38,34,85,,MIXED,39,42,36,35,40,43,volatility_instability,VIX_5day_direction,partially_verified
```

### JSON

CSVと同じ28列順の配列形式です。空欄はnullで表現します。

```json
{
  "date": "2026-11-29",
  "model": "GPT-6.2",
  "atr_table": {
    "status": "available",
    "oldest_as_of": "2026-11-25",
    "asset_count": 10
  },
  "market_leader": "GOLD",
  "columns": [
    "date","signal_id","asset","side","rank","type",
    "entry_low","entry_high","sl","tp1","tp2","rr",
    "win_prob","expected_r","tq_score","opp_score",
    "no_trade_score","risk_pct","regime","ems","ffs",
    "cds","ias","cbs","mes","invalidation",
    "verification_target","verified_status"
  ],
  "rows": [
    ["2026-11-29","20261129_GOLD_BUY_PULLBACK","GOLD","BUY","B","PULLBACK",3610,3640,3480,3850,3950,1.55,0.58,0.39,74,76,37,0.25,"MIXED",66,68,73,65,74,67,"below_3480","GCZ26_5day_R","partially_verified"],
    ["2026-11-29","20261129_BTC_NONE_NO_TRADE","BTC","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,43,40,77,null,"MIXED",43,39,46,48,45,44,"spot_demand_weak","BTCUSD_5day_direction","partially_verified"],
    ["2026-11-29","20261129_ETH_BUY_REVERSAL","ETH","BUY","B","REVERSAL",1630,1670,1520,1830,1950,1.38,0.51,0.12,57,60,54,0.25,"MIXED",54,48,59,53,61,49,"below_1520","ETHUSD_5day_R","partially_verified"],
    ["2026-11-29","20261129_WTI_NONE_NO_TRADE","WTI","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,46,43,81,null,"EVENT",44,48,42,40,46,51,"supply_shock_conflict","CL_5day_direction","partially_verified"],
    ["2026-11-29","20261129_USDJPY_BUY_PULLBACK","USDJPY","BUY","B","PULLBACK",159.10,159.40,158.20,160.50,161.00,1.19,0.57,0.19,69,66,46,0.25,"EVENT",63,72,66,60,69,68,"below_158.20_intervention_risk","USDJPY_5day_R","partially_verified"],
    ["2026-11-29","20261129_SPX_BUY_PULLBACK","SPX","BUY","B","PULLBACK",7220,7260,7000,7600,7750,1.50,0.54,0.25,66,67,48,0.25,"MIXED",61,58,67,63,67,60,"below_7000","ES_5day_R","partially_verified"],
    ["2026-11-29","20261129_NASDAQ_BUY_PULLBACK","NASDAQ","BUY","B","PULLBACK",26200,26500,25000,28200,29000,1.37,0.57,0.30,71,73,43,0.25,"MIXED",64,59,73,64,72,61,"below_25000","NQ_5day_R","partially_verified"],
    ["2026-11-29","20261129_DXY_NONE_NO_TRADE","DXY","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,58,51,65,null,"MIXED",54,65,57,51,58,64,"near_resistance","DXY_5day_direction","partially_verified"],
    ["2026-11-29","20261129_US10Y_NONE_NO_TRADE","US10Y","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,54,48,72,null,"EVENT",51,63,53,49,55,65,"yield_resistance","US10Y_5day_direction","partially_verified"],
    ["2026-11-29","20261129_VIX_NONE_NO_TRADE","VIX","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,38,34,85,null,"MIXED",39,42,36,35,40,43,"volatility_instability","VIX_5day_direction","partially_verified"]
  ]
}
```

### 出力監査

| 検査項目 | 結果 |
|--------|--------|
| 対象10資産 | PASS |
| CSVデータ10行 | PASS |
| 固定28列 | PASS |
| RR再計算 | PASS |
| ATR10参照表取得 | PASS |
| SL幅1×ATR10以上 | 5/5 PASS |
| B級本文・CSV整合 | PASS |
| regime許容語 | PASS |
| ロット制約による判断変更 | なし |
| Entry未到達による二重割引 | なし |
| 最新先物価格の完全照合 | PARTIAL |
| 前日値幅の全資産照合 | PARTIAL |
| 過去invalidation照合 | INCOMPLETE |
| 外部台帳への保存 | 未実施 |
| チャット上の記帳 | COMPLETE |

本日の研究上の収穫は、ATR10参照表を利用して方向あり判断5件のSL幅を統一基準で設定できたことです。今後はシグナル数だけでなく、SL到達率、5営業日後の方向的中率、実現Rを分けて検証する必要があります。
