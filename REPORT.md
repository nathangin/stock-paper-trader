# Paper trading report

_Through the close on **2026-12-29**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $101,003 | +1.00% | +6.04% | +5.15% | -8.23% | 70 | 53.2% ± 3.5 (773) | Too early to tell (49/60 days) |
| Hybrid (news + momentum) | $98,912 | -1.09% | +3.95% | +3.06% | -5.45% | 32 | 50.2% ± 3.4 (807) | Too early to tell (49/60 days) |
| News (word-list sentiment) | $101,901 | +1.90% | +6.94% | +6.05% | -6.76% | 45 | 52.3% ± 4.3 (528) | Too early to tell (49/60 days) |
| Momentum (prices only) | $96,781 | -3.22% | +1.82% | +0.93% | -6.12% | 30 | 48.1% ± 3.3 (896) | Too early to tell (49/60 days) |
| Equal weight, whole list | $95,855 | -4.15% | +0.89% | – | -10.95% | 26 | – |  |
| Buy & hold SPY | $94,965 | -5.04% | – | – | -11.19% | 1 | – |  |

**Hit rate** is the share of up/down calls that were right, ± its 95% margin of error, with the number of graded calls in brackets. The **baseline** is the hit rate of always guessing the more common direction, never below 50%. No verdict is given before 60 graded trading days: calls on the same day move together, so a few weeks of good calls can be one lucky market move.

**vs equal weight** is the fairer yardstick: the list is today's biggest companies, picked with hindsight, so simply holding all of them has beaten SPY by a wide margin in the past (see `research/RESULTS.md`). A strategy has to beat that to show skill.

## Prediction quality

| Strategy | Graded calls | Hit rate | Baseline | Avg. edge per call | Rank IC (days) |
|---|---:|---:|---:|---:|---:|
| FinBERT reads the news (free AI) | 773 | 53.2% | 50.3% | +19.4 bp | +0.081 (49) |
| Hybrid (news + momentum) | 807 | 50.2% | 51.1% | +4.9 bp | +0.035 (49) |
| News (word-list sentiment) | 528 | 52.3% | 50.2% | +13.8 bp | +0.055 (49) |
| Momentum (prices only) | 896 | 48.1% | 50.1% | -10.1 bp | +0.022 (49) |

*Baseline*: the hit rate of always calling whichever direction those stocks moved more often (in hindsight, so it is a tough bar). *Edge*: average next-day return in the called direction, in basis points. *Rank IC*: daily rank correlation between scores and next-day returns across all stocks, averaged; above about 0.03 sustained is useful.

## Holdings and next orders

- **FinBERT reads the news (free AI)**: AVGO (50.61 sh), LLY (15.17 sh), UNH (56.84 sh), V (43.47 sh), XOM (124.68 sh); cash $526
  - next open: AVGO 20%, COST 20%, LLY 20%, UNH 20%, V 20%
- **Hybrid (news + momentum)**: AVGO (49.45 sh), DIS (148.75 sh), LLY (14.25 sh), META (26.84 sh), V (45.78 sh); cash $0
  - next open: AVGO 20%, DIS 20%, LLY 20%, META 20%, V 20%
- **News (word-list sentiment)**: V (45.61 sh), XOM (127.17 sh); cash $60,810
  - next open: all cash
- **Momentum (prices only)**: AVGO (47.87 sh), DIS (153.84 sh), LLY (13.07 sh), META (26.00 sh), V (45.79 sh); cash $0
  - next open: AVGO 20%, DIS 20%, LLY 20%, META 20%, V 20%
