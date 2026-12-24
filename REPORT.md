# Paper trading report

_Through the close on **2026-12-23**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $100,955 | +0.95% | +6.23% | +5.16% | -8.23% | 66 | 53.2% ± 3.6 (724) | Too early to tell (46/60 days) |
| Hybrid (news + momentum) | $98,553 | -1.45% | +3.82% | +2.75% | -5.45% | 31 | 49.9% ± 3.5 (763) | Too early to tell (46/60 days) |
| News (word-list sentiment) | $101,367 | +1.37% | +6.64% | +5.57% | -6.76% | 42 | 52.2% ± 4.4 (502) | Too early to tell (46/60 days) |
| Momentum (prices only) | $96,429 | -3.57% | +1.70% | +0.63% | -6.12% | 30 | 47.9% ± 3.4 (847) | Too early to tell (46/60 days) |
| Equal weight, whole list | $95,799 | -4.20% | +1.07% | – | -10.95% | 26 | – |  |
| Buy & hold SPY | $94,729 | -5.27% | – | – | -11.19% | 1 | – |  |

**Hit rate** is the share of up/down calls that were right, ± its 95% margin of error, with the number of graded calls in brackets. The **baseline** is the hit rate of always guessing the more common direction, never below 50%. No verdict is given before 60 graded trading days: calls on the same day move together, so a few weeks of good calls can be one lucky market move.

**vs equal weight** is the fairer yardstick: the list is today's biggest companies, picked with hindsight, so simply holding all of them has beaten SPY by a wide margin in the past (see `research/RESULTS.md`). A strategy has to beat that to show skill.

## Prediction quality

| Strategy | Graded calls | Hit rate | Baseline | Avg. edge per call | Rank IC (days) |
|---|---:|---:|---:|---:|---:|
| FinBERT reads the news (free AI) | 724 | 53.2% | 50.4% | +19.3 bp | +0.075 (46) |
| Hybrid (news + momentum) | 763 | 49.9% | 51.0% | +4.9 bp | +0.034 (46) |
| News (word-list sentiment) | 502 | 52.2% | 50.4% | +13.6 bp | +0.054 (46) |
| Momentum (prices only) | 847 | 47.9% | 50.4% | -10.3 bp | +0.021 (46) |

*Baseline*: the hit rate of always calling whichever direction those stocks moved more often (in hindsight, so it is a tough bar). *Edge*: average next-day return in the called direction, in basis points. *Rank IC*: daily rank correlation between scores and next-day returns across all stocks, averaged; above about 0.03 sustained is useful.

## Holdings and next orders

- **FinBERT reads the news (free AI)**: AMZN (75.14 sh), AVGO (50.61 sh), LLY (15.17 sh), TSLA (51.32 sh), V (43.47 sh); cash $644
  - next open: AMZN 20%, AVGO 20%, LLY 20%, TSLA 20%, V 20%
- **Hybrid (news + momentum)**: AVGO (49.45 sh), DIS (148.75 sh), LLY (13.26 sh), META (26.84 sh), V (45.78 sh); cash $1,313
  - next open: AVGO 20%, DIS 20%, LLY 20%, META 20%, V 20%
- **News (word-list sentiment)**: DIS (155.80 sh), LLY (14.55 sh), XOM (127.17 sh); cash $40,768
  - next open: DIS 20%, XOM 20%
- **Momentum (prices only)**: AVGO (47.87 sh), DIS (153.84 sh), LLY (13.07 sh), META (26.00 sh), V (45.79 sh); cash $0
  - next open: AVGO 20%, DIS 20%, LLY 20%, META 20%, V 20%
- **Equal weight, whole list**: AAPL (14.50 sh), AMD (8.48 sh), AMZN (19.37 sh), AVGO (14.19 sh), BA (26.93 sh), COST (5.19 sh), DIS (46.06 sh), GOOGL (14.05 sh), INTC (54.41 sh), JPM (15.27 sh), LLY (4.24 sh), META (6.57 sh), MSFT (9.17 sh), NFLX (70.47 sh), NVDA (22.15 sh), TSLA (13.46 sh), UNH (13.07 sh), V (12.62 sh), WMT (43.96 sh), XOM (28.55 sh); cash $104
  - next open: AAPL 5%, AMD 5%, AMZN 5%, AVGO 5%, BA 5%, COST 5%, DIS 5%, GOOGL 5%, INTC 5%, JPM 5%, LLY 5%, META 5%, MSFT 5%, NFLX 5%, NVDA 5%, TSLA 5%, UNH 5%, V 5%, WMT 5%, XOM 5%
- **Buy & hold SPY**: SPY (128.98 sh); cash $0
  - next open: SPY 100%

## Strongest news signals

- **DIS** (Disney) news score +0.22
  - Three analysts raised their price targets for Disney shares ahead of 2027. What convinced them? _(Oninvest; words +0.24)_
  - Disney World’s $499 perk sends loud message on consumers _(unknown; words +0.00)_
  - Palantir, Disney Among 9 Qualifying To Join Best Stock Lists _(Investor's Business Daily; words +0.00)_
- **XOM** (ExxonMobil) news score +0.15
  - What ExxonMobil (XOM) Doubters Got Wrong _(Simply Wall St; words +0.00)_
  - ExxonMobil Holdings (XOM) Jumps 0.3%, GF Score 72/100 _(GuruFocus; words +0.46)_
  - ExxonMobil stock wins one-million-barrel Brazil oil cargo _(AD HOC NEWS; words +0.38)_
- **WMT** (Walmart) news score +0.11
  - Walmart (NASDAQ:WMT) Shares Unloaded by Rep. Kevin Hern _(MarketBeat; words +0.00)_
  - Is Walmart (WMT) Overvalued After 0.3% Rally? _(GuruFocus; words +0.46)_
  - Walmart’s $2.4B Profit Swing Is Mostly One Robot Stock _(FourWeekMBA; words +0.20)_
- **AVGO** (Broadcom) news score +0.10
  - Burry Buys Broadcom in Bulk Two Days After Exiting Nvidia Stake, Calls It 'Winner of AI Localization' _(BigGo Finance; words +0.00)_
  - 'Big Short' Investor Michael Burry Dumps Nvidia, Buys Broadcom _(news.sbs.co.kr; words -0.38)_
  - Micron, Broadcom, CrowdStrike Insiders Cash Out Millions As AI Stocks Regain Momentum _(unknown; words +0.20)_
- **TSLA** (Tesla) news score +0.09
  - Elon Musk May be Pulling the Plug on Tesla’s Cybertruck, but Prices of Used Models Have Soared 21% in Three Months to Above $97,000 _(unknown; words +0.81)_
  - Tesla Stock (TSLA) Rises 0.5% to $394.02 (Dec 23) _(Gotrade; words +0.34)_
  - What Happened to Every Major Tesla Stock Prediction for 2026? _(Coinpaper; words +0.00)_
- **AMZN** (Amazon) news score +0.08
  - Doba Launches Direct Amazon Listing With ASIN Matching and AI-Assisted Listing Optimization _(unknown; words +0.20)_
  - The Zacks Analyst Blog Highlights Amazon, Texas, CrowdStrike, High Roller and Natural Alternatives _(unknown; words +0.00)_
  - Amazon Stock vs. New York City's New Delivery Law: What Investors Need to Know _(The Globe and Mail; words +0.00)_

See `docs/index.html` for the chart and full tables.
