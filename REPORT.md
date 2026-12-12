# Paper trading report

_Through the close on **2026-12-11**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $96,572 | -3.43% | +5.60% | +5.02% | -8.23% | 60 | 52.8% ± 3.8 (646) | Too early to tell (41/60 days) |
| Hybrid (news + momentum) | $98,431 | -1.57% | +7.46% | +6.88% | -4.65% | 26 | 50.3% ± 3.7 (686) | Too early to tell (41/60 days) |
| News (word-list sentiment) | $101,728 | +1.73% | +10.76% | +10.18% | -5.49% | 38 | 50.9% ± 4.6 (452) | Too early to tell (41/60 days) |
| Momentum (prices only) | $97,112 | -2.89% | +6.14% | +5.56% | -4.65% | 26 | 48.6% ± 3.6 (757) | Too early to tell (41/60 days) |
| Equal weight, whole list | $91,549 | -8.45% | +0.58% | – | -10.94% | 26 | – |  |
| Buy & hold SPY | $90,969 | -9.03% | – | – | -11.03% | 1 | – |  |

**Hit rate** is the share of up/down calls that were right, ± its 95% margin of error, with the number of graded calls in brackets. The **baseline** is the hit rate of always guessing the more common direction, never below 50%. No verdict is given before 60 graded trading days: calls on the same day move together, so a few weeks of good calls can be one lucky market move.

**vs equal weight** is the fairer yardstick: the list is today's biggest companies, picked with hindsight, so simply holding all of them has beaten SPY by a wide margin in the past (see `research/RESULTS.md`). A strategy has to beat that to show skill.

## Prediction quality

| Strategy | Graded calls | Hit rate | Baseline | Avg. edge per call | Rank IC (days) |
|---|---:|---:|---:|---:|---:|
| FinBERT reads the news (free AI) | 646 | 52.8% | 52.5% | +13.4 bp | +0.067 (41) |
| Hybrid (news + momentum) | 686 | 50.3% | 52.9% | +7.3 bp | +0.036 (41) |
| News (word-list sentiment) | 452 | 50.9% | 52.2% | +7.9 bp | +0.054 (41) |
| Momentum (prices only) | 757 | 48.6% | 51.7% | -5.6 bp | +0.027 (41) |

*Baseline*: the hit rate of always calling whichever direction those stocks moved more often (in hindsight, so it is a tough bar). *Edge*: average next-day return in the called direction, in basis points. *Rank IC*: daily rank correlation between scores and next-day returns across all stocks, averaged; above about 0.03 sustained is useful.

## Holdings and next orders

- **FinBERT reads the news (free AI)**: AMZN (75.14 sh), AVGO (55.88 sh), COST (17.84 sh), DIS (157.02 sh), LLY (13.54 sh); cash $0
  - next open: AMZN 20%, AVGO 20%, COST 20%, DIS 20%, LLY 20%
- **Hybrid (news + momentum)**: COST (18.52 sh), DIS (163.72 sh), LLY (13.26 sh), V (45.78 sh), WMT (157.18 sh); cash $39
  - next open: COST 20%, DIS 20%, LLY 20%, V 20%, WMT 20%
- **News (word-list sentiment)**: COST (19.11 sh), DIS (155.80 sh), LLY (14.55 sh); cash $41,172
  - next open: AVGO 20%, COST 20%, DIS 20%, LLY 20%
- **Momentum (prices only)**: COST (18.95 sh), DIS (153.84 sh), LLY (13.07 sh), V (45.79 sh), WMT (147.22 sh); cash $1,059
  - next open: COST 20%, DIS 20%, LLY 20%, V 20%, WMT 20%
