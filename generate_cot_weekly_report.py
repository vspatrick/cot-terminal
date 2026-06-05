import html
import json
import math
import re
import textwrap
from collections import OrderedDict
from datetime import date, datetime
from pathlib import Path

import pdfplumber
import requests
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import landscape, letter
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


TODAY = date(2026, 6, 1)
WATCHLIST_PATH = Path(r"C:\Users\patri\Documents\New project\🌞Futures.txt")
OUTPUT_DIR = Path(r"C:\Users\patri\Documents\New project\MotiveWave Work")
REPORT_DATE = "2026-05-26T00:00:00"
CFTC_API = "https://publicreporting.cftc.gov/resource/6dca-aqww.json"
CFTC_ICE = "https://www.cftc.gov/dea/futures/deanybtsf.htm"


SOURCE_LINKS = OrderedDict(
    [
        ("CFTC Legacy Futures Only data", "https://publicreporting.cftc.gov/Commitments-of-Traders/Legacy-Futures-Only/6dca-aqww"),
        ("CFTC ICE futures-only report", CFTC_ICE),
        ("CFTC COT report notes", "https://www.cftc.gov/MarketReports/CommitmentsofTraders/AbouttheCOTReports/index.htm"),
        ("BEA April 2026 Personal Income and Outlays/PCE", "https://www.bea.gov/news/2026/personal-income-and-outlays-april-2026"),
        ("BLS April 2026 Employment Situation", "https://www.bls.gov/news.release/empsit.html"),
        ("BLS June 2026 release calendar", "https://www.bls.gov/schedule/news_release/current_year.asp"),
        ("BLS CPI release schedule", "https://www.bls.gov/schedule/news_release/cpi.htm"),
        ("RBA monetary policy decisions", "https://www.rba.gov.au/monetary-policy/int-rate-decisions/"),
        ("RBNZ May 2026 Monetary Policy Statement", "https://www.rbnz.govt.nz/-/media/project/sites/rbnz/files/publications/monetary-policy-statements/2026/may-272605/monetary-policy-statement-may-2026.pdf"),
        ("BOJ monetary policy meeting calendar", "https://www.boj.or.jp/en/mopo/mpmsche_minu/index.htm"),
        ("ECB monetary policy decisions", "https://www.ecb.europa.eu/press/govcdec/mopo/html/index.en.html"),
        ("USDA WASDE report schedule", "https://www.usda.gov/about-usda/general-information/staff-offices/office-chief-economist/commodity-markets/wasde-report"),
        ("USDA May 2026 WASDE PDF", "https://esmis.nal.usda.gov/sites/default/release-files/795903/wasde0526v2.pdf"),
        ("USDA Crop Progress May 26 2026", "https://esmis.nal.usda.gov/sites/default/release-files/795918/prog2126.pdf"),
        ("EIA Weekly Petroleum Status Report", "https://www.eia.gov/petroleum/supply/weekly/"),
        ("EIA Weekly Natural Gas Storage Report", "https://www.eia.gov/naturalgas/storage/"),
    ]
)


MARKET_GROUPS = OrderedDict(
    [
        ("NASDAQ-100", ["NASDAQ-100 Consolidated - CHICAGO MERCANTILE EXCHANGE"]),
        ("S&P 500", ["S&P 500 Consolidated - CHICAGO MERCANTILE EXCHANGE"]),
        ("DJIA", ["DJIA Consolidated - CHICAGO BOARD OF TRADE"]),
        ("Russell 2000", ["RUSSELL E-MINI - CHICAGO MERCANTILE EXCHANGE"]),
        ("Nikkei 225 Yen", ["NIKKEI STOCK AVERAGE YEN DENOM - CHICAGO MERCANTILE EXCHANGE"]),
        ("WTI crude oil", ["WTI FINANCIAL CRUDE OIL - NEW YORK MERCANTILE EXCHANGE"]),
        ("Natural gas", ["NAT GAS NYME - NEW YORK MERCANTILE EXCHANGE"]),
        ("Silver", ["SILVER - COMMODITY EXCHANGE INC."]),
        ("Gold", ["GOLD - COMMODITY EXCHANGE INC.", "MICRO GOLD - COMMODITY EXCHANGE INC."]),
        ("Palladium", ["PALLADIUM - NEW YORK MERCANTILE EXCHANGE"]),
        ("Platinum", ["PLATINUM - NEW YORK MERCANTILE EXCHANGE"]),
        ("Copper", ["COPPER- #1 - COMMODITY EXCHANGE INC."]),
        ("USD Index", ["USD INDEX - ICE FUTURES U.S."]),
        ("Australian dollar", ["AUSTRALIAN DOLLAR - CHICAGO MERCANTILE EXCHANGE"]),
        ("British pound", ["BRITISH POUND - CHICAGO MERCANTILE EXCHANGE"]),
        ("Canadian dollar", ["CANADIAN DOLLAR - CHICAGO MERCANTILE EXCHANGE"]),
        ("Euro FX", ["EURO FX - CHICAGO MERCANTILE EXCHANGE"]),
        ("Japanese yen", ["JAPANESE YEN - CHICAGO MERCANTILE EXCHANGE"]),
        ("Brazilian real", ["BRAZILIAN REAL - CHICAGO MERCANTILE EXCHANGE"]),
        ("Mexican peso", ["MEXICAN PESO - CHICAGO MERCANTILE EXCHANGE"]),
        ("NZ dollar", ["NZ DOLLAR - CHICAGO MERCANTILE EXCHANGE"]),
        ("Swiss franc", ["SWISS FRANC - CHICAGO MERCANTILE EXCHANGE"]),
        ("5Y Treasury note", ["UST 5Y NOTE - CHICAGO BOARD OF TRADE"]),
        ("10Y Treasury note", ["UST 10Y NOTE - CHICAGO BOARD OF TRADE"]),
        ("30Y Treasury bond", ["UST BOND - CHICAGO BOARD OF TRADE"]),
        ("SRW wheat", ["WHEAT-SRW - CHICAGO BOARD OF TRADE"]),
        ("Cotton", ["COTTON NO. 2 - ICE FUTURES U.S."]),
        ("Corn", ["CORN - CHICAGO BOARD OF TRADE"]),
        ("Cocoa", ["COCOA - ICE FUTURES U.S."]),
        ("Coffee", ["COFFEE C - ICE FUTURES U.S."]),
        ("Oats", ["OATS - CHICAGO BOARD OF TRADE"]),
        ("Orange juice", ["FRZN CONCENTRATED ORANGE JUICE - ICE FUTURES U.S."]),
        ("Rough rice", ["ROUGH RICE - CHICAGO BOARD OF TRADE"]),
        ("Soybeans", ["SOYBEANS - CHICAGO BOARD OF TRADE"]),
        ("Sugar", ["SUGAR NO. 11 - ICE FUTURES U.S."]),
        ("Bitcoin", ["BITCOIN - CHICAGO MERCANTILE EXCHANGE"]),
    ]
)

