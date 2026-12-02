# Paper trading report

_Through the close on **2026-12-02**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $97,956 | -2.04% | +2.66% | +2.05% | -8.23% | 48 | 52.1% ± 4.2 (536) | Too early to tell (34/60 days) |
| Hybrid (news + momentum) | $100,132 | +0.13% | +4.83% | +4.22% | -4.65% | 26 | 49.5% ± 4.1 (572) | Too early to tell (34/60 days) |
| News (word-list sentiment) | $106,001 | +6.00% | +10.70% | +10.09% | -5.49% | 31 | 50.7% ± 5.1 (373) | Too early to tell (34/60 days) |
| Momentum (prices only) | $98,990 | -1.01% | +3.69% | +3.08% | -4.65% | 24 | 47.9% ± 3.9 (631) | Too early to tell (34/60 days) |
| Equal weight, whole list | $95,910 | -4.09% | +0.61% | – | -10.94% | 26 | – |  |
| Buy & hold SPY | $95,299 | -4.70% | – | – | -11.03% | 1 | – |  |

**Hit rate** is the share of up/down calls that were right, ± its 95% margin of error, with the number of graded calls in brackets. The **baseline** is the hit rate of always guessing the more common direction, never below 50%. No verdict is given before 60 graded trading days: calls on the same day move together, so a few weeks of good calls can be one lucky market move.

**vs equal weight** is the fairer yardstick: the list is today's biggest companies, picked with hindsight, so simply holding all of them has beaten SPY by a wide margin in the past (see `research/RESULTS.md`). A strategy has to beat that to show skill.

## Prediction quality

| Strategy | Graded calls | Hit rate | Baseline | Avg. edge per call | Rank IC (days) |
|---|---:|---:|---:|---:|---:|
| FinBERT reads the news (free AI) | 536 | 52.1% | 51.3% | +5.9 bp | +0.046 (34) |
| Hybrid (news + momentum) | 572 | 49.5% | 51.0% | +2.7 bp | +0.020 (34) |
| News (word-list sentiment) | 373 | 50.7% | 50.7% | +2.4 bp | +0.030 (34) |
| Momentum (prices only) | 631 | 47.9% | 50.2% | -9.3 bp | +0.016 (34) |

*Baseline*: the hit rate of always calling whichever direction those stocks moved more often (in hindsight, so it is a tough bar). *Edge*: average next-day return in the called direction, in basis points. *Rank IC*: daily rank correlation between scores and next-day returns across all stocks, averaged; above about 0.03 sustained is useful.

## Holdings and next orders

- **FinBERT reads the news (free AI)**: BA (109.03 sh), COST (17.84 sh), DIS (157.02 sh), LLY (13.54 sh), WMT (152.59 sh); cash $605
  - next open: BA 20%, COST 20%, DIS 20%, LLY 20%, WMT 20%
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

- **DIS** (Disney) news score +0.15
  - Disney (DIS) Extends Winning Streak to Seven Sessions as Shares Near 52-Week High _(GuruFocus; words +0.66)_
  - Walt Disney (DIS) Integrates Hulu And Live TV Into Disney+ _(unknown; words +0.00)_
  - After exercising 2,400 options at Walt Disney (DIS), Brent Woodford sold 2,400 shares at $131.505 each. _(Stock Titan; words +0.00)_
- **XOM** (ExxonMobil) news score +0.13
  - ExxonMobil Unleashes Its Next Wave of Oil Production Growth _(Yahoo Finance; words +0.24)_
  - Will ExxonMobil's Growth Strategy Boost Cash Flows Through 2030? _(The Globe and Mail; words +0.50)_
  - Is ExxonMobil's Next Big Thing Already Here? _(unknown; words +0.00)_
- **AVGO** (Broadcom) news score +0.12
  - Broadcom Poised for Quarterly Beat Amid Robust AI Demand, Oppenheimer Says _(unknown; words +0.46)_
  - AVGO vs MCHP stock comparison - side by side _(Quantisnow; words +0.00)_
  - Broadcom's Custom Chip Ramp Seen Driving Upside to Results and Outlook, Oppenheimer Says _(unknown; words +0.24)_
- **MSFT** (Microsoft) news score -0.11
  - Microsoft announces quarterly dividend _(Quantisnow; words +0.00)_
  - Snowflake Stock Surges After a Revenue Beat. Its Microsoft Deal Just Got Bigger. _(Barron's; words +0.85)_
  - Snowflake stock soars on solid Q3 revenue, expanded Microsoft deal _(unknown; words +0.64)_
- **META** (Meta) news score +0.11
  - Meta Eyes Massive Google TPU Capacity Through Crux AI And Google Cloud: Report _(unknown; words +0.00)_
  - Meta declares $0.525 per share quarterly cash dividend _(scanx.trade; words +0.00)_
  - Meta plans to rent capacity from Crux AI in multi-billion dollar deal: report _(Seeking Alpha; words +0.00)_
- **INTC** (Intel) news score -0.09
  - Intel (NASDAQ:INTC) Stock Falls 3.3% - Should You Sell? _(MarketBeat; words -0.34)_
  - INTC Stock Could Win as Tesla Reportedly Looks to Intel for AI Chip Help _(Barchart.com; words +0.29)_
  - Intel Shares Drop 3.3% as Regulatory Jitters Hit Chip Sector Despite Tesla Foundry Talks : Finance : JKN _(재경일보; words -0.34)_

See `docs/index.html` for the chart and full tables.