- **Equal weight, whole list**: AAPL (14.50 sh), AMD (8.48 sh), AMZN (19.37 sh), AVGO (14.19 sh), BA (26.93 sh), COST (5.19 sh), DIS (46.06 sh), GOOGL (14.05 sh), INTC (54.41 sh), JPM (15.27 sh), LLY (4.24 sh), META (6.57 sh), MSFT (9.17 sh), NFLX (70.47 sh), NVDA (22.15 sh), TSLA (13.46 sh), UNH (13.07 sh), V (12.62 sh), WMT (43.96 sh), XOM (28.55 sh); cash $44
  - next open: AAPL 5%, AMD 5%, AMZN 5%, AVGO 5%, BA 5%, COST 5%, DIS 5%, GOOGL 5%, INTC 5%, JPM 5%, LLY 5%, META 5%, MSFT 5%, NFLX 5%, NVDA 5%, TSLA 5%, UNH 5%, V 5%, WMT 5%, XOM 5%
- **Buy & hold SPY**: SPY (128.98 sh); cash $0
  - next open: SPY 100%

## Strongest news signals

- **XOM** (ExxonMobil) news score -0.24
  - Exxon and Chevron Stock Just Had Their Worst Day Since the Tariff Crash _(24/7 Wall St.; words -0.96)_
  - “Lasting Improvements”? ExxonMobil Is Up 27% in 2026, but Oil Is Sliding. Take Profits, or Buy More? _(TIKR.com; words -0.54)_
  - XOM Stock Thesis: $152.54 Setup & Risk Levels _(JournalArta; words -0.15)_
- **AVGO** (Broadcom) news score +0.15
  - Broadcom: Rarely Been Cheaper, Yet Headwinds Mount; Contrarian Strong Buy (NASDAQ:AVGO) _(Seeking Alpha; words +0.05)_
  - Broadcom (AVGO) Lifts AI Outlook, Is It Still 42% Undervalued? _(Simply Wall St; words +0.00)_
  - Broadcom’s AI Chips Beat by $600 Million. Nothing Else Moved the Needle _(TIKR.com; words +0.46)_
- **BA** (Boeing) news score -0.15
  - Archer registers Boeing's 155 million shares for resale; lock-up runs to 2027 _(MLQ.ai; words +0.00)_
  - Boeing stock falls from EUR 158.28 to EUR 149.18 as Everett line clears FAA checks _(ad-hoc-news.de; words -0.34)_
  - Southwest Is About to Get Its First 737 MAX 7 After Years of Delays. Here's Why That 1 Delivery Matters So Much for Boeing Stock. _(The Globe and Mail; words -0.38)_
- **INTC** (Intel) news score -0.14
  - Intel Stock $54.65: Lagged Chip Rally After 6.6% Weekly Loss _(FinanceFeeds; words -0.10)_
  - Intel stock drops 6.44% as week ends below prior Xetra close _(ad-hoc-news.de; words -0.34)_
  - Intel had 40 daily moves of at least 7% in 2026, the most in any year since at least 1980. _(Pluang; words +0.00)_
- **LLY** (Eli Lilly) news score +0.13
  - Warren Buffett's 27-Year-Old Investing Rule Could Change How You View Eli Lilly and Novo Nordisk _(The Motley Fool; words +0.00)_
  - Eli Lilly's Foundayo obesity pill approved in U.S. for diabetes _(Seeking Alpha; words +0.46)_
  - Eli Lilly Stock Puts Diabetes Drug Makers Back In Focus _(Simply Wall St; words +0.00)_
- **NVDA** (Nvidia) news score -0.11
  - SpaceX Is the Real Loser in Nvidia’s Rent-Not-Sell Plan. Here’s the $40 Billion Problem _(unknown; words +0.00)_
  - Hyperscaler Capex Growth Slows to “About 45%” After 110% This Year, per an Investor on Bloomberg. Nvidia Feels the Downshift _(unknown; words -0.46)_
  - Is Nvidia Stock a Buy After Jensen Huang's Testimony to Congress? _(The Motley Fool; words +0.00)_

See `docs/index.html` for the chart and full tables.
