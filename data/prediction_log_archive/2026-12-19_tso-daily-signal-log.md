<!-- source: ChatGPT会話「TSO Daily Signal Log v2」定時実行 2026-12-19 07:00 JST -->
<!-- transport: ChatGPT read_thread -> tools/archive_gpt_prose.py -->
<!-- archived_at: 2026-12-18T23:01:46Z / chars: 19093 / 値は無修正 -->

# Tactical Swing OS — 2026年12月19日（土）

実行モデル：GPT-6.2 Sol
適用仕様：changelog(25)
運用モード：通常寄り防御
市場レジーム：RISK\_ON
本日の市場の主役：NASDAQ

atr\_table: as\_of=2026-12-17

atr\_table\_updated: 2026-12-18T17:32:55Z

## 1\. 本日の結論

**米国株の3営業日連続上昇により、従来のリスクオフを中心とした市場認識を修正する。**

ただし、今回の株式市場の上昇は金融緩和によるものではない。米長期金利は依然として5%近辺にあり、金は再び下落している。売られ過ぎた株式の買い戻しと、年末の需給改善が主導するリスクオンと判断する。

本日はGOLDの売りを最優先の観察候補とする。暗号資産は反発しているが、株式市場ほど明確な資金回帰は確認できない。

| 資産 | 方向 | 判定 | 主観勝率 | 期待R |
|--------|--------|--------|--------|--------|
| GOLD | SELL | B+ | 61% | \+0.46 |
| BTC | NONE | NO\_TRADE | — | — |
| ETH | SELL | B | 54% | \+0.22 |
| WTI | NONE | NO\_TRADE | — | — |
| USDJPY | SELL | B+ | 57% | \+0.35 |
| SPX | NONE | NO\_TRADE | — | — |
| NASDAQ | NONE | NO\_TRADE | — | — |
| DXY | BUY | B+ | 57% | \+0.36 |
| US10Y | BUY | B+ | 58% | \+0.38 |
| VIX | SELL | B | 55% | \+0.24 |

| 集計 | 件数 |
|--------|--------|
| A級 | 0 |
| B級 | 6 |
| うちB+参考候補 | 4 |
| NO\_TRADE | 4 |
| 合計 | 10 |

SPX・NASDAQについては、方向性の改善を認識しているものの、ATR10参照表の指定限月が12月18日に満期を迎えたため、新規の5営業日判断を同限月で設定できない。これは市場方向の問題ではなく、検証系列の問題である。

私は金融アドバイザーではありません。以下はTSO研究モデルによる主観的な売買判断である。

## 2\. 前回判断の簡易検証

GitHub台帳を新規取得した。

urlシグナル台帳原本https://github.com/Tadaim2tk/tactical-swing-os/blob/main/data/signal_log.csv

12月17日の手動復旧レポートは、10資産すべてが台帳に登録されている。一方、12月16日・18日の記録は確認できなかった。

### 前回判断の無効化確認

| 資産 | 最新方向判断 | 無効化水準 | 判定 |
|--------|--------|--------|--------|
| GOLD | 12/17 SELL | 3830超え | unknown |
| BTC | 12/11 BUY | 44000割れ | fired |
| ETH | 12/17 SELL | 1530超え | unknown |
| WTI | 12/17 SELL | 84.50超え | unknown |
| USDJPY | 12/17 SELL | 163.50超え | unknown |
| SPX | 12/15 SELL | 7200超え | unknown |
| NASDAQ | 12/17 SELL | 27200超え | fired |
| DXY | 12/17 BUY | 105.15割れ | unknown |
| US10Y | 12/17 BUY | 4.77割れ | unknown |
| VIX | 12/15 BUY | 19.50割れ | unknown |

NASDAQは12月17日の指定限月NQZ26の終値27385.8が無効化水準27200を超えているため、firedと判定する。

SPXについては現物指数が7200を超えているが、ESZ26の同一限月価格による確認ができていないためunknownとする。

