# Paper trading report

_Through the close on **2026-12-09**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $97,585 | -2.42% | +4.11% | +4.48% | -8.23% | 54 | 52.8% ± 3.9 (616) | Too early to tell (39/60 days) |
| Hybrid (news + momentum) | $100,462 | +0.46% | +6.98% | +7.36% | -4.65% | 26 | 50.5% ± 3.8 (654) | Too early to tell (39/60 days) |
| News (word-list sentiment) | $103,596 | +3.60% | +10.12% | +10.49% | -5.49% | 35 | 51.4% ± 4.7 (430) | Too early to tell (39/60 days) |
| Momentum (prices only) | $99,069 | -0.93% | +5.59% | +5.96% | -4.65% | 24 | 48.7% ± 3.7 (719) | Too early to tell (39/60 days) |
| Equal weight, whole list | $93,107 | -6.89% | -0.37% | – | -10.94% | 26 | – |  |
| Buy & hold SPY | $93,479 | -6.52% | – | – | -11.03% | 1 | – |  |

**Hit rate** is the share of up/down calls that were right, ± its 95% margin of error, with the number of graded calls in brackets. The **baseline** is the hit rate of always guessing the more common direction, never below 50%. No verdict is given before 60 graded trading days: calls on the same day move together, so a few weeks of good calls can be one lucky market move.

**vs equal weight** is the fairer yardstick: the list is today's biggest companies, picked with hindsight, so simply holding all of them has beaten SPY by a wide margin in the past (see `research/RESULTS.md`). A strategy has to beat that to show skill.

## Prediction quality

| Strategy | Graded calls | Hit rate | Baseline | Avg. edge per call | Rank IC (days) |
|---|---:|---:|---:|---:|---:|
| FinBERT reads the news (free AI) | 616 | 52.8% | 51.8% | +11.3 bp | +0.066 (39) |
| Hybrid (news + momentum) | 654 | 50.5% | 51.8% | +5.0 bp | +0.033 (39) |
| News (word-list sentiment) | 430 | 51.4% | 51.6% | +7.6 bp | +0.051 (39) |
| Momentum (prices only) | 719 | 48.7% | 50.6% | -7.7 bp | +0.023 (39) |

*Baseline*: the hit rate of always calling whichever direction those stocks moved more often (in hindsight, so it is a tough bar). *Edge*: average next-day return in the called direction, in basis points. *Rank IC*: daily rank correlation between scores and next-day returns across all stocks, averaged; above about 0.03 sustained is useful.

## Holdings and next orders

- **FinBERT reads the news (free AI)**: COST (17.84 sh), DIS (157.02 sh), LLY (13.54 sh), META (28.29 sh), V (45.26 sh); cash $0
  - next open: AMZN 20%, COST 20%, DIS 20%, LLY 20%, UNH 20%
- **Hybrid (news + momentum)**: COST (18.52 sh), DIS (163.72 sh), LLY (13.26 sh), V (45.78 sh), WMT (157.18 sh); cash $0
  - next open: COST 20%, DIS 20%, LLY 20%, V 20%, WMT 20%
- **News (word-list sentiment)**: DIS (155.80 sh), LLY (14.55 sh); cash $62,374
  - next open: DIS 20%, LLY 20%, UNH 20%
- **Momentum (prices only)**: AAPL (52.40 sh), COST (18.95 sh), DIS (153.84 sh), LLY (13.07 sh), WMT (147.22 sh); cash $2,647
  - next open: AAPL 20%, COST 20%, DIS 20%, LLY 20%, WMT 20%
- **Equal weight, whole list**: AAPL (14.50 sh), AMD (8.48 sh), AMZN (19.37 sh), AVGO (14.19 sh), BA (26.93 sh), COST (5.19 sh), DIS (46.06 sh), GOOGL (14.05 sh), INTC (54.41 sh), JPM (15.27 sh), LLY (4.24 sh), META (6.57 sh), MSFT (9.17 sh), NFLX (70.47 sh), NVDA (22.15 sh), TSLA (13.46 sh), UNH (13.07 sh), V (12.62 sh), WMT (43.96 sh), XOM (28.55 sh); cash $33
  - next open: AAPL 5%, AMD 5%, AMZN 5%, AVGO 5%, BA 5%, COST 5%, DIS 5%, GOOGL 5%, INTC 5%, JPM 5%, LLY 5%, META 5%, MSFT 5%, NFLX 5%, NVDA 5%, TSLA 5%, UNH 5%, V 5%, WMT 5%, XOM 5%
- **Buy & hold SPY**: SPY (128.98 sh); cash $0
  - next open: SPY 100%

## Strongest news signals

- **LLY** (Eli Lilly) news score +0.21
  - Lilly Pulitzer is still shrinking when Oxford reports in March /... _(Quantisnow; words +0.00)_
  - Eli Lilly Is Up 43% in a Year. JPMorgan Sees Another 23% _(TIKR.com; words +0.00)_
  - Eli Lilly & Co. stock underperforms Wednesday when compared to competitors _(MarketWatch; words +0.00)_
- **NVDA** (Nvidia) news score -0.18
  - Nvidia files delayed 10-Q revealing 'multiple securities lawsuits' related to Megaspeed, Jensen Huang's salary falls to $1 _(Yahoo Finance; words -0.64)_
  - Buy the Nvidia Dip: Jensen Huang Congressional Hearing Noise and Delayed Filing Doesn't Change the AI Bull Case _(unknown; words -0.57)_
  - European shares slip as hawkish Fed and Nvidia risk sour mood _(unknown; words -0.42)_
- **UNH** (UnitedHealth) news score +0.18
  - UnitedHealth Group stock at EUR 330.40, up 0.61% _(ad-hoc-news.de; words +0.00)_
  - Three desks a prior approval crosses, and UnitedHealth just cleared two of them _(Quantisnow; words +0.46)_
  - UNH: Recovery Looks Real, Medicare Policy Risk Still Caps The Upside _(Simply Wall St; words +0.10)_
- **BA** (Boeing) news score -0.16
  - Boeing: A Slow Recovery, But Good Upside As Production And Margins Normalize (NYSE:BA) _(Seeking Alpha; words +0.36)_
  - Boeing (BA) Stock Slips as Options Traders Turn Cautious on Downside Protection _(GuruFocus; words -0.50)_
  - Boeing to lay off more than 300 employees in Washington _(Yahoo Finance; words +0.00)_
- **DIS** (Disney) news score +0.15
  - Did Board Shakeup Just Shift Disney's (DIS) Investment Narrative? _(Simply Wall St; words +0.00)_
  - GTA VI’s Economics “Dwarf the Biggest Franchises That Hollywood Could Ever Produce.” So Where Does That Leave Disney? _(TIKR.com; words +0.00)_
  - New Balance 711 Kinderen Grijs - Disney Wish Ship Magical New Addition to Disney Cruise Line Voyager Info _(tmnotizie.com; words +0.00)_
- **TSLA** (Tesla) news score -0.14
  - Are Tesla, Rivian, and Lucid Chasing an Opportunity Detroit Was Smart to Abandon? _(unknown; words +0.00)_
  - Morgan Stanley Says SpaceX May Need $1T Lead For Tesla Merger Talks — Gary Black Sees ‘No Chance’ Musk Gives Up Shares _(unknown; words +0.00)_
  - Deutsche Bank sees a SpaceX stock win in the dead Tesla deal _(unknown; words +0.29)_

See `docs/index.html` for the chart and full tables.
