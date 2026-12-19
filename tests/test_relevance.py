"""Headline filtering, checked against real headlines from the first live run."""

import pytest

from papertrader.news import Headline, classify, filter_relevant, name_patterns

ALIASES = {
    "AAPL": ["Apple", "iPhone"], "BA": ["Boeing"], "COST": ["Costco"], "V": ["Visa"],
    "GOOGL": ["Alphabet", "Google", "GOOG"], "UNH": ["UnitedHealth"], "NVDA": ["Nvidia"],
    "JPM": ["JPMorgan", "JPMorgan Chase"], "META": ["Meta", "Meta Platforms"],
}


def kind(ticker, title):
    return classify(title, ticker, name_patterns(ticker, ALIASES[ticker]))


@pytest.mark.parametrize("ticker,title", [
    ("UNH", "Is Oscar Health Stock a Buy as Growth Surges but Valuation Stays Rich?"),
    ("NVDA", "Why BigBear.ai Stock Soared as Much as 11.7% Today"),
    ("JPM", "Stock Market Today: Nasdaq-100 Trims Losses; Cheesecake Factory Breaks Out"),
    ("COST", "Kroger to cut 3K corporate jobs over the next 3 years"),
    ("COST", "The cost of AI chips keeps rising"),  # "cost" is not the ticker COST
    ("V", "Stocks rally as V-shaped recovery takes hold"),
])
def test_offtopic(ticker, title):
    assert kind(ticker, title) == "offtopic"


@pytest.mark.parametrize("ticker,title", [
    ("BA", "The Boeing Company $BA Stock Position Increased by NorthCrest Asset Manangement LLC"),
    ("COST", "NorthCrest Asset Manangement LLC Purchases 3,958 Shares of Costco Wholesale Corporation $COST"),
    ("META", "Meta Platforms, Inc. $META Shares Sold by Ring Mountain Capital LLC"),
    ("COST", "1,350 Costco Wholesale Corporation $COST Shares Acquired by First County Bank CT"),
    ("JPM", "JPMorgan Chase, Goldman, Micron, J&J, UnitedHealth, and More Stocks That Explain Today's Market"),
    ("GOOGL", "Alphabet Inc. Tokenized Stock (Coinbase) price today, GOOGLc to USD live price"),
])
def test_junk(ticker, title):
    assert kind(ticker, title) == "junk"


@pytest.mark.parametrize("ticker,title", [
    ("BA", "Boeing vs. Lockheed Martin: Which Aerospace Stock Is a Better Buy in 2026?"),
    ("AAPL", "What Would Weak iPhone Demand Do To Apple Stock?"),
    ("UNH", "UnitedHealth (UNH) Stock Trades Up, Here Is Why"),
])
def test_opinion(ticker, title):
    assert kind(ticker, title) == "opinion"


@pytest.mark.parametrize("ticker,title", [
    ("V", "Visa (V) Gains Approval for China Bank Card Clearing Operation, Shares Rise Premarket"),
    ("BA", "Bernstein cuts target for Boeing stock from USD 298 to USD 278"),
    ("COST", "Costco (COST) Posts Strong Q4 Results Amid Valuation Debate"),
    ("GOOGL", "Google wins dismissal of ad-tech lawsuit"),
    ("NVDA", "INTC, AMD, NVDA: Chip Stocks Jump Premarket"),
    ("AAPL", "Apple (NASDAQ:AAPL) Stock Rises as New US$299 AI Home Device Takes Aim at Amazon"),
])
def test_news(ticker, title):
    assert kind(ticker, title) == "news"


def test_filter_relevant_sets_kind_and_counts():
    hs = [
        Headline("1", "BA", "Boeing vs. Airbus: which is the better buy?", "2026-10-13T12:00:00+00:00"),
        Headline("2", "BA", "Boeing reports 161 deliveries", "2026-10-13T12:00:00+00:00"),
        Headline("3", "BA", "GE Aerospace raises guidance", "2026-10-13T12:00:00+00:00"),
    ]
    kept, counts = filter_relevant(hs, {"BA": ["Boeing"]})
    assert [h.kind for h in kept] == ["opinion", "news"]
    assert counts == {"opinion": 1, "news": 1, "offtopic": 1}