invalidation\_check: 20261217\_GOLD\_SELL\_RALLY=unknown, 20261211\_BTC\_BUY\_PULLBACK=fired, 20261217\_ETH\_SELL\_RALLY=unknown, 20261217\_WTI\_SELL\_RALLY=unknown, 20261217\_USDJPY\_SELL\_REVERSAL=unknown, 20261215\_SPX\_SELL\_RALLY=unknown, 20261217\_NASDAQ\_SELL\_RALLY=fired, 20261217\_DXY\_BUY\_PULLBACK=unknown, 20261217\_US10Y\_BUY\_PULLBACK=unknown, 20261215\_VIX\_BUY\_PULLBACK=unknown

BTCのfiredは前回確認済みの価格記録に基づく。その他のunknownについては、判断後の全高安値を確認できていない。

## 3\. 市場全体の前提

### 3-1. 価格・ATR10参照表

日付付きRaw URL、日付なしRaw URLの双方を実際に開いたがInternal Errorとなった。その後、GitHub連携経由で原本の直接取得に成功した。

urlATR10参照表原本https://github.com/Tadaim2tk/tactical-swing-os/blob/main/data/atr10_reference.csv

| 資産 | ATR表終値 | 最新参考価格 | ATR10 |
|--------|--------|--------|--------|
| GOLD | 3734.60 | 3677.90 | 107.33 |
| BTC | 44772.50 | 45602 | 2486.50 |
| ETH | 1435.24 | 1433 | 84.069 |
| WTI | 81.51 | 80.46 | 2.936 |
| USDJPY | 162.144 | 161.66 | 0.7716 |
| SPX | 7196.25 | 限月満期 | 159.65 |
| NASDAQ | 27385.80 | 限月満期 | 828.62 |
| DXY | 106.05 | 106.12 | 0.675 |
| US10Y | 4.971 | 4.983 | 0.0669 |
| VIX | 20.38 | 20.82 | 3.634 |

GOLDは12月18日の指定限月清算値。その他の参考価格は12月18日の途中観測値を含む。全資産について金曜日の確定終値を取得できたわけではない。

BTC・ETHについても土曜日早朝の最新ティックではなく、今回取得できた金曜日の観測値を使用する。

### 3-2. 米国株式市場

12月18日米国市場終値。

| 指数 | 終値 | 前日比 | 週間騰落率 |
|--------|--------|--------|--------|
| S&amp;P500現物 | 7301.33 | \+1.46% | \+3.33% |
| NASDAQ総合 | 24888.18 | \+1.92% | \+5.51% |
| NYダウ | 49574.63 | \+1.23% | \+1.19% |

S&amp;P500の全11セクターが上昇。半導体だけに依存した反発から、より広範な買い戻しへ移行している。

一方、Micronは決算後に約6.2%下落。AI関連銘柄のすべてが再評価されているわけではない。

出典：urlReuters・12月18日米国株式市場https://www.reuters.com/business/us-stock-futures-dip-chip-rally-pauses-micron-nike-slide-after-results-2026-12-18/、urlAP・12月18日終値https://apnews.com/article/d4b680a5fa081093dd08a4b022ae55ac

### 3-3. 中央銀行・金利環境

| 中央銀行 | 最新状況 | 市場への影響 |
|--------|--------|--------|
| FRB | 追加利上げ観測 | 金・暗号資産の重荷 |
| ECB | 利上げ | ユーロの下支え要因 |
| BOE | 据え置き | 相対的に引き締め姿勢が弱い |
| 日銀 | 利上げ実施 | 円高要因だが反応は限定的 |

日銀の利上げ後、円は一時上昇したものの、その後161.66円付近まで押し戻された。

日米金利差だけではなく、利上げの事前織り込みとポジション調整の影響が大きいと判断する。

出典：urlReuters・12月18日世界市場https://www.reuters.com/world/china/global-markets-global-markets-2026-12-18/

### 3-4. 市場内部の方向性

