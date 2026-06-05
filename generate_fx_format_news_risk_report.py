import json
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


ROOT = Path("C:/Users/patri/Desktop/COT and News")
SUMMARY_JSON = Path("C:/Users/patri/Documents/New project/MotiveWave Work/COT_Weekly_FX_Futures_2026-05-19_summary.json")
OUT = ROOT / "COT_Weekly_FX_Futures_2026-05-19_with_news_risk.pdf"


WATCHLIST_ROWS = [
    ("NQ/MNQ", "Nasdaq-100", "-7.4k", "+14.5k", "-2.3%", "-3.0k", "Bearish, improving"),
    ("ES/MES", "S&P 500", "-134.9k", "+4.0k", "-6.4%", "+40.1k", "Bearish, improving"),
    ("YM/MYM", "Dow Jones", "-10.8k", "-7.2k", "-12.2%", "+8.0k", "Bearish"),
    ("RTY", "Russell 2000", "-21.0k", "-7.9k", "-5.0%", "+15.5k", "Bearish"),
    ("NKD", "Nikkei 225 Yen", "+10.1k", "+1.2k", "+28.6%", "-772", "Bullish"),
    ("CL", "WTI crude", "+172.6k", "+2.7k", "+8.6%", "-200.4k", "Bullish"),
    ("NG", "Natural gas", "-192.2k", "-15.9k", "-12.0%", "+174.2k", "Bearish"),
    ("SI", "Silver", "+24.7k", "-1.4k", "+24.5%", "-42.7k", "Bullish, fading"),
    ("GC/MGC", "Gold", "+159.8k", "-11.8k", "+42.1%", "-191.6k", "Bullish, fading"),
    ("PA", "Palladium", "-2.5k", "-582", "-14.5%", "+1.6k", "Bearish"),
    ("PL", "Platinum", "+17.9k", "-2.8k", "+28.5%", "-23.1k", "Bullish, fading"),
    ("HG", "Copper", "+75.9k", "-423", "+29.4%", "-85.5k", "Bullish, fading"),
    ("DX", "US Dollar Index", "-479", "-3.7k", "-1.2%", "-1.6k", "Bearish"),
    ("6A", "Australian dollar", "+85.6k", "+654", "+28.4%", "-109.6k", "Bullish"),
    ("6B", "British pound", "-64.3k", "-21.2k", "-22.5%", "+68.7k", "Bearish"),
    ("6C", "Canadian dollar", "-31.2k", "-15.0k", "-10.7%", "+35.7k", "Bearish"),
    ("6E", "Euro FX", "+33.5k", "-6.7k", "+4.1%", "-66.5k", "Bullish, fading"),
    ("6J", "Japanese yen", "-93.9k", "-18.8k", "-23.7%", "+90.8k", "Bearish"),
    ("6L", "Brazilian real", "+71.0k", "+2.5k", "+54.9%", "-75.0k", "Bullish"),
    ("6M", "Mexican peso", "+62.2k", "-1.8k", "+30.5%", "-67.3k", "Bullish, fading"),
    ("6N", "New Zealand dollar", "-40.6k", "-1.5k", "-43.9%", "+43.5k", "Bearish"),
    ("6S", "Swiss franc", "-36.9k", "-740", "-35.4%", "+46.8k", "Bearish"),
    ("ZF", "5Y Treasury note", "-1350.5k", "+11.6k", "-19.4%", "+1382.9k", "Bearish, improving"),
    ("ZN", "10Y Treasury note", "-848.1k", "-66.9k", "-14.5%", "+786.3k", "Bearish"),
    ("ZB", "30Y Treasury bond", "-178.7k", "-5.8k", "-9.5%", "+111.3k", "Bearish"),
    ("ZW", "SRW wheat", "+263", "+14.7k", "+0.1%", "-2.0k", "Bullish"),
    ("CT", "Cotton No.2", "+92.5k", "-9.9k", "+28.1%", "-103.5k", "Bullish, fading"),
    ("ZC", "Corn", "+358.1k", "-25.4k", "+19.0%", "-288.6k", "Bullish, fading"),
    ("CC", "Cocoa", "-15.5k", "-2.5k", "-8.0%", "+14.7k", "Bearish"),
    ("KC", "Coffee C", "+16.0k", "-5.1k", "+8.4%", "-15.4k", "Bullish, fading"),
    ("OJ", "Orange juice", "+1.8k", "-692", "+21.4%", "-1.6k", "Bullish, fading"),
    ("ZR", "Rough rice", "-839", "+421", "-6.6%", "-867", "Bearish, improving"),
    ("ZS", "Soybeans", "+212.2k", "-11.8k", "+20.7%", "-183.3k", "Bullish, fading"),
    ("SB", "Sugar No.11", "-78.9k", "+18.5k", "-8.1%", "+71.4k", "Bearish, improving"),
    ("BTC", "Bitcoin", "+2.1k", "+853", "+9.2%", "-2.3k", "Bullish"),
]


