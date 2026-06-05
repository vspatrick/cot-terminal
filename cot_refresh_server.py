import csv
import json
import os
import re
import urllib.request
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parent
COT_FILE = ROOT / "deafut_latest.txt"
DX_FILE = ROOT / "deanybtsf_latest.htm"
WATCHLIST_FILE = ROOT / "🌞Futures.txt"
PORT = int(os.environ.get("PORT", "8765"))
HOST = os.environ.get("HOST") or ("0.0.0.0" if os.environ.get("PORT") else "127.0.0.1")

COT_URL = "https://www.cftc.gov/dea/newcot/deafut.txt"
DX_URL = "https://www.cftc.gov/dea/futures/deanybtsf.htm"

CURRENCY_MARKETS = {
    "AUD": ("6A", "AUSTRALIAN DOLLAR - CHICAGO MERCANTILE EXCHANGE"),
    "GBP": ("6B", "BRITISH POUND - CHICAGO MERCANTILE EXCHANGE"),
    "CAD": ("6C", "CANADIAN DOLLAR - CHICAGO MERCANTILE EXCHANGE"),
    "EUR": ("6E", "EURO FX - CHICAGO MERCANTILE EXCHANGE"),
    "JPY": ("6J", "JAPANESE YEN - CHICAGO MERCANTILE EXCHANGE"),
    "BRL": ("6L", "BRAZILIAN REAL - CHICAGO MERCANTILE EXCHANGE"),
    "MXN": ("6M", "MEXICAN PESO - CHICAGO MERCANTILE EXCHANGE"),
    "NZD": ("6N", "NZ DOLLAR - CHICAGO MERCANTILE EXCHANGE"),
    "CHF": ("6S", "SWISS FRANC - CHICAGO MERCANTILE EXCHANGE"),
    "USD": ("DX", "USD INDEX - ICE FUTURES U.S."),
}

RATE_MARKETS = {
    "ZF": ("5Y Treasury note", "UST 5Y NOTE - CHICAGO BOARD OF TRADE"),
    "ZN": ("10Y Treasury note", "UST 10Y NOTE - CHICAGO BOARD OF TRADE"),
    "ZB": ("30Y Treasury bond", "UST BOND - CHICAGO BOARD OF TRADE"),
}