| 市場 | 短期方向 | 強度 |
|--------|--------|--------|
| 米国株 | 上昇 | 85/100 |
| ドル | 上昇寄り | 67/100 |
| 米長期金利 | 上昇 | 74/100 |
| 金 | 下落 | 78/100 |
| 暗号資産 | 反発・不安定 | 51/100 |
| 原油 | 方向競合 | 48/100 |
| ボラティリティ | 低下 | 73/100 |

強度はモデルの主観評価であり、実測値ではない。

今回の特徴は、**株高・金利高・金安が同時に発生していること**である。通常の金融緩和型リスクオンとは区別する。

## 4\. 10資産別判断

### GOLD — B+ SELL\_RALLY

本日の最優先候補。

12月17日の3734.60ドルから、18日の3677.90ドルへ再下落。前日の反発を維持できなかった。

Reutersによれば、金は2週連続の週間下落となる見通しであり、米追加利上げ観測が重荷になっている。

urlReuters・12月18日金市場https://www.reuters.com/world/india/gold-poised-second-weekly-fall-fed-rate-concerns-loom-2026-12-18/

| 項目 | 設定 |
|--------|--------|
| 参照限月 | GCG27 |
| Entry | 3690～3710 |
| SL | 3830 |
| TP1 | 3490 |
| TP2 | 3400 |
| RR | 1.62 |
| ATR10 | 107.33 |
| 中点SL幅 | 130 |
| 主観勝率 | 61% |
| expected\_r | \+0.46 |
| 想定MAE | 0.31R |
| CBS / EMS | 78 / 72 |

方向の確信度は前回より上昇した。ただし、戻り局面での逆行幅が0.25Rを超えると見込むためB級とする。

無効化：3830超え。

### BTC — NO\_TRADE

金曜日の観測値は45602ドル。44000ドル割れから反発している。

しかし、米国株が大幅に反発している割にはBTCの回復は弱い。ETFからの資金流出も依然として懸念材料である。

url12月18日の暗号資産市場・ETF資金流出https://economictimes.indiatimes.com/world/business/bitcoin-btc-usd-and-ethereum-eth-usd-prices-recover-today-from-weekly-lows-but-915-million-in-btc-etf-outflows-and-weak-demand-weigh-on-crypto-market-recovery-key-price-levels-to-watch/articleshow/136863021.cms

MES：48
CBS：57

CME建玉・basisの裏付けも不足しており、BTC固有のNO\_TRADE優先規則を適用する。

### ETH — B SELL\_RALLY

株式市場の反発に連動して1430ドル台まで回復している。

一部ETFへの資金流入も報じられており、前回より売りの優位性は低下した。ただし、短期の下落構造が完全に解消されたとは判断しない。

| 項目 | 設定 |
|--------|--------|
| Entry | 1460～1480 |
| SL | 1580 |
| TP1 | 1305 |
| TP2 | 1210 |
| RR | 1.50 |
| ATR10 | 84.069 |
| 中点SL幅 | 110 |
| 主観勝率 | 54% |
| expected\_r | \+0.22 |
| 想定MAE | 0.43R |
| CBS / EMS | 64 / 59 |

無効化：1580超え。

url12月18日ETH市場分析https://www.tradingnews.com/news/ethereum-price-forecast-eth-usd-holds-1433-on-etha-inflows-1505-break-opens-1610-usd-target

### WTI — NO\_TRADE

12月17日は81.51ドルまで上昇し、前日比約4%の反発となった。

18日の途中観測値は80.46ドル。上昇の継続性は確認できていない。

従来の戻り売り仮説に対して、直近の急反発が明確な反対材料となっている。供給要因と需要要因が競合するため、方向判断を保留する。

指定限月：CLF27。

なお、同限月も満期が近いため、次回以降の参照表更新を確認する必要がある。

### USDJPY — B+ SELL\_REVERSAL

日銀の利上げは実施されたが、円高方向への反応は限定的だった。

一方、161円台までの下落は維持されており、162円台での戻り売り仮説は残す。

