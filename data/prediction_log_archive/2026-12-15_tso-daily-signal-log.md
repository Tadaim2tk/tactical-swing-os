<!-- source: ChatGPT会話「TSO Daily Signal Log v2」定時実行 2026-12-15 07:00 JST -->
<!-- transport: ChatGPT read_thread raw Markdown -> tools/archive_gpt_prose.py -->
<!-- archived_at: 2026-12-14T23:34:20Z / chars: 17663 / 値は無修正 -->

# Tactical Swing OS — 2026年12月15日（火）

実行モデル：GPT-6.2
適用仕様：changelog(25)
運用モード：通常寄り防御
市場レジーム：RISK\_OFF
本日の市場の主役：NASDAQ

atr\_table: as\_of=2026-12-11

atr\_table\_updated: 2026-12-13T20:19:01Z

## 1\. 本日の結論

米国株の金曜日の反発が月曜日に失速した。昨日の株価指数売りの仮説を維持し、NASDAQの優先順位を引き上げる。

一方、ドル円は米金利低下にもかかわらず162円近辺まで上昇する場面があり、日銀会合前の反転売りに適した価格帯へ接近している。

| 資産 | 方向 | 判定 | 主観勝率 | 期待R |
|--------|--------|--------|--------|--------|
| GOLD | BUY | B | 53% | \+0.23 |
| BTC | NONE | NO\_TRADE | — | — |
| ETH | SELL | B | 57% | \+0.35 |
| WTI | SELL | B | 55% | \+0.29 |
| USDJPY | SELL | B+ | 59% | \+0.47 |
| SPX | SELL | B+ | 58% | \+0.39 |
| NASDAQ | SELL | B+ | 60% | \+0.48 |
| DXY | NONE | NO\_TRADE | — | — |
| US10Y | SELL | B | 56% | \+0.31 |
| VIX | BUY | B | 55% | \+0.26 |

- A級：0件
- B級：8件
- B+観察候補：3件
- NO\_TRADE：2件
- 日次最大リスク：0.50%

優先順位はNASDAQ、USDJPY、SPX。ただしNASDAQとSPXは同一の株式市場リスクを持つため、独立した機会とはみなさない。

私は金融アドバイザーではありません。以下の確率・期待Rは研究モデルによる主観評価であり、統計的に保証された数値ではない。

## 2\. 前回判断の簡易検証

本日もurlGitHubシグナル台帳https://github.com/Tadaim2tk/tactical-swing-os/blob/main/data/signal_log.csvの直接取得に成功した。

12月14日の自動実行版と手動再生成版では、一部のSL・TPが異なっている。今回の無効化判定では、研究台帳に登録されている自動実行版を優先する。

| 資産 | 最新判断日 | 台帳上の無効化水準 | 判定 |
|--------|--------|--------|--------|
| GOLD | 12/14 | 3580割れ | unknown |
| BTC | 12/11 | 44000割れ | unknown |
| ETH | 12/14 | 1660超え | unknown |
| WTI | 12/14 | 85超え | unknown |
| USDJPY | 12/14 | 163.20超え | unknown |
| SPX | 12/14 | 7310超え | unknown |
| NASDAQ | 12/14 | 27500超え | unknown |
| DXY | 12/9・会話記録 | 103.90割れ | unknown |
| US10Y | 12/14 | 5.01超え | unknown |
| VIX | 12/13 | 18割れ | unknown |

invalidation\_check: 20261214\_GOLD\_BUY\_PULLBACK=unknown, 20261211\_BTC\_BUY\_PULLBACK=unknown, 20261214\_ETH\_SELL\_RALLY=unknown, 20261214\_WTI\_SELL\_RALLY=unknown, 20261214\_USDJPY\_SELL\_REVERSAL=unknown, 20261214\_SPX\_SELL\_RALLY=unknown, 20261214\_NASDAQ\_SELL\_RALLY=unknown, 20261209\_DXY\_BUY\_PULLBACK=unknown, 20261214\_US10Y\_SELL\_RALLY=unknown, 20261213\_VIX\_BUY\_PULLBACK=unknown

現時点で取得した途中価格では明確な無効化発動を確認していない。ただし、判断後の全高値・安値を取得できていないため、not\_firedとは断定しない。

昨日のNASDAQ・SPX・ETHの売り方向は市場の下落と整合しているが、指値約定の有無とは別であり、勝ちトレードには計上しない。