PAST_NEWS = [
    ("May 8", "US jobs", "Payrolls +115k, jobless rate 4.3%, wages +0.2% m/m.", "USD, rates, indices, gold, BTC", "Soft but not recessionary; mildly risk supportive, not enough to force Fed easing."),
    ("May 12", "US CPI", "CPI +0.6% m/m, +3.8% y/y; core +0.4% m/m.", "DX, ZF/ZN/ZB, GC/SI, NQ/ES, BTC", "Supports USD/yields; pressures bonds, gold and duration risk. Conflicts with bearish DXY COT."),
    ("May 12", "USDA WASDE", "Initial 2026/27 crop balances kept weather/supply risk in focus.", "ZW, ZC, ZS, CT, SB, ZR", "Supports wheat/crop risk premium, but corn/soy/cotton longs are crowded/fading."),
    ("May 13", "US PPI", "Final demand PPI +1.4% m/m; core ex food/energy/trade +0.6%.", "DX, rates, metals, indices", "Reinforces higher-for-longer rates; bearish bond prices, mixed for metals/equities."),
    ("May 14-15", "Retail sales/IP", "Retail sales +0.5%; industrial production +0.7%.", "ES/YM/RTY, HG/SI/PL, CL", "Demand held up; supports cyclicals/metals, but gasoline squeeze limits equity breadth."),
    ("May 18", "Crop progress", "Corn 76% planted, soybeans 67%; winter wheat only 27% good/excellent.", "ZC, ZS, ZW", "Fast planting pressures corn/soy; poor wheat condition supports wheat reversal watch."),
    ("May 20-21", "FOMC minutes / PMI", "Fed minutes stayed inflation-focused; flash PMI 51.7 with price pressure.", "USD, rates, indices, gold, BTC", "Hawkish macro backdrop confirms bearish bond-price COT and complicates risk assets."),
    ("May 7-14", "EIA gas storage", "Storage rose to 2,205 then 2,290 Bcf.", "NG", "Confirms bearish natural gas COT unless weather/LNG demand tightens balances."),
]


UPCOMING_RISK = [
    ("May 27", "RBNZ OCR/MPS", "6N, NZD crosses", "Dovish RBNZ confirms NZD weakness; hawkish surprise can squeeze crowded NZD shorts."),
    ("May 28", "US GDP + Personal Income/PCE", "USD, rates, indices, gold, BTC", "Hot PCE supports USD/yields and pressures bonds/gold/risk; cool PCE can reverse crowded shorts in bonds."),
    ("Weekly", "EIA petroleum/gas reports", "CL, NG, CAD", "Crude draws support CL/CAD; gas builds confirm NG bearish read."),
    ("Jun 1-2", "ISM manufacturing + JOLTS", "USD, rates, indices, metals", "Weak activity helps bonds and hurts cyclicals; hot prices/jobs support USD/yields."),
    ("Jun 5", "US employment situation", "All macro assets", "Payrolls/wages are the next major Fed repricing risk for FX, rates, metals and indices."),
    ("Jun 10", "US CPI + Bank of Canada", "DX, ZF/ZN/ZB, GC/SI, 6C", "Hot CPI supports USD/yields; BoC tone can override oil-driven CAD support."),
    ("Jun 11", "US PPI + USDA WASDE", "Rates, USD, ags", "PPI tests inflation persistence; WASDE can dominate ZW/ZC/ZS/CT/SB positioning."),
    ("Jun 16-17", "FOMC with projections", "USD, rates, indices, gold, BTC", "SEP/dot-plot risk can reset the whole COT setup."),
]