SYMBOL_GROUPS = OrderedDict(
    [
        ("NQ1!, MNQ1!", "NASDAQ-100"),
        ("ES1!, MES1!", "S&P 500"),
        ("YM1!, MYM1!", "DJIA"),
        ("RTY1!", "Russell 2000"),
        ("NKD1!", "Nikkei 225 Yen"),
        ("CL1!", "WTI crude oil"),
        ("NG1!", "Natural gas"),
        ("SI1!", "Silver"),
        ("GC1!, MGC1!", "Gold"),
        ("PA1!", "Palladium"),
        ("PL1!", "Platinum"),
        ("HG1!", "Copper"),
        ("DX1!", "USD Index"),
        ("6A1!", "Australian dollar"),
        ("6B1!", "British pound"),
        ("6C1!", "Canadian dollar"),
        ("6E1!", "Euro FX"),
        ("6J1!", "Japanese yen"),
        ("6L1!", "Brazilian real"),
        ("6M1!", "Mexican peso"),
        ("6N1!", "NZ dollar"),
        ("6S1!", "Swiss franc"),
        ("ZF1!", "5Y Treasury note"),
        ("ZN1!", "10Y Treasury note"),
        ("ZB1!", "30Y Treasury bond"),
        ("ZW1!", "SRW wheat"),
        ("CT1!", "Cotton"),
        ("ZC1!", "Corn"),
        ("CC1!", "Cocoa"),
        ("KC1!", "Coffee"),
        ("ZO1!", "Oats"),
        ("OJ1!", "Orange juice"),
        ("ZR1!", "Rough rice"),
        ("ZS1!", "Soybeans"),
        ("SB1!", "Sugar"),
        ("BTC1!", "Bitcoin"),
    ]
)

UNRESOLVED = [
    "CME:CNH1! - no clean Chinese yuan/renminbi legacy futures row appeared in the current CFTC futures-only feed."
]

FX_CODES = OrderedDict(
    [
        ("EUR", "Euro FX"),
        ("GBP", "British pound"),
        ("JPY", "Japanese yen"),
        ("AUD", "Australian dollar"),
        ("CAD", "Canadian dollar"),
        ("CHF", "Swiss franc"),
        ("NZD", "NZ dollar"),
        ("USD", "USD Index"),
    ]
)

MAJOR_PAIRS = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD", "USDCHF", "NZDUSD", "DXY"]
CROSSES = [
    "EURGBP", "EURJPY", "EURCHF", "EURAUD", "EURCAD", "EURNZD",
    "GBPJPY", "GBPCHF", "GBPAUD", "GBPCAD", "GBPNZD",
    "AUDJPY", "AUDCHF", "AUDCAD", "AUDNZD",
    "CADJPY", "CADCHF",
    "NZDJPY", "NZDCHF", "NZDCAD",
    "CHFJPY",
]