| 項目 | 設定 |
|--------|--------|
| Entry | 161.90～162.20 |
| SL | 163.40 |
| TP1 | 159.90 |
| TP2 | 158.50 |
| RR | 1.59 |
| ATR10 | 0.7716 |
| 中点SL幅 | 1.35 |
| 主観勝率 | 57% |
| expected\_r | \+0.35 |
| 想定MAE | 0.36R |
| CBS / EMS | 72 / 65 |

日銀イベント通過後のポジション調整を想定する。ただし米長期金利の上昇が円高を阻害する可能性がある。

無効化：163.40超え。

終値成行参加規則は維持する。土曜日は通常の為替取引時間外であるため、金曜日終値を遡及的な約定価格にはしない。

### SPX — NO\_TRADE

市場方向の評価：上昇優勢。

米国株の全面高は従来の売り仮説を弱めている。新限月であれば押し目買いを検討する市場構造である。

ただし、ATR10参照表はESZ26を指定しており、同限月は12月18日に満期を迎えた。

CMEでは新限月ESH27の価格7232.50を12月18日の遅延値として確認したが、旧限月のATR10をそのまま新限月の検証に適用しない。

urlCME・ES限月カレンダーhttps://www.cmegroup.com/markets/equities/sp/e-mini-sandp500/calendar?videoId=6395433677112

本日のNO\_TRADEは限月整合性を理由とする例外的な判断である。

### NASDAQ — NO\_TRADE

市場方向の評価：上昇優勢。

前回の売り仮説は指定限月の価格によって無効化された。半導体株の急反発と米国株全体の買い戻しから、方向評価を上昇側へ変更する。

しかし、NQZ26は12月18日に満期を迎えた。

新限月NQH27の27525.75という遅延値をCMEで確認したものの、指定参照表の更新前に新限月で5営業日判断を記帳すると、採点系列が一致しなくなる。

urlCME・NQ限月カレンダーhttps://www.cmegroup.com/markets/equities/nasdaq/e-mini-nasdaq-100/calendar?videoId=6392461113112

本日は売買水準を設定しない。成行参加規則の廃止や変更は行わない。

### DXY — B+ BUY\_PULLBACK

12月17日に106.05まで下落したが、18日は再び上昇方向へ転じている。

米追加利上げ観測がドルの下支えとなる一方、ECB・日銀も利上げしているため、一方向のドル高を過信しない。

| 項目 | 設定 |
|--------|--------|
| Entry | 105.90～106.10 |
| SL | 105.15 |
| TP1 | 107.35 |
| TP2 | 107.90 |
| RR | 1.59 |
| ATR10 | 0.675 |
| 中点SL幅 | 0.85 |
| 主観勝率 | 57% |
| expected\_r | \+0.36 |
| 想定MAE | 0.35R |
| CBS / EMS | 73 / 67 |

無効化：105.15割れ。

### US10Y — B+ BUY\_PULLBACK

米10年債利回りは4.98%近辺。

株式市場の反発によって安全資産としての国債需要が後退し、追加利上げ観測も利回り上昇を支えている。

| 項目 | 設定 |
|--------|--------|
| Entry | 4.94～4.96 |
| SL | 4.85 |
| TP1 | 5.11 |
| TP2 | 5.20 |
| RR | 1.60 |
| ATR10 | 0.0669 |
| 中点SL幅 | 0.10 |
| 主観勝率 | 58% |
| expected\_r | \+0.38 |
| 想定MAE | 0.34R |
| CBS / EMS | 74 / 69 |

5%という心理的節目の突破を検証する。

BUYは利回り上昇の予測であり、債券価格の買い判断ではない。

無効化：4.85%割れ。

### VIX — B SELL\_RALLY

Reutersによれば、12月18日のVIXは3営業日連続で低下し、11月4日以来の低水準で終了した。

米国株の上昇が広範なセクターに及んでいることから、ボラティリティ低下方向を採用する。

| 項目 | 設定 |
|--------|--------|
| Entry | 22.0～23.0 |
| SL | 27.0 |
| TP1 | 16.0 |
| TP2 | 14.5 |
| RR | 1.44 |
| ATR10 | 3.634 |
| 中点SL幅 | 4.50 |
| 主観勝率 | 55% |
| expected\_r | \+0.24 |
| 想定MAE | 0.42R |
| CBS / EMS | 68 / 62 |

