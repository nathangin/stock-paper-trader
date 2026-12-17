# Paper trading report

_Through the close on **2026-12-16**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $95,172 | -4.83% | +5.38% | +5.32% | -8.23% | 62 | 52.6% ± 3.8 (661) | Too early to tell (42/60 days) |
| Hybrid (news + momentum) | $95,319 | -4.68% | +5.53% | +5.46% | -5.31% | 27 | 50.6% ± 3.7 (703) | Too early to tell (42/60 days) |
| News (word-list sentiment) | $99,721 | -0.28% | +9.93% | +9.87% | -6.76% | 38 | 50.5% ± 4.6 (461) | Too early to tell (42/60 days) |
| Momentum (prices only) | $94,008 | -5.99% | +4.22% | +4.15% | -5.99% | 26 | 49.0% ± 3.5 (776) | Too early to tell (42/60 days) |
| Equal weight, whole list | $89,856 | -10.14% | +0.07% | – | -10.95% | 26 | – |  |
| Buy & hold SPY | $89,790 | -10.21% | – | – | -11.19% | 1 | – |  |

**Hit rate** is the share of up/down calls that were right, ± its 95% margin of error, with the number of graded calls in brackets. The **baseline** is the hit rate of always guessing the more common direction, never below 50%. No verdict is given before 60 graded trading days: calls on the same day move together, so a few weeks of good calls can be one lucky market move.

**vs equal weight** is the fairer yardstick: the list is today's biggest companies, picked with hindsight, so simply holding all of them has beaten SPY by a wide margin in the past (see `research/RESULTS.md`). A strategy has to beat that to show skill.

## Prediction quality

| Strategy | Graded calls | Hit rate | Baseline | Avg. edge per call | Rank IC (days) |
|---|---:|---:|---:|---:|---:|
| FinBERT reads the news (free AI) | 661 | 52.6% | 53.3% | +12.0 bp | +0.067 (42) |
| Hybrid (news + momentum) | 703 | 50.6% | 53.8% | +9.6 bp | +0.043 (42) |
| News (word-list sentiment) | 461 | 50.5% | 52.7% | +5.4 bp | +0.053 (42) |
| Momentum (prices only) | 776 | 49.0% | 52.4% | -3.0 bp | +0.035 (42) |

*Baseline*: the hit rate of always calling whichever direction those stocks moved more often (in hindsight, so it is a tough bar). *Edge*: average next-day return in the called direction, in basis points. *Rank IC*: daily rank correlation between scores and next-day returns across all stocks, averaged; above about 0.03 sustained is useful.

## Holdings and next orders

- **FinBERT reads the news (free AI)**: AMZN (75.14 sh), AVGO (55.88 sh), DIS (157.02 sh), LLY (13.54 sh), V (43.47 sh); cash $157
  - next open: AMZN 20%, AVGO 20%, LLY 20%, TSLA 20%, V 20%
- **Hybrid (news + momentum)**: COST (18.52 sh), DIS (148.75 sh), LLY (13.26 sh), V (45.78 sh), WMT (157.18 sh); cash $2,170
  - next open: DIS 20%, LLY 20%, V 20%
- **News (word-list sentiment)**: COST (19.11 sh), DIS (155.80 sh), LLY (14.55 sh); cash $41,328
  - next open: COST 20%, DIS 20%, LLY 20%
- **Momentum (prices only)**: COST (18.95 sh), DIS (153.84 sh), LLY (13.07 sh), V (45.79 sh), WMT (147.22 sh); cash $1,213
  - next open: DIS 20%, LLY 20%, V 20%
- **Equal weight, whole list**: AAPL (14.50 sh), AMD (8.48 sh), AMZN (19.37 sh), AVGO (14.19 sh), BA (26.93 sh), COST (5.19 sh), DIS (46.06 sh), GOOGL (14.05 sh), INTC (54.41 sh), JPM (15.27 sh), LLY (4.24 sh), META (6.57 sh), MSFT (9.17 sh), NFLX (70.47 sh), NVDA (22.15 sh), TSLA (13.46 sh), UNH (13.07 sh), V (12.62 sh), WMT (43.96 sh), XOM (28.55 sh); cash $94
  - next open: AAPL 5%, AMD 5%, AMZN 5%, AVGO 5%, BA 5%, COST 5%, DIS 5%, GOOGL 5%, INTC 5%, JPM 5%, LLY 5%, META 5%, MSFT 5%, NFLX 5%, NVDA 5%, TSLA 5%, UNH 5%, V 5%, WMT 5%, XOM 5%
- **Buy & hold SPY**: SPY (128.98 sh); cash $0
  - next open: SPY 100%

## Strongest news signals

- **BA** (Boeing) news score -0.22
  - Prediction: Here's What a $2,500 Investment in Archer Aviation Will Be Worth in 5 Years Now That It Owns 3 Boeing Businesses _(unknown; words +0.00)_
  - Is It Worth Investing in Boeing (BA) Based on Wall Street's Bullish Views? _(unknown; words +0.54)_
  - How to Play Boeing Stock as 777X Engine Woes Drag On _(unknown; words +0.00)_
- **LLY** (Eli Lilly) news score +0.16
  - Wrapped Eli Lilly Tokenized Stock (xStock): Funding, Investors, Team and Key Events _(CryptoRank; words +0.00)_
  - Eli Lilly (LLY) Stock Declines While Market Improves: Some Information for Investors _(unknown; words -0.34)_
  - Foghorn says Eli Lilly terminated collaboration agreement _(TipRanks; words +0.00)_
- **WMT** (Walmart) news score -0.14
  - Walmart makes tough store decision about holiday hours _(unknown; words +0.00)_
  - Bond-Rotation Warning Puts Walmart (NYSE: WMT), Costco (NASDAQ: COST), And Starbucks (NASDAQ: SBUX) Valuations Under Pressure _(Foreign Policy Journal; words -0.46)_
  - Walmart, Target and more offer deals on Christmas dinner essentials _(Good Morning America; words +0.00)_
- **TSLA** (Tesla) news score +0.10
  - ‘No Demand… No Awareness’: Gary Black Has a Blunt Warning for Tesla Bulls Betting on Robotaxi _(Benzinga; words -0.46)_
  - Tesla Shareholders Allege Musk Diverted $500 Million of Nvidia Chips to X and xAI. Now SpaceX Has an AI Unit That Brought In $7.56 Billion in the Third Quarter _(unknown; words +0.00)_
  - Tesla Stock (TSLA) Falls 0.7% to $363.56 (Dec 16) _(Gotrade; words -0.34)_
- **AAPL** (Apple) news score +0.10
  - Apple Pulls Back on Vision Pro as Stores and Engineers Shift Focus _(Briefs Finance; words -0.29)_
  - MU Stock Soars on New Apple Deal, but Options Price 8% Micron Earnings Swing _(Mitrade; words +0.36)_
  - Apple Just Picked Micron to Make Memory Chips in Virginia. Here's What the Deal Is Actually Worth to Micron Stock. _(unknown; words +0.00)_
- **XOM** (ExxonMobil) news score -0.10
  - Exxon, partners approve $13.8B Papua LNG project (XOM:NYSE) _(Seeking Alpha; words +0.00)_
  - ExxonMobil stock: Iraq deal targets 970,000 barrels per day _(AD HOC NEWS; words +0.00)_
  - Musk: EVs Win on Efficiency “Even if the Whole Grid Is Powered by Hydrocarbons.” Bad News for Exxon and Chevron _(TIKR.com; words +0.29)_

See `docs/index.html` for the chart and full tables.