PREV_MAJOR_BIAS = {
    "EURUSD": "Neutral / mixed",
    "GBPUSD": "Strong bearish",
    "USDJPY": "Strong bullish",
    "AUDUSD": "Bullish",
    "USDCAD": "Strong bullish",
    "USDCHF": "Strong bullish",
    "NZDUSD": "Strong bearish",
    "DXY": "Bullish",
}


PREV_CROSS_BIAS = {
    "EURGBP": "Strong bullish",
    "EURJPY": "Strong bullish",
    "EURCHF": "Strong bullish",
    "EURAUD": "Strong bearish",
    "EURCAD": "Strong bullish",
    "EURNZD": "Strong bullish",
    "GBPJPY": "Neutral / mixed",
    "GBPCHF": "Strong bullish",
    "GBPAUD": "Strong bearish",
    "GBPCAD": "Bearish",
    "GBPNZD": "Strong bullish",
    "AUDJPY": "Strong bullish",
    "AUDCHF": "Strong bullish",
    "AUDCAD": "Strong bullish",
    "AUDNZD": "Strong bullish",
    "CADJPY": "Strong bullish",
    "CADCHF": "Strong bullish",
    "NZDJPY": "Strong bearish",
    "NZDCHF": "Bearish",
    "NZDCAD": "Strong bearish",
    "CHFJPY": "Bearish",
}


def p(text, style):
    return Paragraph(str(text).replace("&", "&amp;"), style)


def make_table(rows, widths, style, header=True):
    table = Table(rows, colWidths=widths, repeatRows=1 if header else 0)
    table.setStyle(style)
    return table


def add_base_style(table, header_color=colors.HexColor("#111827")):
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), header_color),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#e2e8f0")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f3f6f8")]),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return table