SYMBOL_MARKETS = {
    "CME_MINI:NQ1!": "NASDAQ-100 Consolidated - CHICAGO MERCANTILE EXCHANGE",
    "CME_MINI:MNQ1!": "NASDAQ-100 Consolidated - CHICAGO MERCANTILE EXCHANGE",
    "CME_MINI:ES1!": "S&P 500 Consolidated - CHICAGO MERCANTILE EXCHANGE",
    "CME_MINI:MES1!": "S&P 500 Consolidated - CHICAGO MERCANTILE EXCHANGE",
    "CBOT_MINI:YM1!": "DJIA Consolidated - CHICAGO BOARD OF TRADE",
    "CBOT_MINI:MYM1!": "DJIA Consolidated - CHICAGO BOARD OF TRADE",
    "CME_MINI:RTY1!": "RUSSELL E-MINI - CHICAGO MERCANTILE EXCHANGE",
    "CME:NKD1!": "NIKKEI STOCK AVERAGE YEN DENOM - CHICAGO MERCANTILE EXCHANGE",
    "NYMEX:CL1!": "WTI-PHYSICAL - NEW YORK MERCANTILE EXCHANGE",
    "NYMEX:NG1!": "NAT GAS NYME - NEW YORK MERCANTILE EXCHANGE",
    "COMEX:SI1!": "SILVER - COMMODITY EXCHANGE INC.",
    "COMEX:GC1!": "GOLD - COMMODITY EXCHANGE INC.",
    "COMEX_MINI:MGC1!": "GOLD - COMMODITY EXCHANGE INC.",
    "NYMEX:PA1!": "PALLADIUM - NEW YORK MERCANTILE EXCHANGE",
    "NYMEX:PL1!": "PLATINUM - NEW YORK MERCANTILE EXCHANGE",
    "COMEX:HG1!": "COPPER- #1 - COMMODITY EXCHANGE INC.",
    "ICEUS:DX1!": "USD INDEX - ICE FUTURES U.S.",
    "CME:6A1!": "AUSTRALIAN DOLLAR - CHICAGO MERCANTILE EXCHANGE",
    "CME:6B1!": "BRITISH POUND - CHICAGO MERCANTILE EXCHANGE",
    "CME:6C1!": "CANADIAN DOLLAR - CHICAGO MERCANTILE EXCHANGE",
    "CME:6E1!": "EURO FX - CHICAGO MERCANTILE EXCHANGE",
    "CME:6J1!": "JAPANESE YEN - CHICAGO MERCANTILE EXCHANGE",
    "CME:6L1!": "BRAZILIAN REAL - CHICAGO MERCANTILE EXCHANGE",
    "CME:6M1!": "MEXICAN PESO - CHICAGO MERCANTILE EXCHANGE",
    "CME:6N1!": "NZ DOLLAR - CHICAGO MERCANTILE EXCHANGE",
    "CME:6S1!": "SWISS FRANC - CHICAGO MERCANTILE EXCHANGE",
    "CBOT:ZF1!": "UST 5Y NOTE - CHICAGO BOARD OF TRADE",
    "CBOT:ZN1!": "UST 10Y NOTE - CHICAGO BOARD OF TRADE",
    "CBOT:ZB1!": "UST BOND - CHICAGO BOARD OF TRADE",
    "CBOT:ZW1!": "WHEAT-SRW - CHICAGO BOARD OF TRADE",
    "ICEUS:CT1!": "COTTON NO. 2 - ICE FUTURES U.S.",
    "CBOT:ZC1!": "CORN - CHICAGO BOARD OF TRADE",
    "ICEUS:CC1!": "COCOA - ICE FUTURES U.S.",
    "ICEUS:KC1!": "COFFEE C - ICE FUTURES U.S.",
    "CBOT:ZO1!": "OATS - CHICAGO BOARD OF TRADE",
    "ICEUS:OJ1!": "FRZN CONCENTRATED ORANGE JUICE - ICE FUTURES U.S.",
    "CBOT:ZR1!": "ROUGH RICE - CHICAGO BOARD OF TRADE",
    "CBOT:ZS1!": "SOYBEANS - CHICAGO BOARD OF TRADE",
    "ICEUS:SB1!": "SUGAR NO. 11 - ICE FUTURES U.S.",
    "CME:BTC1!": "BITCOIN - CHICAGO MERCANTILE EXCHANGE",
}

MAJOR_PAIRS = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD", "USDCHF", "NZDUSD", "DXY"]
CROSSES = [
    "EURGBP", "EURJPY", "EURCHF", "EURAUD", "EURCAD", "EURNZD",
    "GBPJPY", "GBPCHF", "GBPAUD", "GBPCAD", "GBPNZD",
    "AUDJPY", "AUDCHF", "AUDCAD", "AUDNZD",
    "CADJPY", "CADCHF", "NZDJPY", "NZDCHF", "NZDCAD", "CHFJPY",
]

POLICY_RATES = [
    {"currency": "USD", "bank": "Federal Reserve", "rate": "3.50-3.75%", "level": "mid", "decision": "Held Apr 29, 2026", "next": "FOMC Jun 16-17", "context": "DXY COT is refreshed live; policy-rate row is reference data verified 2026-05-25."},
    {"currency": "EUR", "bank": "ECB", "rate": "MRO 2.15% / DFR 2.00%", "level": "mid", "decision": "Effective Mar 2026", "next": "ECB Jun 4", "context": "EUR COT is refreshed live; rate differential versus USD remains a key EURUSD driver."},
    {"currency": "GBP", "bank": "Bank of England", "rate": "3.75%", "level": "mid", "decision": "Held Apr 2026", "next": "MPC Jun 18", "context": "GBP COT is refreshed live; BoE hold/cut risk can shift sterling crosses."},
    {"currency": "JPY", "bank": "Bank of Japan", "rate": "0.75%", "level": "low", "decision": "Held Apr 28, 2026", "next": "BoJ Jun 18-19", "context": "JPY COT is refreshed live; low policy rate keeps carry pressure but hike risk can squeeze shorts."},
    {"currency": "AUD", "bank": "RBA", "rate": "4.35%", "level": "mid", "decision": "Raised May 6, 2026", "next": "RBA Jun 16", "context": "AUD COT is refreshed live; cash-rate support remains important for carry."},
    {"currency": "CAD", "bank": "Bank of Canada", "rate": "2.25%", "level": "mid", "decision": "Held Apr 29, 2026", "next": "BoC Jun 10", "context": "CAD COT is refreshed live; BoC risk and oil both matter."},
    {"currency": "CHF", "bank": "Swiss National Bank", "rate": "0.00%", "level": "low", "decision": "Held Mar 19, 2026", "next": "SNB Jun 18", "context": "CHF COT is refreshed live; haven squeeze risk can override carry."},
    {"currency": "NZD", "bank": "RBNZ", "rate": "2.25%", "level": "mid", "decision": "Held Apr 8, 2026", "next": "RBNZ May 27", "context": "NZD COT is refreshed live; OCR risk is near-term."},
    {"currency": "MXN", "bank": "Banco de Mexico", "rate": "6.50%", "level": "hot", "decision": "Cut May 7, 2026", "next": "Banxico Jun 25", "context": "MXN COT is refreshed live; high carry remains supportive but less one-way."},
    {"currency": "BRL", "bank": "Banco Central do Brasil", "rate": "14.50%", "level": "hot", "decision": "Apr 29, 2026", "next": "Copom Jun 17", "context": "BRL COT is refreshed live; very high carry can become crowded."},
]


