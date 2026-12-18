# Paper trading report

_Through the close on **2026-12-17**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $97,621 | -2.38% | +4.87% | +4.86% | -8.23% | 64 | 52.6% ± 3.8 (677) | Too early to tell (43/60 days) |
| Hybrid (news + momentum) | $95,177 | -4.82% | +2.42% | +2.41% | -5.45% | 29 | 50.1% ± 3.7 (719) | Too early to tell (43/60 days) |
| News (word-list sentiment) | $99,771 | -0.23% | +7.02% | +7.01% | -6.76% | 38 | 50.5% ± 4.5 (473) | Too early to tell (43/60 days) |
| Momentum (prices only) | $93,877 | -6.12% | +1.12% | +1.11% | -6.12% | 28 | 48.2% ± 3.5 (796) | Too early to tell (43/60 days) |
| Equal weight, whole list | $92,763 | -7.24% | +0.01% | – | -10.95% | 26 | – |  |
| Buy & hold SPY | $92,755 | -7.24% | – | – | -11.19% | 1 | – |  |

**Hit rate** is the share of up/down calls that were right, ± its 95% margin of error, with the number of graded calls in brackets. The **baseline** is the hit rate of always guessing the more common direction, never below 50%. No verdict is given before 60 graded trading days: calls on the same day move together, so a few weeks of good calls can be one lucky market move.

**vs equal weight** is the fairer yardstick: the list is today's biggest companies, picked with hindsight, so simply holding all of them has beaten SPY by a wide margin in the past (see `research/RESULTS.md`). A strategy has to beat that to show skill.

## Prediction quality

| Strategy | Graded calls | Hit rate | Baseline | Avg. edge per call | Rank IC (days) |
|---|---:|---:|---:|---:|---:|
| FinBERT reads the news (free AI) | 677 | 52.6% | 52.1% | +14.9 bp | +0.071 (43) |
| Hybrid (news + momentum) | 719 | 50.1% | 52.7% | +5.2 bp | +0.038 (43) |
| News (word-list sentiment) | 473 | 50.5% | 51.6% | +9.3 bp | +0.056 (43) |
| Momentum (prices only) | 796 | 48.2% | 51.3% | -9.1 bp | +0.027 (43) |

*Baseline*: the hit rate of always calling whichever direction those stocks moved more often (in hindsight, so it is a tough bar). *Edge*: average next-day return in the called direction, in basis points. *Rank IC*: daily rank correlation between scores and next-day returns across all stocks, averaged; above about 0.03 sustained is useful.

## Holdings and next orders

- **FinBERT reads the news (free AI)**: AMZN (75.14 sh), AVGO (55.88 sh), LLY (13.54 sh), TSLA (51.32 sh), V (43.47 sh); cash $737
  - next open: AMZN 20%, AVGO 20%, LLY 20%, TSLA 20%, V 20%
- **Hybrid (news + momentum)**: DIS (148.75 sh), LLY (13.26 sh), V (45.78 sh); cash $39,413
  - next open: AVGO 20%, DIS 20%, LLY 20%, V 20%
- **News (word-list sentiment)**: COST (19.11 sh), DIS (155.80 sh), LLY (14.55 sh); cash $41,328
  - next open: DIS 20%, INTC 20%, LLY 20%
- **Momentum (prices only)**: DIS (153.84 sh), LLY (13.07 sh), V (45.79 sh); cash $37,718
  - next open: DIS 20%, LLY 20%, V 20%
- **Equal weight, whole list**: AAPL (14.50 sh), AMD (8.48 sh), AMZN (19.37 sh), AVGO (14.19 sh), BA (26.93 sh), COST (5.19 sh), DIS (46.06 sh), GOOGL (14.05 sh), INTC (54.41 sh), JPM (15.27 sh), LLY (4.24 sh), META (6.57 sh), MSFT (9.17 sh), NFLX (70.47 sh), NVDA (22.15 sh), TSLA (13.46 sh), UNH (13.07 sh), V (12.62 sh), WMT (43.96 sh), XOM (28.55 sh); cash $94
  - next open: AAPL 5%, AMD 5%, AMZN 5%, AVGO 5%, BA 5%, COST 5%, DIS 5%, GOOGL 5%, INTC 5%, JPM 5%, LLY 5%, META 5%, MSFT 5%, NFLX 5%, NVDA 5%, TSLA 5%, UNH 5%, V 5%, WMT 5%, XOM 5%
- **Buy & hold SPY**: SPY (128.98 sh); cash $0
  - next open: SPY 100%

## Strongest news signals

- **INTC** (Intel) news score +0.18
  - Nvidia Sold $6.5 Billion of Intel Stock and Bought More SpaceX Stock. Here’s Which One I’d Buy. _(unknown; words +0.00)_
  - Cloudflare CEO Thomas Seifert Just Delivered Great News for Intel, AMD, and Arm _(unknown; words +0.00)_
  - Intel (NASDAQ:INTC) Stock Jumps 9.2% - Should You Buy? _(MarketBeat; words +0.46)_
- **AMD** (AMD) news score +0.14
  - AMD executive Norrod sold $4.17M of shares (Form 4) _(Quantisnow; words +0.00)_
  - Advanced Micro Devices (AMD) CEO Su sold 40,000 shares for $16.4M at an average $410.88 under a 10b5-1 plan _(Quantisnow; words +0.00)_
  - Cloudflare CEO Thomas Seifert Just Delivered Great News for Intel, AMD, and Arm _(unknown; words +0.00)_
- **AVGO** (Broadcom) news score +0.13
  - If You Buy Broadcom (AVGO) Stock Below $400 Per Share, Could It Make You a Millionaire? _(The Globe and Mail; words +0.00)_
  - Anthropic Will Be “$60 Billion for Broadcom Alone” by Fiscal 2028, per Stephanie Link. Time to Buy Broadcom? _(TIKR.com; words +0.00)_
  - Broadcom Stock Could Extend Rebound Into 2027 _(Forbes; words +0.38)_
- **LLY** (Eli Lilly) news score +0.13
  - NVO Stock Advances After-Hours On Glemway FDA Nod, Intensifying Obesity Market Share Fight With Lilly _(unknown; words +0.00)_
  - Novo gets US approval for next-gen obesity drug in race with Lilly _(Reuters; words +0.46)_
  - 2 Weight-Loss Drug Stocks to Buy That Aren't Eli Lilly or Novo Nordisk _(unknown; words +0.00)_
- **BA** (Boeing) news score -0.10
  - Does Boeing (BA) Trade At A Discount As Orders Clash With Delays? _(Simply Wall St; words -0.38)_
  - Boeing (NYSE:BA) Shares Up 1.2% - Should You Buy? _(MarketBeat; words +0.00)_
  - Boeing (BA) Increases Yet Falls Behind Market: What Investors Need to Know _(unknown; words -0.34)_
- **TSLA** (Tesla) news score +0.10
  - Musk Promises 2027 “Will Be Even Wilder.” Tesla’s Robotaxi Now Has to Show Up in Its Revenue _(TIKR.com; words +0.00)_
  - Musk: “Tesla Has Superhuman Vision.” A Robotaxi Crash in Round Rock Gives Tesla Bears an Opening _(TIKR.com; words -0.76)_
  - Tesla Stock Is Down 18% in 2026. Europe Could Help in 2027. _(unknown; words +0.00)_

See `docs/index.html` for the chart and full tables.