## 3\. 市場全体の前提

### 3-1. 市場の変化

12月14日の米国市場では、S&amp;P500とNASDAQ総合がともに約1.2%下落したとの報道がある。金曜日の反発から再び下落方向へ転じている。citeturn458113news6turn458113news0

NYSEの12月14日午後1時の市場報告でも、AI・サイバーセキュリティ関連の悪材料、株式市場の下落、金利低下、ドル上昇、暗号資産・金の下落が確認されている。citeturn458113search14

| 市場要因 | 本日の評価 |
|--------|--------|
| 米国株 | 弱気 |
| AI関連株 | 弱気 |
| 暗号資産 | 弱気 |
| 米長期金利 | 低下方向 |
| ドル | 短期的に強含み |
| 原油 | 急落後の反発 |
| ボラティリティ | 上昇方向 |
| 金 | ドル高と金利低下が競合 |

### 3-2. 価格・ATR10参照表

urlATR10参照表原本https://github.com/Tadaim2tk/tactical-swing-os/blob/main/data/atr10_reference.csv

日付付きRaw URLへのアクセスはInternal Errorとなったが、GitHub直接取得には成功した。

ただし、原本は昨日取得したものと同一の更新時刻であり、12月14日の日足がまだ反映されていない。

| 資産 | ATR表終値 | 12/14新規参考値 | ATR10 |
|--------|--------|--------|--------|
| GOLD | 3743.70 | 現物3684 | 113.77 |
| BTC | 47602.10 | 46409付近 | 4554.80 |
| ETH | 1457.71 | 1456付近 | 124.91 |
| WTI | 77.20 | 78.12付近 | 3.120 |
| USDJPY | 161.56 | 161.98 | 0.8946 |
| SPX | 7068.75 | 7107.25※ | 123.03 |
| NASDAQ | 26322.50 | 26409.50※ | 703.42 |
| DXY | 105.51 | 最新値未確認 | 0.627 |
| US10Y | 4.883 | 4.88付近 | 0.0713 |
| VIX | 23.25 | 25付近 | 3.537 |

※SPX・NASDAQの新規参考値は12月13日22:20米東部時間の12月限先物。米国月曜日の取引終了後の価格ではない。

参照情報：

- urlNYSE市場報告・12月14日https://e.nyse.com/mac-desk-midday-market-update
- urlGlobalCharts・12月14日の市場価格https://globalcharts.com/open/2026-12-14/
- url米株価指数12月限先物価格https://www.stl.news/stock-market-today-update-december-14-2026-1230-am-et/
- urlBTC・VIXの12月14日市場報告https://cryptoticker.io/en/crypto-news-vix-25-wall-street-sell-off-bitcoin/

異なる時刻の観測値を同時点の価格として扱わない。現物金・WTI参考価格は指定限月の価格に直接代用せず、方向判断の補助に限定する。

### 3-3. 指定限月

| 資産 | Contract | 限月 |
|--------|--------|--------|
| GOLD | GCG27 | 2027年2月 |
| WTI | CLF27 | 2027年1月 |
| SPX | ESZ26 | 2026年12月 |
| NASDAQ | NQZ26 | 2026年12月 |

### 3-4. イベントリスク

| 日付 | イベント・観察事項 |
|--------|--------|
| 12/15 | 米PPI予定 |
| 12/16 | 米小売売上高予定 |
| 12/17 | ECB・BOE政策決定 |
| 12/17～18 | 日銀金融政策決定会合 |
| 12/18 | 米株価指数先物満期・指数リバランス |

米経済指標の正確な発表時刻は今回再確認できていない。日銀会合についてはurl日銀公式カレンダーhttps://www.boj.or.jp/en/about/calendar/を参照すること。

## 4\. 10資産別判断

### GOLD — B BUY\_PULLBACK

金利低下にもかかわらず現物金が下落している点を重視する。リスク回避局面でも換金売りやドル高によって金が下落する可能性がある。

昨日より買いの確信度を引き下げ、Entryを低くする。

| 項目 | 設定 |
|--------|--------|
| Entry | 3660～3690 |
| SL | 3530 |
| TP1 | 3890 |
| TP2 | 4000 |
| RR | 1.48 |
| SL幅 | 145 |
| SL/ATR10 | 1.27倍 |
| 主観勝率 | 53% |
| 期待R | \+0.23 |
| 想定MAE | 0.43R |
| CBS / EMS | 65 / 61 |

