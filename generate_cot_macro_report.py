import csv
import re
from datetime import date
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path("C:/Users/patri/Desktop/COT and News")
WATCHLIST = ROOT / "🌞Futures.txt"
OUTPUT = ROOT
COT_FILE = ROOT / "deafut_latest.txt"
DX_FILE = ROOT / "deanybtsf_latest.htm"
REPORT_DATE = date(2026, 5, 23)
PDF_PATH = OUTPUT / f"COT_Macro_Asset_Report_{REPORT_DATE.isoformat()}.pdf"


SYMBOL_MAP = {
    "CME_MINI:NQ1!": ("Indices", "NASDAQ-100 Consolidated - CHICAGO MERCANTILE EXCHANGE"),
    "CME_MINI:MNQ1!": ("Indices", "NASDAQ-100 Consolidated - CHICAGO MERCANTILE EXCHANGE"),
    "CME_MINI:ES1!": ("Indices", "S&P 500 Consolidated - CHICAGO MERCANTILE EXCHANGE"),
    "CME_MINI:MES1!": ("Indices", "S&P 500 Consolidated - CHICAGO MERCANTILE EXCHANGE"),
    "CBOT_MINI:YM1!": ("Indices", "DJIA Consolidated - CHICAGO BOARD OF TRADE"),
    "CBOT_MINI:MYM1!": ("Indices", "DJIA Consolidated - CHICAGO BOARD OF TRADE"),
    "CME_MINI:RTY1!": ("Indices", "RUSSELL E-MINI - CHICAGO MERCANTILE EXCHANGE"),
    "CME:NKD1!": ("Indices", "NIKKEI STOCK AVERAGE YEN DENOM - CHICAGO MERCANTILE EXCHANGE"),
    "NYMEX:CL1!": ("Energies & Metals", "WTI FINANCIAL CRUDE OIL - NEW YORK MERCANTILE EXCHANGE"),
    "NYMEX:NG1!": ("Energies & Metals", "NAT GAS NYME - NEW YORK MERCANTILE EXCHANGE"),
    "COMEX:SI1!": ("Energies & Metals", "SILVER - COMMODITY EXCHANGE INC."),
    "COMEX:GC1!": ("Energies & Metals", "GOLD - COMMODITY EXCHANGE INC."),
    "COMEX_MINI:MGC1!": ("Energies & Metals", "GOLD - COMMODITY EXCHANGE INC."),
    "NYMEX:PA1!": ("Energies & Metals", "PALLADIUM - NEW YORK MERCANTILE EXCHANGE"),
    "NYMEX:PL1!": ("Energies & Metals", "PLATINUM - NEW YORK MERCANTILE EXCHANGE"),
    "COMEX:HG1!": ("Energies & Metals", "COPPER- #1 - COMMODITY EXCHANGE INC."),
    "ICEUS:DX1!": ("Forex", "USD INDEX - ICE FUTURES U.S."),
    "CME:6A1!": ("Forex", "AUSTRALIAN DOLLAR - CHICAGO MERCANTILE EXCHANGE"),
    "CME:6B1!": ("Forex", "BRITISH POUND - CHICAGO MERCANTILE EXCHANGE"),
    "CME:6C1!": ("Forex", "CANADIAN DOLLAR - CHICAGO MERCANTILE EXCHANGE"),
    "CME:6E1!": ("Forex", "EURO FX - CHICAGO MERCANTILE EXCHANGE"),
    "CME:6J1!": ("Forex", "JAPANESE YEN - CHICAGO MERCANTILE EXCHANGE"),
    "CME:6L1!": ("Forex", "BRAZILIAN REAL - CHICAGO MERCANTILE EXCHANGE"),
    "CME:6M1!": ("Forex", "MEXICAN PESO - CHICAGO MERCANTILE EXCHANGE"),
    "CME:6N1!": ("Forex", "NZ DOLLAR - CHICAGO MERCANTILE EXCHANGE"),
    "CME:6S1!": ("Forex", "SWISS FRANC - CHICAGO MERCANTILE EXCHANGE"),
    "CBOT:ZF1!": ("Interest Rates", "UST 5Y NOTE - CHICAGO BOARD OF TRADE"),
    "CBOT:ZN1!": ("Interest Rates", "UST 10Y NOTE - CHICAGO BOARD OF TRADE"),
    "CBOT:ZB1!": ("Interest Rates", "UST BOND - CHICAGO BOARD OF TRADE"),
    "CBOT:ZW1!": ("Agriculturals", "WHEAT-SRW - CHICAGO BOARD OF TRADE"),
    "ICEUS:CT1!": ("Agriculturals", "COTTON NO. 2 - ICE FUTURES U.S."),
    "CBOT:ZC1!": ("Agriculturals", "CORN - CHICAGO BOARD OF TRADE"),
    "ICEUS:CC1!": ("Agriculturals", "COCOA - ICE FUTURES U.S."),
    "ICEUS:KC1!": ("Agriculturals", "COFFEE C - ICE FUTURES U.S."),
    "CBOT:ZO1!": ("Agriculturals", "OATS - CHICAGO BOARD OF TRADE"),
    "ICEUS:OJ1!": ("Agriculturals", "FRZN CONCENTRATED ORANGE JUICE - ICE FUTURES U.S."),
    "CBOT:ZR1!": ("Agriculturals", "ROUGH RICE - CHICAGO BOARD OF TRADE"),
    "CBOT:ZS1!": ("Agriculturals", "SOYBEANS - CHICAGO BOARD OF TRADE"),
    "ICEUS:SB1!": ("Agriculturals", "SUGAR NO. 11 - ICE FUTURES U.S."),
    "CME:BTC1!": ("Crypto", "BITCOIN - CHICAGO MERCANTILE EXCHANGE"),
}