無効化：27超え。

VIX現物指数の方向予測であり、VIX先物や関連ETFの価格予測とは区別する。

## 5\. A級候補

該当なし。

GOLDは期待R・CBS・EMS・RRの条件を満たすが、想定MAEが0.31RであるためA級には昇格しない。

| A級条件 | GOLD評価 | 適否 |
|--------|--------|--------|
| CBS ≥75 | 78 | 適合 |
| EMS ≥65 | 72 | 適合 |
| expected\_r ≥0.45 | 0.46 | 適合 |
| MAE ≤0.25R | 0.31R | 不適合 |
| RR ≥1.2 | 1.62 | 適合 |

A級未達を理由にB級判断を削除していない。

## 6\. B級監視候補

| 優先 | 資産 | 方向 | Entry | SL | TP1 | RR |
|--------|--------|--------|--------|--------|--------|--------|
| 1 | GOLD B+ | SELL | 3690～3710 | 3830 | 3490 | 1.62 |
| 2 | US10Y B+ | BUY | 4.94～4.96 | 4.85 | 5.11 | 1.60 |
| 3 | DXY B+ | BUY | 105.90～106.10 | 105.15 | 107.35 | 1.59 |
| 4 | USDJPY B+ | SELL | 161.90～162.20 | 163.40 | 159.90 | 1.59 |
| 5 | VIX | SELL | 22～23 | 27 | 16 | 1.44 |
| 6 | ETH | SELL | 1460～1480 | 1580 | 1305 | 1.50 |

B+は最新の較正係数を取得できていないため、生の主観勝率を用いた参考分類。

GOLD・US10Y・DXYは米金融引き締めという共通テーマへのエクスポージャーであり、独立した3つの機会とは評価しない。

各候補のrisk\_pctは0.25%。日次合計上限は0.50%。

## 7\. 触らない資産

| 資産 | 理由 |
|--------|--------|
| BTC | MES不足・ETF需要の弱さ・CME根拠不足 |
| WTI | 急反発による従来の下落構造の弱まり |
| SPX | 指定限月満期・参照表更新待ち |
| NASDAQ | 指定限月満期・参照表更新待ち |

SPX・NASDAQは方向性がないのではなく、上昇方向の観察仮説を持っている。今回は満期済み限月での新規判断を避けるという例外処理を採用した。

## 8\. 後日検証ポイント

### SL・RR算術確認

| 資産 | ATR10 | 最短SL幅 | 中点SL幅 | TP1距離 | RR |
|--------|--------|--------|--------|--------|--------|
| GOLD | 107.33 | 120 | 130 | 210 | 1.62 |
| ETH | 84.069 | 100 | 110 | 165 | 1.50 |
| USDJPY | 0.7716 | 1.20 | 1.35 | 2.15 | 1.59 |
| DXY | 0.675 | 0.75 | 0.85 | 1.35 | 1.59 |
| US10Y | 0.0669 | 0.09 | 0.10 | 0.16 | 1.60 |
| VIX | 3.634 | 4.00 | 4.50 | 6.50 | 1.44 |

全6件で、Entry帯の最もSLに近い端からでも1×ATR10以上を確保している。

前営業日の確定高安値は全資産について取得できていないため、前日値幅との比較は未完了。

### 今回の研究仮説

| 仮説 | 確認条件 |
|--------|--------|
| 金融引き締め型株高 | 株高と米10年債利回り5%近辺が併存 |
| GOLDの下落継続 | GCG27が3490方向へ進む |
| 暗号資産の相対的弱さ | ETHの戻りが1580未満にとどまる |
| 日銀利上げの遅延効果 | USDJPYが159.90方向へ進む |
| ボラティリティ正常化 | VIXが16方向へ低下 |

来週はクリスマス休場と年末の流動性低下がある。通常市場については12月21日を次の取引可能日とし、12月28日を5営業日目の参考日とする。暗号資産の休日処理は既存の採点仕様に従う。