無効化：3530割れ。

### BTC — NO\_TRADE

46000ドル台まで下落。米国株の下落と連動しており、現物需要による反転を示す材料が不足している。

弱気方向に傾いているが、ATR10が価格の約9.6%に達しており、反発時の逆行リスクも大きい。

最新ETFフロー・CME建玉・basisは未確認。MESは46と評価する。

### ETH — B SELL\_RALLY

昨日の売り方向を維持する。BTCの弱さに加えて、ETHは1500ドル台を回復・維持できていない。

| 項目 | 設定 |
|--------|--------|
| Entry | 1480～1510 |
| SL | 1640 |
| TP1 | 1270 |
| TP2 | 1170 |
| RR | 1.55 |
| SL幅 | 145 |
| SL/ATR10 | 1.16倍 |
| 主観勝率 | 57% |
| 期待R | \+0.35 |
| 想定MAE | 0.34R |
| CBS / EMS | 70 / 62 |

昨日の1500～1530から売り帯を20ドル引き下げる。

B+条件についてはCBS・EMS・RRを満たすが、最新の較正係数が未確認であるため、正式なB+集計には加えていない。

無効化：1640超え。

### WTI — B SELL\_RALLY

金曜日の急落に対して月曜日は反発している。供給リスクプレミアム縮小という中期仮説は維持するが、急落直後の反発リスクを考慮する。

| 項目 | 設定 |
|--------|--------|
| Entry | 79.50～80.50 |
| SL | 86.30 |
| TP1 | 70.50 |
| TP2 | 67.00 |
| RR | 1.51 |
| SL幅 | 6.30 |
| SL/ATR10 | 2.02倍 |
| 主観勝率 | 55% |
| 期待R | \+0.29 |
| 想定MAE | 0.39R |
| CBS / EMS | 68 / 62 |

12月11日の値幅5.71ドルを引き続き考慮し、SLを縮小しない。

無効化：86.30超え、供給リスクの再拡大。

### USDJPY — B+ SELL\_REVERSAL

昨日の売り仮説を維持する。

米金利低下とドル円上昇が並存しており、日銀会合前の円売りポジション巻き戻しが発生した場合の下落余地を評価する。

| 項目 | 設定 |
|--------|--------|
| Entry | 161.90～162.30 |
| SL | 163.40 |
| TP1 | 159.90 |
| TP2 | 158.00 |
| RR | 1.69 |
| SL幅 | 1.30 |
| SL/ATR10 | 1.45倍 |
| 主観勝率 | 59% |
| 期待R | \+0.47 |
| 想定MAE | 0.31R |
| CBS / EMS | 78 / 70 |

A級の期待R条件は満たすが、MAEとイベントリスクを考慮してB級とする。

Entry未到達時の終値成行参加規則を適用する前提で評価している。

無効化：163.40超え。

### SPX — B+ SELL\_RALLY

金曜日の反発が月曜日に失速したことで、戻り売り仮説の確信度を引き上げる。

| 項目 | 設定 |
|--------|--------|
| Entry | 7020～7060 |
| SL | 7200 |
| TP1 | 6800 |
| TP2 | 6680 |
| RR | 1.50 |
| SL幅 | 160 |
| SL/ATR10 | 1.30倍 |
| 主観勝率 | 58% |
| 期待R | \+0.39 |
| 想定MAE | 0.32R |
| CBS / EMS | 73 / 65 |

指定限月の12月14日終値は未確認。Entryは12月11日の指定限月終値と、その後の現物株式市場の方向から推定した監視帯である。

無効化：7200超え。

### NASDAQ — B+ SELL\_RALLY

本日の市場の主役。

AI関連株の不安定化と金曜日の反発失速から、株価指数の中ではNASDAQの下落方向を最も強く評価する。

| 項目 | 設定 |
|--------|--------|
| Entry | 26000～26300 |
| SL | 27200 |
| TP1 | 24500 |
| TP2 | 23700 |
| RR | 1.57 |
| SL幅 | 1050 |
| SL/ATR10 | 1.49倍 |
| 主観勝率 | 60% |
| 期待R | \+0.48 |
| 想定MAE | 0.30R |
| CBS / EMS | 79 / 70 |

SLはEntry帯の最も近い端からでも900ポイントを確保し、12月11日の値幅882.50ポイントを上回る。

