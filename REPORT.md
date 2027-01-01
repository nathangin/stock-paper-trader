# Paper trading report

_Through the close on **2026-12-31**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $99,570 | -0.43% | +6.26% | +5.17% | -8.23% | 74 | 53.1% ± 3.5 (799) | Too early to tell (51/60 days) |
| Hybrid (news + momentum) | $96,583 | -3.42% | +3.28% | +2.19% | -5.45% | 32 | 49.8% ± 3.4 (839) | Too early to tell (51/60 days) |
| News (word-list sentiment) | $101,827 | +1.83% | +8.52% | +7.43% | -6.76% | 47 | 52.1% ± 4.2 (541) | Too early to tell (51/60 days) |
| Momentum (prices only) | $94,501 | -5.50% | +1.19% | +0.10% | -6.12% | 30 | 47.9% ± 3.2 (932) | Too early to tell (51/60 days) |
| Equal weight, whole list | $94,396 | -5.60% | +1.09% | – | -10.95% | 26 | – |  |
| Buy & hold SPY | $93,306 | -6.69% | – | – | -11.19% | 1 | – |  |

**Hit rate** is the share of up/down calls that were right, ± its 95% margin of error, with the number of graded calls in brackets. The **baseline** is the hit rate of always guessing the more common direction, never below 50%. No verdict is given before 60 graded trading days: calls on the same day move together, so a few weeks of good calls can be one lucky market move.

**vs equal weight** is the fairer yardstick: the list is today's biggest companies, picked with hindsight, so simply holding all of them has beaten SPY by a wide margin in the past (see `research/RESULTS.md`). A strategy has to beat that to show skill.

## Prediction quality

| Strategy | Graded calls | Hit rate | Baseline | Avg. edge per call | Rank IC (days) |
|---|---:|---:|---:|---:|---:|
| FinBERT reads the news (free AI) | 799 | 53.1% | 51.2% | +19.4 bp | +0.084 (51) |
| Hybrid (news + momentum) | 839 | 49.8% | 52.4% | +4.6 bp | +0.035 (51) |
| News (word-list sentiment) | 541 | 52.1% | 50.6% | +13.9 bp | +0.054 (51) |
| Momentum (prices only) | 932 | 47.9% | 51.3% | -9.7 bp | +0.023 (51) |

*Baseline*: the hit rate of always calling whichever direction those stocks moved more often (in hindsight, so it is a tough bar). *Edge*: average next-day return in the called direction, in basis points. *Rank IC*: daily rank correlation between scores and next-day returns across all stocks, averaged; above about 0.03 sustained is useful.

## Holdings and next orders

- **FinBERT reads the news (free AI)**: AVGO (50.61 sh), LLY (15.17 sh), UNH (56.84 sh); cash $39,958
  - next open: AVGO 20%, LLY 20%, UNH 20%
- **Hybrid (news + momentum)**: AVGO (49.45 sh), DIS (148.75 sh), LLY (14.25 sh), META (26.84 sh), V (45.78 sh); cash $0
  - next open: AVGO 20%, DIS 20%, LLY 20%, META 20%, V 20%
- **News (word-list sentiment)**: all cash; cash $101,827
  - next open: all cash
- **Momentum (prices only)**: AVGO (47.87 sh), DIS (153.84 sh), LLY (13.07 sh), META (26.00 sh), V (45.79 sh); cash $0
  - next open: AVGO 20%, DIS 20%, LLY 20%, META 20%, V 20%
- **Equal weight, whole list**: AAPL (14.50 sh), AMD (8.48 sh), AMZN (19.37 sh), AVGO (14.19 sh), BA (26.93 sh), COST (5.19 sh), DIS (46.06 sh), GOOGL (14.05 sh), INTC (54.41 sh), JPM (15.27 sh), LLY (4.24 sh), META (6.57 sh), MSFT (9.17 sh), NFLX (70.47 sh), NVDA (22.15 sh), TSLA (13.46 sh), UNH (13.07 sh), V (12.62 sh), WMT (43.96 sh), XOM (28.55 sh); cash $104
  - next open: AAPL 5%, AMD 5%, AMZN 5%, AVGO 5%, BA 5%, COST 5%, DIS 5%, GOOGL 5%, INTC 5%, JPM 5%, LLY 5%, META 5%, MSFT 5%, NFLX 5%, NVDA 5%, TSLA 5%, UNH 5%, V 5%, WMT 5%, XOM 5%
- **Buy & hold SPY**: SPY (128.98 sh); cash $0
  - next open: SPY 100%

## Strongest news signals

- **BA** (Boeing) news score -0.10
  - Boeing (NYSE:BA) Stock Falls 1.1% - Here's Why _(MarketBeat; words -0.34)_
  - Boeing Shares Trail the S&P 500 Despite Recovery Prospects _(www.suaralandak.co.id; words +0.00)_
  - Boeing (BA) Declines More Than Market: Some Information for Investors _(unknown; words -0.34)_
- **DIS** (Disney) news score +0.09
  - Disney stock fell 1.29%, outpacing the S&P 500’s loss _(JournalArta; words -0.57)_
  - Media Stocks 2026 Winners & Losers: Netflix and Skydance Stumble, Disney Climbs, Lionsgate and Starz Soar, and More _(IMDb; words +0.80)_
  - Disney (DIS) Stock Could Trade Near Fair Value After News _(Yahoo Finance; words +0.00)_
- **TSLA** (Tesla) news score -0.08
  - What Does Tesla (TSLA) Face From The 15 Year China Car Ban? _(unknown; words +0.00)_
  - China just handed Tesla a battery problem _(unknown; words +0.00)_
  - Elon Musk's Net Worth Surges $400 Billion in a Year, While Tesla Shareholders Lose 13% _(BigGo Finance; words +0.64)_
- **AMZN** (Amazon) news score +0.06
  - Cathie Wood’s ARK sells Amazon stock, buys Bullish and Coinbase _(Investing.com; words +0.54)_
  - Amazon.com (AMZN) Starts Delivery Robot Trials In Austin _(Yahoo Finance; words +0.00)_
  - Amazon Is the Only Hyperscaler to Beat the Nasdaq-100 in 2026 as AWS Growth Accelerates _(BigGo Finance; words +0.78)_
- **COST** (Costco) news score -0.06
  - What’s open on New Year’s Day 2027? Costco, USPS, banks, mail delivery, stock markets, restaurants, more _(NewsBreak: Local News & Alerts; words +0.00)_
  - Texas Man Credits Costco Pizza With Growing His Bank Account To 6 Figures _(BroBible; words +0.00)_
  - Is Costco open on New Year's Eve? What's open and closed Thursday _(NBC 5 Chicago; words +0.00)_
- **NVDA** (Nvidia) news score -0.06
  - Memory Wins Despite Halved Stock Prices as Nvidia Falls and Apple Rises _(조선일보; words +0.38)_
  - Nvidia stock forecast 2027: Can AI chip demand drive a 47% NVDA rally and restore its $5 trillion market c _(The Economic Times; words +0.46)_
  - Broadcom, Marvell or Google? Michael Burry Picks a Winner on Nvidia’s Fall _(unknown; words -0.34)_

See `docs/index.html` for the chart and full tables.