# Oct 17-23 2026: 113 of JPM's 370 headlines were JPMorgan's analysts rating other companies.
@pytest.mark.parametrize("title", [
    "JPMorgan cuts target for Nucor stock to USD 296.00",
    "Intel Stock Jumps After JPMorgan Upgrade on AI Demand",
    "How Investors Are Reacting To Eastman Chemical (EMN) JPMorgan Downgrade",
    "JPMorgan upgrades Kumba Iron Ore stock to Overweight at ZAR 300.00",
    "Goldman Sachs stock: JPMorgan raises target for Goldman Sachs stock from USD 955.00 to USD 970.00",
    "CRWV Stock Gets JPMorgan Upgrade Despite 'Lackluster' Share Performance",
    # Oct 24-31: formats the first rule missed, which let 394 of the bank's stored headlines through
    "Southwest Gas stock: JPMorgan cuts Southwest Gas stock target to USD 101.00",
    "XPENG (NYSE:XPEV) Stock Price Target Cut by JPMorgan Chase & Co.",
    "JPMorgan Chase & Co. Forecasts Strong Price Appreciation for Honeywell International (NASDAQ:HON) Stock",
    "Cadence Design Systems (NASDAQ:CDNS) Stock Price Expected to Rise, JPMorgan Chase & Co. Analyst Says",
    "Kaiser Aluminum upgraded at J.P. Morgan following post-earnings weakness",
    "JPMorgan starts Palantir at Overweight, calls it a disruptive AI leader",
    "Unitree Stock Surges 65% in Seven Trading Days as JPMorgan Turns Bullish",
    "JPMorgan Sees 13% Downside for Intel Stock - Intel (NASDAQ:INTC)",
    "PayPal (NASDAQ: PYPL) stock forecast: JPMorgan sees $65, Barclays cuts to $53 after Q3 earnings",
    "Alphabet Stock Can Soar 22%, J.P. Morgan Says. Why Google Can Defy AI Fears.",
    "Jamie Dimon Hated Bitcoin: JPMorgan Now Expects BTC to Beat Stocks and Gold",
    "JPMorgan Strategists See Bond Stability Boosting Stock Market",
    "Precision Trading with Jpmorgan Active Value Etf (JAVA) Risk Zones",
])
def test_bank_research_on_other_companies_is_not_bank_news(title):
    assert kind("JPM", title) == "offtopic"


@pytest.mark.parametrize("title", [
    "JPMorgan Chase beats estimates as trading revenue jumps",
    "Wells Fargo upgrades JPMorgan to overweight",
    "JPMorgan shares slip after Dimon warns on credit",
    "Barclays raises target for JPMorgan Chase stock to USD 425.00",
    "JPMorgan Chase & Co. (NYSE:JPM) Shares Climb 1.1% on Analyst Upgrade",
    "JPMorgan Q3 2026 earnings miss analyst estimates",
    "JPMorgan profit rises 6% but misses third-quarter forecasts",
    "JPMorgan Stocks Rise After Buy Upgrade as Credit Costs Face Scrutiny",
    "JPMorgan's Dimon Sees Benefits From AI, Warns of Risks",
    "JPMorgan Sees Deal Delays, Not Cancellations, During Market Uncertainty",
    "JPMorgan to fund $10 billion lending program",
])
def test_news_about_the_bank_itself_is_kept(title):
    assert kind("JPM", title) == "news"
    assert kind("NVDA", "Nvidia stock rises after JPMorgan upgrade") == "news"   # still news for the rated stock


# Real headlines from Nov 28-Dec 5 2026.
@pytest.mark.parametrize("ticker,title", [
    ("GOOGL", "GOOGL CLASS ACTION DEADLINE TONIGHT: Faruqi & Faruqi, LLP Reminds Alphabet Investors of Securities "
              "Class Action Lawsuit Deadline on December 1"),
    ("GOOGL", "Alphabet, Inc. (NASDAQ: GOOG) SHAREHOLDER ALERT: Investors With Losses May Seek to Lead the Class Action "
              "in Alphabet, Inc. Securities Litigation"),
    ("GOOGL", "Alphabet Inc. (GOOGL) Shareholders Who Lost Money Have Opportunity to Lead Securities Fraud Lawsuit"),
    ("BA", "The Boeing Company (NYSE: BA) Investors: Kaplan Fox Files Securities Class Action and Announces Opportunity "
           "for Investors With Substantial Losses to Lead the Boeing Class Action Lawsuit"),
])
def test_law_firm_ads_are_junk(ticker, title):
    assert kind(ticker, title) == "junk"


