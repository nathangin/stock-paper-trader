# Paper trading report

_Through the close on **2026-12-18**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $99,025 | -0.98% | +5.21% | +4.77% | -8.23% | 65 | 53.0% ± 3.7 (692) | Too early to tell (44/60 days) |
| Hybrid (news + momentum) | $95,987 | -4.01% | +2.17% | +1.73% | -5.45% | 31 | 49.8% ± 3.6 (733) | Too early to tell (44/60 days) |
| News (word-list sentiment) | $100,775 | +0.77% | +6.96% | +6.52% | -6.76% | 40 | 51.1% ± 4.4 (485) | Too early to tell (44/60 days) |
| Momentum (prices only) | $94,379 | -5.62% | +0.56% | +0.12% | -6.12% | 28 | 47.9% ± 3.4 (812) | Too early to tell (44/60 days) |
| Equal weight, whole list | $94,256 | -5.74% | +0.44% | – | -10.95% | 26 | – |  |
| Buy & hold SPY | $93,820 | -6.18% | – | – | -11.19% | 1 | – |  |

**Hit rate** is the share of up/down calls that were right, ± its 95% margin of error, with the number of graded calls in brackets. The **baseline** is the hit rate of always guessing the more common direction, never below 50%. No verdict is given before 60 graded trading days: calls on the same day move together, so a few weeks of good calls can be one lucky market move.

**vs equal weight** is the fairer yardstick: the list is today's biggest companies, picked with hindsight, so simply holding all of them has beaten SPY by a wide margin in the past (see `research/RESULTS.md`). A strategy has to beat that to show skill.

## Prediction quality

| Strategy | Graded calls | Hit rate | Baseline | Avg. edge per call | Rank IC (days) |
|---|---:|---:|---:|---:|---:|
| FinBERT reads the news (free AI) | 692 | 53.0% | 51.2% | +16.4 bp | +0.062 (44) |
| Hybrid (news + momentum) | 733 | 49.8% | 51.8% | +3.9 bp | +0.028 (44) |
| News (word-list sentiment) | 485 | 51.1% | 50.5% | +11.4 bp | +0.045 (44) |
| Momentum (prices only) | 812 | 47.9% | 50.5% | -10.7 bp | +0.018 (44) |

*Baseline*: the hit rate of always calling whichever direction those stocks moved more often (in hindsight, so it is a tough bar). *Edge*: average next-day return in the called direction, in basis points. *Rank IC*: daily rank correlation between scores and next-day returns across all stocks, averaged; above about 0.03 sustained is useful.

## Holdings and next orders

- **FinBERT reads the news (free AI)**: AMZN (75.14 sh), AVGO (50.61 sh), LLY (13.54 sh), TSLA (51.32 sh), V (43.47 sh); cash $2,764
  - next open: AMZN 20%, AVGO 20%, LLY 20%, TSLA 20%, V 20%
- **Hybrid (news + momentum)**: AVGO (49.45 sh), DIS (148.75 sh), LLY (13.26 sh), META (26.84 sh), V (45.78 sh); cash $1,277
  - next open: AVGO 20%, DIS 20%, LLY 20%, META 20%, V 20%
- **News (word-list sentiment)**: DIS (155.80 sh), INTC (349.98 sh), LLY (14.55 sh); cash $40,953
  - next open: DIS 20%, INTC 20%, LLY 20%
- **Momentum (prices only)**: DIS (153.84 sh), LLY (13.07 sh), V (45.79 sh); cash $37,718
  - next open: AVGO 20%, DIS 20%, LLY 20%, META 20%, V 20%
- **Equal weight, whole list**: AAPL (14.50 sh), AMD (8.48 sh), AMZN (19.37 sh), AVGO (14.19 sh), BA (26.93 sh), COST (5.19 sh), DIS (46.06 sh), GOOGL (14.05 sh), INTC (54.41 sh), JPM (15.27 sh), LLY (4.24 sh), META (6.57 sh), MSFT (9.17 sh), NFLX (70.47 sh), NVDA (22.15 sh), TSLA (13.46 sh), UNH (13.07 sh), V (12.62 sh), WMT (43.96 sh), XOM (28.55 sh); cash $94
  - next open: AAPL 5%, AMD 5%, AMZN 5%, AVGO 5%, BA 5%, COST 5%, DIS 5%, GOOGL 5%, INTC 5%, JPM 5%, LLY 5%, META 5%, MSFT 5%, NFLX 5%, NVDA 5%, TSLA 5%, UNH 5%, V 5%, WMT 5%, XOM 5%
- **Buy & hold SPY**: SPY (128.98 sh); cash $0
  - next open: SPY 100%

## Strongest news signals

- **LLY** (Eli Lilly) news score +0.14
  - Eli Lilly’s CEO, David Ricks, Just Announced Great News for Investors _(unknown; words +0.00)_
  - Why Eli Lilly Stock Looks Risky and a Tough Competitor Seems to Be a Better Choice _(Barchart.com; words +0.00)_
  - The FDA Approved Novo’s Glemway, and Novo’s Stock Still Fell. That’s Good News for Eli Lilly _(TIKR.com; words +0.15)_
- **V** (Visa) news score +0.08
  - Visa (V) Has Everyone Asking The Same Question _(Simply Wall St; words +0.00)_
  - Visa (V) Could Be 76% Overvalued Following Governance Pressure at $428 _(JournalArta; words +0.00)_
  - Visa (V) Could Be 76% Overvalued Following Governance Pressure _(unknown; words +0.00)_
- **AMZN** (Amazon) news score +0.08
  - Amazon Plans 20,000 AI Glasses for Drivers as Wearable AI Gains Momentum _(Coinpaper; words +0.50)_
  - Amazon's Drone Pact, Cloud Expansion and a Raised Target Give the Stock a Lift _(AD HOC NEWS; words +0.46)_
  - 63% of Businesses Expect Anthropic to Take the Biggest Share of New AI Spend. That’s Great News for Amazon _(TIKR.com; words +0.00)_
- **AVGO** (Broadcom) news score +0.06
  - Broadcom's Jalapeño Financing Puts Balance Sheet on the Line as Wall Street Backs the Custom-Chip S _(AD HOC NEWS; words +0.00)_
  - Broadcom stock sets December 21 ex-date for 0.72 USD dividend _(AD HOC NEWS; words +0.00)_
  - Goldman Sachs Replaces Broadcom with Microsoft as Top Pick, Sets $640 Target _(BigGo Finance; words +0.00)_
- **INTC** (Intel) news score +0.06
  - Top AI stocks of 2026: Up to 111% returns; Micron to Intel - 5 chip stocks that outperformed in 2026 / List _(Livemint; words +0.00)_
  - Intel Shares Drop Over 60% From 52-Week High: Is Turnaround Story Losing Appeal? _(TradingKey; words +0.15)_
  - Intel Stock Has Rallied About 15% in 3 Days. Here's Where I Stand on It Now. _(unknown; words +0.46)_
- **NVDA** (Nvidia) news score -0.05
  - Nvidia (NVDA) Unveils AI Chip Revenue Sharing As Senate Passes Export Curbs _(unknown; words +0.00)_
  - AI Investing Without Nvidia Stock? New ETF Targets the AI Infrastructure Debt Market _(Coinpaper; words +0.00)_
  - Tokenized Nvidia stock gains 46,800 holders in 30 days, Token Terminal data shows _(Crypto Briefing; words +0.34)_

See `docs/index.html` for the chart and full tables.