### 運用上の重要な問題

ESZ26・NQZ26の満期が到来したにもかかわらず、ATR10参照表は旧限月を指定している。

次回以降、ESH27・NQH27への切り替えを確認する必要がある。旧限月の価格と新限月の価格を混在させると、無効化判定や期待値検証に誤差が生じる。

今回、満期済み限月をNO\_TRADEとする例外処理はモデル側の判断であり、恒久的な運用ルールの変更ではない。

## 9\. Obsidian保存用Observation Draft

```markdown
# TSO Observation — 2026-12-19

model: GPT-6.2 Sol
mode: NORMAL_DEFENSIVE
regime: RISK_ON
market_leader: NASDAQ

atr_table: as_of=2026-12-17
atr_table_updated: 2026-12-18T17:32:55Z
atr_source: github_direct

A_count: 0
B_count: 6
B_plus_count: 4
NO_TRADE_count: 4
daily_risk_limit_pct: 0.50

## Priority
GOLD SELL
US10Y BUY
DXY BUY
USDJPY SELL

## Market structure
US equities: broad rebound
US yields: elevated
Gold: renewed decline
Crypto: relative weakness
VIX: declining

## Direction changes
NASDAQ: bearish thesis invalidated
NASDAQ: bullish observational bias
SPX: bullish observational bias
WTI: SELL to NONE
VIX: NONE to SELL

## Contract issue
ESZ26: expired 2026-12-18
NQZ26: expired 2026-12-18
ESH27: observed
NQH27: observed
rollover_reference_pending: true

## Infrastructure
web_search: success
github_raw_dated: failed
github_raw_plain: failed
github_direct: success
ledger_latest_date: 2026-12-17
ledger_missing_dates: 2026-12-16,2026-12-18

## Quality
atr_coverage: 10/10
reference_price_coverage: 10/10
directional_signals: 6
atr_floor_compliant: 6/6
rr_arithmetic_checked: 6/6
invalidation_complete: false
friday_close_complete: false
external_write: false

## Research
金融引き締め型リスクオンの持続性。
株式と暗号資産の相対強度の乖離。
GOLDの戻り売り継続性。
日銀利上げ後の円高反応。
先物限月更新に伴う検証系列の整合性。
```

## 10\. TSO\_LOG

### CSV