- **Equal weight, whole list**: AAPL (14.50 sh), AMD (8.48 sh), AMZN (19.37 sh), AVGO (14.19 sh), BA (26.93 sh), COST (5.19 sh), DIS (46.06 sh), GOOGL (14.05 sh), INTC (54.41 sh), JPM (15.27 sh), LLY (4.24 sh), META (6.57 sh), MSFT (9.17 sh), NFLX (70.47 sh), NVDA (22.15 sh), TSLA (13.46 sh), UNH (13.07 sh), V (12.62 sh), WMT (43.96 sh), XOM (28.55 sh); cash $104
  - next open: AAPL 5%, AMD 5%, AMZN 5%, AVGO 5%, BA 5%, COST 5%, DIS 5%, GOOGL 5%, INTC 5%, JPM 5%, LLY 5%, META 5%, MSFT 5%, NFLX 5%, NVDA 5%, TSLA 5%, UNH 5%, V 5%, WMT 5%, XOM 5%
- **Buy & hold SPY**: SPY (128.98 sh); cash $0
  - next open: SPY 100%

## Strongest news signals

- **INTC** (Intel) news score -0.11
  - Intel (INTC) Is Central To US Chip Supply Security _(unknown; words +0.00)_
  - Intel (NASDAQ:INTC) Stock Price Down 1.6% - Time to Sell? _(MarketBeat; words +0.00)_
  - Intel (INTC) Suffers a Larger Drop Than the General Market: Key Insights _(unknown; words -0.34)_
- **TSLA** (Tesla) news score -0.11
  - Tesla stock gets Neutral rating reiterated by Baird amid 2027 outlook _(Investing.com; words +0.00)_
  - Tesla, Palantir, SpaceX Among Top Stock Picks for 2027: Shay Boloor, Tom Nash Reveal What They’re Avoidin _(Benzinga; words +0.00)_
  - Tesla Stock At $384: Does Selling More Cars Pay You? _(Trefis; words +0.00)_
- **NFLX** (Netflix) news score -0.09
  - Netflix (NASDAQ:NFLX) Shares Down 2.4% - Here's Why _(MarketBeat; words +0.00)_
  - Netflix (NFLX) Dips More Than Broader Market: What You Should Know _(unknown; words -0.24)_
  - Michael Burry Warns Netflix Could Make a Surprising Mistake _(unknown; words -0.46)_
- **AVGO** (Broadcom) news score +0.07
  - Oracle Taps Broadcom for Up to $15.7 Billion Financing for OpenAI’s Jalapeño Chips, Potentially Boosting _(Benzinga; words +0.00)_
  - Oracle taps Broadcom for $15.7B to fund OpenAI chip deal: how the financing works _(Invezz; words +0.00)_
  - Oracle to secure up to $15.7B from Broadcom for OpenAI's Jalapeño chips - report (ORCL) _(Seeking Alpha; words +0.00)_
- **AAPL** (Apple) news score +0.06
  - Dow, S&P 500, Nasdaq Futures Recover Overnight Ahead Of Fed December Minutes — PANW, RBLX, AAPL, FTNT In Focus _(unknown; words +0.00)_
  - Apple, Amazon and Tesla Are Now Value Stocks: Genuine Discount or Temporary Shift? _(NAI500; words +0.00)_
  - Tim Cook Was Told He’d Be ‘a Fool’ to Leave Compaq for Apple in 1998. Apple Promised to Buy Back His Stock Options for $3 Million if He Wanted Out. He Cashed Them In Early, and They Would Be Worth $27 Billion Today _(unknown; words +0.00)_
- **XOM** (ExxonMobil) news score -0.05
  - Exxon (XOM) Stock May Be Below Fair Value After Iraq Oilfield Deals _(Simply Wall St; words +0.00)_
  - XOM Stock Heads For Best Year Since 2022 — Why This Analyst Cut Its Price Target _(Yahoo Finance; words -0.20)_
  - John D. Rockefeller Told a Priest to ‘Buy Standard Oil’ When the Supreme Court Broke Up His Company. A Quarter of Exxon Mobil’s Dividend Is Now More Than $4 Billion a Year. Here’s What 1,000 Shares Pay a 70-Year-Old _(unknown; words +0.00)_

See `docs/index.html` for the chart and full tables.
