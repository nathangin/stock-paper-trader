# Paper trading report

_Through the close on **2026-11-30**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $97,426 | -2.57% | +2.89% | +2.41% | -8.23% | 48 | 51.6% ± 4.3 (523) | Too early to tell (33/60 days) |
| Hybrid (news + momentum) | $99,603 | -0.40% | +5.07% | +4.59% | -4.65% | 26 | 49.6% ± 4.2 (554) | Too early to tell (33/60 days) |
| News (word-list sentiment) | $105,610 | +5.61% | +11.08% | +10.60% | -5.49% | 30 | 50.0% ± 5.1 (366) | Too early to tell (33/60 days) |
| Momentum (prices only) | $98,822 | -1.18% | +4.29% | +3.81% | -4.65% | 23 | 48.3% ± 4.0 (611) | Too early to tell (33/60 days) |
| Equal weight, whole list | $95,013 | -4.99% | +0.48% | – | -10.94% | 26 | – |  |
| Buy & hold SPY | $94,533 | -5.47% | – | – | -11.03% | 1 | – |  |

**Hit rate** is the share of up/down calls that were right, ± its 95% margin of error, with the number of graded calls in brackets. The **baseline** is the hit rate of always guessing the more common direction, never below 50%. No verdict is given before 60 graded trading days: calls on the same day move together, so a few weeks of good calls can be one lucky market move.

**vs equal weight** is the fairer yardstick: the list is today's biggest companies, picked with hindsight, so simply holding all of them has beaten SPY by a wide margin in the past (see `research/RESULTS.md`). A strategy has to beat that to show skill.

## Prediction quality

| Strategy | Graded calls | Hit rate | Baseline | Avg. edge per call | Rank IC (days) |
|---|---:|---:|---:|---:|---:|
| FinBERT reads the news (free AI) | 523 | 51.6% | 51.6% | +2.6 bp | +0.039 (33) |
| Hybrid (news + momentum) | 554 | 49.6% | 51.3% | +3.6 bp | +0.023 (33) |
| News (word-list sentiment) | 366 | 50.0% | 51.4% | -1.4 bp | +0.022 (33) |
| Momentum (prices only) | 611 | 48.3% | 50.1% | -6.5 bp | +0.019 (33) |

*Baseline*: the hit rate of always calling whichever direction those stocks moved more often (in hindsight, so it is a tough bar). *Edge*: average next-day return in the called direction, in basis points. *Rank IC*: daily rank correlation between scores and next-day returns across all stocks, averaged; above about 0.03 sustained is useful.

## Holdings and next orders

- **FinBERT reads the news (free AI)**: BA (109.03 sh), COST (17.84 sh), DIS (157.02 sh), LLY (13.54 sh), WMT (152.59 sh); cash $605
  - next open: BA 20%, COST 20%, DIS 20%, LLY 20%, WMT 20%
- **Hybrid (news + momentum)**: COST (18.52 sh), DIS (163.72 sh), LLY (13.26 sh), V (45.78 sh), WMT (157.18 sh); cash $0
  - next open: COST 20%, DIS 20%, LLY 20%, V 20%, WMT 20%
- **News (word-list sentiment)**: DIS (172.58 sh), WMT (168.69 sh); cash $61,483
  - next open: AVGO 20%, DIS 20%, WMT 20%
- **Momentum (prices only)**: AAPL (52.40 sh), COST (18.95 sh), DIS (170.08 sh), LLY (13.07 sh), WMT (147.22 sh); cash $569
  - next open: AAPL 20%, COST 20%, DIS 20%, LLY 20%, WMT 20%
- **Equal weight, whole list**: AAPL (14.50 sh), AMD (8.48 sh), AMZN (19.37 sh), AVGO (14.19 sh), BA (26.93 sh), COST (5.19 sh), DIS (46.06 sh), GOOGL (14.05 sh), INTC (54.41 sh), JPM (15.27 sh), LLY (4.24 sh), META (6.57 sh), MSFT (9.17 sh), NFLX (70.47 sh), NVDA (22.15 sh), TSLA (13.46 sh), UNH (13.07 sh), V (12.62 sh), WMT (43.96 sh), XOM (28.55 sh); cash $0
  - next open: AAPL 5%, AMD 5%, AMZN 5%, AVGO 5%, BA 5%, COST 5%, DIS 5%, GOOGL 5%, INTC 5%, JPM 5%, LLY 5%, META 5%, MSFT 5%, NFLX 5%, NVDA 5%, TSLA 5%, UNH 5%, V 5%, WMT 5%, XOM 5%
- **Buy & hold SPY**: SPY (128.98 sh); cash $0
  - next open: SPY 100%

## Strongest news signals

- **AVGO** (Broadcom) news score +0.19
  - Should You Buy Broadcom Stock Before the End of 2026? _(The Motley Fool; words +0.00)_
  - 18,514 Broadcom Inc. $AVGO Shares Purchased by Coastal Bridge Advisors LLC _(MarketBeat; words +0.00)_
  - Morgan Stanley Names Broadcom Its Top Semiconductor Pick _(Demokratis.co.id; words +0.00)_
- **TSLA** (Tesla) news score +0.15
  - Ross Gerber Sees No Windfall From Tesla-SpaceX Merger, Expects SPCX Shares to Decline: ‘Tesla 420 Is Coming’ _(Benzinga; words -0.34)_
  - SpaceX Stock Rebounds as Musk Starlink Talk Fuels Hopes of Tesla Merger _(Barron's; words +0.38)_
  - The Zacks Analyst Blog Highlights Tesla, GE Vernova, Vertex and United Bancorp _(unknown; words +0.00)_
- **LLY** (Eli Lilly) news score +0.14
  - Eli Lilly (LLY) Stock Price Prediction: Lilly holds above key support as analysts still see room higher _(Blockchain News; words +0.00)_
  - Eli Lilly stock gains 0.76% to EUR 1,282.90 premarket _(ad-hoc-news.de; words +0.34)_
  - Can Eli Lilly (NYSE:LLY) Wow The Market With Its Innovation Day Event? _(Kalkine Media; words +0.00)_
- **BA** (Boeing) news score +0.12
  - Boeing stock at EUR 157.13, up 1.32% versus Monday's Xetra close _(ad-hoc-news.de; words +0.00)_
  - Boeing Stock And GE Aerospace Shares In Focus As Brazil Jet Tariff Risk Grows _(Simply Wall St; words -0.38)_
  - Hana Aerodynamics Makes First Export of Tooling for Boeing 777X; Shares Hit Daily Limit _(BigGo Finance; words +0.00)_
- **GOOGL** (Alphabet) news score +0.11
  - Alphabet Stock Price Surges Over 7% as AI Stocks Rebound and Google Eyes More SpaceX Computing Capacity _(Kotak Neo; words +0.82)_
  - Why Did Alphabet Stock Jump 7% On Monday? _(Trefis; words +0.46)_
  - GOOGL: Alphabet Stock Soars 7.4% as Wall Street Bets the AI Selloff Is Over _(TradingView; words +0.15)_
- **DIS** (Disney) news score +0.09
  - What Walt Disney Holders Bought Into _(unknown; words +0.00)_
  - Form 4 Walt Disney: Brent Woodford (EVP, Control, Fin Plan & Tax) For: 25 November _(Investing.com Canada; words +0.00)_
  - Form 4 Walt Disney: Sonia L. Coleman (Sr. EVP & Chief People Officer) For: 27 November _(Investing.com India; words +0.00)_

See `docs/index.html` for the chart and full tables.