NEWS_BY_MARKET = {
    "NASDAQ-100": "Hotter U.S. PCE and hawkish Fed minutes argue for rate sensitivity; labor data is the next confirmation check.",
    "S&P 500": "Macro tone is mixed: inflation/rates are a headwind, while still-positive payrolls and spending support risk appetite.",
    "DJIA": "Cyclical risk is mixed; higher inflation/rates offset steady U.S. activity.",
    "Russell 2000": "Most vulnerable to higher real-rate repricing; needs softer CPI/NFP to confirm bullish positioning.",
    "Nikkei 225 Yen": "BoJ June meeting risk and yen sensitivity complicate the COT read.",
    "WTI crude oil": "EIA weekly inventory headlines and geopolitical supply risk remain the dominant near-term driver.",
    "Natural gas": "EIA storage updates and weather demand dominate; COT is useful but price confirmation is essential.",
    "Silver": "Higher U.S. inflation and yields are a headwind; industrial/China demand can offset.",
    "Gold": "Inflation/geopolitical risk supports, but USD/yield firmness can cap upside.",
    "Palladium": "Auto/industrial demand risk and USD strength complicate any COT signal.",
    "Platinum": "Industrial demand and precious-metal beta matter; USD/yields remain the macro swing factor.",
    "Copper": "China PMI/demand and USD/yield direction are the key confirmation variables.",
    "USD Index": "April PCE and Fed minutes leaned USD supportive; upcoming payrolls and CPI are decisive.",
    "Australian dollar": "RBA hike supports AUD, but China demand data and risk sentiment must confirm.",
    "British pound": "BoE remains data-dependent; GBP positioning needs UK inflation/growth confirmation.",
    "Canadian dollar": "CAD is tied to BoC risk and crude oil tone; oil draws support CAD when confirmed by price.",
    "Euro FX": "ECB June risk and inflation trend are key; COT needs confirmation against USD strength.",
    "Japanese yen": "BoJ June meeting risk supports JPY on hawkish repricing but carry still matters.",
    "Brazilian real": "EM FX remains sensitive to USD, global rates, and commodity beta.",
    "Mexican peso": "Carry remains important, but USD/rates shocks can quickly reverse crowded peso longs.",
    "NZ dollar": "RBNZ held but projected earlier/more hikes; this is NZD supportive if risk sentiment holds.",
    "Swiss franc": "CHF is a defensive/yield-sensitive cross; SNB/event risk can override COT.",
    "5Y Treasury note": "Fed minutes and PCE keep front/intermediate yields sensitive to payrolls/CPI.",
    "10Y Treasury note": "Inflation and supply expectations dominate; futures strength implies lower-yield bias only with price confirmation.",
    "30Y Treasury bond": "Long-end is vulnerable to inflation premium and fiscal/supply concerns.",
    "SRW wheat": "USDA WASDE and weak winter wheat condition support volatility and weather premium.",
    "Cotton": "USDA crop progress/weather and China demand are the key confirmation inputs.",
    "Corn": "May WASDE started 2026/27 balance-sheet focus; crop progress and weather dominate.",
    "Cocoa": "Supply tightness remains the structural theme, but long liquidation risk is high when positioning is extended.",
    "Coffee": "Weather and crop risk dominate; COT helps identify squeeze/liquidation risk.",
    "Oats": "Thin market; treat COT with extra caution and demand price confirmation.",
    "Orange juice": "Very thin market; weather/disease supply risk can overwhelm positioning.",
    "Rough rice": "USDA cut 2026/27 rice production outlook; this supports bullish risk if price confirms.",
    "Soybeans": "USDA sees higher production and strong crush demand; weather/export demand will decide.",
    "Sugar": "WASDE/global supply and FX/energy links matter; COT is bearish while shorts remain in control.",
    "Bitcoin": "BTC COT is sensitive to macro liquidity and risk appetite; rates and USD confirmation matter most.",
}


LAST_3_WEEKS_EVENTS = [
    ["2026-05-12", "U.S. CPI for April", "BLS", "April CPI was released; next CPI is Jun. 10.", "USD, rates, gold, indices, BTC", "Hot inflation sensitivity supports USD/rates and pressures duration/risk if confirmed.", "Confirms USD/rates caution."],
    ["2026-05-12", "USDA May WASDE", "USDA", "Initial 2026/27 crop outlook; lower U.S. wheat/rice production, lower corn output, higher soybean output.", "ZW, ZC, ZR, ZS, SB", "Supports weather/supply premium in wheat/rice; mixed corn/soybeans.", "Complicates ag COT, needs weather confirmation."],
    ["2026-05-20", "FOMC minutes", "Federal Reserve", "Minutes signaled concern that persistent above-target inflation could require policy firming.", "USD, ZF, ZN, ZB, GC, equities", "Supports USD/yields; pressures bond futures, gold, and rate-sensitive equities.", "Confirms USD/rates support."],
    ["2026-05-26", "USDA Crop Progress", "USDA NASS", "Corn 86% planted, soybeans 79% planted, winter wheat 26% good/excellent.", "ZC, ZS, ZW, CT, ZO", "Fast planting is supply-friendly; poor winter wheat condition supports wheat risk premium.", "Mixed for grains."],
    ["2026-05-27", "RBNZ May MPS/OCR", "RBNZ", "OCR held at 2.25%, with projections pointing to earlier/more hikes.", "6N, NZD crosses", "Supports NZD on relative-rate repricing if risk sentiment holds.", "Confirms NZD bullish COT if net/change agree."],
    ["2026-05-28", "U.S. PCE and personal income/outlays for April", "BEA", "PCE price index +0.4% m/m, core +0.2% m/m; headline +3.8% y/y, core +3.3% y/y.", "USD, rates, GC, SI, equities, BTC", "Inflation still high enough to keep USD/rate risk alive.", "Confirms rate-sensitive caveat."],
    ["2026-05-28", "EIA weekly energy reports", "EIA", "Weekly petroleum and gas storage updates remained key volatility points.", "CL, NG, CAD, inflation assets", "Inventory draws support energy/CAD; builds pressure energy.", "Use as price-confirmation trigger."],
    ["2026-05-29", "CFTC COT release", "CFTC", "Latest positions are as of 2026-05-26.", "All mapped futures", "Positions are lagged; use for 1-4 week bias, not entries.", "Core positioning input."],
]