NEWS = {
    "indices": "US inflation and PPI stayed firm, payroll growth slowed but did not break, and PMIs were uneven. This keeps equity upside tactical and vulnerable to hot PCE, payrolls, or hawkish Fed language.",
    "energy": "Oil has a supportive supply-risk layer from EIA balance forecasts and weekly inventory risk. Gas remains more storage/weather sensitive, with COT still pointing to heavy speculative shorts.",
    "metals": "Gold, silver, copper, and platinum still have inflation/geopolitical support, but a firmer USD and real-yield pressure make several long metals trades look crowded or fading.",
    "fx": "Hot US inflation/PPI data supports USD and rates, while COT is bearish DXY. That conflict favors selective crosses instead of a simple broad-dollar call.",
    "rates": "Sticky inflation and PPI confirm the large spec short in Treasuries. The risk is a sharp bond rally if PCE or payrolls soften enough to reprice the Fed path.",
    "ags": "USDA crop-progress and WASDE/weather risks dominate ags. Corn/soy longs are still positive but fading, while wheat improved sharply from a neutral base.",
    "crypto": "BTC COT is bullish and improving, but macro liquidity and ETF-flow tone remain the key confirmation inputs.",
}


SOURCE_LINKS = [
    ("CFTC current legacy futures-only COT file", "https://www.cftc.gov/dea/newcot/deafut.txt"),
    ("CFTC ICE futures-only report page for USD Index", "https://www.cftc.gov/dea/futures/deanybtsf.htm"),
    ("CFTC COT report notes and timing", "https://www.cftc.gov/MarketReports/CommitmentsofTraders/AbouttheCOTReports/index.htm"),
    ("BLS April 2026 Employment Situation", "https://www.bls.gov/news.release/archives/empsit_05082026.htm"),
    ("BLS April 2026 CPI", "https://www.bls.gov/news.release/cpi.htm"),
    ("BLS April 2026 PPI", "https://www.bls.gov/news.release/ppi.htm"),
    ("Axios summary of April FOMC minutes", "https://www.axios.com/2026/05/20/fed-rates-minutes-warsh"),
    ("US Census retail sales", "https://www.census.gov/retail/sales.html"),
    ("Federal Reserve industrial production", "https://www.federalreserve.gov/RELEASES/g17/current/default.htm"),
    ("S&P Global Flash US PMI May 2026", "https://www.spglobal.com/market-intelligence/en/news-insights/research/2026/05/flash-us-pmi-signals-subdued-growth-and-job-cuts-in-may-amid-price-surge"),
    ("AP gasoline/oil pressure from Iran war", "https://apnews.com/article/0e5b61be4a4c8a8a077ed5ff6f84c0ce"),
    ("AP oil volatility and Hormuz risk", "https://apnews.com/article/e7b781e8e2394be6486fa5f006e5e06e"),
    ("EIA natural gas storage", "https://www.eia.gov/naturalgas/storage/"),
    ("USDA Crop Progress May 18, 2026", "https://esmis.nal.usda.gov/sites/default/release-files/795908/prog2026.pdf"),
    ("USDA May 2026 WASDE PDF", "https://esmis.nal.usda.gov/sites/default/release-files/795903/wasde0526v2.pdf"),
    ("CoinDesk BTC ETF flows May 2026", "https://www.coindesk.com/markets/2026/05/04/the-bitcoin-etf-recovery-in-flows-is-real-it-is-just-not-complete-yet"),
    ("Federal Reserve FOMC calendars", "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm"),
    ("BLS release calendar", "https://www.bls.gov/schedule/news_release/"),
    ("BEA release schedule", "https://www.bea.gov/news/schedule"),
    ("EIA Short-Term Energy Outlook", "https://www.eia.gov/outlooks/steo/"),
    ("EIA weekly petroleum status report", "https://www.eia.gov/petroleum/supply/weekly/"),
    ("EIA natural gas weekly update", "https://www.eia.gov/naturalgas/weekly/"),
    ("USDA WASDE report", "https://www.usda.gov/oce/commodity/wasde"),
    ("USDA NASS crop progress", "https://www.nass.usda.gov/Publications/National_Crop_Progress/"),
    ("ECB monetary policy calendar", "https://www.ecb.europa.eu/press/calendars/mgcgc/html/index.en.html"),
    ("Bank of England MPC dates", "https://www.bankofengland.co.uk/monetary-policy/upcoming-mpc-dates"),
    ("Bank of Canada fixed announcement dates", "https://www.bankofcanada.ca/core-functions/monetary-policy/key-interest-rate/"),
    ("RBNZ monetary policy announcements", "https://www.rbnz.govt.nz/monetary-policy/about-monetary-policy/monetary-policy-decisions"),
]


