# Paper trading report

_Through the close on **2026-12-10**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $95,626 | -4.37% | +4.89% | +4.67% | -8.23% | 58 | 52.9% ± 3.9 (631) | Too early to tell (40/60 days) |
| Hybrid (news + momentum) | $98,888 | -1.11% | +8.15% | +7.94% | -4.65% | 26 | 50.6% ± 3.8 (670) | Too early to tell (40/60 days) |
| News (word-list sentiment) | $102,211 | +2.21% | +11.47% | +11.26% | -5.49% | 36 | 51.4% ± 4.6 (444) | Too early to tell (40/60 days) |
| Momentum (prices only) | $97,372 | -2.63% | +6.63% | +6.42% | -4.65% | 24 | 48.9% ± 3.6 (738) | Too early to tell (40/60 days) |
| Equal weight, whole list | $90,952 | -9.05% | +0.21% | – | -10.94% | 26 | – |  |
| Buy & hold SPY | $90,738 | -9.26% | – | – | -11.03% | 1 | – |  |

**Hit rate** is the share of up/down calls that were right, ± its 95% margin of error, with the number of graded calls in brackets. The **baseline** is the hit rate of always guessing the more common direction, never below 50%. No verdict is given before 60 graded trading days: calls on the same day move together, so a few weeks of good calls can be one lucky market move.

**vs equal weight** is the fairer yardstick: the list is today's biggest companies, picked with hindsight, so simply holding all of them has beaten SPY by a wide margin in the past (see `research/RESULTS.md`). A strategy has to beat that to show skill.

## Prediction quality

| Strategy | Graded calls | Hit rate | Baseline | Avg. edge per call | Rank IC (days) |
|---|---:|---:|---:|---:|---:|
| FinBERT reads the news (free AI) | 631 | 52.9% | 52.6% | +12.8 bp | +0.071 (40) |
| Hybrid (news + momentum) | 670 | 50.6% | 52.8% | +8.4 bp | +0.042 (40) |
| News (word-list sentiment) | 444 | 51.4% | 52.7% | +7.8 bp | +0.058 (40) |
| Momentum (prices only) | 738 | 48.9% | 51.6% | -3.6 bp | +0.033 (40) |

*Baseline*: the hit rate of always calling whichever direction those stocks moved more often (in hindsight, so it is a tough bar). *Edge*: average next-day return in the called direction, in basis points. *Rank IC*: daily rank correlation between scores and next-day returns across all stocks, averaged; above about 0.03 sustained is useful.

## Holdings and next orders

- **FinBERT reads the news (free AI)**: AMZN (75.14 sh), COST (17.84 sh), DIS (157.02 sh), LLY (13.54 sh), UNH (53.42 sh); cash $0
  - next open: AMZN 20%, AVGO 20%, COST 20%, DIS 20%, LLY 20%
- **Hybrid (news + momentum)**: COST (18.52 sh), DIS (163.72 sh), LLY (13.26 sh), V (45.78 sh), WMT (157.18 sh); cash $0
  - next open: COST 20%, DIS 20%, LLY 20%, V 20%, WMT 20%
- **News (word-list sentiment)**: DIS (155.80 sh), LLY (14.55 sh), UNH (57.65 sh); cash $41,709
  - next open: COST 20%, DIS 20%, LLY 20%
- **Momentum (prices only)**: AAPL (52.40 sh), COST (18.95 sh), DIS (153.84 sh), LLY (13.07 sh), WMT (147.22 sh); cash $2,647
  - next open: COST 20%, DIS 20%, LLY 20%, V 20%, WMT 20%
- **Equal weight, whole list**: AAPL (14.50 sh), AMD (8.48 sh), AMZN (19.37 sh), AVGO (14.19 sh), BA (26.93 sh), COST (5.19 sh), DIS (46.06 sh), GOOGL (14.05 sh), INTC (54.41 sh), JPM (15.27 sh), LLY (4.24 sh), META (6.57 sh), MSFT (9.17 sh), NFLX (70.47 sh), NVDA (22.15 sh), TSLA (13.46 sh), UNH (13.07 sh), V (12.62 sh), WMT (43.96 sh), XOM (28.55 sh); cash $33
  - next open: AAPL 5%, AMD 5%, AMZN 5%, AVGO 5%, BA 5%, COST 5%, DIS 5%, GOOGL 5%, INTC 5%, JPM 5%, LLY 5%, META 5%, MSFT 5%, NFLX 5%, NVDA 5%, TSLA 5%, UNH 5%, V 5%, WMT 5%, XOM 5%
- **Buy & hold SPY**: SPY (128.98 sh); cash $0
  - next open: SPY 100%

## Strongest news signals

- **INTC** (Intel) news score -0.19
  - What Is The Biggest Threat To Intel Stock? _(Trefis; words +0.00)_
  - Intel (INTC) Receives a Rating Update from a Top Analyst _(The Globe and Mail; words +0.00)_
  - Intel (INTC) Stock Price Prediction: $52.18 tests lower Bollinger support after a 7.42% slide, while Citi trims its target to $90 _(blockchain.news; words -0.38)_
- **DIS** (Disney) news score +0.17
  - Disney Is Up 23% in a Year. Tigress Financial Sees Another 28% _(TIKR.com; words +0.00)_
  - Should You Buy Disney Stock With $1,000 in December? _(unknown; words +0.00)_
  - The Walt Disney Company Names Jennifer Prince Its First Head of Commercial Partnerships _(Quantisnow; words +0.00)_
- **COST** (Costco) news score +0.16
  - Stifel reiterates Costco stock Buy rating amid solid Q1 membership growth _(Investing.com UK; words +0.42)_
  - What's Going On With Costco Stock Friday? - Costco Wholesale (NASDAQ:COST) _(Benzinga; words +0.00)_
  - Investors hiding out in Walmart, Apple and Costco could be walking into a recession trap, Bank of America warns _(MarketWatch; words -0.46)_
- **BA** (Boeing) news score -0.15
  - Boeing (BA) Sets Up China Used Parts Partnership As Aftermarket Demand Builds _(unknown; words +0.29)_
  - Boeing Cuts Nearly 500 Jobs Amid Production Challenges _(Demokratis.co.id; words -0.24)_
  - Boeing investors have until Feb. 2, 2027, to se... _(Pluang; words +0.00)_
- **NVDA** (Nvidia) news score -0.12
  - What Happens to Nvidia Stock if Jensen Huang Leaves for Good? _(unknown; words +0.00)_
  - Nvidia Stock Has Erased Its Huang Bump. What Could Spark a Rebound. _(Barron's; words -0.10)_
  - Nvidia-Nscale Outlooks Blunt Asian Stock Markets _(unknown; words +0.00)_
- **AVGO** (Broadcom) news score +0.11
  - Are Broadcom’s $50 Billion Guarantees An AI Bubble Risk? _(Trefis; words -0.15)_
  - New Buy Rating for Broadcom (AVGO), the Technology Giant _(The Globe and Mail; words +0.20)_
  - Broadcom shares rise following robust quarterly earnings results _(www.equiti.com; words +0.34)_

See `docs/index.html` for the chart and full tables.