UPCOMING_EVENTS = [
    ["2026-06-02 10:00 ET", "JOLTS for April", "BLS", "USD, rates, equities, gold", "Labor tightness can reinforce Fed hawkishness."],
    ["2026-06-04", "ECB monetary policy decision", "ECB", "EUR, DXY, EUR crosses", "Decision and guidance can validate or reverse EUR COT strength."],
    ["2026-06-05 08:30 ET", "U.S. Employment Situation for May", "BLS", "USD, rates, gold, equities, BTC", "Strong payrolls/wages support USD/yields; weak data supports bonds/gold/risk relief."],
    ["2026-06-10 08:30 ET", "U.S. CPI for May", "BLS", "USD, rates, GC, SI, equities, BTC", "Hot CPI supports USD/yields and pressures duration/risk; soft CPI does the opposite."],
    ["2026-06-11 08:30 ET", "U.S. PPI for May", "BLS", "USD, rates, metals, equities", "Input inflation can confirm or fade CPI impulse."],
    ["2026-06-11 12:00 ET", "USDA WASDE", "USDA", "ZW, ZC, ZS, ZR, SB, KC, CC, CT", "Balance-sheet revisions can overwhelm existing COT bias."],
    ["Weekly Wed/Thu", "EIA petroleum and natural gas storage", "EIA", "CL, NG, CAD, inflation assets", "Inventory surprises are the nearest price-confirmation catalysts."],
    ["2026-06-15/16", "BoJ Monetary Policy Meeting", "BOJ", "JPY, JPY crosses, Nikkei", "Hawkish guidance supports JPY and can pressure yen-funded risk trades."],
    ["2026-06-15/16", "RBA Monetary Policy Board Meeting", "RBA", "AUD, AUD crosses, copper", "Further inflation concern supports AUD, but risk sentiment and China data still matter."],
]


def as_int(value):
    if value is None or value == "":
        return 0
    return int(str(value).replace(",", "").strip())


def as_float(value):
    if value is None or value == "":
        return 0.0
    return float(str(value).replace(",", "").strip())


def query_cftc(where, select="*", limit=5000, order=None):
    params = {"$where": where, "$limit": str(limit)}
    if select:
        params["$select"] = select
    if order:
        params["$order"] = order
    response = requests.get(CFTC_API, params=params, timeout=45)
    response.raise_for_status()
    return response.json()


def fetch_latest_rows():
    fields = ",".join(
        [
            "market_and_exchange_names",
            "report_date_as_yyyy_mm_dd",
            "open_interest_all",
            "noncomm_positions_long_all",
            "noncomm_positions_short_all",
            "comm_positions_long_all",
            "comm_positions_short_all",
            "change_in_open_interest_all",
            "change_in_noncomm_long_all",
            "change_in_noncomm_short_all",
            "change_in_comm_long_all",
            "change_in_comm_short_all",
            "pct_of_oi_noncomm_long_all",
            "pct_of_oi_noncomm_short_all",
        ]
    )
    rows = query_cftc(f"report_date_as_yyyy_mm_dd='{REPORT_DATE}'", fields, limit=5000)
    by_name = {row["market_and_exchange_names"]: row for row in rows}
    by_name["USD INDEX - ICE FUTURES U.S."] = fetch_dxy_from_ice()
    return by_name


def fetch_history_for_market(market_name):
    if market_name == "USD INDEX - ICE FUTURES U.S.":
        return []
    fields = ",".join(
        [
            "market_and_exchange_names",
            "report_date_as_yyyy_mm_dd",
            "open_interest_all",
            "noncomm_positions_long_all",
            "noncomm_positions_short_all",
            "change_in_noncomm_long_all",
            "change_in_noncomm_short_all",
        ]
    )
    where = "market_and_exchange_names='{}'".format(market_name.replace("'", "''"))
    return query_cftc(where, fields, limit=60, order="report_date_as_yyyy_mm_dd DESC")