LAST3_EVENTS = [
    (
        "2026-05-05",
        "US gasoline/oil shock intensified",
        "AP / energy markets",
        "Regular gasoline averaged about $4.48/gal, up sharply since the Iran war began; crude and refined-products inflation remained the dominant macro shock.",
        "CL, CAD, USD, rates, gold, indices, ag input costs",
        "Bullish CL and inflation breakevens; supports USD/yields, pressures bonds and rate-sensitive equity duration; raises fertilizer/freight risk for ags.",
        "Confirms bullish CL COT and bearish Treasury-price COT; complicates equity and metals longs.",
    ),
    (
        "2026-05-08",
        "US Employment Situation - April",
        "BLS",
        "Payrolls rose 115k, unemployment held 4.3%, average hourly earnings rose 0.2% m/m and 3.6% y/y.",
        "ES, NQ, RTY, YM, USD, ZF, ZN, ZB, gold, BTC",
        "Labor cooled but did not break; reduces hard-landing risk but does not give the Fed a clean easing signal.",
        "Complicates bearish equity COT; confirms short-duration/rates pressure only mildly.",
    ),
    (
        "2026-05-12",
        "US CPI - April",
        "BLS",
        "CPI rose 0.6% m/m and 3.8% y/y; core CPI rose 0.4% m/m.",
        "USD, rates, gold, silver, copper, indices, BTC",
        "Hot inflation supports USD/yields and policy hawkishness; headwind to bonds, gold, duration equities, and BTC liquidity.",
        "Confirms bearish Treasury COT; contradicts bearish DXY COT; complicates crowded gold/metals longs.",
    ),
    (
        "2026-05-12",
        "USDA WASDE - May",
        "USDA",
        "Initial 2026/27 balances pointed to tighter supplies/higher prices for several crops, with wheat, corn, rice, and cotton supply risk highlighted.",
        "ZW, ZC, ZS, ZR, CT, SB",
        "Supports wheat/corn/cotton risk premium, but large corn/soy COT longs mean confirmation should come from price and weather.",
        "Confirms wheat improvement; complicates fading corn/soy/cotton longs.",
    ),
    (
        "2026-05-13",
        "US PPI - April",
        "BLS",
        "Final-demand PPI rose 1.4% m/m; core final demand less foods, energy, and trade services rose 0.6% m/m.",
        "USD, rates, metals, indices, oil, ag freight/input costs",
        "Producer inflation shock reinforces higher-for-longer rates and margin pressure; supports USD/yields and real-asset inflation hedges selectively.",
        "Confirms bearish bond-price COT; contradicts bearish DXY COT; complicates equity and metals reads.",
    ),
    (
        "2026-05-14",
        "US retail sales - April",
        "US Census / AP",
        "Retail sales rose 0.5% m/m, slower than March but still resilient; higher gasoline costs squeezed discretionary categories.",
        "ES, RTY, YM, USD, CL, metals",
        "Resilient nominal demand is risk supportive, but energy-driven consumer squeeze caps cyclical upside.",
        "Complicates bearish index COT; supports CL inflation channel.",
    ),
    (
        "2026-05-15",
        "US industrial production - April",
        "Federal Reserve",
        "Industrial production increased 0.7% after a March decline.",
        "Copper, silver, platinum, oil, indices, USD",
        "Supports cyclical metals and industrial demand, but can keep inflation/rates pressure alive.",
        "Partly confirms copper/silver/platinum longs, but crowded long positioning remains a risk.",
    ),
    (
        "2026-05-18",
        "USDA Crop Progress",
        "USDA NASS",
        "Corn was 76% planted, soybeans 67% planted, and winter wheat condition was only 27% good/excellent.",
        "ZC, ZS, ZW, oats, rice",
        "Fast corn/soy planting is bearish supply risk; poor winter wheat condition is bullish wheat.",
        "Confirms wheat reversal watch; contradicts or complicates corn/soy longs.",
    ),
    (
        "2026-05-18",
        "Oil markets swung on Hormuz headlines",
        "AP / energy markets",
        "Brent traded near/above $109-$112 as the Iran war and Strait of Hormuz disruption kept supply risk elevated.",
        "CL, CAD, USD, rates, gold, indices",
        "Bullish crude and inflation risk; negative for bonds and consumer-sensitive equities if sustained.",
        "Confirms bullish CL COT and bearish Treasury-price COT; complicates index longs.",
    ),
    (
        "2026-05-20",
        "April FOMC minutes",
        "Federal Reserve / Axios",
        "Minutes indicated a majority saw policy firming as likely appropriate if inflation stayed persistently above 2%.",
        "USD, ZF, ZN, ZB, gold, indices, BTC, FX",
        "Hawkish relative to easing hopes; supports USD/yields, pressures bond prices and long-duration risk.",
        "Confirms bearish Treasury COT; contradicts bearish DXY COT; complicates gold/BTC/equity upside.",
    ),
    (
        "2026-05-21",
        "S&P Global Flash US PMI - May",
        "S&P Global",
        "Composite PMI held at 51.7; manufacturing strengthened while the release flagged subdued growth, job cuts, and price surge.",
        "Indices, USD, rates, copper, oil, gold",
        "Mixed: activity avoids contraction, but price pressure keeps the Fed reaction function hawkish.",
        "Complicates equities; supports selective copper/oil demand but reinforces rates risk.",
    ),
    (
        "2026-05-04 to 2026-05-22",
        "Bitcoin ETF flow recovery lost momentum",
        "CoinDesk / ETF-flow trackers",
        "US spot BTC ETFs had resumed inflows after earlier outflows, but May flow momentum was uneven and demand was not fully restored.",
        "BTC, NQ, USD liquidity",
        "ETF bid supports BTC dips, but hot inflation and hawkish Fed minutes are liquidity headwinds.",
        "Partly confirms bullish BTC COT, but macro liquidity complicates follow-through.",
    ),
    (
        "2026-05-07 to 2026-05-14",
        "EIA natural gas storage builds",
        "EIA",
        "Working gas rose to 2,205 Bcf for the week ending May 1 and 2,290 Bcf for the week ending May 8.",
        "NG",
        "Healthy shoulder-season injections are bearish unless weather demand or LNG disruptions tighten balances.",
        "Confirms bearish NG COT.",
    ),
]