```csv
date,signal_id,asset,side,rank,type,entry_low,entry_high,sl,tp1,tp2,rr,win_prob,expected_r,tq_score,opp_score,no_trade_score,risk_pct,regime,ems,ffs,cds,ias,cbs,mes,invalidation,verification_target,verified_status
2026-12-19,20261219_GOLD_SELL_RALLY,GOLD,SELL,B,RALLY,3690,3710,3830,3490,3400,1.62,0.61,0.46,78,81,31,0.25,RISK_ON,72,75,78,69,78,71,above_3830_rates_reversal,GCG27_5D,partially_verified
2026-12-19,20261219_BTC_NONE_NO_TRADE,BTC,NONE,NO_TRADE,NO_TRADE,,,,,,,,,51,49,76,,MIXED,49,45,56,51,57,48,ETF_weak_demand_CME_unverified,BTCUSD_SPOT_5D,partially_verified
2026-12-19,20261219_ETH_SELL_RALLY,ETH,SELL,B,RALLY,1460,1480,1580,1305,1210,1.5,0.54,0.22,63,65,48,0.25,MIXED,59,56,65,60,64,54,above_1580_crypto_recovery,ETHUSD_SPOT_5D,partially_verified
2026-12-19,20261219_WTI_NONE_NO_TRADE,WTI,NONE,NO_TRADE,NO_TRADE,,,,,,,,,52,48,73,,MIXED,51,54,50,49,55,53,rebound_supply_demand_conflict,CLF27_5D,partially_verified
2026-12-19,20261219_USDJPY_SELL_REVERSAL,USDJPY,SELL,B,REVERSAL,161.9,162.2,163.4,159.9,158.5,1.59,0.57,0.35,72,74,42,0.25,MIXED,65,64,71,72,72,67,above_163.4_post_BOJ_reversal,USDJPY_SPOT_5D,partially_verified
2026-12-19,20261219_SPX_NONE_NO_TRADE,SPX,NONE,NO_TRADE,NO_TRADE,,,,,,,,,73,77,85,,RISK_ON,70,68,75,72,76,73,expired_contract_rollover_pending,ESZ26_5D,partially_verified
2026-12-19,20261219_NASDAQ_NONE_NO_TRADE,NASDAQ,NONE,NO_TRADE,NO_TRADE,,,,,,,,,78,82,85,,RISK_ON,73,72,80,74,79,76,expired_contract_rollover_pending,NQZ26_5D,partially_verified
2026-12-19,20261219_DXY_BUY_PULLBACK,DXY,BUY,B,PULLBACK,105.9,106.1,105.15,107.35,107.9,1.59,0.57,0.36,73,75,39,0.25,MIXED,67,70,72,65,73,68,below_105.15_policy_repricing,DXY_INDEX_5D,partially_verified
2026-12-19,20261219_US10Y_BUY_PULLBACK,US10Y,BUY,B,PULLBACK,4.94,4.96,4.85,5.11,5.2,1.6,0.58,0.38,74,76,37,0.25,RISK_ON,69,72,74,67,74,70,below_4.85_yield_reversal,US10Y_YIELD_5D,partially_verified
2026-12-19,20261219_VIX_SELL_RALLY,VIX,SELL,B,RALLY,22,23,27,16,14.5,1.44,0.55,0.24,66,68,46,0.25,RISK_ON,62,63,70,64,68,65,above_27_volatility_reversal,VIX_INDEX_5D,partially_verified
```

### JSON