def download(url, path):
    request = urllib.request.Request(url, headers={"User-Agent": "COT-Terminal/1.0"})
    with urllib.request.urlopen(request, timeout=30) as response:
        path.write_bytes(response.read())


def refresh_files():
    download(COT_URL, COT_FILE)
    download(DX_URL, DX_FILE)


def to_int(value):
    value = value.strip()
    if value in {"", "."}:
        return None
    return int(value)


def fmt_k(value):
    if value is None:
        return "n/a"
    sign = "+" if value > 0 else ""
    abs_value = abs(value)
    if abs_value >= 1000:
        return f"{sign}{value / 1000:.1f}k"
    return f"{sign}{value:,}"


def clean_market_name(market):
    return market.split(" - ")[0].replace("Consolidated", "Consol.").strip()


def read_watchlist():
    tokens = [part.strip() for part in WATCHLIST_FILE.read_text(encoding="utf-8-sig").split(",") if part.strip()]
    rows = []
    category = "Other"
    for token in tokens:
        if token.startswith("###"):
            category = token[3:].replace("INDICIES", "INDICES").title()
            continue
        rows.append({"symbol": token, "category": category})
    return rows


def parse_cot_file():
    rows = [row for row in csv.reader(COT_FILE.open(newline="", encoding="utf-8")) if row]
    data = {}
    for row in rows:
        long = to_int(row[8])
        short = to_int(row[9])
        chg_long = to_int(row[38])
        chg_short = to_int(row[39])
        oi = to_int(row[7])
        commercial_long = to_int(row[11])
        commercial_short = to_int(row[12])
        net = long - short if long is not None and short is not None else None
        weekly = chg_long - chg_short if chg_long is not None and chg_short is not None else None
        retail_long = to_int(row[15])
        retail_short = to_int(row[16])
        retail_chg_long = to_int(row[45]) if len(row) > 45 else None
        retail_chg_short = to_int(row[46]) if len(row) > 46 else None
        retail_net = retail_long - retail_short if retail_long is not None and retail_short is not None else None
        retail_weekly = retail_chg_long - retail_chg_short if retail_chg_long is not None and retail_chg_short is not None else None
        data[row[0]] = {
            "market": row[0],
            "asOf": row[2],
            "oi": oi,
            "net": net,
            "weekly": weekly,
            "previousNet": net - weekly if net is not None and weekly is not None else None,
            "retailNet": retail_net,
            "retailWeekly": retail_weekly,
            "previousRetailNet": retail_net - retail_weekly if retail_net is not None and retail_weekly is not None else None,
            "commercialNet": commercial_long - commercial_short if commercial_long is not None and commercial_short is not None else None,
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
    net = commitments[0] - commitments[1]
    weekly = changes[0] - changes[1]
    retail_net = commitments[7] - commitments[8]
    retail_weekly = changes[7] - changes[8]
    date_text = as_of_match.group(1)
    as_of = f"20{date_text[6:]}-{date_text[:2]}-{date_text[3:5]}"
    data["USD INDEX - ICE FUTURES U.S."] = {
        "market": "USD INDEX - ICE FUTURES U.S.",
        "asOf": as_of,
        "oi": int(oi_match.group(1).replace(",", "")),
        "net": net,
        "weekly": weekly,
        "previousNet": net - weekly,
        "retailNet": retail_net,
        "retailWeekly": retail_weekly,
        "previousRetailNet": retail_net - retail_weekly,
        "commercialNet": commitments[3] - commitments[4],
    }


def cot_bias(net, weekly):
    if net is None:
        return "Neutral / mixed"
    if weekly is None:
        return "Bullish" if net > 0 else "Bearish" if net < 0 else "Neutral / mixed"
    if net > 0 and weekly > 0:
        return "Bullish"
    if net > 0 and weekly < 0:
        return "Bullish, fading"
    if net < 0 and weekly < 0:
        return "Bearish"
    if net < 0 and weekly > 0:
        return "Bearish, improving"
    return "Neutral / mixed"


def retail_bias(item):
    if not item or item.get("retailNet") is None:
        return "n/a"
    return cot_bias(item["retailNet"], item.get("retailWeekly"))


def strength(item, previous=False):
    if not item or not item.get("oi"):
        return 0
    net = item["previousNet"] if previous else item["net"]
    weekly = 0 if previous else (item["weekly"] or 0)
    return ((net or 0) + weekly) / item["oi"] * 100


def retail_strength(item):
    if not item or not item.get("oi") or item.get("retailNet") is None:
        return 0
    weekly = item.get("retailWeekly") or 0
    return (item["retailNet"] + weekly) / item["oi"] * 100


def score_bias(score):
    if score >= 15:
        return "Strong bullish"
    if score >= 5:
        return "Bullish"
    if score <= -15:
        return "Strong bearish"
    if score <= -5:
        return "Bearish"
    return "Neutral / mixed"


def pair_score(pair, scores):
    if pair == "DXY":
        return scores["USD"]
    base, quote = pair[:3], pair[3:]
    if quote == "USD":
        return scores[base] - scores["USD"]
    if base == "USD":
        return scores["USD"] - scores[quote]
    return scores[base] - scores[quote]


def change_label(current, previous):
    diff = current - previous
    if diff >= 5:
        return "Improved"
    if diff <= -5:
        return "Weaker"
    current_bias = score_bias(current)
    previous_bias = score_bias(previous)
    if current_bias != previous_bias:
        return "Reversed"
    return "Flat"


def make_payload(refresh=False):
    if refresh or not COT_FILE.exists() or not DX_FILE.exists():
        refresh_files()
    cot = parse_cot_file()
    currency_items = {ccy: cot[market] for ccy, (_, market) in CURRENCY_MARKETS.items()}
    scores = {ccy: strength(item) for ccy, item in currency_items.items()}
    prev_scores = {ccy: strength(item, previous=True) for ccy, item in currency_items.items()}
    retail_scores = {ccy: retail_strength(item) for ccy, item in currency_items.items()}

    majors = []
    for pair in MAJOR_PAIRS:
        current = pair_score(pair, scores)
        previous = pair_score(pair, prev_scores)
        if pair == "DXY":
            read = f"DX specs net {fmt_k(currency_items['USD']['net'])}, weekly {fmt_k(currency_items['USD']['weekly'])}."
        elif pair.endswith("USD"):
            base = pair[:3]
            item = currency_items[base]
            read = f"{base} futures {cot_bias(item['net'], item['weekly']).lower()} (net {fmt_k(item['net'])}, wk {fmt_k(item['weekly'])}); DXY score {scores['USD']:.1f}."
        else:
            quote = pair[3:]
            item = currency_items[quote]
            read = f"{quote} futures {cot_bias(item['net'], item['weekly']).lower()} (net {fmt_k(item['net'])}, wk {fmt_k(item['weekly'])}); DXY score {scores['USD']:.1f}."
        majors.append({
            "symbol": pair,
            "bias": score_bias(current),
            "prev": score_bias(previous),
            "retailBias": score_bias(pair_score(pair, retail_scores)),
            "score": round(current, 1),
            "change": change_label(current, previous),
            "read": read,
        })

    crosses = []
    for pair in CROSSES:
        current = pair_score(pair, scores)
        previous = pair_score(pair, prev_scores)
        base, quote = pair[:3], pair[3:]
        crosses.append({
            "symbol": pair,
            "bias": score_bias(current),
            "prev": score_bias(previous),
            "retailBias": score_bias(pair_score(pair, retail_scores)),
            "score": round(current, 1),
            "change": change_label(current, previous),
            "read": f"{base} score {scores[base]:+.1f} vs {quote} score {scores[quote]:+.1f}.",
        })

    rates = []
    for symbol, (label, market) in RATE_MARKETS.items():
        item = cot[market]
        current_bias = cot_bias(item["net"], item["weekly"])
        prev_bias = cot_bias(item["previousNet"], None)
        rates.append({
            "symbol": symbol,
            "market": label,
            "bias": current_bias,
            "prev": prev_bias,
            "retailBias": retail_bias(item),
            "net": fmt_k(item["net"]),
            "weekly": fmt_k(item["weekly"]),
            "oi": f"{item['net'] / item['oi'] * 100:.1f}%" if item.get("oi") else "n/a",
            "read": f"Bond-price bias {current_bias.lower()}; yield implication is the inverse.",
        })

    futures = []
    for row in read_watchlist():
        symbol = row["symbol"]
        market = SYMBOL_MARKETS.get(symbol)
        if not market:
            futures.append({
                "symbol": symbol,
                "category": row["category"],
                "market": "Unmapped",
                "bias": "Neutral / mixed",
                "prev": "n/a",
                "retailBias": "n/a",
                "net": "n/a",
                "weekly": "n/a",
                "oi": "n/a",
                "read": "No clean CFTC futures-only mapping is available.",
            })
            continue
        item = cot.get(market)
        if not item:
            futures.append({
                "symbol": symbol,
                "category": row["category"],
                "market": clean_market_name(market),
                "bias": "Neutral / mixed",
                "prev": "n/a",
                "retailBias": "n/a",
                "net": "n/a",
                "weekly": "n/a",
                "oi": "n/a",
                "read": "Mapped CFTC market was not found in the current feed.",
            })
            continue
        bias = cot_bias(item["net"], item["weekly"])
        previous = cot_bias(item["previousNet"], None) if item["previousNet"] is not None else "n/a"
        futures.append({
            "symbol": symbol,
            "category": row["category"],
            "market": clean_market_name(market),
            "bias": bias,
            "prev": previous,
            "retailBias": retail_bias(item),
            "net": fmt_k(item["net"]),
            "weekly": fmt_k(item["weekly"]),
            "oi": f"{item['net'] / item['oi'] * 100:.1f}%" if item.get("oi") and item.get("net") is not None else "n/a",
            "read": f"{bias}; spec net {fmt_k(item['net'])}, weekly {fmt_k(item['weekly'])}.",
        })

    as_of = next(iter(currency_items.values()))["asOf"]
    return {
        "asOf": as_of,
        "updatedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "majors": majors,
        "crosses": crosses,
        "futures": futures,
        "rates": rates,
        "policyRates": POLICY_RATES,
    }


class Handler(BaseHTTPRequestHandler):
    def send_common_headers(self, content_type):
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()

    def send_json(self, payload):
        self.send_common_headers("application/json; charset=utf-8")
        self.wfile.write(json.dumps(payload).encode("utf-8"))

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_POST(self):
        path = urlparse(self.path).path
        if path == "/api/refresh":
            self.send_json(make_payload(refresh=True))
            return
        self.send_error(404)

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/data":
            self.send_json(make_payload(refresh=False))
            return
        if path in {"/", "/index.html"}:
            target = ROOT / "index.html"
        else:
            target = ROOT / path.lstrip("/")
        if target.exists() and target.is_file() and target.resolve().is_relative_to(ROOT):
            suffix = target.suffix.lower()
            content_type = {
                ".html": "text/html; charset=utf-8",
                ".css": "text/css; charset=utf-8",
                ".js": "application/javascript; charset=utf-8",
            }.get(suffix, "application/octet-stream")
            self.send_common_headers(content_type)
            self.wfile.write(target.read_bytes())
            return
        self.send_error(404)


def main():
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    display_host = "127.0.0.1" if HOST in {"0.0.0.0", ""} else HOST
    print(f"COT terminal server running at http://{display_host}:{PORT}/")
    server.serve_forever()


if __name__ == "__main__":
    main()
