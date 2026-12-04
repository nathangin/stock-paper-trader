# Paper trading report

_Through the close on **2026-12-03**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $97,541 | -2.46% | +2.20% | +1.78% | -8.23% | 48 | 52.0% ± 4.2 (552) | Too early to tell (35/60 days) |
| Hybrid (news + momentum) | $99,514 | -0.49% | +4.17% | +3.76% | -4.65% | 26 | 49.2% ± 4.0 (589) | Too early to tell (35/60 days) |
| News (word-list sentiment) | $105,894 | +5.89% | +10.55% | +10.14% | -5.49% | 31 | 50.9% ± 5.0 (385) | Too early to tell (35/60 days) |
| Momentum (prices only) | $98,310 | -1.69% | +2.97% | +2.55% | -4.65% | 24 | 47.5% ± 3.8 (650) | Too early to tell (35/60 days) |
| Equal weight, whole list | $95,758 | -4.24% | +0.42% | – | -10.94% | 26 | – |  |
| Buy & hold SPY | $95,340 | -4.66% | – | – | -11.03% | 1 | – |  |

**Hit rate** is the share of up/down calls that were right, ± its 95% margin of error, with the number of graded calls in brackets. The **baseline** is the hit rate of always guessing the more common direction, never below 50%. No verdict is given before 60 graded trading days: calls on the same day move together, so a few weeks of good calls can be one lucky market move.

**vs equal weight** is the fairer yardstick: the list is today's biggest companies, picked with hindsight, so simply holding all of them has beaten SPY by a wide margin in the past (see `research/RESULTS.md`). A strategy has to beat that to show skill.

## Prediction quality

| Strategy | Graded calls | Hit rate | Baseline | Avg. edge per call | Rank IC (days) |
|---|---:|---:|---:|---:|---:|
| FinBERT reads the news (free AI) | 552 | 52.0% | 51.4% | +5.7 bp | +0.046 (35) |
| Hybrid (news + momentum) | 589 | 49.2% | 51.4% | +1.2 bp | +0.016 (35) |
| News (word-list sentiment) | 385 | 50.9% | 50.6% | +2.5 bp | +0.029 (35) |
| Momentum (prices only) | 650 | 47.5% | 50.2% | -11.4 bp | +0.013 (35) |

*Baseline*: the hit rate of always calling whichever direction those stocks moved more often (in hindsight, so it is a tough bar). *Edge*: average next-day return in the called direction, in basis points. *Rank IC*: daily rank correlation between scores and next-day returns across all stocks, averaged; above about 0.03 sustained is useful.

## Holdings and next orders

- **FinBERT reads the news (free AI)**: BA (109.03 sh), COST (17.84 sh), DIS (157.02 sh), LLY (13.54 sh), WMT (152.59 sh); cash $605
  - next open: BA 20%, COST 20%, DIS 20%, LLY 20%, XOM 20%
- **Hybrid (news + momentum)**: COST (18.52 sh), DIS (163.72 sh), LLY (13.26 sh), V (45.78 sh), WMT (157.18 sh); cash $0
  - next open: COST 20%, DIS 20%, LLY 20%, V 20%, WMT 20%
- **News (word-list sentiment)**: AVGO (63.39 sh), DIS (172.58 sh), WMT (168.69 sh); cash $40,394
  - next open: AVGO 20%, DIS 20%, WMT 20%
- **Momentum (prices only)**: AAPL (52.40 sh), COST (18.95 sh), DIS (153.84 sh), LLY (13.07 sh), WMT (147.22 sh); cash $2,647
  - next open: AAPL 20%, COST 20%, DIS 20%, LLY 20%, WMT 20%
- **Equal weight, whole list**: AAPL (14.50 sh), AMD (8.48 sh), AMZN (19.37 sh), AVGO (14.19 sh), BA (26.93 sh), COST (5.19 sh), DIS (46.06 sh), GOOGL (14.05 sh), INTC (54.41 sh), JPM (15.27 sh), LLY (4.24 sh), META (6.57 sh), MSFT (9.17 sh), NFLX (70.47 sh), NVDA (22.15 sh), TSLA (13.46 sh), UNH (13.07 sh), V (12.62 sh), WMT (43.96 sh), XOM (28.55 sh); cash $0
  - next open: AAPL 5%, AMD 5%, AMZN 5%, AVGO 5%, BA 5%, COST 5%, DIS 5%, GOOGL 5%, INTC 5%, JPM 5%, LLY 5%, META 5%, MSFT 5%, NFLX 5%, NVDA 5%, TSLA 5%, UNH 5%, V 5%, WMT 5%, XOM 5%
- **Buy & hold SPY**: SPY (128.98 sh); cash $0
  - next open: SPY 100%

## Strongest news signals

- **COST** (Costco) news score +0.13
  - The Zacks Analyst Blog Highlights Costco, Walmart and BJ's Wholesale Club _(The Globe and Mail; words +0.00)_
  - Costco Wholesale Corp Stock Fut (SCOST=F) _(Yahoo! Finance Canada; words +0.00)_
  - As Nvidia and Other AI Stocks Bleed Red for 2026, Powerhouse Costco Stock Is Up More Than 25% _(Barchart.com; words +0.00)_
- **DIS** (Disney) news score +0.10
  - The Disney family’s Irish castle sold to American buyers for $6.8 million after a year on the market _(unknown; words +0.00)_
  - Disney Is Up 23% in a Year. Is It Really “an Earnings Compounder”? _(TIKR.com; words +0.00)_
  - Disney (DIS) Stock Looks Fully Priced On Its 48% Run _(unknown; words +0.00)_
- **XOM** (ExxonMobil) news score +0.09
  - ExxonMobil Sets 2027 Capex at $28B to $30B _(Wisevoter; words +0.00)_
  - ExxonMobil (NYSE:XOM) Stock Price Down 1% - What's Next? _(MarketBeat; words +0.00)_
  - ExxonMobil (XOM) Targets Data Center Power With Carbon Capture _(unknown; words +0.00)_
- **AMD** (AMD) news score +0.08
  - AMD Shares Close Above Short-Term Averages After 7.14% Gain _(www.tokenpost.com; words +0.34)_
  - AMD Stock Price Prediction: Shares hold above the 20-day average as Wall Street stays anchored to $646.82 _(Blockchain News; words +0.00)_
  - NVDA, CRWV, ORCL, AMD, AVGO Stocks Plunge After Report Says OpenAI Trails Internal Sales Target _(unknown; words -0.72)_
- **UNH** (UnitedHealth) news score +0.08
  - UNH, HUM: Raymond James Sees “Compelling Entry Point” in UnitedHealth and Humana After Recent Selloff _(TipRanks; words -0.54)_
  - Here’s How Much You Would Have Made Owning UnitedHealth Group Stock In The Last 20 Years _(Benzinga; words +0.00)_
  - UnitedHealth Group (NYSE:UNH) Focuses on Stronger Hospital Partnerships _(Kalkine Media; words +0.00)_
- **META** (Meta) news score +0.06
  - Meta Platforms stock price target held at $880 by Barclays on AI revenue outlook _(Investing.com; words +0.00)_
  - Wall Street Wrap: Goldman, Scotiabank See Bargains In MU And META Stocks While TMUS Faces A Starlink Reckoning _(unknown; words +0.00)_
  - Meta Shares Fall 4.4% Despite Scotiabank Upgrade _(Wisevoter; words -0.34)_

See `docs/index.html` for the chart and full tables.