A級条件のうちMAEが未達。方向の確信は高いが、急反発による逆行を想定する。

Entry未到達時の終値成行参加規則は期待Rに反映済み。

無効化：27200超え。

### DXY — NO\_TRADE

株式市場のリスク回避によるドル需要と、米金利低下によるドル安圧力が競合している。

欧州・英国・日本の金融政策決定も控えているため、ドル指数単体での方向性は保留する。

### US10Y — B SELL\_RALLY

株式市場の不安定化による債券需要を評価し、利回り低下を予測する。

| 項目 | 設定 |
|--------|--------|
| Entry | 4.890～4.910 |
| SL | 5.010 |
| TP1 | 4.730 |
| TP2 | 4.650 |
| RR | 1.55 |
| SL幅 | 0.110 |
| SL/ATR10 | 1.54倍 |
| 主観勝率 | 56% |
| 期待R | \+0.31 |
| 想定MAE | 0.35R |
| CBS / EMS | 69 / 63 |

SELLは利回り低下の予測である。

無効化：5.010%超え。

### VIX — B BUY\_PULLBACK

昨日のNO\_TRADEから買い方向へ変更する。

株式市場の反発失速に伴いVIXが25付近まで上昇したとの報道がある。週後半の金融政策決定と先物満期もボラティリティ上昇の要因となり得る。

| 項目 | 設定 |
|--------|--------|
| Entry | 23.50～24.50 |
| SL | 19.50 |
| TP1 | 31.00 |
| TP2 | 35.00 |
| RR | 1.56 |
| SL幅 | 4.50 |
| SL/ATR10 | 1.27倍 |
| 主観勝率 | 55% |
| 期待R | \+0.26 |
| 想定MAE | 0.40R |
| CBS / EMS | 67 / 61 |

VIX指数そのものの方向予測であり、VIX先物や関連ETFの価格とは区別する。

無効化：19.50割れ。

## 5\. A級候補

該当なし。

| 条件 | NASDAQ | USDJPY | SPX |
|--------|--------|--------|--------|
| CBS ≥75 | 79 | 78 | 73 |
| EMS ≥65 | 70 | 70 | 65 |
| 期待R ≥0.45 | 0.48 | 0.47 | 0.39 |
| MAE ≤0.25R | 0.30 | 0.31 | 0.32 |
| RR ≥1.2 | 1.57 | 1.69 | 1.50 |
| SL ≥1ATR10 | 適合 | 適合 | 適合 |

NASDAQとUSDJPYは方向性の確信度ではA級に近い。

今回もATR表の取得状況やロット制約を理由とした降格は行っていない。

## 6\. B級監視候補

| 優先 | 資産 | 方向 | Entry | SL | TP1 | RR |
|--------|--------|--------|--------|--------|--------|--------|
| 1 | NASDAQ（B+） | SELL | 26000～26300 | 27200 | 24500 | 1.57 |
| 2 | USDJPY（B+） | SELL | 161.90～162.30 | 163.40 | 159.90 | 1.69 |
| 3 | SPX（B+） | SELL | 7020～7060 | 7200 | 6800 | 1.50 |
| 4 | ETH | SELL | 1480～1510 | 1640 | 1270 | 1.55 |
| 5 | US10Y | SELL | 4.890～4.910 | 5.010 | 4.730 | 1.55 |
| 6 | WTI | SELL | 79.50～80.50 | 86.30 | 70.50 | 1.51 |
| 7 | VIX | BUY | 23.50～24.50 | 19.50 | 31.00 | 1.56 |
| 8 | GOLD | BUY | 3660～3690 | 3530 | 3890 | 1.48 |

B+は較正後勝率が0.50以上であることを前提とした参考判定。最新較正係数は未確認。

各候補のリスク設定は0.25%。日次合計上限は0.50%。

### リスクの重複

NASDAQ売り、SPX売り、ETH売り、VIX買いは、いずれもリスク回避の継続という共通仮説に依存している。

この中から複数を選択しても、十分な分散にはならない。

組み合わせとしてはNASDAQ売りとUSDJPY売りが比較的異なる固有材料を持つ。ただし、両者とも米国の経済指標による影響は受ける。

## 7\. 触らない資産

| 資産 | NO\_TRADE理由 |
|--------|--------|
| BTC | 高ボラティリティ・現物需要の弱さ・MES不足 |
| DXY | ドル需要と米金利低下の競合 |