EVENTS = [
    ("RBNZ OCR decision", "RBNZ", "2026-05-27 14:00 NZT / 06:00 GST", "6N, NZD crosses", "Hawkish hold/cut delay supports NZD; dovish guidance pressures NZD."),
    ("US GDP second estimate and jobless claims", "BEA/DOL", "2026-05-28 08:30 ET / 16:30 GST", "Indices, USD, rates, metals", "Stronger growth or lower claims supports yields/USD and can pressure bonds/gold."),
    ("EIA petroleum and natural gas reports", "EIA", "2026-05-28 weekly window", "CL, NG, CAD", "Crude draws support CL/CAD; gas builds pressure NG."),
    ("US Personal Income and Outlays/PCE", "BEA", "2026-05-29 08:30 ET / 16:30 GST", "All macro assets", "Hot PCE supports USD/yields, pressures indices/gold/bonds; cool PCE does the opposite."),
    ("US ISM manufacturing PMI", "ISM", "2026-06-01 10:00 ET / 18:00 GST", "Indices, USD, metals, oil", "Weak activity hurts cyclical demand; strong prices-paid can lift inflation risk."),
    ("US JOLTS job openings", "BLS", "2026-06-02 10:00 ET / 18:00 GST", "USD, rates, indices", "Hot labor demand supports yields/USD; softening supports bonds and risk duration."),
    ("US Employment Situation", "BLS", "2026-06-05 08:30 ET / 16:30 GST", "All macro assets", "Payrolls/wages are the highest-impact near-term Fed repricing risk."),
    ("Bank of Canada rate decision", "BoC", "2026-06-10 09:45 ET / 17:45 GST", "6C, CAD crosses, CL", "Dovish BoC can override oil support for CAD; hawkish guidance helps CAD."),
    ("US CPI and PPI", "BLS", "2026-06-10 and 2026-06-11 08:30 ET", "USD, rates, indices, metals", "Hot prints reinforce short-Treasury/long-USD pressure; cool prints trigger crowded-position reversals."),
    ("USDA WASDE", "USDA", "2026-06-11 12:00 ET / 20:00 GST", "ZW, ZC, ZS, SB, CT", "Yield, stock, and export revisions can dominate ag COT signals."),
    ("Central bank cluster", "Fed/BoJ/SNB/BoE", "2026-06-17 to 2026-06-19", "FX, rates, indices, metals", "Policy divergence risk for USD, JPY, CHF, GBP, gold, and equity duration."),
]


def read_symbols():
    text = WATCHLIST.read_text(encoding="utf-8-sig")
    return [part.strip() for part in text.split(",") if part.strip() and not part.startswith("###")]


def to_int(value):
    value = value.strip()
    if value in {"", "."}:
        return None
    return int(value)


def load_cot_rows():
    rows = [r for r in csv.reader(COT_FILE.open(newline="", encoding="utf-8")) if r]
    data = {}
    for row in rows:
        long = to_int(row[8])
        short = to_int(row[9])
        chg_long = to_int(row[38])
        chg_short = to_int(row[39])
        oi = to_int(row[7])
        commercial_long = to_int(row[11])
        commercial_short = to_int(row[12])
        data[row[0]] = {
            "market": row[0],
            "as_of": row[2],
            "oi": oi,
            "spec_long": long,
            "spec_short": short,
            "spec_net": long - short if long is not None and short is not None else None,
            "weekly_net_change": chg_long - chg_short if chg_long is not None and chg_short is not None else None,
            "commercial_net": commercial_long - commercial_short
            if commercial_long is not None and commercial_short is not None
            else None,
        }
    add_dx(data)
    return data


def add_dx(data):
    text = DX_FILE.read_text(encoding="utf-8", errors="ignore")
    block = text[text.find("USD INDEX - ICE FUTURES U.S."): text.find("CANOLA - ICE FUTURES U.S.")]
    as_of_match = re.search(r"POSITIONS AS OF\s+(\d{2}/\d{2}/\d{2})", block)
    oi_match = re.search(r"OPEN INTEREST:\s+([\d,]+)", block)
    lines = [line.strip() for line in block.splitlines()]
    commitments = []
    changes = []
    for idx, line in enumerate(lines):
        if line == "COMMITMENTS":
            commitments = [int(x.replace(",", "")) for x in lines[idx + 1].split()]
        if line.startswith("CHANGES FROM"):
            changes = [int(x.replace(",", "")) for x in lines[idx + 1].split()]
    long, short = commitments[0], commitments[1]
    chg_long, chg_short = changes[0], changes[1]
    data["USD INDEX - ICE FUTURES U.S."] = {
        "market": "USD INDEX - ICE FUTURES U.S.",
        "as_of": "20" + as_of_match.group(1)[6:] + "-" + as_of_match.group(1)[:2] + "-" + as_of_match.group(1)[3:5],
        "oi": int(oi_match.group(1).replace(",", "")),
        "spec_long": long,
        "spec_short": short,
        "spec_net": long - short,
        "weekly_net_change": chg_long - chg_short,
        "commercial_net": commitments[3] - commitments[4],
    }


