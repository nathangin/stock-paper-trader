# Paper trading report

_Through the close on **2026-12-28**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $101,354 | +1.35% | +6.09% | +5.05% | -8.23% | 66 | 53.1% ± 3.6 (759) | Too early to tell (48/60 days) |
| Hybrid (news + momentum) | $99,325 | -0.68% | +4.06% | +3.02% | -5.45% | 32 | 49.9% ± 3.5 (794) | Too early to tell (48/60 days) |
| News (word-list sentiment) | $101,774 | +1.77% | +6.51% | +5.47% | -6.76% | 44 | 51.9% ± 4.3 (522) | Too early to tell (48/60 days) |
| Momentum (prices only) | $97,181 | -2.82% | +1.92% | +0.87% | -6.12% | 30 | 47.7% ± 3.3 (880) | Too early to tell (48/60 days) |
| Equal weight, whole list | $96,307 | -3.69% | +1.04% | – | -10.95% | 26 | – |  |
| Buy & hold SPY | $95,263 | -4.74% | – | – | -11.19% | 1 | – |  |

**Hit rate** is the share of up/down calls that were right, ± its 95% margin of error, with the number of graded calls in brackets. The **baseline** is the hit rate of always guessing the more common direction, never below 50%. No verdict is given before 60 graded trading days: calls on the same day move together, so a few weeks of good calls can be one lucky market move.

**vs equal weight** is the fairer yardstick: the list is today's biggest companies, picked with hindsight, so simply holding all of them has beaten SPY by a wide margin in the past (see `research/RESULTS.md`). A strategy has to beat that to show skill.

## Prediction quality

| Strategy | Graded calls | Hit rate | Baseline | Avg. edge per call | Rank IC (days) |
|---|---:|---:|---:|---:|---:|
| FinBERT reads the news (free AI) | 759 | 53.1% | 50.1% | +19.0 bp | +0.073 (48) |
| Hybrid (news + momentum) | 794 | 49.9% | 50.8% | +4.6 bp | +0.025 (48) |
| News (word-list sentiment) | 522 | 51.9% | 50.2% | +13.2 bp | +0.044 (48) |
| Momentum (prices only) | 880 | 47.7% | 50.6% | -10.5 bp | +0.016 (48) |

*Baseline*: the hit rate of always calling whichever direction those stocks moved more often (in hindsight, so it is a tough bar). *Edge*: average next-day return in the called direction, in basis points. *Rank IC*: daily rank correlation between scores and next-day returns across all stocks, averaged; above about 0.03 sustained is useful.

## Holdings and next orders

- **FinBERT reads the news (free AI)**: AMZN (75.14 sh), AVGO (50.61 sh), LLY (15.17 sh), TSLA (51.32 sh), V (43.47 sh); cash $644
  - next open: AVGO 20%, LLY 20%, UNH 20%, V 20%, XOM 20%
- **Hybrid (news + momentum)**: AVGO (49.45 sh), DIS (148.75 sh), LLY (14.25 sh), META (26.84 sh), V (45.78 sh); cash $0
  - next open: AVGO 20%, DIS 20%, LLY 20%, META 20%, V 20%
- **News (word-list sentiment)**: DIS (155.80 sh), V (45.61 sh), XOM (127.17 sh); cash $39,779
  - next open: V 20%, XOM 20%
- **Momentum (prices only)**: AVGO (47.87 sh), DIS (153.84 sh), LLY (13.07 sh), META (26.00 sh), V (45.79 sh); cash $0
  - next open: AVGO 20%, DIS 20%, LLY 20%, META 20%, V 20%
- **Equal weight, whole list**: AAPL (14.50 sh), AMD (8.48 sh), AMZN (19.37 sh), AVGO (14.19 sh), BA (26.93 sh), COST (5.19 sh), DIS (46.06 sh), GOOGL (14.05 sh), INTC (54.41 sh), JPM (15.27 sh), LLY (4.24 sh), META (6.57 sh), MSFT (9.17 sh), NFLX (70.47 sh), NVDA (22.15 sh), TSLA (13.46 sh), UNH (13.07 sh), V (12.62 sh), WMT (43.96 sh), XOM (28.55 sh); cash $104
  - next open: AAPL 5%, AMD 5%, AMZN 5%, AVGO 5%, BA 5%, COST 5%, DIS 5%, GOOGL 5%, INTC 5%, JPM 5%, LLY 5%, META 5%, MSFT 5%, NFLX 5%, NVDA 5%, TSLA 5%, UNH 5%, V 5%, WMT 5%, XOM 5%
- **Buy & hold SPY**: SPY (128.98 sh); cash $0
  - next open: SPY 100%

## Strongest news signals

- **NFLX** (Netflix) news score -0.10
  - Netflix: It Makes Sense To Stay Bearish _(Seeking Alpha; words -0.54)_
  - Netflix (NASDAQ:NFLX) Stock Falls 1.5% - What's Next? _(MarketBeat; words -0.34)_
  - Michael Burry Warns Netflix Could Be Headed for a ‘Big Dumb Deal’ _(Benzinga; words -0.46)_
- **INTC** (Intel) news score -0.09
  - Intel (NASDAQ:INTC) Shares Up 2.4% - Time to Buy? _(MarketBeat; words +0.00)_
  - Intel's Data Center Sales Jumped 78%, but Its Forecast Points Lower _(unknown; words +0.24)_
  - Intel Stock (NASDAQ:INTC) Gains amid New Chip Export Law _(TipRanks; words +0.34)_
- **AVGO** (Broadcom) news score +0.09
  - US markets today: How Nvidia, Broadcom, AMD and other AI stocks performed amid fall in Wall Street futures? Explained _(Livemint; words -0.34)_
  - UBS and Erste Group Reinforce Broadcom’s Growth Outlook as AVGO Reclaims $400 _(FXLeaders; words +0.24)_
  - Broadcom (NASDAQ:AVGO) Stock Jumps 1.4% - Here's Why _(MarketBeat; words +0.46)_
- **BA** (Boeing) news score -0.09
  - Widebody Orders Might Change The Case For Investing In Boeing (BA) _(Simply Wall St; words +0.00)_
  - Archer Aviation (ACHR) Stock: Boeing Deal, Defense Expansion and Cash Burn Shape 2027 Outlook _(unknown; words +0.24)_
  - Deadline Alert: The Boeing Company Investors Have Until _(GlobeNewswire; words +0.00)_
- **XOM** (ExxonMobil) news score +0.07
  - ExxonMobil Holdings (XOM) Up 0.8%, GF Value Says Overvalued _(GuruFocus; words +0.00)_
  - Exxon Mobil Corporation (LSE: 0R1M) Stock Price, News & Analysis _(kalkine.ca; words +0.00)_
  - ExxonMobil Holdings Corporation Rises Amid Global Energy Market Interest _(재경일보; words +0.34)_
- **V** (Visa) news score +0.05
  - Visa (V) Down 0.1% but Still Overvalued _(GuruFocus; words +0.00)_
  - Why Visa Stock Is Pacing Its Best Year Since 2019 _(Barron's; words +0.00)_
  - Top Analyst Reports for Apple, Visa & Cisco _(Zacks Investment Research; words +0.00)_

See `docs/index.html` for the chart and full tables.
