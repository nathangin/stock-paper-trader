# Paper trading report

_Through the close on **2026-12-08**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $98,039 | -1.96% | +4.61% | +4.74% | -8.23% | 54 | 53.0% ± 4.0 (600) | Too early to tell (38/60 days) |
| Hybrid (news + momentum) | $100,659 | +0.66% | +7.23% | +7.36% | -4.65% | 26 | 50.8% ± 3.9 (636) | Too early to tell (38/60 days) |
| News (word-list sentiment) | $103,819 | +3.82% | +10.39% | +10.52% | -5.49% | 35 | 52.2% ± 4.8 (416) | Too early to tell (38/60 days) |
| Momentum (prices only) | $99,462 | -0.54% | +6.03% | +6.16% | -4.65% | 24 | 49.0% ± 3.7 (702) | Too early to tell (38/60 days) |
| Equal weight, whole list | $93,300 | -6.70% | -0.13% | – | -10.94% | 26 | – |  |
| Buy & hold SPY | $93,429 | -6.57% | – | – | -11.03% | 1 | – |  |

**Hit rate** is the share of up/down calls that were right, ± its 95% margin of error, with the number of graded calls in brackets. The **baseline** is the hit rate of always guessing the more common direction, never below 50%. No verdict is given before 60 graded trading days: calls on the same day move together, so a few weeks of good calls can be one lucky market move.

**vs equal weight** is the fairer yardstick: the list is today's biggest companies, picked with hindsight, so simply holding all of them has beaten SPY by a wide margin in the past (see `research/RESULTS.md`). A strategy has to beat that to show skill.

## Prediction quality

| Strategy | Graded calls | Hit rate | Baseline | Avg. edge per call | Rank IC (days) |
|---|---:|---:|---:|---:|---:|
| FinBERT reads the news (free AI) | 600 | 53.0% | 51.7% | +11.8 bp | +0.070 (38) |
| Hybrid (news + momentum) | 636 | 50.8% | 51.7% | +6.1 bp | +0.039 (38) |
| News (word-list sentiment) | 416 | 52.2% | 51.4% | +9.5 bp | +0.060 (38) |
| Momentum (prices only) | 702 | 49.0% | 50.7% | -6.6 bp | +0.029 (38) |

*Baseline*: the hit rate of always calling whichever direction those stocks moved more often (in hindsight, so it is a tough bar). *Edge*: average next-day return in the called direction, in basis points. *Rank IC*: daily rank correlation between scores and next-day returns across all stocks, averaged; above about 0.03 sustained is useful.

## Holdings and next orders

- **FinBERT reads the news (free AI)**: COST (17.84 sh), DIS (157.02 sh), LLY (13.54 sh), META (28.29 sh), V (45.26 sh); cash $0
  - next open: COST 20%, DIS 20%, LLY 20%, META 20%, V 20%
- **Hybrid (news + momentum)**: COST (18.52 sh), DIS (163.72 sh), LLY (13.26 sh), V (45.78 sh), WMT (157.18 sh); cash $0
  - next open: COST 20%, DIS 20%, LLY 20%, V 20%, WMT 20%
- **News (word-list sentiment)**: DIS (155.80 sh), LLY (14.55 sh); cash $62,374
  - next open: DIS 20%, LLY 20%
- **Momentum (prices only)**: AAPL (52.40 sh), COST (18.95 sh), DIS (153.84 sh), LLY (13.07 sh), WMT (147.22 sh); cash $2,647
  - next open: AAPL 20%, COST 20%, DIS 20%, LLY 20%, WMT 20%
- **Equal weight, whole list**: AAPL (14.50 sh), AMD (8.48 sh), AMZN (19.37 sh), AVGO (14.19 sh), BA (26.93 sh), COST (5.19 sh), DIS (46.06 sh), GOOGL (14.05 sh), INTC (54.41 sh), JPM (15.27 sh), LLY (4.24 sh), META (6.57 sh), MSFT (9.17 sh), NFLX (70.47 sh), NVDA (22.15 sh), TSLA (13.46 sh), UNH (13.07 sh), V (12.62 sh), WMT (43.96 sh), XOM (28.55 sh); cash $33
  - next open: AAPL 5%, AMD 5%, AMZN 5%, AVGO 5%, BA 5%, COST 5%, DIS 5%, GOOGL 5%, INTC 5%, JPM 5%, LLY 5%, META 5%, MSFT 5%, NFLX 5%, NVDA 5%, TSLA 5%, UNH 5%, V 5%, WMT 5%, XOM 5%
- **Buy & hold SPY**: SPY (128.98 sh); cash $0
  - next open: SPY 100%

## Strongest news signals

- **LLY** (Eli Lilly) news score +0.27
  - Eli Lilly Lifts Payout 15% and Clears $30 Billion for Buybacks as Wall Street Races to Raise Targets _(ad-hoc-news.de; words +0.00)_
  - Eli Lilly Doubles Buyback Authorization to $30 Billion, But the Cash Won't Flow Until the Old Progra _(ad-hoc-news.de; words +0.20)_
  - Eli Lilly's 77-pound breakthrough raises big question _(unknown; words +0.54)_
- **TSLA** (Tesla) news score -0.16
  - Tesla Has to Sell Its Roadmap Without SpaceX _(The Daily Upside; words +0.00)_
  - The SpaceX and Tesla Merger Is Dead. Here's Why SpaceX Is Better Off by Itself in 2027. _(unknown; words +0.00)_
  - Tesla CFO Vaibhav Taneja sells $1.06 million in common stock _(Investing.com; words +0.00)_
- **NVDA** (Nvidia) news score -0.13
  - Nvidia 10-Q filing risks: delay, disclosure, and governance concerns _(unknown; words -0.57)_
  - INTC Stock Slides Overnight: Intel Sees Nvidia Taking AI Server CPU Share — But Bets AI Agents Could Double Its Opportunity _(unknown; words -0.20)_
  - Cathie Wood Dumps $4.8M of Nvidia Stock, Loads Up on Tesla and Rocket Lab _(BigGo Finance; words -0.38)_
- **DIS** (Disney) news score +0.13
  - Form 4 Walt Disney: Brent Woodford (EVP, Control, Fin Plan & Tax) For: 7 December _(Investing.com Canada; words +0.00)_
  - Disney EVP Brent Woodford sells $317,520 in common stock _(Investing.com; words +0.00)_
  - Disney (DIS) Stock May Look Fully Valued As Streaming App Merger Lands _(Simply Wall St; words +0.00)_
- **META** (Meta) news score +0.13
  - Meta Stock Rises 1.5% to $660.62, Then Unveils Cheaper Muse Ember 1.1 AI Model _(JournalArta; words +0.34)_
  - Meta Platforms, Inc. Reports Leadership Designation Update for Chief Technology Officer _(Nasdaq; words +0.00)_
  - Meta Platforms (NASDAQ:META) Shares Up 1.5% - Here's What Happened _(MarketBeat; words +0.00)_
- **INTC** (Intel) news score -0.11
  - INTC Stock Slides Overnight: Intel Sees Nvidia Taking AI Server CPU Share — But Bets AI Agents Could Double Its Opportunity _(unknown; words -0.20)_
  - Intel Stock (INTC) Falls 0.5% for 3rd Straight Session (Dec 8) _(Gotrade; words -0.34)_
  - Intel Balances Courtroom Wins Against Fresh Securities Litigation as Foundry Draws Customer Interest _(ad-hoc-news.de; words +0.38)_

See `docs/index.html` for the chart and full tables.