def test_a_lawsuit_report_is_still_news():
    assert kind("GOOGL", "Class action lawsuit filed against Alphabet over ad tracking") == "news"
    assert kind("BA", "Boeing faces securities fraud probe after FAA delays 737 MAX 10") == "news"


@pytest.mark.parametrize("ticker,title", [
    ("META", "Trump Media Rises 9% After Retiring $883.5 Million in Notes Ahead of TAE Merger Vote; Rumble Gains 4%, "
             "Meta Holds Steady"),
    ("NVDA", "Intel and AMD Drop 3% as Rotation Out of AI Chip Stocks Continues; NVIDIA Holds Steady"),
])
def test_company_listed_as_holding_steady_is_not_its_news(ticker, title):
    assert kind(ticker, title) == "offtopic"


@pytest.mark.parametrize("title", [
    "JPMorgan Drops Stark Warning on Adidas, Puma Stocks",
    "JPMorgan warns of Korean market volatility as chip margins face decline",
])
def test_bank_warnings_about_others_are_not_bank_news(title):
    assert kind("JPM", title) == "offtopic"


# Real headlines from Dec 6-12 2026.
@pytest.mark.parametrize("ticker,title", [
    ("GOOGL", "ROSEN, A LEADING LAW FIRM, Encourages Alphabet Inc. Investors to Secure Counsel in Securities Class "
              "Action - GOOGL, GOOG"),
    ("NVDA", "Dow Jones Futures: Micron, Nvidia Lead AI Trade Lower; Apple, Meta Rally Near Buy Points"),
    ("NVDA", "Dow Jones Soars 1,132 Points As Amazon, Tesla Rally, But Nvidia Dives; CPI Inflation Report Next"),
    ("META", "Stock Market Week: Chips, AI Sector Dive But Other Sectors Healthy; SpaceX, Tesla, Meta In Focus"),
])
def test_more_ads_and_market_wraps_are_junk(ticker, title):
    assert kind(ticker, title) == "junk"


@pytest.mark.parametrize("ticker,title", [
    ("JPM", "J.P. Morgan turns cautious on Renk as battlefield technology shifts; stock down 5%"),
    ("JPM", "JPMorgan Global Markets Emerging Income Trust (LSE:JEMI) Extends Its Market Narrative With treasury share "
            "activity"),
    ("COST", "Post Recalls 22 Cereals Sold at Walmart, Aldi and Costco, Stock Falls"),
])
def test_research_funds_and_retail_bystanders_are_offtopic(ticker, title):
    assert kind(ticker, title) == "offtopic"


def test_a_retailers_own_recall_is_news():
    assert kind("COST", "Costco recalls Kirkland Signature cold brew over packaging defect") == "news"


# Real headlines from Dec 13-19 2026.
def test_lead_the_case_ads_are_junk():
    assert kind("BA", "A securities fraud class action against Boeing sets a Feb. 2, 2027 deadline for investors "
                      "seeking to lead the case.") == "junk"


@pytest.mark.parametrize("title", [
    "Dave Ramsey Warns About Sports Betting as JPMorgan Report Links Legalization to 25% Higher Bankruptcy Risk",
    "The Dow Plunged 3,000 Points in 4 Days. JPMorgan Warns the Fed Could Make It Worse. Here's What to Do Now.",
    "JPMorgan Warns the K-Shaped US Economy Could Spark a Broader Macro Shock",
])
def test_bank_research_and_macro_calls_are_not_bank_news(title):
    assert kind("JPM", title) == "offtopic"


def test_the_banks_own_profits_are_its_news():
    assert kind("JPM", "JPMorgan Chase Earned a Profit in Both 2008 and 2009. History Says That's the Bank to Own If a "
                       "Recession Hits.") in ("news", "opinion")