def cot_bias(item):
    net = item["spec_net"]
    change = item["weekly_net_change"]
    if net is None:
        return "Neutral / mixed"
    if change is None:
        return "Bullish" if net > 0 else "Bearish" if net < 0 else "Neutral / mixed"
    if net > 0 and change > 0:
        return "Bullish"
    if net > 0 and change < 0:
        return "Bullish, fading"
    if net < 0 and change < 0:
        return "Bearish"
    if net < 0 and change > 0:
        return "Bearish, improving"
    return "Neutral / mixed"


def fmt_int(value):
    if value is None:
        return "n/a"
    return f"{value:,}"


def pct_net(item):
    if not item["oi"] or item["spec_net"] is None:
        return "n/a"
    return f"{item['spec_net'] / item['oi'] * 100:.1f}%"


def combined_bias(symbol, category, cot, market):
    if symbol == "CME:CNH1!":
        return ("Unresolved", "No clean CNH CFTC market in this feed.")
    b = cot_bias(cot)
    key = category.lower()
    if category == "Interest Rates":
        return ("Bearish bond price / bullish yield", NEWS["rates"])
    if "CRUDE" in market:
        return ("Bullish", NEWS["energy"])
    if "NAT GAS" in market:
        return ("Bearish", NEWS["energy"])
    if "GOLD" in market:
        return ("Bullish, crowded/fading", NEWS["metals"])
    if any(x in market for x in ["SILVER", "COPPER", "PLATINUM"]):
        return ("Bullish, fading", NEWS["metals"])
    if "PALLADIUM" in market:
        return ("Bearish", NEWS["metals"])
    if category == "Indices":
        if "NIKKEI" in market:
            return ("Bullish with BoJ risk", "COT confirms, but BoJ and yen-reversal risk complicate the setup.")
        if "DJIA" in market or "RUSSELL" in market:
            return ("Bearish", NEWS["indices"])
        return ("Neutral / bearish", NEWS["indices"])
    if category == "Forex":
        if "USD INDEX" in market:
            return ("Mixed", NEWS["fx"])
        if "AUSTRALIAN" in market or "BRAZILIAN" in market:
            return ("Bullish", NEWS["fx"])
        if "MEXICAN" in market or "EURO FX" in market:
            return ("Bullish, fading", NEWS["fx"])
        if any(x in market for x in ["BRITISH", "JAPANESE", "NZ DOLLAR", "SWISS", "CANADIAN"]):
            return ("Bearish", NEWS["fx"])
    if category == "Agriculturals":
        if "WHEAT" in market:
            return ("Bullish reversal watch", NEWS["ags"])
        if "SUGAR" in market or "ROUGH RICE" in market or "COCOA" in market:
            return ("Bearish, improving" if "SUGAR" in market or "ROUGH RICE" in market else "Bearish", NEWS["ags"])
        if "OATS" in market:
            return ("Bullish but thin", NEWS["ags"])
        return ("Bullish, fading", NEWS["ags"])
    if category == "Crypto":
        return ("Bullish", NEWS["crypto"])
    return (b, "Macro/news layer is mixed.")


