# Paper trading report

_Through the close on **2026-12-24**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $101,539 | +1.54% | +6.06% | +5.10% | -8.23% | 66 | 53.6% ± 3.6 (742) | Too early to tell (47/60 days) |
| Hybrid (news + momentum) | $99,460 | -0.54% | +3.98% | +3.03% | -5.45% | 32 | 50.1% ± 3.5 (778) | Too early to tell (47/60 days) |
| News (word-list sentiment) | $101,759 | +1.76% | +6.28% | +5.32% | -6.76% | 43 | 52.6% ± 4.3 (511) | Too early to tell (47/60 days) |
| Momentum (prices only) | $97,320 | -2.68% | +1.84% | +0.89% | -6.12% | 30 | 47.9% ± 3.3 (864) | Too early to tell (47/60 days) |
| Equal weight, whole list | $96,434 | -3.57% | +0.96% | – | -10.95% | 26 | – |  |
| Buy & hold SPY | $95,476 | -4.52% | – | – | -11.19% | 1 | – |  |

**Hit rate** is the share of up/down calls that were right, ± its 95% margin of error, with the number of graded calls in brackets. The **baseline** is the hit rate of always guessing the more common direction, never below 50%. No verdict is given before 60 graded trading days: calls on the same day move together, so a few weeks of good calls can be one lucky market move.

**vs equal weight** is the fairer yardstick: the list is today's biggest companies, picked with hindsight, so simply holding all of them has beaten SPY by a wide margin in the past (see `research/RESULTS.md`). A strategy has to beat that to show skill.

## Prediction quality

| Strategy | Graded calls | Hit rate | Baseline | Avg. edge per call | Rank IC (days) |
|---|---:|---:|---:|---:|---:|
| FinBERT reads the news (free AI) | 742 | 53.6% | 50.3% | +20.1 bp | +0.078 (47) |
| Hybrid (news + momentum) | 778 | 50.1% | 50.4% | +5.4 bp | +0.033 (47) |
| News (word-list sentiment) | 511 | 52.6% | 50.7% | +14.7 bp | +0.053 (47) |
| Momentum (prices only) | 864 | 47.9% | 50.9% | -10.1 bp | +0.020 (47) |

*Baseline*: the hit rate of always calling whichever direction those stocks moved more often (in hindsight, so it is a tough bar). *Edge*: average next-day return in the called direction, in basis points. *Rank IC*: daily rank correlation between scores and next-day returns across all stocks, averaged; above about 0.03 sustained is useful.

## Holdings and next orders

- **FinBERT reads the news (free AI)**: AMZN (75.14 sh), AVGO (50.61 sh), LLY (15.17 sh), TSLA (51.32 sh), V (43.47 sh); cash $644
  - next open: AMZN 20%, AVGO 20%, LLY 20%, TSLA 20%, V 20%
- **Hybrid (news + momentum)**: AVGO (49.45 sh), DIS (148.75 sh), LLY (14.25 sh), META (26.84 sh), V (45.78 sh); cash $0
  - next open: AVGO 20%, DIS 20%, LLY 20%, META 20%, V 20%
- **News (word-list sentiment)**: DIS (155.80 sh), XOM (127.17 sh); cash $60,161
  - next open: DIS 20%, V 20%, XOM 20%
- **Momentum (prices only)**: AVGO (47.87 sh), DIS (153.84 sh), LLY (13.07 sh), META (26.00 sh), V (45.79 sh); cash $0
  - next open: AVGO 20%, DIS 20%, LLY 20%, META 20%, V 20%
- **Equal weight, whole list**: AAPL (14.50 sh), AMD (8.48 sh), AMZN (19.37 sh), AVGO (14.19 sh), BA (26.93 sh), COST (5.19 sh), DIS (46.06 sh), GOOGL (14.05 sh), INTC (54.41 sh), JPM (15.27 sh), LLY (4.24 sh), META (6.57 sh), MSFT (9.17 sh), NFLX (70.47 sh), NVDA (22.15 sh), TSLA (13.46 sh), UNH (13.07 sh), V (12.62 sh), WMT (43.96 sh), XOM (28.55 sh); cash $104
  - next open: AAPL 5%, AMD 5%, AMZN 5%, AVGO 5%, BA 5%, COST 5%, DIS 5%, GOOGL 5%, INTC 5%, JPM 5%, LLY 5%, META 5%, MSFT 5%, NFLX 5%, NVDA 5%, TSLA 5%, UNH 5%, V 5%, WMT 5%, XOM 5%
- **Buy & hold SPY**: SPY (128.98 sh); cash $0
  - next open: SPY 100%

## Strongest news signals

- **DIS** (Disney) news score +0.20
  - Avengers: Doomsday Opened to $977 Million, and Disney Gets Paid Long After the Credits Roll _(unknown; words +0.00)_
  - ESPN shares updated Michigan women’s basketball power ranking _(Yahoo Sports; words +0.00)_
  - Disney Is Up 20% in a Year. Needham Sees Another 19% _(TIKR.com; words +0.00)_
- **V** (Visa) news score +0.17
  - Visa and Mastercard Shares Both Hit Record Highs as Payment Giants Become Safe Havens _(TradingKey; words +0.38)_
  - Visa (V) Stock Could Be 8% Below Fair Value As Data Centre And BioCatch Deal Land _(Simply Wall St; words +0.00)_
  - Visa (NYSE:V) Stock Jumps 1.7% - Should You Buy? _(MarketBeat; words +0.46)_
- **XOM** (ExxonMobil) news score +0.11
  - ExxonMobil (NYSE:XOM) Stock Ticks Up 0.62% in Christmas Eve Session With $20 Billion 2027 Repurchase Plan in Focus _(kalkine.ca; words +0.00)_
  - ExxonMobil (NYSE:XOM) Stock Edges Higher on Christmas Eve as $20 Billion 2027 Buyback Plan Stays in Focus _(kalkine.com; words +0.54)_
  - Why ExxonMobil's Low Debt Matters in a Volatile Energy Market _(Zacks Investment Research; words +0.00)_
- **AAPL** (Apple) news score +0.08
  - Apple’s Flight-to-Safety Appeal Drives Near 26% Gain; Analyst Sees Only 5% Upside in 2027 _(NAI500; words +0.54)_
  - Prediction: A $12,000 Investment in Apple Now Will Be Worth This Much by the End of 2027 _(The Globe and Mail; words +0.00)_
  - Apple's New Way to Pay for an iPhone Could Keep Upgrades Coming in 2027 _(unknown; words +0.64)_
- **AVGO** (Broadcom) news score +0.08
  - Michael Burry Just Bought Broadcom Stock and Got Out of Nvidia. Here's What I Think About Broadcom. _(unknown; words +0.00)_
  - The Broadcom (AVGO) CEO Sold $17.2m. How Much Do They Still Hold? _(Simply Wall St; words +0.00)_
  - 'Big Short' Investor Burry Dumps Nvidia, Buys Broadcom in Size _(Seoul Economic Daily; words -0.38)_
- **INTC** (Intel) news score -0.07
  - UBS notes pay up to 28% a year on Intel, triple Microsoft’s rate _(Techi; words +0.00)_
  - Intel (NASDAQ:INTC) Stock Falls 2.4% - Here's What Happened _(MarketBeat; words -0.34)_
  - Intel Macs About to Lose ChatGPT Support; Intel Stock (NASDAQ:INTC) Slips _(TipRanks; words -0.29)_

See `docs/index.html` for the chart and full tables.