## 8\. 後日検証ポイント

### RR・SL幅の算術確認

| 資産 | ATR10 | 最短SL距離 | 中点SL距離 | TP1距離 | RR |
|--------|--------|--------|--------|--------|--------|
| GOLD | 113.77 | 130 | 145 | 215 | 1.48 |
| ETH | 124.91 | 130 | 145 | 225 | 1.55 |
| WTI | 3.120 | 5.80 | 6.30 | 9.50 | 1.51 |
| USDJPY | 0.8946 | 1.10 | 1.30 | 2.20 | 1.69 |
| SPX | 123.03 | 140 | 160 | 240 | 1.50 |
| NASDAQ | 703.42 | 900 | 1050 | 1650 | 1.57 |
| US10Y | 0.0713 | 0.100 | 0.110 | 0.170 | 1.55 |
| VIX | 3.537 | 4.00 | 4.50 | 7.00 | 1.56 |

全8件でEntry帯の端から計算しても、取得済みATR10以上のSL幅を確保した。

ただし12月14日の確定日足値幅は未取得であるため、前日値幅を含めた完全な検証は未完了。

### 本日の研究仮説

- 金曜日の反発失速がNASDAQの下落継続につながるか。
- USDJPYと米長期金利の乖離が円高方向に解消されるか。
- ETHがBTCより弱い状態を維持するか。
- 金が金利低下に反応するか、換金売りが優勢になるか。
- VIX上昇が一過性か、週後半まで持続するか。

基本時間決済日：2026年12月22日。

ESZ26・NQZ26は12月18日に満期を迎えるため、指定限月のまま5営業日検証を完了できない問題が残る。別限月への無断置換は行わない。

## 9\. Obsidian保存用Observation Draft

```markdown
# TSO Observation — 2026-12-15

model: GPT-6.2
mode: NORMAL_DEFENSIVE
regime: RISK_OFF
market_leader: NASDAQ

atr_table: as_of=2026-12-11
atr_table_updated: 2026-12-13T20:19:01Z
atr_source: github_direct
atr_table_sha: edfc720c31f04773b17965ce42c475619627d8e8
atr_updated_since_previous_run: false

A_count: 0
B_count: 8
B_plus_count: 3
NO_TRADE_count: 2

daily_risk_limit_pct: 0.50

## Priority

NASDAQ SELL
USDJPY SELL
SPX SELL

## Changes

NASDAQ: bearish conviction increased
SPX: bearish conviction increased
USDJPY: bearish reversal maintained
ETH: sell entry lowered
GOLD: bullish conviction reduced
WTI: bearish conviction reduced
VIX: NO_TRADE to BUY

## Research

米国株の反発失速と下落継続。
ドル円と米金利の乖離解消。
暗号資産の相対的弱さ。
VIX上昇の持続性。

## Infrastructure

web_search: success
raw_github_fetch: failed
github_direct_fetch: success
signal_ledger_fetch: success
atr_coverage: 10/10
atr_freshness: unchanged
reference_price_coverage: 10/10
invalidation_price_path_complete: false
external_write: false

## Limitations

latest_futures_close_complete: false
previous_day_range_complete: false
latest_ETF_CME_basis_verified: false
calibration_coefficients_verified: false
ledger_regeneration_discrepancy: true

## Review

time_exit: 2026-12-22
equity_futures_expiration: 2026-12-18
```

## 10\. TSO\_LOG

### CSV