def fetch_dxy_from_ice():
    text = requests.get(CFTC_ICE, timeout=45).text
    text = html.unescape(re.sub(r"<[^>]+>", "", text))
    marker = "USD INDEX - ICE FUTURES U.S."
    start = text.find(marker)
    if start < 0:
        raise RuntimeError("Could not find USD INDEX on ICE CFTC page")
    block = text[start : start + 1800]
    report_match = re.search(r"POSITIONS AS OF\s+(\d{2})/(\d{2})/(\d{2})", block)
    oi_match = re.search(r"OPEN INTEREST:\s+([\d,]+)", block)
    commitments = re.search(r"COMMITMENTS\s+([\d,\s-]+)\n", block)
    changes = re.search(r"CHANGES FROM.*?\)\s+([\d,\s-]+)\n", block, flags=re.S)
    if not (report_match and oi_match and commitments and changes):
        raise RuntimeError("Could not parse USD INDEX block")
    nums = [as_int(x) for x in re.findall(r"-?[\d,]+", commitments.group(1))]
    chg = [as_int(x) for x in re.findall(r"-?[\d,]+", changes.group(1))]
    mm, dd, yy = report_match.groups()
    report_date = f"20{yy}-{mm}-{dd}T00:00:00"
    return {
        "market_and_exchange_names": marker,
        "report_date_as_yyyy_mm_dd": report_date,
        "open_interest_all": str(as_int(oi_match.group(1))),
        "noncomm_positions_long_all": str(nums[0]),
        "noncomm_positions_short_all": str(nums[1]),
        "comm_positions_long_all": str(nums[3]),
        "comm_positions_short_all": str(nums[4]),
        "change_in_open_interest_all": "0",
        "change_in_noncomm_long_all": str(chg[0]),
        "change_in_noncomm_short_all": str(chg[1]),
        "change_in_comm_long_all": str(chg[3]),
        "change_in_comm_short_all": str(chg[4]),
        "pct_of_oi_noncomm_long_all": str(round(nums[0] / as_int(oi_match.group(1)) * 100, 1)),
        "pct_of_oi_noncomm_short_all": str(round(nums[1] / as_int(oi_match.group(1)) * 100, 1)),
    }


def aggregate_group(label, market_names, latest_by_name, history_by_market):
    rows = []
    missing = []
    for name in market_names:
        row = latest_by_name.get(name)
        if row:
            rows.append(row)
        else:
            missing.append(name)
    if not rows:
        return None
    oi = sum(as_int(r.get("open_interest_all")) for r in rows)
    ncl = sum(as_int(r.get("noncomm_positions_long_all")) for r in rows)
    ncs = sum(as_int(r.get("noncomm_positions_short_all")) for r in rows)
    cl = sum(as_int(r.get("comm_positions_long_all")) for r in rows)
    cs = sum(as_int(r.get("comm_positions_short_all")) for r in rows)
    dlong = sum(as_int(r.get("change_in_noncomm_long_all")) for r in rows)
    dshort = sum(as_int(r.get("change_in_noncomm_short_all")) for r in rows)
    dcl = sum(as_int(r.get("change_in_comm_long_all")) for r in rows)
    dcs = sum(as_int(r.get("change_in_comm_short_all")) for r in rows)
    net = ncl - ncs
    net_change = dlong - dshort
    comm_net = cl - cs
    comm_change = dcl - dcs
    net_pct = net / oi * 100 if oi else 0.0
    prev_oi = oi - sum(as_int(r.get("change_in_open_interest_all")) for r in rows)
    prev_net = net - net_change
    prev_net_pct = prev_net / prev_oi * 100 if prev_oi else 0.0
    crowd_pctile = crowding_percentile(label, market_names, history_by_market, net_pct)
    bias = cot_bias(net, net_change, oi)
    prev_bias = cot_bias(prev_net, 0, prev_oi, previous=True)
    if crowd_pctile is not None and crowd_pctile >= 85 and bias != "Neutral / mixed":
        bias += " / Crowded"
    return {
        "market": label,
        "cftc_names": "; ".join(market_names),
        "open_interest": oi,
        "noncomm_long": ncl,
        "noncomm_short": ncs,
        "noncomm_net": net,
        "weekly_net_change": net_change,
        "commercial_net": comm_net,
        "commercial_change": comm_change,
        "net_pct_oi": net_pct,
        "prev_net_pct_oi": prev_net_pct,
        "bias": bias,
        "previous_bias": prev_bias,
        "crowd_percentile": crowd_pctile,
        "missing": missing,
    }


def crowding_percentile(label, market_names, history_by_market, current_net_pct):
    values = []
    for idx in range(60):
        oi = net = 0
        found = False
        for name in market_names:
            hist = history_by_market.get(name, [])
            if idx < len(hist):
                row = hist[idx]
                oi += as_int(row.get("open_interest_all"))
                net += as_int(row.get("noncomm_positions_long_all")) - as_int(row.get("noncomm_positions_short_all"))
                found = True
        if found and oi:
            values.append(abs(net / oi * 100))
    if len(values) < 10:
        return None
    below = sum(1 for x in values if x <= abs(current_net_pct))
    return round(below / len(values) * 100)


def cot_bias(net, change, oi, previous=False):
    if oi and abs(net) / oi * 100 < 2.5:
        return "Neutral / mixed"
    if previous:
        if net > 0:
            return "Bullish"
        if net < 0:
            return "Bearish"
        return "Neutral / mixed"
    if net > 0 and change > 0:
        return "Bullish"
    if net > 0 and change < 0:
        return "Bullish, fading"
    if net < 0 and change < 0:
        return "Bearish"
    if net < 0 and change > 0:
        return "Bearish, improving"
    return "Neutral / mixed"


