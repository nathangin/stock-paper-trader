# Paper trading report

_Through the close on **2026-12-30**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $100,126 | +0.13% | +6.02% | +5.08% | -8.23% | 72 | 53.0% ± 3.5 (787) | Too early to tell (50/60 days) |
| Hybrid (news + momentum) | $97,820 | -2.18% | +3.71% | +2.78% | -5.45% | 32 | 49.9% ± 3.4 (823) | Too early to tell (50/60 days) |
| News (word-list sentiment) | $101,827 | +1.83% | +7.72% | +6.79% | -6.76% | 47 | 52.2% ± 4.2 (536) | Too early to tell (50/60 days) |
| Momentum (prices only) | $95,719 | -4.28% | +1.61% | +0.68% | -6.12% | 30 | 48.0% ± 3.2 (913) | Too early to tell (50/60 days) |
| Equal weight, whole list | $95,041 | -4.96% | +0.93% | – | -10.95% | 26 | – |  |
| Buy & hold SPY | $94,106 | -5.89% | – | – | -11.19% | 1 | – |  |

**Hit rate** is the share of up/down calls that were right, ± its 95% margin of error, with the number of graded calls in brackets. The **baseline** is the hit rate of always guessing the more common direction, never below 50%. No verdict is given before 60 graded trading days: calls on the same day move together, so a few weeks of good calls can be one lucky market move.

**vs equal weight** is the fairer yardstick: the list is today's biggest companies, picked with hindsight, so simply holding all of them has beaten SPY by a wide margin in the past (see `research/RESULTS.md`). A strategy has to beat that to show skill.

## Prediction quality

| Strategy | Graded calls | Hit rate | Baseline | Avg. edge per call | Rank IC (days) |
|---|---:|---:|---:|---:|---:|
| FinBERT reads the news (free AI) | 787 | 53.0% | 51.0% | +19.4 bp | +0.083 (50) |
| Hybrid (news + momentum) | 823 | 49.9% | 51.8% | +4.6 bp | +0.036 (50) |
| News (word-list sentiment) | 536 | 52.2% | 50.7% | +13.7 bp | +0.052 (50) |
| Momentum (prices only) | 913 | 48.0% | 50.6% | -9.9 bp | +0.023 (50) |

*Baseline*: the hit rate of always calling whichever direction those stocks moved more often (in hindsight, so it is a tough bar). *Edge*: average next-day return in the called direction, in basis points. *Rank IC*: daily rank correlation between scores and next-day returns across all stocks, averaged; above about 0.03 sustained is useful.

## Holdings and next orders

- **FinBERT reads the news (free AI)**: AVGO (50.61 sh), COST (19.16 sh), LLY (15.17 sh), UNH (56.84 sh), V (43.47 sh); cash $554
  - next open: AVGO 20%, LLY 20%, UNH 20%
- **Hybrid (news + momentum)**: AVGO (49.45 sh), DIS (148.75 sh), LLY (14.25 sh), META (26.84 sh), V (45.78 sh); cash $0
  - next open: AVGO 20%, DIS 20%, LLY 20%, META 20%, V 20%
- **News (word-list sentiment)**: all cash; cash $101,827
  - next open: all cash
- **Momentum (prices only)**: AVGO (47.87 sh), DIS (153.84 sh), LLY (13.07 sh), META (26.00 sh), V (45.79 sh); cash $0
  - next open: AVGO 20%, DIS 20%, LLY 20%, META 20%, V 20%
- **Equal weight, whole list**: AAPL (14.50 sh), AMD (8.48 sh), AMZN (19.37 sh), AVGO (14.19 sh), BA (26.93 sh), COST (5.19 sh), DIS (46.06 sh), GOOGL (14.05 sh), INTC (54.41 sh), JPM (15.27 sh), LLY (4.24 sh), META (6.57 sh), MSFT (9.17 sh), NFLX (70.47 sh), NVDA (22.15 sh), TSLA (13.46 sh), UNH (13.07 sh), V (12.62 sh), WMT (43.96 sh), XOM (28.55 sh); cash $104
  - next open: AAPL 5%, AMD 5%, AMZN 5%, AVGO 5%, BA 5%, COST 5%, DIS 5%, GOOGL 5%, INTC 5%, JPM 5%, LLY 5%, META 5%, MSFT 5%, NFLX 5%, NVDA 5%, TSLA 5%, UNH 5%, V 5%, WMT 5%, XOM 5%
- **Buy & hold SPY**: SPY (128.98 sh); cash $0
  - next open: SPY 100%

## Strongest news signals

- **INTC** (Intel) news score -0.10
  - AMD Could Steal The Spotlight From Nvidia And Intel In 2027, Says SemiAnalysis — Sees AI’s ‘Most Underappreciated’ Trade Taking Off _(unknown; words +0.00)_
  - Intel’s Manufacturing Gamble Comes Under Scrutiny as AMD Gains Ground _(Business News This Week; words +0.34)_
  - Intel stock sits 60% below its June record after a wild 2026 _(Startup Fortune; words +0.38)_
- **TSLA** (Tesla) news score -0.10
  - Tesla, Ford and GM stocks: who wins from Trump’s 2042 Chinese car ban? _(Invezz; words +0.38)_
  - Anthropic Stock $153: Musk Says Tesla Signed Long-Term Deal _(FinanceFeeds; words +0.00)_
  - Jeff Bezos-backed Tesla rival gives buyers a July 2027 problem _(unknown; words +0.00)_
- **NFLX** (Netflix) news score -0.08
  - Netflix 37 yıllık NFL izlenme rekorunu kırdı _(Borsatek; words +0.00)_
  - Netflix (NFLX) Could Chase A Risky Acquisition As Growth Slows _(unknown; words -0.46)_
  - Netflix (NASDAQ:NFLX) Shares Down 1.2% - Time to Sell? _(MarketBeat; words +0.00)_
- **XOM** (ExxonMobil) news score +0.06
  - Exxon Mobil hisseleri 9 günlük yükselişe ara verdi _(Borsatek; words +0.00)_
  - How Exxon and Chevron Could Rewrite Iraq’s Oil Future _(unknown; words +0.00)_
  - Chevron Stayed in Venezuela When Exxon Walked Away. History Shows How That Strategy Plays Out. _(The Globe and Mail; words +0.00)_
- **GOOGL** (Alphabet) news score +0.06
  - Google Stock At $282: What If Search Keeps Slowing? _(Trefis; words +0.00)_
  - After Google, Anthropic Also Detects Hacking Attempt; Cybersecurity Stocks Surge on AI Technology Theft Fears _(BigGo Finance; words +0.34)_
  - Cloudflare Shares Rise Overnight - Alphabet (NASDAQ:GOOGL), Alphabet (NASDAQ:GOOG) _(Benzinga; words +0.34)_
- **AMZN** (Amazon) news score +0.04
  - How often is Amazon stock in a clear trend for NASDAQ:AMZN by chanceuponatrade _(TradingView; words +0.00)_
  - Dan Ives Top Stock Picks for 2027: Microsoft, Amazon and Apple Lead His AI Bets, Palantir and CrowdStrike _(Benzinga; words +0.00)_
  - Amazon: What I Got Wrong About AI Capex (Rating Upgrade) _(Seeking Alpha; words +0.64)_

See `docs/index.html` for the chart and full tables.
