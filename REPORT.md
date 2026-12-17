# Paper trading report

_Through the close on **2026-12-15**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $95,145 | -4.86% | +6.33% | +6.04% | -8.23% | 62 | 52.6% ± 3.8 (661) | Too early to tell (42/60 days) |
| Hybrid (news + momentum) | $95,933 | -4.07% | +7.12% | +6.83% | -4.70% | 27 | 50.6% ± 3.7 (703) | Too early to tell (42/60 days) |
| News (word-list sentiment) | $100,313 | +0.31% | +11.50% | +11.21% | -6.21% | 38 | 50.5% ± 4.6 (461) | Too early to tell (42/60 days) |
| Momentum (prices only) | $94,621 | -5.38% | +5.81% | +5.52% | -5.38% | 26 | 49.0% ± 3.5 (776) | Too early to tell (42/60 days) |
| Equal weight, whole list | $89,104 | -10.90% | +0.29% | – | -10.95% | 26 | – |  |
| Buy & hold SPY | $88,813 | -11.19% | – | – | -11.19% | 1 | – |  |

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

- **FinBERT reads the news (free AI)**: AMZN (75.14 sh), AVGO (55.88 sh), DIS (157.02 sh), LLY (13.54 sh), V (43.47 sh); cash $0
- **Hybrid (news + momentum)**: COST (18.52 sh), DIS (148.75 sh), LLY (13.26 sh), V (45.78 sh), WMT (157.18 sh); cash $2,021
- **News (word-list sentiment)**: COST (19.11 sh), DIS (155.80 sh), LLY (14.55 sh); cash $41,172
- **Momentum (prices only)**: COST (18.95 sh), DIS (153.84 sh), LLY (13.07 sh), V (45.79 sh), WMT (147.22 sh); cash $1,059
- **Equal weight, whole list**: AAPL (14.50 sh), AMD (8.48 sh), AMZN (19.37 sh), AVGO (14.19 sh), BA (26.93 sh), COST (5.19 sh), DIS (46.06 sh), GOOGL (14.05 sh), INTC (54.41 sh), JPM (15.27 sh), LLY (4.24 sh), META (6.57 sh), MSFT (9.17 sh), NFLX (70.47 sh), NVDA (22.15 sh), TSLA (13.46 sh), UNH (13.07 sh), V (12.62 sh), WMT (43.96 sh), XOM (28.55 sh); cash $48
- **Buy & hold SPY**: SPY (128.98 sh); cash $0

## Strongest news signals

- **LLY** (Eli Lilly) news score +0.20
  - Is Eli Lilly Stock’s Winning Streak Skill Or Luck? _(Trefis; words +0.29)_
  - S&P 500 Stock in Focus: Eli Lilly (NYSE:LLY) Extends Foundayo Pill Into Diabetes Care _(Kalkine Media; words +0.00)_
  - Lilly’s Foundayo Pill Wins FDA Approval for Type 2 Diabetes _(AskTraders.com; words +0.89)_
- **MSFT** (Microsoft) news score -0.18
  - Forget Microsoft: Broadcom Has 10 Gigawatts Riding on “the WeWork of AI” _(unknown; words +0.00)_
  - Microsoft Fixes Azure Outage That Disrupted Instagram, WhatsApp And Flights In India _(unknown; words -0.46)_
  - IndiGo shares fall after Microsoft outage disrupts flights _(NewsBytes; words -0.69)_
- **XOM** (ExxonMobil) news score -0.16
  - Is ExxonMobil Stock’s Dividend Safe After Oil’s Drop? _(Trefis; words -0.34)_
  - S&P 500 Stock in Focus: Exxon Mobil (NYSE:XOM) Steps Into Guyana's Roraima Area _(Kalkine Media; words +0.00)_
  - Exxon Hits 1.1 Million Bpd in Guyana, but Its Newest Block Is in Limbo _(unknown; words +0.00)_
- **AVGO** (Broadcom) news score +0.10
  - Forget Microsoft: Broadcom Has 10 Gigawatts Riding on “the WeWork of AI” _(TIKR.com; words +0.00)_
  - Will Broadcom Stock Rejoin the $2 Trillion Club in 2027? _(The Motley Fool; words +0.00)_
  - Broadcom Paid 544M Shares for VMware; Now Worth $191B _(FourWeekMBA; words +0.00)_
- **NFLX** (Netflix) news score +0.07
  - Netflix director Richard Barton sells $55,871 in stock By Investing.com _(Investing.com Nigeria; words +0.00)_
  - Netflix stock rises 2.17% before Xetra _(ad-hoc-news.de; words +0.34)_
  - S&P 500 Stock in Focus: Netflix (NASDAQ:NFLX) Details TV-Led Plans for Film and Sports _(Kalkine Media; words +0.00)_
- **INTC** (Intel) news score +0.07
  - Intel Stock (INTC): Revenue, Foundry, Government Stake and News, Tracked _(FourWeekMBA; words +0.00)_
  - What Could Go Wrong With Intel Stock? _(Trefis; words +0.00)_
  - What Is Intel (INTC) Telling Investors About Alleged Government Pressure? _(unknown; words +0.00)_

See `docs/index.html` for the chart and full tables.
