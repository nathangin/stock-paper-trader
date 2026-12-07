# Paper trading report

_Through the close on **2026-12-04**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $98,026 | -1.97% | +4.12% | +4.07% | -8.23% | 50 | 52.3% ± 4.1 (566) | Too early to tell (36/60 days) |
| Hybrid (news + momentum) | $100,290 | +0.29% | +6.38% | +6.33% | -4.65% | 26 | 50.1% ± 4.0 (603) | Too early to tell (36/60 days) |
| News (word-list sentiment) | $104,324 | +4.32% | +10.42% | +10.37% | -5.49% | 31 | 50.9% ± 4.9 (393) | Too early to tell (36/60 days) |
| Momentum (prices only) | $98,995 | -1.01% | +5.09% | +5.04% | -4.65% | 24 | 48.4% ± 3.8 (667) | Too early to tell (36/60 days) |
| Equal weight, whole list | $93,958 | -6.04% | +0.05% | – | -10.94% | 26 | – |  |
| Buy & hold SPY | $93,909 | -6.09% | – | – | -11.03% | 1 | – |  |

**Hit rate** is the share of up/down calls that were right, ± its 95% margin of error, with the number of graded calls in brackets. The **baseline** is the hit rate of always guessing the more common direction, never below 50%. No verdict is given before 60 graded trading days: calls on the same day move together, so a few weeks of good calls can be one lucky market move.

**vs equal weight** is the fairer yardstick: the list is today's biggest companies, picked with hindsight, so simply holding all of them has beaten SPY by a wide margin in the past (see `research/RESULTS.md`). A strategy has to beat that to show skill.

## Prediction quality

| Strategy | Graded calls | Hit rate | Baseline | Avg. edge per call | Rank IC (days) |
|---|---:|---:|---:|---:|---:|
| FinBERT reads the news (free AI) | 566 | 52.3% | 51.6% | +7.3 bp | +0.059 (36) |
| Hybrid (news + momentum) | 603 | 50.1% | 51.7% | +5.4 bp | +0.030 (36) |
| News (word-list sentiment) | 393 | 50.9% | 50.9% | +2.1 bp | +0.042 (36) |
| Momentum (prices only) | 667 | 48.4% | 50.5% | -7.0 bp | +0.026 (36) |

*Baseline*: the hit rate of always calling whichever direction those stocks moved more often (in hindsight, so it is a tough bar). *Edge*: average next-day return in the called direction, in basis points. *Rank IC*: daily rank correlation between scores and next-day returns across all stocks, averaged; above about 0.03 sustained is useful.

## Holdings and next orders

- **FinBERT reads the news (free AI)**: BA (109.03 sh), COST (17.84 sh), DIS (157.02 sh), LLY (13.54 sh), XOM (121.63 sh); cash $393
  - next open: COST 20%, DIS 20%, LLY 20%, V 20%
- **Hybrid (news + momentum)**: COST (18.52 sh), DIS (163.72 sh), LLY (13.26 sh), V (45.78 sh), WMT (157.18 sh); cash $0
  - next open: COST 20%, DIS 20%, LLY 20%, V 20%, WMT 20%
- **News (word-list sentiment)**: AVGO (63.39 sh), DIS (172.58 sh), WMT (168.69 sh); cash $40,394
  - next open: DIS 20%, WMT 20%
- **Momentum (prices only)**: AAPL (52.40 sh), COST (18.95 sh), DIS (153.84 sh), LLY (13.07 sh), WMT (147.22 sh); cash $2,647
  - next open: AAPL 20%, COST 20%, DIS 20%, LLY 20%, WMT 20%
- **Equal weight, whole list**: AAPL (14.50 sh), AMD (8.48 sh), AMZN (19.37 sh), AVGO (14.19 sh), BA (26.93 sh), COST (5.19 sh), DIS (46.06 sh), GOOGL (14.05 sh), INTC (54.41 sh), JPM (15.27 sh), LLY (4.24 sh), META (6.57 sh), MSFT (9.17 sh), NFLX (70.47 sh), NVDA (22.15 sh), TSLA (13.46 sh), UNH (13.07 sh), V (12.62 sh), WMT (43.96 sh), XOM (28.55 sh); cash $0
  - next open: AAPL 5%, AMD 5%, AMZN 5%, AVGO 5%, BA 5%, COST 5%, DIS 5%, GOOGL 5%, INTC 5%, JPM 5%, LLY 5%, META 5%, MSFT 5%, NFLX 5%, NVDA 5%, TSLA 5%, UNH 5%, V 5%, WMT 5%, XOM 5%
- **Buy & hold SPY**: SPY (128.98 sh); cash $0
  - next open: SPY 100%

## Strongest news signals

- **MSFT** (Microsoft) news score -0.17
  - Microsoft (MSFT) Stock Chart _(Stock Titan; words +0.00)_
  - Musk Says Anthropic’s Founders Left OpenAI Because They “Didn’t Trust Sam Altman for Good Reason.” Microsoft Backs OpenAI _(TIKR.com; words +0.00)_
  - Microsoft Paid $1B for Anthropic Shares; Worth $1.52B Now _(FourWeekMBA; words +0.00)_
- **NVDA** (Nvidia) news score -0.15
  - Dow Jones Futures Fall As 23-Hour Stock Market Trading Begins; Nvidia In Focus _(unknown; words -0.34)_
  - ANT, SPCX, NVDA, GME, DASH: Why Retail Traders Couldn’t Take Their Eyes Off These Stocks Last Week _(unknown; words +0.00)_
  - John Kennedy Isn't Letting Howard Lutnick Off the Hook Over Nvidia's China Chip Controversy: 'Some Explaining To Do' _(Benzinga; words +0.00)_
- **UNH** (UnitedHealth) news score +0.11
  - UnitedHealth Group stock: USD 2.32 dividend goes ex on Dec. 7 _(AD HOC NEWS; words +0.00)_
  - How Raised Profit Guidance Will Impact UnitedHealth Stock _(unknown; words +0.42)_
  - How Many Shares of UnitedHealth or Cigna Pay $1,000 a Month in Dividends? _(TIKR.com; words +0.00)_
- **BA** (Boeing) news score -0.08
  - BAE Systems (LSE:BA.) Lands $6 Billion Pan European CV90 Vehicle Deal _(unknown; words +0.00)_
  - Boeing Wing Squeeze: Drilling and Flow Fixes Are Slowing the 737 Ramp _(Briefs Finance; words +0.00)_
  - Boeing Doubles Down on Wichita _(Briefs Finance; words +0.00)_
- **TSLA** (Tesla) news score -0.08
  - Cathie Wood Believes Bitcoin Could Resume Its Rally, But This Tesla Critic Warns Againts Buying The Dip _(unknown; words -0.70)_
  - ‘90% safety company’: Flying car CEO touts $1B in pre-orders and weighs in on Tesla’s Roadster _(unknown; words +0.00)_
  - Tesla (TSLA) Stock Dropped, So What Is Driving Attention Now? _(Simply Wall St; words -0.34)_
- **INTC** (Intel) news score -0.07
  - Intel Stock $58.51: Can It Hold $57.68 Before the Fed? _(FinanceFeeds; words +0.00)_
  - An AI Hedge Fund Took Profits on Intel (INTC). Is the Comeback Over? _(unknown; words +0.00)_
  - Intel Stock Faces Softer AI Demand Questions What's Changed _(unknown; words +0.00)_

See `docs/index.html` for the chart and full tables.