```json
{
  "date": "2026-12-19",
  "model": "GPT-6.2 Sol",
  "regime": "RISK_ON",
  "market_leader": "NASDAQ",
  "mode": "NORMAL_DEFENSIVE",
  "atr_table": {
    "status": "available",
    "source": "github_direct",
    "as_of": "2026-12-17",
    "updated_at_utc": "2026-12-18T17:32:55Z"
  },
  "counts": {
    "A": 0,
    "B": 6,
    "B_plus_subset": 4,
    "NO_TRADE": 4,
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
    ["2026-12-19","20261219_GOLD_SELL_RALLY","GOLD","SELL","B","RALLY",3690,3710,3830,3490,3400,1.62,0.61,0.46,78,81,31,0.25,"RISK_ON",72,75,78,69,78,71,"above_3830_rates_reversal","GCG27_5D","partially_verified"],
    ["2026-12-19","20261219_BTC_NONE_NO_TRADE","BTC","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,51,49,76,null,"MIXED",49,45,56,51,57,48,"ETF_weak_demand_CME_unverified","BTCUSD_SPOT_5D","partially_verified"],
    ["2026-12-19","20261219_ETH_SELL_RALLY","ETH","SELL","B","RALLY",1460,1480,1580,1305,1210,1.5,0.54,0.22,63,65,48,0.25,"MIXED",59,56,65,60,64,54,"above_1580_crypto_recovery","ETHUSD_SPOT_5D","partially_verified"],
    ["2026-12-19","20261219_WTI_NONE_NO_TRADE","WTI","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,52,48,73,null,"MIXED",51,54,50,49,55,53,"rebound_supply_demand_conflict","CLF27_5D","partially_verified"],
    ["2026-12-19","20261219_USDJPY_SELL_REVERSAL","USDJPY","SELL","B","REVERSAL",161.9,162.2,163.4,159.9,158.5,1.59,0.57,0.35,72,74,42,0.25,"MIXED",65,64,71,72,72,67,"above_163.4_post_BOJ_reversal","USDJPY_SPOT_5D","partially_verified"],
    ["2026-12-19","20261219_SPX_NONE_NO_TRADE","SPX","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,73,77,85,null,"RISK_ON",70,68,75,72,76,73,"expired_contract_rollover_pending","ESZ26_5D","partially_verified"],
    ["2026-12-19","20261219_NASDAQ_NONE_NO_TRADE","NASDAQ","NONE","NO_TRADE","NO_TRADE",null,null,null,null,null,null,null,null,78,82,85,null,"RISK_ON",73,72,80,74,79,76,"expired_contract_rollover_pending","NQZ26_5D","partially_verified"],
    ["2026-12-19","20261219_DXY_BUY_PULLBACK","DXY","BUY","B","PULLBACK",105.9,106.1,105.15,107.35,107.9,1.59,0.57,0.36,73,75,39,0.25,"MIXED",67,70,72,65,73,68,"below_105.15_policy_repricing","DXY_INDEX_5D","partially_verified"],
    ["2026-12-19","20261219_US10Y_BUY_PULLBACK","US10Y","BUY","B","PULLBACK",4.94,4.96,4.85,5.11,5.2,1.6,0.58,0.38,74,76,37,0.25,"RISK_ON",69,72,74,67,74,70,"below_4.85_yield_reversal","US10Y_YIELD_5D","partially_verified"],
    ["2026-12-19","20261219_VIX_SELL_RALLY","VIX","SELL","B","RALLY",22,23,27,16,14.5,1.44,0.55,0.24,66,68,46,0.25,"RISK_ON",62,63,70,64,68,65,"above_27_volatility_reversal","VIX_INDEX_5D","partially_verified"]
  ],
  "invalidation_check": {
    "20261217_GOLD_SELL_RALLY": "unknown",
    "20261211_BTC_BUY_PULLBACK": "fired",
    "20261217_ETH_SELL_RALLY": "unknown",
    "20261217_WTI_SELL_RALLY": "unknown",
    "20261217_USDJPY_SELL_REVERSAL": "unknown",
    "20261215_SPX_SELL_RALLY": "unknown",
    "20261217_NASDAQ_SELL_RALLY": "fired",
    "20261217_DXY_BUY_PULLBACK": "unknown",
    "20261217_US10Y_BUY_PULLBACK": "unknown",
    "20261215_VIX_BUY_PULLBACK": "unknown"
  },
  "b_plus_assets": [
    "GOLD",
    "US10Y",
    "DXY",
    "USDJPY"
  ],
  "contract_rollover": {
    "status": "reference_update_pending",
    "expired": ["ESZ26","NQZ26"],
    "next": ["ESH27","NQH27"],
    "expiration_date": "2026-12-18"
  },
  "quality": {
    "fresh_web_search": true,
    "github_raw_dated_success": false,
    "github_raw_plain_success": false,
    "github_direct_fetch_success": true,
    "signal_ledger_retrieved": true,
    "ledger_latest_date": "2026-12-17",
    "ledger_missing_dates": [
      "2026-12-16",
      "2026-12-18"
    ],
    "reference_prices_available": 10,
    "atr10_available": 10,
    "directional_signals": 6,
    "rr_arithmetic_checked": 6,
    "atr_floor_compliant": 6,
    "friday_close_complete": false,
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

### 本日の実行結果・残存課題

| 項目 | 結果 |
|--------|--------|
| 新規Web検索 | 成功 |
| ATR10原本取得 | 成功 |
| ATR10対象資産 | 10/10 |
| GitHub台帳取得 | 成功 |
| 12月17日分の台帳登録 | 確認済み |
| 12月18日分の台帳登録 | 未確認 |
| 方向あり判断 | 6件 |
| ATR10下限 | 6/6適合 |
| TSO\_LOG | 10資産出力 |
| CSV列構成 | 28列 |
| 外部書き込み | 未実施 |

今回の残存課題は、株価指数先物の限月更新、金曜日の全資産確定終値・高安値の取得、暗号資産の最新ティック取得、過去判断の無効化確認である。RRと列構成は手計算・目視確認であり、プログラムによる検算は実施していない。

**12月19日分のTSO\_LOGは全10資産出力完了。運用ルールおよび定期実行設定の変更は行っていない。**