def last3_asset_impact(category, market):
    if category == "Indices":
        if "NIKKEI" in market:
            return "US data were inflationary and BoJ/JPY risk remains the key external driver; weaker JPY helps NKD, but global yields and oil shock cap risk appetite."
        if "RUSSELL" in market or "DJIA" in market:
            return "Payrolls and retail sales prevented a recession read, but CPI/PPI/FOMC minutes and gasoline shock hurt rate-sensitive and consumer/cyclical breadth."
        return "AI/large-cap duration can hold better than cyclicals, but hot CPI/PPI, hawkish Fed minutes, and oil shock are clear valuation headwinds."
    if "CRUDE" in market:
        return "Iran/Hormuz headlines and elevated gasoline prices kept supply-risk premium high; recent calendar/news confirms bullish crude positioning."
    if "NAT GAS" in market:
        return "EIA storage injections to 2,205 Bcf then 2,290 Bcf confirm ample shoulder-season supply; news confirms bearish NG positioning."
    if "GOLD" in market:
        return "Geopolitical/inflation hedge demand supports gold, but CPI/PPI/FOMC minutes lifted real-yield risk; news complicates a crowded long."
    if "SILVER" in market:
        return "Industrial production and PMI manufacturing support demand, while higher real yields pressure precious-beta exposure; news is mixed."
    if "COPPER" in market:
        return "Industrial production, manufacturing PMI, grid/AI/electrification demand, and supply-risk chatter support copper, but long COT is crowded."
    if "PLATINUM" in market:
        return "Industrial activity helps, but USD/yield pressure and fading spec longs argue for confirmation before chasing."
    if "PALLADIUM" in market:
        return "Auto/industrial demand news was not strong enough to offset bearish COT; recent macro keeps palladium vulnerable."
    if category == "Interest Rates":
        return "Hot CPI/PPI and hawkish FOMC minutes support higher yields; payroll cooling is not enough to reverse the bearish bond-price setup yet."
    if category == "Forex":
        if "USD INDEX" in market:
            return "CPI/PPI/FOMC minutes support USD despite bearish DXY COT; broad dollar view is conflicted."
        if "AUSTRALIAN" in market:
            return "Cyclical metals/China-demand proxies and risk appetite help AUD, but hot US inflation and USD support are headwinds."
        if "BRITISH" in market:
            return "USD/rate support and weak GBP COT dominate; sterling needs local policy surprise to reverse."
        if "CANADIAN" in market:
            return "Oil strength supports CAD, but bearish CAD COT and BoC event risk keep the read mixed-to-bearish."
        if "EURO FX" in market:
            return "EUR COT is positive but fading; US inflation and USD yield support complicate EURUSD upside."
        if "JAPANESE" in market:
            return "JPY shorts are confirmed by yield differentials, but BoJ intervention/policy risk is a sharp reversal caveat."
        if "BRAZILIAN" in market:
            return "Carry and commodity/inflation hedge flows support BRL; positioning is very crowded."
        if "MEXICAN" in market:
            return "MXN carry remains supportive, but longs are fading and crowded into US inflation/Fed risk."
        if "NZ DOLLAR" in market:
            return "NZD COT remains deeply bearish; upcoming RBNZ risk is the main possible catalyst."
        if "SWISS" in market:
            return "CHF shorts are large and align with yield/risk-on pressure, but geopolitical shocks can trigger safe-haven squeezes."
    if category == "Agriculturals":
        if "WHEAT" in market:
            return "WASDE and Crop Progress show poor winter wheat condition, confirming the sharp weekly COT improvement."
        if "CORN" in market:
            return "WASDE supports crop risk, but fast planting progress contradicts crowded/fading corn longs."
        if "SOYBEANS" in market:
            return "Fast planting progress is a bearish supply offset to still-positive but fading soybean COT."
        if "COTTON" in market:
            return "WASDE supply risk supports cotton, but consumer/growth risk and fading crowded longs require caution."
        if "ROUGH RICE" in market:
            return "WASDE/rice balance risk matters, but COT remains bearish improving rather than outright bullish."
        if "OATS" in market:
            return "Thin market; nearest drivers are feed grain planting/weather and corn/wheat spillover."
        if "COCOA" in market:
            return "Softs remain supply/weather sensitive, but COT is bearish and recent macro does not confirm a sustained long."
        if "COFFEE" in market:
            return "Weather/supply risk keeps coffee supported, but fading positive COT warns against chasing."
        if "ORANGE" in market:
            return "OJ remains supply-sensitive; fading positive COT and thin liquidity call for confirmation."
        if "SUGAR" in market:
            return "Sugar shorts improved sharply; crude/ethanol linkage helps, but COT is still net bearish."
    if category == "Crypto":
        return "BTC ETF flows recovered but May momentum was uneven; hot inflation and hawkish Fed minutes are liquidity headwinds, partly offsetting bullish COT."
    return "No direct material news in the lookback window; use nearest macro driver and price confirmation."


def cot_confirmation(record):
    combined = record["combined"].lower()
    cot = record["cot_bias"].lower()
    if "mixed" in combined or "fading" in combined or "complicates" in record["news"].lower():
        return "Complicates"
    if "bearish" in combined and "bearish" in cot:
        return "Confirms"
    if "bullish" in combined and "bullish" in cot:
        return "Confirms"
    return "Mixed"


def build_records():
    symbols = read_symbols()
    cot_data = load_cot_rows()
    records = []
    unresolved = []
    seen = {}
    for symbol in symbols:
        if symbol == "CME:CNH1!":
            unresolved.append((symbol, "No clean CNH market in current CFTC futures-only feed."))
            continue
        mapped = SYMBOL_MAP.get(symbol)
        if not mapped:
            unresolved.append((symbol, "No mapping configured."))
            continue
        category, market = mapped
        cot = cot_data.get(market)
        if not cot:
            unresolved.append((symbol, f"Mapped market not found: {market}"))
            continue
        if market in seen:
            seen[market]["symbols"].append(symbol)
            continue
        seen[market] = {
            "symbols": [symbol],
            "category": category,
            "market": market,
            "cot": cot,
        }
    for item in seen.values():
        symbol_label = ", ".join(item["symbols"])
        combined, news = combined_bias(symbol_label, item["category"], item["cot"], item["market"])
        item.update(
            {
                "symbol": symbol_label,
                "cot_bias": cot_bias(item["cot"]),
                "combined": combined,
                "news": news,
                "last3_impact": last3_asset_impact(item["category"], item["market"]),
            }
        )
        records.append(item)
    return records, unresolved


def paragraph(text, style):
    return Paragraph(text.replace("&", "&amp;"), style)


def add_header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#555555"))
    canvas.drawString(0.55 * inch, 0.35 * inch, "COT Macro Asset Report - not financial advice; COT is delayed and requires price confirmation.")
    canvas.drawRightString(8.0 * inch, 0.35 * inch, f"Page {doc.page}")
    canvas.restoreState()