```csv
date,signal_id,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,rr,win_prob,expected_r,tq_score,opp_score,no_trade_score,risk_pct,regime,ems,ffs,cds,ias,cbs,mes,invalidation,verification_target,verified_status
2026-12-15,20261215_GOLD_BUY_PULLBACK,GOLD,BUY,B,PULLBACK,3660,3690,3530,3890,4000,1.48,0.53,0.23,64,65,48,0.25,MIXED,61,59,65,60,65,59,below_3530_dollar_strength,GCG27_5D,partially_verified
2026-12-15,20261215_BTC_NONE_NO_TRADE,BTC,NONE,NO_TRADE,NO_TRADE,,,,,,,,,45,43,79,,RISK_OFF,48,45,47,49,52,46,weak_demand_CME_ETF_unverified,BTCUSD_SPOT_5D,partially_verified
2026-12-15,20261215_ETH_SELL_RALLY,ETH,SELL,B,RALLY,1480,1510,1640,1270,1170,1.55,0.57,0.35,69,72,41,0.25,RISK_OFF,62,65,69,64,70,58,above_1640_crypto_reversal,ETHUSD_SPOT_5D,partially_verified
2026-12-15,20261215_WTI_SELL_RALLY,WTI,SELL,B,RALLY,79.5,80.5,86.3,70.5,67,1.51,0.55,0.29,67,68,47,0.25,MIXED,62,66,69,62,68,63,above_86.3_supply_risk,CLF27_5D,partially_verified
2026-12-15,20261215_USDJPY_SELL_REVERSAL,USDJPY,SELL,B,REVERSAL,161.9,162.3,163.4,159.9,158,1.69,0.59,0.47,78,80,32,0.25,EVENT,70,71,76,78,78,73,above_163.4_BOJ_event,USDJPY_5D,partially_verified
2026-12-15,20261215_SPX_SELL_RALLY,SPX,SELL,B,RALLY,7020,7060,7200,6800,6680,1.50,0.58,0.39,73,75,38,0.25,RISK_OFF,65,63,74,68,73,67,above_7200_expiry,ESZ26_5D,partially_verified
2026-12-15,20261215_NASDAQ_SELL_RALLY,NASDAQ,SELL,B,RALLY,26000,26300,27200,24500,23700,1.57,0.60,0.48,79,82,30,0.25,RISK_OFF,70,65,79,73,79,71,above_27200_expiry,NQZ26_5D,partially_verified
2026-12-15,20261215_DXY_NONE_NO_TRADE,DXY,NONE,NO_TRADE,NO_TRADE,,,,,,,,,44,42,76,,EVENT,47,51,45,48,50,52,dollar_yield_conflict,DXY_INDEX_5D,partially_verified
2026-12-15,20261215_US10Y_SELL_RALLY,US10Y,SELL,B,RALLY,4.89,4.91,5.01,4.73,4.65,1.55,0.56,0.31,68,69,43,0.25,EVENT,63,66,69,62,69,64,above_5.01_PPI_event,US10Y_YIELD_5D,partially_verified
2026-12-15,20261215_VIX_BUY_PULLBACK,VIX,BUY,B,PULLBACK,23.5,24.5,19.5,31,35,1.56,0.55,0.26,66,68,47,0.25,RISK_OFF,61,60,67,66,67,64,below_19.5_volatility_compression,VIX_INDEX_5D,partially_verified
```

### JSON