def strength_score(row, previous=False):
    if not row:
        return 0.0
    if previous:
        return row["prev_net_pct_oi"]
    return row["net_pct_oi"] + 0.6 * (row["weekly_net_change"] / row["open_interest"] * 100 if row["open_interest"] else 0.0)


def pair_bias(pair, market_data, previous=False):
    if pair == "DXY":
        usd = market_data["USD Index"]
        score = strength_score(usd, previous)
        return label_from_score(score), f"USD Index spec net {fmt_int(usd['noncomm_net'])} ({usd['net_pct_oi']:+.1f}% OI), weekly change {fmt_int(usd['weekly_net_change'])}."
    base, quote = pair[:3], pair[3:]
    base_row = market_data.get(FX_CODES[base])
    quote_row = market_data.get(FX_CODES[quote])
    score = strength_score(base_row, previous) - strength_score(quote_row, previous)
    read = (
        f"{base} score {strength_score(base_row, previous):+.1f} vs "
        f"{quote} score {strength_score(quote_row, previous):+.1f}; "
        f"{base_row['bias']} vs {quote_row['bias']}."
    )
    return label_from_score(score), read


def label_from_score(score):
    if score >= 5:
        return "Bullish"
    if score <= -5:
        return "Bearish"
    return "Neutral / mixed"


def fmt_int(n):
    return f"{n:+,}" if n < 0 else f"+{n:,}"


def fmt_plain(n):
    return f"{n:,}"


def wrap(value, width=64):
    return "\n".join(textwrap.wrap(str(value), width=width, break_long_words=False))


def build_pdf(pdf_path, summary):
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="TitleCenter", parent=styles["Title"], alignment=TA_CENTER, fontSize=20, leading=24, textColor=colors.HexColor("#14213d")))
    styles.add(ParagraphStyle(name="Small", parent=styles["BodyText"], fontSize=7.5, leading=9.2))
    styles.add(ParagraphStyle(name="Tiny", parent=styles["BodyText"], fontSize=6.7, leading=8.0))
    styles.add(ParagraphStyle(name="Section", parent=styles["Heading2"], fontSize=11, leading=13, spaceBefore=10, spaceAfter=5, textColor=colors.HexColor("#1f4e5f")))
    styles.add(ParagraphStyle(name="Box", parent=styles["BodyText"], fontSize=8.2, leading=10, borderColor=colors.HexColor("#d0d7de"), borderWidth=0.4, borderPadding=6, backColor=colors.HexColor("#f6f8fa")))

    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=landscape(letter),
        rightMargin=0.35 * inch,
        leftMargin=0.35 * inch,
        topMargin=0.35 * inch,
        bottomMargin=0.35 * inch,
    )
    story = []
    story.append(Paragraph("Weekly COT Positioning Analysis", styles["TitleCenter"]))
    watchlist_display = r"C:\Users\patri\Documents\New project\Futures.txt (emoji-prefixed filename)"
    story.append(Paragraph(f"COT positions as of 2026-05-26. Report generated {TODAY.isoformat()}. Watchlist source: {watchlist_display}", styles["Small"]))
    story.append(Spacer(1, 0.08 * inch))
    boxes = [
        ["FX theme", summary["fx_theme"]],
        ["Futures theme", summary["futures_theme"]],
        ["Risk note", "COT is delayed and best used as a 1-4 week positioning bias. Crowded trades can reverse violently; wait for price confirmation."],
    ]
    story.append(make_table(boxes, [1.1 * inch, 3.2 * inch], styles, header=False, body_style="Small"))

    story.append(Paragraph("Major FX Pairs", styles["Section"]))
    story.append(make_table(summary["major_pairs_table"], [0.85 * inch, 1.1 * inch, 1.1 * inch, 6.7 * inch], styles))
    story.append(Paragraph("Major FX Crosses", styles["Section"]))
    story.append(make_table(summary["crosses_table"], [0.85 * inch, 1.1 * inch, 1.1 * inch, 6.7 * inch], styles))
    story.append(PageBreak())

    story.append(Paragraph("Futures Watchlist COT Table", styles["Section"]))
    story.append(make_table(summary["futures_table"], [1.0 * inch, 1.45 * inch, 1.15 * inch, 0.8 * inch, 0.85 * inch, 0.9 * inch, 0.85 * inch, 3.15 * inch], styles, body_style="Tiny"))
    story.append(PageBreak())

    story.append(Paragraph("Best Setups And Caveats", styles["Section"]))
    story.append(make_table(summary["setups_table"], [1.7 * inch, 1.2 * inch, 7.0 * inch], styles, body_style="Small"))
    story.append(Paragraph("Crowded Trades And Reversal Risks", styles["Section"]))
    story.append(make_table(summary["crowding_table"], [1.8 * inch, 1.15 * inch, 6.95 * inch], styles, body_style="Small"))

    story.append(Paragraph("Last 3 Weeks Calendar/News Impact", styles["Section"]))
    story.append(make_table(summary["news_table"], [0.8 * inch, 1.3 * inch, 0.8 * inch, 2.25 * inch, 1.55 * inch, 2.15 * inch, 1.25 * inch], styles, body_style="Tiny"))
    story.append(PageBreak())

    story.append(Paragraph("Last 3 Weeks Asset Impact Summary", styles["Section"]))
    story.append(make_table(summary["asset_news_table"], [1.05 * inch, 1.3 * inch, 2.85 * inch, 1.45 * inch, 3.0 * inch], styles, body_style="Tiny"))
    story.append(PageBreak())

    story.append(Paragraph("Upcoming Official Releases To Watch", styles["Section"]))
    story.append(make_table(summary["upcoming_table"], [1.2 * inch, 1.8 * inch, 0.8 * inch, 2.2 * inch, 3.75 * inch], styles, body_style="Tiny"))
    story.append(Paragraph("Event Risk Summary", styles["Section"]))
    story.append(Paragraph("Highest impact: U.S. payrolls, U.S. CPI, ECB decision, WASDE, EIA weekly energy reports, BoJ meeting, and RBA meeting. These are the events most likely to confirm or invalidate the COT setups in the next one to two weeks.", styles["Box"]))
    story.append(Paragraph("Unresolved Mappings", styles["Section"]))
    for item in UNRESOLVED:
        story.append(Paragraph(item, styles["Small"]))
    story.append(Paragraph("Disclaimer", styles["Section"]))
    story.append(Paragraph("This report is for market research only and is not financial advice. COT data is delayed, positioning can stay crowded longer than expected, and all directional reads require independent price confirmation and risk management.", styles["Small"]))
    story.append(Paragraph("Sources", styles["Section"]))
    source_items = [f"{name}: {url}" for name, url in SOURCE_LINKS.items()]
    source_rows = []
    for idx in range(0, len(source_items), 2):
        source_rows.append([source_items[idx], source_items[idx + 1] if idx + 1 < len(source_items) else ""])
    story.append(make_table(source_rows, [4.85 * inch, 4.85 * inch], styles, header=False, body_style="Tiny"))

    def footer(canvas, doc_obj):
        canvas.saveState()
        canvas.setFont("Helvetica", 7)
        canvas.setFillColor(colors.HexColor("#586069"))
        canvas.drawString(0.35 * inch, 0.18 * inch, "Weekly COT Positioning Analysis")
        canvas.drawRightString(10.65 * inch, 0.18 * inch, f"Page {doc_obj.page}")
        canvas.restoreState()

    doc.build(story, onFirstPage=footer, onLaterPages=footer)