def make_pdf():
    records, unresolved = build_records()
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="TitleCenter", parent=styles["Title"], alignment=TA_CENTER, fontSize=20, leading=24, textColor=colors.HexColor("#12343b")))
    styles.add(ParagraphStyle(name="Section", parent=styles["Heading2"], fontSize=13, leading=16, textColor=colors.HexColor("#12343b"), spaceBefore=10, spaceAfter=5))
    styles.add(ParagraphStyle(name="Small", parent=styles["BodyText"], fontSize=8.2, leading=10.2))
    styles.add(ParagraphStyle(name="BodyTight", parent=styles["BodyText"], fontSize=9.3, leading=11.5))
    styles.add(ParagraphStyle(name="TableText", parent=styles["BodyText"], fontSize=7.3, leading=8.8))
    styles.add(ParagraphStyle(name="TableHead", parent=styles["TableText"], textColor=colors.white))
    doc = SimpleDocTemplate(
        str(PDF_PATH),
        pagesize=letter,
        rightMargin=0.45 * inch,
        leftMargin=0.45 * inch,
        topMargin=0.45 * inch,
        bottomMargin=0.55 * inch,
    )
    story = []
    story.append(Paragraph("COT Macro Asset Report", styles["TitleCenter"]))
    story.append(Paragraph("Weekly futures positioning, 3-week macro/news analysis, and upcoming official-release risk", styles["BodyText"]))
    story.append(Spacer(1, 0.08 * inch))

    as_of = records[0]["cot"]["as_of"]
    story.append(Paragraph(f"<b>COT report date:</b> positions as of {as_of}. Generated {REPORT_DATE.isoformat()} Asia/Dubai.", styles["BodyTight"]))
    story.append(Paragraph("<b>Last-3-weeks lookback window:</b> 2026-05-02 through 2026-05-23.", styles["BodyTight"]))
    story.append(Paragraph("<b>Executive summary:</b> The cleanest COT-confirmed bullish reads are WTI crude, AUD, BRL, Bitcoin, Nikkei, and wheat reversal risk. The cleanest bearish reads are natural gas, palladium, GBP, JPY, CHF, NZD, and bond prices/yield-sensitive duration. Gold, copper, silver, corn, soybeans, cotton, and MXN remain long but fading or crowded, so they need price confirmation rather than blind follow-through.", styles["BodyTight"]))
    story.append(Paragraph("<b>Strongest currencies:</b> BRL, AUD, MXN, EUR. <b>Weakest currencies:</b> NZD, CHF, JPY, GBP, CAD. <b>Recent calendar/news read:</b> hot CPI/PPI, hawkish Fed minutes, and oil/Hormuz risk supported USD, yields, crude, and inflation hedges while pressuring bonds and long-duration risk. <b>Major caveat:</b> US PCE/payrolls, CPI/PPI, and the mid-June central-bank cluster can unwind crowded positioning quickly.", styles["BodyTight"]))
    story.append(Spacer(1, 0.08 * inch))

    story.append(Paragraph("Last 3 Weeks Calendar/News Impact", styles["Section"]))
    timeline_rows = [[paragraph(h, styles["TableHead"]) for h in ["Date", "Event", "Source", "Fact", "Impacted", "Directional Impact", "COT Link"]]]
    for event in LAST3_EVENTS:
        timeline_rows.append([paragraph(x, styles["TableText"]) for x in event])
    timeline_table = Table(timeline_rows, colWidths=[0.62 * inch, 1.0 * inch, 0.72 * inch, 1.4 * inch, 1.1 * inch, 1.38 * inch, 1.05 * inch], repeatRows=1)
    timeline_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#12343b")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#c8d3d6")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f5f8f8")]),
        ("LEFTPADDING", (0, 0), (-1, -1), 2),
        ("RIGHTPADDING", (0, 0), (-1, -1), 2),
    ]))
    story.append(timeline_table)
    story.append(Spacer(1, 0.08 * inch))

    story.append(Paragraph("Last 3 Weeks Asset Impact Summary", styles["Section"]))
    asset_rows = [[paragraph(h, styles["TableHead"]) for h in ["Symbol", "Asset", "Last 3 Weeks News/Calendar Impact", "COT Confirmation", "Trading Read"]]]
    for r in records:
        asset_rows.append([
            paragraph(r["symbol"], styles["TableText"]),
            paragraph(r["market"].split(" - ")[0], styles["TableText"]),
            paragraph(r["last3_impact"], styles["TableText"]),
            paragraph(cot_confirmation(r), styles["TableText"]),
            paragraph(r["combined"], styles["TableText"]),
        ])
    asset_table = Table(asset_rows, colWidths=[0.9 * inch, 1.25 * inch, 2.9 * inch, 0.85 * inch, 1.3 * inch], repeatRows=1)
    asset_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#805b10")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#d6cab7")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#fbf7ef")]),
        ("LEFTPADDING", (0, 0), (-1, -1), 2),
        ("RIGHTPADDING", (0, 0), (-1, -1), 2),
    ]))
    story.append(asset_table)
    story.append(PageBreak())

    main_rows = [[paragraph(h, styles["TableHead"]) for h in ["Symbols", "Market", "COT Bias", "News Bias", "Combined Bias", "Key Reason"]]]
    for r in records:
        c = r["cot"]
        reason = f"Spec net {fmt_int(c['spec_net'])}; wk {fmt_int(c['weekly_net_change'])}; net/OI {pct_net(c)}."
        main_rows.append([
            paragraph(r["symbol"], styles["TableText"]),
            paragraph(r["market"].split(" - ")[0], styles["TableText"]),
            paragraph(r["cot_bias"], styles["TableText"]),
            paragraph(cot_confirmation(r), styles["TableText"]),
            paragraph(r["combined"], styles["TableText"]),
            paragraph(reason, styles["TableText"]),
        ])
    table = Table(main_rows, colWidths=[0.95 * inch, 1.45 * inch, 0.9 * inch, 0.75 * inch, 1.05 * inch, 2.1 * inch], repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#12343b")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#c8d3d6")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f5f8f8")]),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(table)
    story.append(Spacer(1, 0.08 * inch))

    for category in ["Indices", "Energies & Metals", "Forex", "Interest Rates", "Agriculturals", "Crypto"]:
        story.append(Paragraph(category, styles["Section"]))
        for r in [x for x in records if x["category"] == category]:
            c = r["cot"]
            story.append(Paragraph(f"<b>{r['symbol']} - {r['market'].split(' - ')[0]}</b>", styles["BodyTight"]))
            story.append(Paragraph(f"<b>COT positioning:</b> {r['cot_bias']}; non-commercial longs {fmt_int(c['spec_long'])}, shorts {fmt_int(c['spec_short'])}, net {fmt_int(c['spec_net'])}; weekly net change {fmt_int(c['weekly_net_change'])}; commercial net {fmt_int(c['commercial_net'])}.", styles["Small"]))
            story.append(Paragraph(f"<b>News/data impact:</b> {r['last3_impact']} {r['news']}", styles["Small"]))
            story.append(Paragraph(f"<b>Trading implication:</b> {r['combined']} as a 1-4 week positioning read, only with price confirmation.", styles["Small"]))
            story.append(Paragraph("<b>Risk/caveat:</b> Upcoming official releases can invalidate the positioning signal; avoid treating delayed COT as an entry trigger.", styles["Small"]))
            story.append(Spacer(1, 0.04 * inch))
        story.append(Spacer(1, 0.05 * inch))

    story.append(PageBreak())
    story.append(Paragraph("Best Bullish Setups", styles["Section"]))
    story.append(Paragraph("WTI crude; AUD futures/AUD crosses; BRL carry; Nikkei with yen-weakness confirmation; Bitcoin; wheat if price confirms the sharp weekly COT improvement.", styles["BodyTight"]))
    story.append(Paragraph("Best Bearish Setups", styles["Section"]))
    story.append(Paragraph("Natural gas, palladium, GBP, NZD, CHF, JPY, and Treasury bond prices remain the more coherent bearish reads. USDJPY bullish is the spot-FX translation of bearish JPY futures, but it is exposed to BoJ reversal risk.", styles["BodyTight"]))
    story.append(Paragraph("Crowded Trades And Reversal Risk", styles["Section"]))
    story.append(Paragraph("Crowded/caution flags: gold long, copper long, BRL long, MXN long, CHF short, NZD short, JPY short, 5Y/10Y Treasury shorts, cotton long, corn/soybean longs, and OJ/oats thin-market longs. These are not wrong, but they are vulnerable to softer US inflation/labor data, policy surprises, or weather/crop revisions.", styles["BodyTight"]))
    story.append(Paragraph("FX Cross Read", styles["Section"]))
    story.append(Paragraph("Relative COT strength favors EURGBP, EURJPY, EURCHF, AUDJPY, AUDCHF, AUDNZD, GBPNZD short, NZDJPY short, and CHFJPY long only with price confirmation. Broad DXY is mixed because COT is bearish while recent US inflation and PPI data are USD-supportive.", styles["BodyTight"]))

    story.append(Paragraph("Upcoming Official Releases To Watch", styles["Section"]))
    event_rows = [[paragraph(h, styles["TableHead"]) for h in ["Event", "Source", "Date/Time", "Impacted", "Directional Sensitivity"]]]
    for event in EVENTS:
        event_rows.append([paragraph(x, styles["TableText"]) for x in event])
    event_table = Table(event_rows, colWidths=[1.3 * inch, 0.75 * inch, 1.35 * inch, 1.2 * inch, 2.6 * inch], repeatRows=1)
    event_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#805b10")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#d6cab7")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#fbf7ef")]),
    ]))
    story.append(event_table)
    story.append(Paragraph("<b>Event Risk Summary:</b> Highest market-impact risks are US PCE, US payrolls, US CPI/PPI, EIA oil/gas reports for CL/NG/CAD, WASDE for ags, and the June central-bank cluster for USD, JPY, CHF, GBP, rates, metals, and indices.", styles["BodyTight"]))

    story.append(Paragraph("Unresolved Mappings", styles["Section"]))
    if unresolved:
        for sym, reason in unresolved:
            story.append(Paragraph(f"{sym}: {reason}", styles["BodyTight"]))
    else:
        story.append(Paragraph("None.", styles["BodyTight"]))

    story.append(Paragraph("Sources", styles["Section"]))
    for label, url in SOURCE_LINKS:
        story.append(Paragraph(f"{label}: {url}", styles["Small"]))
    story.append(Spacer(1, 0.08 * inch))
    story.append(Paragraph("<b>Disclaimer:</b> This report is not financial advice. COT data is delayed, positioning is not an entry signal, and price confirmation/risk management are required.", styles["BodyTight"]))

    doc.build(story, onFirstPage=add_header_footer, onLaterPages=add_header_footer)
    return PDF_PATH


if __name__ == "__main__":
    print(make_pdf())