```json
{
  "date": "2026-12-15",
  "model": "GPT-6.2",
  "regime": "RISK_OFF",
  "market_leader": "NASDAQ",
  "atr_table": {
    "status": "available",
    "source": "github_direct",
    "as_of": "2026-12-11",
    "updated_at_utc": "2026-12-13T20:19:01Z",
    "updated_since_previous_run": false
  },
  "counts": {
    "A": 0,
    "B": 8,
    "B_plus_subset": 3,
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
    ["2026-12-15","20261215_GOLD_BUY_PULLBACK","GOLD","BUY","B","PULLBACK",3660,3690,3530,3890,4000,1.48,0.53,0.23,64,65,48,0.25,"MIXED",61,59,65,60,65,59,"below_3530_dollar_strength","GCG27_5D","partially_verified"],
    ["2026-12-15","20261215_BTC_NONE_NO_TRADE","BTC","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,45,43,79,null,"RISK_OFF",48,45,47,49,52,46,"weak_demand_CME_ETF_unverified","BTCUSD_SPOT_5D","partially_verified"],
    ["2026-12-15","20261215_ETH_SELL_RALLY","ETH","SELL","B","RALLY",1480,1510,1640,1270,1170,1.55,0.57,0.35,69,72,41,0.25,"RISK_OFF",62,65,69,64,70,58,"above_1640_crypto_reversal","ETHUSD_SPOT_5D","partially_verified"],
    ["2026-12-15","20261215_WTI_SELL_RALLY","WTI","SELL","B","RALLY",79.5,80.5,86.3,70.5,67,1.51,0.55,0.29,67,68,47,0.25,"MIXED",62,66,69,62,68,63,"above_86.3_supply_risk","CLF27_5D","partially_verified"],
    ["2026-12-15","20261215_USDJPY_SELL_REVERSAL","USDJPY","SELL","B","REVERSAL",161.9,162.3,163.4,159.9,158,1.69,0.59,0.47,78,80,32,0.25,"EVENT",70,71,76,78,78,73,"above_163.4_BOJ_event","USDJPY_5D","partially_verified"],
    ["2026-12-15","20261215_SPX_SELL_RALLY","SPX","SELL","B","RALLY",7020,7060,7200,6800,6680,1.50,0.58,0.39,73,75,38,0.25,"RISK_OFF",65,63,74,68,73,67,"above_7200_expiry","ESZ26_5D","partially_verified"],
    ["2026-12-15","20261215_NASDAQ_SELL_RALLY","NASDAQ","SELL","B","RALLY",26000,26300,27200,24500,23700,1.57,0.60,0.48,79,82,30,0.25,"RISK_OFF",70,65,79,73,79,71,"above_27200_expiry","NQZ26_5D","partially_verified"],
    ["2026-12-15","20261215_DXY_NONE_NO_TRADE","DXY","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,44,42,76,null,"EVENT",47,51,45,48,50,52,"dollar_yield_conflict","DXY_INDEX_5D","partially_verified"],
    ["2026-12-15","20261215_US10Y_SELL_RALLY","US10Y","SELL","B","RALLY",4.89,4.91,5.01,4.73,4.65,1.55,0.56,0.31,68,69,43,0.25,"EVENT",63,66,69,62,69,64,"above_5.01_PPI_event","US10Y_YIELD_5D","partially_verified"],
    ["2026-12-15","20261215_VIX_BUY_PULLBACK","VIX","BUY","B","PULLBACK",23.5,24.5,19.5,31,35,1.56,0.55,0.26,66,68,47,0.25,"RISK_OFF",61,60,67,66,67,64,"below_19.5_volatility_compression","VIX_INDEX_5D","partially_verified"]
  ],
  "invalidation_check": {
    "20261214_GOLD_BUY_PULLBACK": "unknown",
    "20261211_BTC_BUY_PULLBACK": "unknown",
    "20261214_ETH_SELL_RALLY": "unknown",
    "20261214_WTI_SELL_RALLY": "unknown",
    "20261214_USDJPY_SELL_REVERSAL": "unknown",
    "20261214_SPX_SELL_RALLY": "unknown",
    "20261214_NASDAQ_SELL_RALLY": "unknown",
    "20261209_DXY_BUY_PULLBACK": "unknown",
    "20261214_US10Y_SELL_RALLY": "unknown",
    "20261213_VIX_BUY_PULLBACK": "unknown"
  },
  "b_plus_assets": [
    "NASDAQ",
    "USDJPY",
    "SPX"
  ],
  "quality": {
    "fresh_web_search": true,
    "github_raw_fetch_success": false,
    "github_direct_fetch_success": true,
    "reference_prices_available": 10,
    "atr10_available": 10,
    "atr_table_updated": false,
    "futures_contracts_identified": 4,
    "signal_ledger_retrieved": true,
    "directional_signals": 8,
    "rr_arithmetic_checked": 8,
    "atr_floor_compliant": 8,
    "previous_day_range_complete": false,
    "invalidation_complete": false,
    "external_write": false,
    "log_rows": 10
  }
}
```

---

## 実行監査・残存課題

| 検査項目 | 結果 |
|--------|--------|
| 新規Web検索 | 成功 |
| GitHub直接取得 | 成功 |
| ATR10参照表 | 10/10取得 |
| ATR10の前日比更新 | なし |
| 価格基準 | 10/10 |
| 最新指定限月終値 | 部分取得 |
| RR算術確認 | 8/8 |
| 取得済みATR10下限 | 8/8 |
| 前日値幅の完全検証 | 未完了 |
| CSV | 10資産・固定28列 |
| Invalidation | ID特定・価格経路未完了 |
| GitHub書き込み | なし |
| 運用ルール変更 | なし |

**本日分のTSO\_LOGは10資産すべて出力完了。**

インフラ面ではGitHub直接取得が引き続き機能している。ただしATR10原本が昨日から更新されていない点は確認が必要である。

また、昨日の自動実行版と手動再生成版の数値差については、今回は台帳登録版を検証基準として採用した。これは取り込み済みデータとの整合性を優先した今回の判断であり、恒久的な運用ルールの変更ではない。

売買方向については、昨日よりNASDAQ・SPXの売りの確信度が上昇している。
