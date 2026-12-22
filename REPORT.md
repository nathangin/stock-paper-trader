# Paper trading report

_Through the close on **2026-12-21**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $99,988 | -0.01% | +5.64% | +4.87% | -8.23% | 66 | 52.6% ± 3.7 (707) | Too early to tell (45/60 days) |
| Hybrid (news + momentum) | $97,162 | -2.84% | +2.81% | +2.04% | -5.45% | 31 | 49.5% ± 3.6 (748) | Too early to tell (45/60 days) |
| News (word-list sentiment) | $101,158 | +1.16% | +6.81% | +6.04% | -6.76% | 40 | 51.4% ± 4.4 (490) | Too early to tell (45/60 days) |
| Momentum (prices only) | $95,025 | -4.97% | +0.68% | -0.10% | -6.12% | 30 | 47.5% ± 3.4 (831) | Too early to tell (45/60 days) |
| Equal weight, whole list | $95,121 | -4.88% | +0.77% | – | -10.95% | 26 | – |  |
| Buy & hold SPY | $94,347 | -5.65% | – | – | -11.19% | 1 | – |  |

**Hit rate** is the share of up/down calls that were right, ± its 95% margin of error, with the number of graded calls in brackets. The **baseline** is the hit rate of always guessing the more common direction, never below 50%. No verdict is given before 60 graded trading days: calls on the same day move together, so a few weeks of good calls can be one lucky market move.

**vs equal weight** is the fairer yardstick: the list is today's biggest companies, picked with hindsight, so simply holding all of them has beaten SPY by a wide margin in the past (see `research/RESULTS.md`). A strategy has to beat that to show skill.

## Prediction quality

| Strategy | Graded calls | Hit rate | Baseline | Avg. edge per call | Rank IC (days) |
|---|---:|---:|---:|---:|---:|
| FinBERT reads the news (free AI) | 707 | 52.6% | 50.6% | +16.7 bp | +0.061 (45) |
| Hybrid (news + momentum) | 748 | 49.5% | 51.3% | +3.8 bp | +0.024 (45) |
| News (word-list sentiment) | 490 | 51.4% | 50.2% | +12.5 bp | +0.040 (45) |
| Momentum (prices only) | 831 | 47.5% | 50.1% | -11.1 bp | +0.015 (45) |

*Baseline*: the hit rate of always calling whichever direction those stocks moved more often (in hindsight, so it is a tough bar). *Edge*: average next-day return in the called direction, in basis points. *Rank IC*: daily rank correlation between scores and next-day returns across all stocks, averaged; above about 0.03 sustained is useful.

## Holdings and next orders

- **FinBERT reads the news (free AI)**: AMZN (75.14 sh), AVGO (50.61 sh), LLY (15.17 sh), TSLA (51.32 sh), V (43.47 sh); cash $644
  - next open: AMZN 20%, AVGO 20%, LLY 20%, TSLA 20%, V 20%
- **Hybrid (news + momentum)**: AVGO (49.45 sh), DIS (148.75 sh), LLY (13.26 sh), META (26.84 sh), V (45.78 sh); cash $1,313
  - next open: AVGO 20%, DIS 20%, LLY 20%, META 20%, V 20%
- **News (word-list sentiment)**: DIS (155.80 sh), INTC (349.98 sh), LLY (14.55 sh); cash $40,953
  - next open: DIS 20%, LLY 20%, XOM 20%
- **Momentum (prices only)**: AVGO (47.87 sh), DIS (153.84 sh), LLY (13.07 sh), META (26.00 sh), V (45.79 sh); cash $0
  - next open: AVGO 20%, DIS 20%, LLY 20%, META 20%, V 20%
- **Equal weight, whole list**: AAPL (14.50 sh), AMD (8.48 sh), AMZN (19.37 sh), AVGO (14.19 sh), BA (26.93 sh), COST (5.19 sh), DIS (46.06 sh), GOOGL (14.05 sh), INTC (54.41 sh), JPM (15.27 sh), LLY (4.24 sh), META (6.57 sh), MSFT (9.17 sh), NFLX (70.47 sh), NVDA (22.15 sh), TSLA (13.46 sh), UNH (13.07 sh), V (12.62 sh), WMT (43.96 sh), XOM (28.55 sh); cash $104
  - next open: AAPL 5%, AMD 5%, AMZN 5%, AVGO 5%, BA 5%, COST 5%, DIS 5%, GOOGL 5%, INTC 5%, JPM 5%, LLY 5%, META 5%, MSFT 5%, NFLX 5%, NVDA 5%, TSLA 5%, UNH 5%, V 5%, WMT 5%, XOM 5%
- **Buy & hold SPY**: SPY (128.98 sh); cash $0
  - next open: SPY 100%

## Strongest news signals

- **XOM** (ExxonMobil) news score +0.16
  - ExxonMobil (NYSE:XOM) Shares Climb 1% After Analyst Upgrade _(MarketBeat; words +0.80)_
  - ExxonMobil Holdings Corp. stock underperforms Monday when compared to competitors despite daily gains _(MarketWatch; words +0.00)_
  - ExxonMobil Wins First Bacalhau Cargo Since Brazilian Field Shutdown _(PrimeXBT; words +0.38)_
- **GOOGL** (Alphabet) news score +0.14
  - Is Alphabet Stock a Buy After Google's Gemini Tied Claude Opus on an AI Test at About a Third of the Cost? _(unknown; words +0.00)_
  - GOOG Stock $288: Helium Reviews, Then a $396M Army Deal _(FinanceFeeds; words +0.00)_
  - Wall St closes higher for fourth straight day as Alphabet, Meta climb _(Reuters; words +0.34)_
- **V** (Visa) news score +0.12
  - Visa and Ubisoft expand strategic partnership, bringing fresh gaming experiences and rewards to Asia Pacific _(unknown; words +0.29)_
  - Visa (NYSE:V) Stock Price Up 1% on Analyst Upgrade _(MarketBeat; words +0.64)_
  - Give the Gift of Dining Out with the New OpenTable Visa Gift Card _(unknown; words +0.00)_
- **LLY** (Eli Lilly) news score +0.12
  - Novo Nordisk Stock at 11 Times Earnings vs. Eli Lilly at 43: Which Is the Better Buy? _(unknown; words +0.00)_
  - Eli Lilly (LLY) Won the Vote Overwhelmingly. Why Did It Still Lose? _(unknown; words +0.00)_
  - Eli Lilly (LLY) Stock Could Trade At A Discount To Fair Value _(Simply Wall St; words +0.00)_
- **TSLA** (Tesla) news score +0.12
  - The SpaceX/Tesla Merger Is Off (For Now) and Microsoft Wants More AI Safety _(unknown; words +0.00)_
  - Buffett Never Bought Tesla, Yet Berkshire Still Owns a Slice of SpaceX Through Alphabet _(BigGo Finance; words +0.00)_
  - A $40 Million Reason to Buy Tesla Stock Today _(Barchart.com; words +0.00)_
- **AMZN** (Amazon) news score +0.11
  - Amazon-backed Indian insurer Acko seeks $135 million in IPO issue _(Reuters; words +0.00)_
  - Opinion: “Rates Are Not the Wall. Time Is the Wall.” Amazon and Meta Need Their AI to Pay Off Sooner _(TIKR.com; words +0.00)_
  - Cathie Wood Adds Archer After Air Taxi Stock’s Brutal Year, Trims Nvidia, Amazon, Palantir and Meta _(Benzinga; words +0.00)_

See `docs/index.html` for the chart and full tables.
