# Paper trading report

_Through the close on **2026-11-27**. Every account started with $100,000 of fake money. This file is rewritten by every run._

| Strategy | Equity | Return | vs SPY | vs equal weight | Max drawdown | Trades | Hit rate | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| FinBERT reads the news (free AI) | $97,486 | -2.51% | +3.55% | +3.34% | -8.23% | 46 | 51.7% ± 4.3 (507) | Too early to tell (32/60 days) |
| Hybrid (news + momentum) | $100,215 | +0.22% | +6.28% | +6.07% | -4.65% | 26 | 50.2% ± 4.2 (534) | Too early to tell (32/60 days) |
| News (word-list sentiment) | $105,900 | +5.90% | +11.96% | +11.75% | -5.49% | 30 | 49.3% ± 5.2 (355) | Too early to tell (32/60 days) |
| Momentum (prices only) | $99,604 | -0.40% | +5.66% | +5.46% | -4.65% | 23 | 48.7% ± 4.0 (591) | Too early to tell (32/60 days) |
| Equal weight, whole list | $94,148 | -5.85% | +0.21% | – | -10.94% | 26 | – |  |
| Buy & hold SPY | $93,940 | -6.06% | – | – | -11.03% | 1 | – |  |

**Hit rate** is the share of up/down calls that were right, ± its 95% margin of error, with the number of graded calls in brackets. The **baseline** is the hit rate of always guessing the more common direction, never below 50%. No verdict is given before 60 graded trading days: calls on the same day move together, so a few weeks of good calls can be one lucky market move.

**vs equal weight** is the fairer yardstick: the list is today's biggest companies, picked with hindsight, so simply holding all of them has beaten SPY by a wide margin in the past (see `research/RESULTS.md`). A strategy has to beat that to show skill.

## Prediction quality

| Strategy | Graded calls | Hit rate | Baseline | Avg. edge per call | Rank IC (days) |
|---|---:|---:|---:|---:|---:|
| FinBERT reads the news (free AI) | 507 | 51.7% | 52.3% | +2.2 bp | +0.042 (32) |
| Hybrid (news + momentum) | 534 | 50.2% | 52.1% | +7.2 bp | +0.035 (32) |
| News (word-list sentiment) | 355 | 49.3% | 52.4% | -4.7 bp | +0.022 (32) |
| Momentum (prices only) | 591 | 48.7% | 50.8% | -3.6 bp | +0.035 (32) |

*Baseline*: the hit rate of always calling whichever direction those stocks moved more often (in hindsight, so it is a tough bar). *Edge*: average next-day return in the called direction, in basis points. *Rank IC*: daily rank correlation between scores and next-day returns across all stocks, averaged; above about 0.03 sustained is useful.

## Holdings and next orders

- **FinBERT reads the news (free AI)**: BA (109.03 sh), DIS (157.02 sh), LLY (13.54 sh), V (46.81 sh), WMT (152.59 sh); cash $0
  - next open: BA 20%, COST 20%, DIS 20%, LLY 20%, WMT 20%
- **Hybrid (news + momentum)**: COST (18.52 sh), DIS (163.72 sh), LLY (13.26 sh), V (45.78 sh), WMT (157.18 sh); cash $0
  - next open: COST 20%, DIS 20%, LLY 20%, V 20%, WMT 20%
- **News (word-list sentiment)**: DIS (172.58 sh), WMT (168.69 sh); cash $61,483
  - next open: DIS 20%, WMT 20%
- **Momentum (prices only)**: AAPL (52.40 sh), COST (18.95 sh), DIS (170.08 sh), LLY (13.07 sh), WMT (147.22 sh); cash $569
  - next open: AAPL 20%, COST 20%, DIS 20%, LLY 20%, WMT 20%
- **Equal weight, whole list**: AAPL (14.50 sh), AMD (8.48 sh), AMZN (19.37 sh), AVGO (14.19 sh), BA (26.93 sh), COST (5.19 sh), DIS (46.06 sh), GOOGL (14.05 sh), INTC (54.41 sh), JPM (15.27 sh), LLY (4.24 sh), META (6.57 sh), MSFT (9.17 sh), NFLX (70.47 sh), NVDA (22.15 sh), TSLA (13.46 sh), UNH (13.07 sh), V (12.62 sh), WMT (43.96 sh), XOM (28.55 sh); cash $0
  - next open: AAPL 5%, AMD 5%, AMZN 5%, AVGO 5%, BA 5%, COST 5%, DIS 5%, GOOGL 5%, INTC 5%, JPM 5%, LLY 5%, META 5%, MSFT 5%, NFLX 5%, NVDA 5%, TSLA 5%, UNH 5%, V 5%, WMT 5%, XOM 5%
- **Buy & hold SPY**: SPY (128.98 sh); cash $0
  - next open: SPY 100%

## Strongest news signals

- **DIS** (Disney) news score +0.21
  - Disney Flops at Holiday Box Office. Movie Studios Are Still Eyeing a Record Year. _(unknown; words +0.38)_
  - DIS vs FUN stock comparison - side by side _(Quantisnow; words +0.00)_
  - Disney's fiscal 2026 revenue and profits rise; dividend up 33%, $9B buybacks boost shareholder value. _(Pluang; words +0.57)_
- **LLY** (Eli Lilly) news score +0.15
  - One Eli Lilly Drug Is “Outselling the Top AI Lab on the Planet.” And It Actually Makes Money _(TIKR.com; words +0.00)_
  - Biotech Loses Ground In November’s Market Slide — These 5 Stocks Bucked The Selloff As Lilly, AbbVie And Amgen Fell _(Stocktwits; words -0.87)_
  - Eli Lilly's oncology pipeline growth boosts fut... _(Pluang; words +0.50)_
- **WMT** (Walmart) news score +0.12
  - Walmart price-to-earnings ratio rises to 50 while shares climb, Dave Collum notes _(Traders Union; words +0.60)_
  - What Could Walmart (WMT) Gain From Adding Joe Creed To Its Board? _(unknown; words +0.34)_
  - Amazon bets on AI growth while Walmart focuses on retail stability and dividends. _(Pluang; words +0.24)_
- **INTC** (Intel) news score +0.11
  - Intel Stock $57.40: Down 12.7% in November Into Month-End _(FinanceFeeds; words +0.00)_
  - Intel (INTC) Stock Trades Below Fair Value After Its 46% Rise _(Simply Wall St; words +0.34)_
  - Aspex Management HK Ltd Makes New $109.51 Million Investment in Intel Corporation $INTC _(MarketBeat; words +0.00)_
- **BA** (Boeing) news score +0.11
  - Boeing (BA) Is Poised To Win Most Of A Major Long Range Jet Order _(unknown; words +0.29)_
  - 760,000 Shares of The Boeing Company $BA Purchased by Appaloosa LP _(MarketBeat; words +0.00)_
  - Boeing (BA) Could Be 5% Above Fair Value After Fresh Contract Wins _(Simply Wall St; words +0.38)_
- **TSLA** (Tesla) news score +0.11
  - Dow Jones Futures Rise After Big Market Rally. SpaceX-Tesla Merger Seen Close. _(unknown; words +0.69)_
  - SpaceX, Tesla Evaluate All-Stock Merger Valued at $3.4 Trillion _(www.tokenpost.com; words +0.00)_
  - If SpaceX Buys Tesla at a 30% Premium, a $10,000 Tesla Stake Would Turn Into This Many SpaceX Shares _(unknown; words +0.00)_

See `docs/index.html` for the chart and full tables.