def build():
    data = json.loads(SUMMARY_JSON.read_text(encoding="utf-8"))
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle("TitleCenter", parent=styles["Title"], alignment=TA_CENTER, fontSize=22, leading=26, textColor=colors.HexColor("#111827"), spaceAfter=8))
    styles.add(ParagraphStyle("H2", parent=styles["Heading2"], fontSize=13, leading=15, textColor=colors.HexColor("#111827"), spaceBefore=12, spaceAfter=6))
    styles.add(ParagraphStyle("Box", parent=styles["BodyText"], fontSize=8, leading=9.5, textColor=colors.HexColor("#475569")))
    styles.add(ParagraphStyle("Tiny", parent=styles["BodyText"], fontSize=7.8, leading=9.2))
    styles.add(ParagraphStyle("Head", parent=styles["Tiny"], textColor=colors.white))
    styles.add(ParagraphStyle("Foot", parent=styles["BodyText"], fontSize=8, leading=10, textColor=colors.HexColor("#475569")))

    doc = SimpleDocTemplate(str(OUT), pagesize=letter, leftMargin=0.42 * inch, rightMargin=0.42 * inch, topMargin=0.45 * inch, bottomMargin=0.42 * inch)
    story = []
    story.append(Paragraph("Weekly COT Positioning Analysis", styles["TitleCenter"]))
    story.append(Paragraph("Latest available CFTC Commitment of Traders data: <b>2026-05-19</b>. Futures watchlist source: C:\\Users\\patri\\Desktop\\COT and News\\Futures.txt.", styles["Foot"]))
    story.append(Spacer(1, 8))

    boxes = [[
        p("<b>FX theme</b><br/>USD Index is net short but recent inflation news supports USD. AUD, MXN, BRL, EUR remain the strongest currency futures; JPY, CHF, NZD and GBP remain net short.", styles["Box"]),
        p("<b>Futures theme</b><br/>Gold, copper, platinum, silver, cotton and Bitcoin are constructive. US equity index futures, natural gas, sugar and palladium are weak.", styles["Box"]),
        p("<b>Risk note</b><br/>Crowded longs need price confirmation. COT is delayed and should be treated as a 1-4 week positioning bias, not an entry signal.", styles["Box"]),
    ]]
    box_table = Table(boxes, colWidths=[2.45 * inch, 2.45 * inch, 2.45 * inch])
    box_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f3f6f8")),
        ("BOX", (0, 0), (-1, -1), 0.25, colors.HexColor("#dbe3eb")),
        ("INNERGRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#dbe3eb")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(box_table)

    story.append(Paragraph("Major FX Pairs", styles["H2"]))
    rows = [[p("Pair", styles["Head"]), p("Bias", styles["Head"]), p("Previous Week Bias", styles["Head"]), p("Positioning read", styles["Head"])]]
    rows += [
        [p(x["pair"], styles["Tiny"]), p(x["bias"], styles["Tiny"]), p(PREV_MAJOR_BIAS.get(x["pair"], "n/a"), styles["Tiny"]), p(x["read"], styles["Tiny"])]
        for x in data["majors"]
    ]
    story.append(add_base_style(make_table(rows, [0.8 * inch, 1.05 * inch, 1.15 * inch, 4.35 * inch], TableStyle([]))))

    story.append(Paragraph("Major FX Crosses", styles["H2"]))
    rows = [[p("Cross", styles["Head"]), p("Bias", styles["Head"]), p("Previous Week Bias", styles["Head"]), p("Relative read", styles["Head"])]]
    rows += [
        [p(x["pair"], styles["Tiny"]), p(x["bias"], styles["Tiny"]), p(PREV_CROSS_BIAS.get(x["pair"], "n/a"), styles["Tiny"]), p(x["read"], styles["Tiny"])]
        for x in data["crosses"]
    ]
    story.append(add_base_style(make_table(rows, [0.8 * inch, 1.1 * inch, 1.15 * inch, 4.3 * inch], TableStyle([]))))

    story.append(Paragraph("Futures Watchlist COT Table", styles["H2"]))
    rows = [[p(x, styles["Head"]) for x in ["Symbol", "Market", "Spec Net", "Wk Chg", "Net/OI", "Commercial Net", "Bias"]]]
    rows += [[p(v, styles["Tiny"]) for v in row] for row in WATCHLIST_ROWS]
    story.append(add_base_style(make_table(rows, [0.7 * inch, 1.85 * inch, 0.85 * inch, 0.75 * inch, 0.7 * inch, 1.0 * inch, 1.35 * inch], TableStyle([]))))

    story.append(Paragraph("Best Setups And Caveats", styles["H2"]))
    story.append(Paragraph("<b>Best bullish:</b> 6L (Brazilian real), GC/MGC (Gold), NKD (Nikkei 225 Yen), 6M (Mexican peso), HG (Copper), 6A (Australian dollar)<br/><b>Best bearish:</b> 6N (New Zealand dollar), 6S (Swiss franc), 6B (British pound), 6J (Japanese yen), ZF (5Y Treasury note), YM/MYM (Dow Jones)<br/><b>Unresolved mappings:</b> CNH: no clean current CFTC row found in the checked legacy futures-only feed; ZO/Oats: current row is thin and weekly change is not reported cleanly.<br/>COT reports show Tuesday positioning and are published later in the week. Use price action, trend structure, and macro/event risk for confirmation before trading.", styles["Tiny"]))

    story.append(Paragraph("Past News Impact Summary", styles["H2"]))
    rows = [[p(x, styles["Head"]) for x in ["Date", "News/Event", "What Happened", "Impacted", "Trading Impact"]]]
    rows += [[p(v, styles["Tiny"]) for v in row] for row in PAST_NEWS]
    story.append(add_base_style(make_table(rows, [0.65 * inch, 1.2 * inch, 2.0 * inch, 1.45 * inch, 2.05 * inch], TableStyle([])), colors.HexColor("#374151")))

    story.append(Paragraph("Upcoming Risk Summary", styles["H2"]))
    rows = [[p(x, styles["Head"]) for x in ["Date", "Risk/Event", "Impacted", "Why It Matters"]]]
    rows += [[p(v, styles["Tiny"]) for v in row] for row in UPCOMING_RISK]
    story.append(add_base_style(make_table(rows, [0.75 * inch, 1.65 * inch, 1.45 * inch, 3.5 * inch], TableStyle([])), colors.HexColor("#7c2d12")))

    story.append(Spacer(1, 8))
    story.append(Paragraph("Sources: CFTC current futures-only COT file, CFTC ICE futures report for USD Index, CFTC COT report notes, BLS release schedule and April CPI/PPI/jobs releases, BEA release schedule, Federal Reserve FOMC calendar/minutes, EIA weekly petroleum/natural gas releases, USDA WASDE/Crop Progress.", styles["Foot"]))
    story.append(Paragraph("Disclaimer: not financial advice. COT is delayed; price confirmation and risk management are required.", styles["Foot"]))

    doc.build(story)
    return OUT


if __name__ == "__main__":
    print(build())