def make_table(rows, widths, styles, header=True, body_style="Small"):
    data = []
    for r_idx, row in enumerate(rows):
        style_name = "Tiny" if body_style == "Tiny" and r_idx > 0 else body_style
        if header and r_idx == 0:
            cell_style = ParagraphStyle(name="Hdr", parent=styles["Small"], fontSize=7.5, leading=9, textColor=colors.white, alignment=TA_LEFT)
        else:
            cell_style = styles[style_name]
        data.append([Paragraph(str(cell).replace("\n", "<br/>"), cell_style) for cell in row])
    table = Table(data, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f4e5f") if header else colors.HexColor("#f6f8fa")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white if header else colors.HexColor("#24292f")),
                ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#d0d7de")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("ROWBACKGROUNDS", (0, 1 if header else 0), (-1, -1), [colors.white, colors.HexColor("#f6f8fa")]),
                ("LEFTPADDING", (0, 0), (-1, -1), 4),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ("TOPPADDING", (0, 0), (-1, -1), 3),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ]
        )
    )
    return table


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    watchlist_text = WATCHLIST_PATH.read_text(encoding="utf-8-sig")
    latest = fetch_latest_rows()
    history = {}
    for names in MARKET_GROUPS.values():
        for name in names:
            if name not in history:
                history[name] = fetch_history_for_market(name)
    market_data = OrderedDict()
    for label, names in MARKET_GROUPS.items():
        market_data[label] = aggregate_group(label, names, latest, history)
    missing = [label for label, row in market_data.items() if not row]
    if missing:
        raise RuntimeError(f"Missing market data for: {missing}")

    major_pairs = [["Pair", "Bias", "Previous Week Bias", "Positioning read"]]
    for pair in MAJOR_PAIRS:
        bias, read = pair_bias(pair, market_data)
        prev, _ = pair_bias(pair, market_data, previous=True)
        major_pairs.append([pair, bias, prev, wrap(read, 110)])

    crosses = [["Cross", "Bias", "Previous Week Bias", "Relative read"]]
    for pair in CROSSES:
        bias, read = pair_bias(pair, market_data)
        prev, _ = pair_bias(pair, market_data, previous=True)
        crosses.append([pair, bias, prev, wrap(read, 110)])

    futures = [["Symbol(s)", "CFTC market", "COT bias", "Net", "Weekly chg", "Net % OI", "Comm net", "News/price confirmation read"]]
    for symbols, market in SYMBOL_GROUPS.items():
        row = market_data[market]
        futures.append(
            [
                symbols,
                market,
                row["bias"],
                fmt_int(row["noncomm_net"]),
                fmt_int(row["weekly_net_change"]),
                f"{row['net_pct_oi']:+.1f}%",
                fmt_int(row["commercial_net"]),
                wrap(NEWS_BY_MARKET.get(market, "Use nearest macro/news catalyst for confirmation."), 78),
            ]
        )

    sorted_bull = sorted(
        [r for r in market_data.values() if r["bias"].startswith("Bullish")],
        key=lambda r: (r["net_pct_oi"] + r["weekly_net_change"] / max(r["open_interest"], 1) * 100),
        reverse=True,
    )
    sorted_bear = sorted(
        [r for r in market_data.values() if r["bias"].startswith("Bearish")],
        key=lambda r: (r["net_pct_oi"] + r["weekly_net_change"] / max(r["open_interest"], 1) * 100),
    )
    setups = [["Setup", "Bias", "Why it matters"]]
    for row in sorted_bull[:7]:
        setups.append([row["market"], row["bias"], wrap(f"Specs net long {fmt_plain(row['noncomm_net'])} and weekly net change {fmt_int(row['weekly_net_change'])}; news check: {NEWS_BY_MARKET.get(row['market'], '')}", 120)])
    for row in sorted_bear[:7]:
        setups.append([row["market"], row["bias"], wrap(f"Specs net short {fmt_plain(abs(row['noncomm_net']))} and weekly net change {fmt_int(row['weekly_net_change'])}; news check: {NEWS_BY_MARKET.get(row['market'], '')}", 120)])

    crowded = [["Market", "Crowd pctile", "Risk"]]
    for row in sorted(market_data.values(), key=lambda r: r["crowd_percentile"] or 0, reverse=True)[:10]:
        crowded.append([row["market"], "n/a" if row["crowd_percentile"] is None else f"{row['crowd_percentile']}%", wrap(f"Net is {row['net_pct_oi']:+.1f}% of OI. Crowded COT supports trend only while price confirms; failed breakouts can trigger fast liquidation.", 118)])

    news = [["Date", "Event", "Source", "Fact", "Impacted markets", "Directional impact", "COT read"]]
    news.extend([[wrap(c, 34) for c in event] for event in LAST_3_WEEKS_EVENTS])

    asset_news = [["Symbol(s)", "Asset", "Last 3 Weeks News/Calendar Impact", "COT Confirmation", "Trading Read"]]
    for symbols, market in SYMBOL_GROUPS.items():
        row = market_data[market]
        confirm = "Confirms" if row["bias"].startswith(("Bullish", "Bearish")) else "Mixed"
        asset_news.append([symbols, market, wrap(NEWS_BY_MARKET.get(market, ""), 78), confirm, wrap(f"{row['bias']}; require break/hold confirmation on the traded chart before acting.", 88)])

    upcoming = [["Date/time", "Release/event", "Source", "Impacted markets", "Why it matters"]]
    upcoming.extend([[wrap(c, 56) for c in event] for event in UPCOMING_EVENTS])

    currency_scores = {ccy: strength_score(market_data[market]) for ccy, market in FX_CODES.items()}
    strongest = sorted(currency_scores.items(), key=lambda x: x[1], reverse=True)
    fx_theme = f"Strongest COT currencies: {strongest[0][0]}, {strongest[1][0]}; weakest: {strongest[-1][0]}, {strongest[-2][0]}. USD is {market_data['USD Index']['bias']}."
    futures_theme = f"Best spec-long clusters are {', '.join(r['market'] for r in sorted_bull[:3])}; best spec-short clusters are {', '.join(r['market'] for r in sorted_bear[:3])}."

    summary = {
        "watchlist_text": watchlist_text,
        "report_date": REPORT_DATE,
        "fx_theme": fx_theme,
        "futures_theme": futures_theme,
        "market_data": market_data,
        "major_pairs_table": major_pairs,
        "crosses_table": crosses,
        "futures_table": futures,
        "setups_table": setups,
        "crowding_table": crowded,
        "news_table": news,
        "asset_news_table": asset_news,
        "upcoming_table": upcoming,
        "best_bullish": [r["market"] for r in sorted_bull[:6]],
        "best_bearish": [r["market"] for r in sorted_bear[:6]],
        "unresolved": UNRESOLVED,
        "sources": SOURCE_LINKS,
    }

    pdf_path = OUTPUT_DIR / f"COT_Macro_Asset_Report_{TODAY.isoformat()}.pdf"
    json_path = OUTPUT_DIR / f"COT_Macro_Asset_Report_{TODAY.isoformat()}_summary.json"
    build_pdf(pdf_path, summary)
    with json_path.open("w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, default=str)

    with pdfplumber.open(str(pdf_path)) as pdf:
        text = "\n".join(page.extract_text() or "" for page in pdf.pages)
        page_count = len(pdf.pages)
    required = [
        "Weekly COT Positioning Analysis",
        "NQ1!",
        "Last 3 Weeks Calendar/News Impact",
        "Last 3 Weeks Asset Impact Summary",
        "Upcoming Official Releases To Watch",
    ]
    missing_text = [item for item in required if item not in text]
    if missing_text:
        raise RuntimeError(f"PDF verification failed, missing text: {missing_text}")
    print(json.dumps({"pdf": str(pdf_path), "json": str(json_path), "pages": page_count, "best_bullish": summary["best_bullish"], "best_bearish": summary["best_bearish"], "unresolved": UNRESOLVED}, indent=2))


if __name__ == "__main__":
    main()
