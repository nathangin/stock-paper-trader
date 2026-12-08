# Paper trading report

_Through the close on **2026-12-07**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $98,087 | -1.91% | +5.07% | +5.00% | -8.23% | 53 | 52.5% ± 4.1 (583) | Too early to tell (37/60 days) |
| Hybrid (news + momentum) | $100,627 | +0.63% | +7.61% | +7.54% | -4.65% | 26 | 50.4% ± 3.9 (619) | Too early to tell (37/60 days) |
| News (word-list sentiment) | $103,973 | +3.97% | +10.96% | +10.89% | -5.49% | 32 | 51.4% ± 4.9 (401) | Too early to tell (37/60 days) |
| Momentum (prices only) | $99,378 | -0.62% | +6.36% | +6.29% | -4.65% | 24 | 48.7% ± 3.7 (684) | Too early to tell (37/60 days) |
| Equal weight, whole list | $93,088 | -6.91% | +0.07% | – | -10.94% | 26 | – |  |
| Buy & hold SPY | $93,013 | -6.99% | – | – | -11.03% | 1 | – |  |

**Hit rate** is the share of up/down calls that were right, ± its 95% margin of error, with the number of graded calls in brackets. The **baseline** is the hit rate of always guessing the more common direction, never below 50%. No verdict is given before 60 graded trading days: calls on the same day move together, so a few weeks of good calls can be one lucky market move.

**vs equal weight** is the fairer yardstick: the list is today's biggest companies, picked with hindsight, so simply holding all of them has beaten SPY by a wide margin in the past (see `research/RESULTS.md`). A strategy has to beat that to show skill.

## Prediction quality

| Strategy | Graded calls | Hit rate | Baseline | Avg. edge per call | Rank IC (days) |
|---|---:|---:|---:|---:|---:|
| FinBERT reads the news (free AI) | 583 | 52.5% | 51.8% | +11.0 bp | +0.066 (37) |
| Hybrid (news + momentum) | 619 | 50.4% | 51.9% | +5.8 bp | +0.035 (37) |
| News (word-list sentiment) | 401 | 51.4% | 51.6% | +8.5 bp | +0.053 (37) |
| Momentum (prices only) | 684 | 48.7% | 50.7% | -7.1 bp | +0.028 (37) |

*Baseline*: the hit rate of always calling whichever direction those stocks moved more often (in hindsight, so it is a tough bar). *Edge*: average next-day return in the called direction, in basis points. *Rank IC*: daily rank correlation between scores and next-day returns across all stocks, averaged; above about 0.03 sustained is useful.

## Holdings and next orders

- **FinBERT reads the news (free AI)**: COST (17.84 sh), DIS (157.02 sh), LLY (13.54 sh), V (45.26 sh); cash $18,683
  - next open: COST 20%, DIS 20%, LLY 20%, META 20%, V 20%
- **Hybrid (news + momentum)**: COST (18.52 sh), DIS (163.72 sh), LLY (13.26 sh), V (45.78 sh), WMT (157.18 sh); cash $0
  - next open: COST 20%, DIS 20%, LLY 20%, V 20%, WMT 20%
- **News (word-list sentiment)**: DIS (172.58 sh), WMT (168.69 sh); cash $59,822
  - next open: DIS 20%, LLY 20%
- **Momentum (prices only)**: AAPL (52.40 sh), COST (18.95 sh), DIS (153.84 sh), LLY (13.07 sh), WMT (147.22 sh); cash $2,647
  - next open: AAPL 20%, COST 20%, DIS 20%, LLY 20%, WMT 20%
- **Equal weight, whole list**: AAPL (14.50 sh), AMD (8.48 sh), AMZN (19.37 sh), AVGO (14.19 sh), BA (26.93 sh), COST (5.19 sh), DIS (46.06 sh), GOOGL (14.05 sh), INTC (54.41 sh), JPM (15.27 sh), LLY (4.24 sh), META (6.57 sh), MSFT (9.17 sh), NFLX (70.47 sh), NVDA (22.15 sh), TSLA (13.46 sh), UNH (13.07 sh), V (12.62 sh), WMT (43.96 sh), XOM (28.55 sh); cash $33
  - next open: AAPL 5%, AMD 5%, AMZN 5%, AVGO 5%, BA 5%, COST 5%, DIS 5%, GOOGL 5%, INTC 5%, JPM 5%, LLY 5%, META 5%, MSFT 5%, NFLX 5%, NVDA 5%, TSLA 5%, UNH 5%, V 5%, WMT 5%, XOM 5%
- **Buy & hold SPY**: SPY (128.98 sh); cash $0
  - next open: SPY 100%

## Strongest news signals

- **LLY** (Eli Lilly) news score +0.25
  - Eli Lilly Stock Barely Moves on $30 Billion Buyback After 33% Rally _(BeInCrypto; words +0.72)_
  - Eli Lilly Authorizes $30 Billion Buyback, Raises Quarterly Dividend 15% _(The Globe and Mail; words +0.38)_
  - Eli Lilly shares hold near $1,426 after retatrutide delivers 25.7% weight loss _(JournalArta; words -0.29)_
- **INTC** (Intel) news score -0.19
  - Intel shares have fallen 62% from their June pe... _(Pluang; words +0.00)_
  - Intel Stock Is Up 48% This Year. Is It Too Late to Buy? _(unknown; words +0.00)_
  - Intel Stock (NASDAQ:INTC) Slides as it Beats Nvidia to the Naming Punch _(TipRanks; words +0.10)_
- **NVDA** (Nvidia) news score -0.18
  - Where Will Nvidia Stock Be in 5 Years? _(The Globe and Mail; words +0.00)_
  - Jensen Huang Moves $26 Billion of Nvidia Stock Into Six LLCs; New York Times Estimates $8 Billion in Estate Tax Savings _(BigGo Finance; words +0.00)_
  - Nvidia Faces Wednesday Filing Deadline as Some Directors Push for More Time: Report _(unknown; words +0.00)_
- **MSFT** (Microsoft) news score -0.15
  - IT sure Joins PSG-backed Be-Cloud and QualityHosting Group, Strengthening Microsoft Cloud and AI Capabilities Across Europe _(unknown; words +0.00)_
  - Microsoft Faces Twin Reckoning: Shareholder Human-Rights Votes and an Exploited Outlook Flaw _(ad-hoc-news.de; words +0.00)_
  - MSFT stock at risk of a deeper slide below 450 after a 1.9% rebound _(JournalArta; words -0.15)_
- **META** (Meta) news score +0.14
  - META Dec 2026 502.500 put (META261209P00502500) Stock Price, News, Quote & History _(Yahoo! Finance Canada; words +0.00)_
  - ‘Big Short’ Investor Steve Eisman Won’t Sell ‘Very Expensive’ Apple Stock — Weighs Musk’s ‘Telepocalypse’ And Meta’s Soaring Costs _(unknown; words +0.64)_
  - Meta Stock Rises 4.0% on EU Launch of Muse Agent (Dec 7) _(Gotrade; words +0.50)_
- **BA** (Boeing) news score -0.12
  - Boeing Company (BA) stock drops 2.66% to $164.99 as 737 doubts weigh _(JournalArta; words -0.34)_
  - Boeing Investor Alleges Production Snags Sank Stock Value _(Law360; words -0.54)_
  - South Korea’s Jeju Air to add eight Boeing jets _(unknown; words +0.00)_

See `docs/index.html` for the chart and full tables.
