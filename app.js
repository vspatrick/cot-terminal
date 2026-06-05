let majors = [
  { symbol: "EURUSD", bias: "Bullish", prev: "Neutral / mixed", retailBias: "n/a", score: 6.0, change: "Improved", read: "EUR futures bullish, fading (net +33.5k, wk -6.7k); DX bearish is a USD headwind." },
  { symbol: "GBPUSD", bias: "Strong bearish", prev: "Strong bearish", retailBias: "n/a", score: -24.9, change: "Flat", read: "GBP futures bearish (net -64.3k, wk -21.2k); DX bearish is a USD headwind." },
  { symbol: "USDJPY", bias: "Strong bullish", prev: "Strong bullish", retailBias: "n/a", score: 19.7, change: "Flat", read: "JPY futures bearish (net -93.9k, wk -18.8k); DX bearish." },
  { symbol: "AUDUSD", bias: "Strong bullish", prev: "Bullish", retailBias: "n/a", score: 31.0, change: "Improved", read: "AUD futures bullish (net +85.6k, wk +654); DX bearish is a USD headwind." },
  { symbol: "USDCAD", bias: "Bullish", prev: "Strong bullish", retailBias: "n/a", score: 6.9, change: "Weaker", read: "CAD futures bearish (net -31.2k, wk -15.0k); DX bearish." },
  { symbol: "USDCHF", bias: "Strong bullish", prev: "Strong bullish", retailBias: "n/a", score: 28.9, change: "Flat", read: "CHF futures bearish (net -36.9k, wk -740); DX bearish." },
  { symbol: "NZDUSD", bias: "Strong bearish", prev: "Strong bearish", retailBias: "n/a", score: -42.4, change: "Flat", read: "NZD futures bearish (net -40.6k, wk -1.5k); DX bearish is a USD headwind." },
  { symbol: "DXY", bias: "Bearish", prev: "Bullish", retailBias: "n/a", score: -7.0, change: "Reversed", read: "DX specs net -479, weekly -3.7k." },
];

let crosses = [
  { symbol: "EURGBP", bias: "Strong bullish", prev: "Strong bullish", score: 30.9, change: "Flat", read: "EUR score +3.5 vs GBP score -27.3." },
  { symbol: "EURJPY", bias: "Strong bullish", prev: "Strong bullish", score: 30.3, change: "Flat", read: "EUR score +3.5 vs JPY score -26.8." },
  { symbol: "EURCHF", bias: "Strong bullish", prev: "Strong bullish", score: 39.4, change: "Flat", read: "EUR score +3.5 vs CHF score -35.9." },
  { symbol: "EURAUD", bias: "Strong bearish", prev: "Strong bearish", score: -25.0, change: "Flat", read: "EUR score +3.5 vs AUD score +28.6." },
  { symbol: "EURCAD", bias: "Strong bullish", prev: "Strong bullish", score: 17.5, change: "Flat", read: "EUR score +3.5 vs CAD score -14.0." },
  { symbol: "EURNZD", bias: "Strong bullish", prev: "Strong bullish", score: 48.4, change: "Flat", read: "EUR score +3.5 vs NZD score -44.9." },
  { symbol: "GBPJPY", bias: "Neutral / mixed", prev: "Neutral / mixed", score: -0.6, change: "Flat", read: "GBP score -27.3 vs JPY score -26.8." },
  { symbol: "GBPCHF", bias: "Bullish", prev: "Strong bullish", score: 8.6, change: "Weaker", read: "GBP score -27.3 vs CHF score -35.9." },
  { symbol: "GBPAUD", bias: "Strong bearish", prev: "Strong bearish", score: -55.9, change: "Flat", read: "GBP score -27.3 vs AUD score +28.6." },
  { symbol: "GBPCAD", bias: "Strong bearish", prev: "Bearish", score: -13.4, change: "Weaker", read: "GBP score -27.3 vs CAD score -14.0." },
  { symbol: "GBPNZD", bias: "Strong bullish", prev: "Strong bullish", score: 17.6, change: "Flat", read: "GBP score -27.3 vs NZD score -44.9." },
  { symbol: "AUDJPY", bias: "Strong bullish", prev: "Strong bullish", score: 55.3, change: "Flat", read: "AUD score +28.6 vs JPY score -26.8." },
  { symbol: "AUDCHF", bias: "Strong bullish", prev: "Strong bullish", score: 64.5, change: "Flat", read: "AUD score +28.6 vs CHF score -35.9." },
  { symbol: "AUDCAD", bias: "Strong bullish", prev: "Strong bullish", score: 42.6, change: "Flat", read: "AUD score +28.6 vs CAD score -14.0." },
  { symbol: "AUDNZD", bias: "Strong bullish", prev: "Strong bullish", score: 73.5, change: "Flat", read: "AUD score +28.6 vs NZD score -44.9." },
  { symbol: "CADJPY", bias: "Strong bullish", prev: "Strong bullish", score: 12.8, change: "Flat", read: "CAD score -14.0 vs JPY score -26.8." },
  { symbol: "CADCHF", bias: "Strong bullish", prev: "Strong bullish", score: 21.9, change: "Flat", read: "CAD score -14.0 vs CHF score -35.9." },
  { symbol: "NZDJPY", bias: "Strong bearish", prev: "Strong bearish", score: -18.2, change: "Flat", read: "NZD score -44.9 vs JPY score -26.8." },
  { symbol: "NZDCHF", bias: "Bearish", prev: "Bearish", score: -9.0, change: "Flat", read: "NZD score -44.9 vs CHF score -35.9." },
  { symbol: "NZDCAD", bias: "Strong bearish", prev: "Strong bearish", score: -30.9, change: "Flat", read: "NZD score -44.9 vs CAD score -14.0." },
  { symbol: "CHFJPY", bias: "Bearish", prev: "Bearish", score: -9.1, change: "Flat", read: "CHF score -35.9 vs JPY score -26.8." },
];

let futures = [
  { symbol: "CME_MINI:NQ1!", category: "Indices", market: "NASDAQ-100 Consol.", bias: "Bearish, improving", prev: "Bearish", net: "-7.4k", weekly: "+14.5k", oi: "-2.3%", read: "Bearish, improving; spec net -7.4k, weekly +14.5k." },
  { symbol: "CME_MINI:MNQ1!", category: "Indices", market: "NASDAQ-100 Consol.", bias: "Bearish, improving", prev: "Bearish", net: "-7.4k", weekly: "+14.5k", oi: "-2.3%", read: "Bearish, improving; spec net -7.4k, weekly +14.5k." },
  { symbol: "CME_MINI:ES1!", category: "Indices", market: "S&P 500 Consol.", bias: "Bearish, improving", prev: "Bearish", net: "-134.9k", weekly: "+4.0k", oi: "-6.4%", read: "Bearish, improving; spec net -134.9k, weekly +4.0k." },
  { symbol: "CME_MINI:MES1!", category: "Indices", market: "S&P 500 Consol.", bias: "Bearish, improving", prev: "Bearish", net: "-134.9k", weekly: "+4.0k", oi: "-6.4%", read: "Bearish, improving; spec net -134.9k, weekly +4.0k." },
  { symbol: "CBOT_MINI:YM1!", category: "Indices", market: "DJIA Consol.", bias: "Bearish", prev: "Neutral / mixed", net: "-10.8k", weekly: "-7.2k", oi: "-12.2%", read: "Bearish; spec net -10.8k, weekly -7.2k." },
  { symbol: "CBOT_MINI:MYM1!", category: "Indices", market: "DJIA Consol.", bias: "Bearish", prev: "Neutral / mixed", net: "-10.8k", weekly: "-7.2k", oi: "-12.2%", read: "Bearish; spec net -10.8k, weekly -7.2k." },
  { symbol: "CME_MINI:RTY1!", category: "Indices", market: "RUSSELL E-MINI", bias: "Bearish", prev: "Bearish", net: "-21.0k", weekly: "-7.9k", oi: "-5.0%", read: "Bearish; spec net -21.0k, weekly -7.9k." },
  { symbol: "CME:NKD1!", category: "Indices", market: "NIKKEI STOCK AVERAGE YEN DENOM", bias: "Bullish", prev: "Bullish", net: "+10.1k", weekly: "+1.2k", oi: "+28.6%", read: "Bullish; spec net +10.1k, weekly +1.2k." },
  { symbol: "NYMEX:CL1!", category: "Energies & Metals", market: "WTI crude", bias: "Bullish", prev: "Bullish", net: "+172.6k", weekly: "+2.7k", oi: "+8.6%", read: "Bullish; spec net +172.6k, weekly +2.7k." },
  { symbol: "NYMEX:NG1!", category: "Energies & Metals", market: "Natural gas", bias: "Bearish", prev: "Bearish", net: "-192.2k", weekly: "-15.9k", oi: "-12.0%", read: "Bearish; spec net -192.2k, weekly -15.9k." },
  { symbol: "COMEX:SI1!", category: "Energies & Metals", market: "Silver", bias: "Bullish, fading", prev: "Bullish", net: "+24.7k", weekly: "-1.4k", oi: "+24.5%", read: "Bullish, fading; spec net +24.7k, weekly -1.4k." },
  { symbol: "COMEX:GC1!", category: "Energies & Metals", market: "Gold", bias: "Bullish, fading", prev: "Bullish", net: "+159.8k", weekly: "-11.8k", oi: "+42.1%", read: "Bullish, fading; spec net +159.8k, weekly -11.8k." },
  { symbol: "COMEX_MINI:MGC1!", category: "Energies & Metals", market: "Gold", bias: "Bullish, fading", prev: "Bullish", net: "+159.8k", weekly: "-11.8k", oi: "+42.1%", read: "Bullish, fading; spec net +159.8k, weekly -11.8k." },
  { symbol: "NYMEX:PA1!", category: "Energies & Metals", market: "Palladium", bias: "Bearish", prev: "Bearish", net: "-2.5k", weekly: "-582", oi: "-14.5%", read: "Bearish; spec net -2.5k, weekly -582." },
  { symbol: "NYMEX:PL1!", category: "Energies & Metals", market: "Platinum", bias: "Bullish, fading", prev: "Bullish", net: "+17.9k", weekly: "-2.8k", oi: "+28.5%", read: "Bullish, fading; spec net +17.9k, weekly -2.8k." },
  { symbol: "COMEX:HG1!", category: "Energies & Metals", market: "Copper", bias: "Bullish, fading", prev: "Bullish", net: "+75.9k", weekly: "-423", oi: "+29.4%", read: "Bullish, fading; spec net +75.9k, weekly -423." },
  { symbol: "ICEUS:DX1!", category: "Forex", market: "US Dollar Index", bias: "Bearish", prev: "Bullish", net: "-479", weekly: "-3.7k", oi: "-1.2%", read: "Bearish; spec net -479, weekly -3.7k." },
  { symbol: "CME:6A1!", category: "Forex", market: "Australian dollar", bias: "Bullish", prev: "Bullish", net: "+85.6k", weekly: "+654", oi: "+28.4%", read: "Bullish; spec net +85.6k, weekly +654." },
  { symbol: "CME:6B1!", category: "Forex", market: "British pound", bias: "Bearish", prev: "Bearish", net: "-64.3k", weekly: "-21.2k", oi: "-22.5%", read: "Bearish; spec net -64.3k, weekly -21.2k." },
  { symbol: "CME:6C1!", category: "Forex", market: "Canadian dollar", bias: "Bearish", prev: "Bearish", net: "-31.2k", weekly: "-15.0k", oi: "-10.7%", read: "Bearish; spec net -31.2k, weekly -15.0k." },
  { symbol: "CME:6E1!", category: "Forex", market: "Euro FX", bias: "Bullish, fading", prev: "Bullish", net: "+33.5k", weekly: "-6.7k", oi: "+4.1%", read: "Bullish, fading; spec net +33.5k, weekly -6.7k." },
  { symbol: "CME:6J1!", category: "Forex", market: "Japanese yen", bias: "Bearish", prev: "Bearish", net: "-93.9k", weekly: "-18.8k", oi: "-23.7%", read: "Bearish; spec net -93.9k, weekly -18.8k." },
  { symbol: "CME:6L1!", category: "Forex", market: "Brazilian real", bias: "Bullish", prev: "Bullish", net: "+71.0k", weekly: "+2.5k", oi: "+54.9%", read: "Bullish; spec net +71.0k, weekly +2.5k." },
  { symbol: "CME:6M1!", category: "Forex", market: "Mexican peso", bias: "Bullish, fading", prev: "Bullish", net: "+62.2k", weekly: "-1.8k", oi: "+30.5%", read: "Bullish, fading; spec net +62.2k, weekly -1.8k." },
  { symbol: "CME:6N1!", category: "Forex", market: "New Zealand dollar", bias: "Bearish", prev: "Bearish", net: "-40.6k", weekly: "-1.5k", oi: "-43.9%", read: "Bearish; spec net -40.6k, weekly -1.5k." },
  { symbol: "CME:6S1!", category: "Forex", market: "Swiss franc", bias: "Bearish", prev: "Bearish", net: "-36.9k", weekly: "-740", oi: "-35.4%", read: "Bearish; spec net -36.9k, weekly -740." },
  { symbol: "CME:CNH1!", category: "Forex", market: "Unmapped", bias: "Neutral / mixed", prev: "n/a", net: "n/a", weekly: "n/a", oi: "n/a", read: "No clean CFTC futures-only mapping is available." },
  { symbol: "CBOT:ZF1!", category: "Interest Rates", market: "5Y Treasury note", bias: "Bearish, improving", prev: "Bearish", net: "-1350.5k", weekly: "+11.6k", oi: "-19.4%", read: "Bearish, improving; spec net -1350.5k, weekly +11.6k." },
  { symbol: "CBOT:ZN1!", category: "Interest Rates", market: "10Y Treasury note", bias: "Bearish", prev: "Bearish", net: "-848.1k", weekly: "-66.9k", oi: "-14.5%", read: "Bearish; spec net -848.1k, weekly -66.9k." },
  { symbol: "CBOT:ZB1!", category: "Interest Rates", market: "30Y Treasury bond", bias: "Bearish", prev: "Bearish", net: "-178.7k", weekly: "-5.8k", oi: "-9.5%", read: "Bearish; spec net -178.7k, weekly -5.8k." },
  { symbol: "CBOT:ZW1!", category: "Agriculturals", market: "SRW wheat", bias: "Bullish", prev: "Bearish", net: "+263", weekly: "+14.7k", oi: "+0.1%", read: "Bullish; spec net +263, weekly +14.7k." },
  { symbol: "ICEUS:CT1!", category: "Agriculturals", market: "Cotton No.2", bias: "Bullish, fading", prev: "Bullish", net: "+92.5k", weekly: "-9.9k", oi: "+28.1%", read: "Bullish, fading; spec net +92.5k, weekly -9.9k." },
  { symbol: "CBOT:ZC1!", category: "Agriculturals", market: "Corn", bias: "Bullish, fading", prev: "Bullish", net: "+358.1k", weekly: "-25.4k", oi: "+19.0%", read: "Bullish, fading; spec net +358.1k, weekly -25.4k." },
  { symbol: "ICEUS:CC1!", category: "Agriculturals", market: "Cocoa", bias: "Bearish", prev: "Bearish", net: "-15.5k", weekly: "-2.5k", oi: "-8.0%", read: "Bearish; spec net -15.5k, weekly -2.5k." },
  { symbol: "ICEUS:KC1!", category: "Agriculturals", market: "Coffee C", bias: "Bullish, fading", prev: "Bullish", net: "+16.0k", weekly: "-5.1k", oi: "+8.4%", read: "Bullish, fading; spec net +16.0k, weekly -5.1k." },
  { symbol: "CBOT:ZO1!", category: "Agriculturals", market: "Oats", bias: "Bullish", prev: "n/a", net: "+1.0k", weekly: "n/a", oi: "+23.1%", read: "Bullish; spec net +1.0k, weekly n/a." },
  { symbol: "ICEUS:OJ1!", category: "Agriculturals", market: "Orange juice", bias: "Bullish, fading", prev: "Bullish", net: "+1.8k", weekly: "-692", oi: "+21.4%", read: "Bullish, fading; spec net +1.8k, weekly -692." },
  { symbol: "CBOT:ZR1!", category: "Agriculturals", market: "Rough rice", bias: "Bearish, improving", prev: "Bearish", net: "-839", weekly: "+421", oi: "-6.6%", read: "Bearish, improving; spec net -839, weekly +421." },
  { symbol: "CBOT:ZS1!", category: "Agriculturals", market: "Soybeans", bias: "Bullish, fading", prev: "Bullish", net: "+212.2k", weekly: "-11.8k", oi: "+20.7%", read: "Bullish, fading; spec net +212.2k, weekly -11.8k." },
  { symbol: "ICEUS:SB1!", category: "Agriculturals", market: "Sugar No.11", bias: "Bearish, improving", prev: "Bearish", net: "-78.9k", weekly: "+18.5k", oi: "-8.1%", read: "Bearish, improving; spec net -78.9k, weekly +18.5k." },
  { symbol: "CME:BTC1!", category: "Cryptos", market: "Bitcoin", bias: "Bullish", prev: "Bullish", net: "+2.1k", weekly: "+853", oi: "+9.2%", read: "Bullish; spec net +2.1k, weekly +853." },
];

let rates = [
  { symbol: "ZF", market: "5Y Treasury note", bias: "Bearish, improving", prev: "Bearish", retailBias: "n/a", net: "-1350.5k", weekly: "+11.6k", oi: "-19.4%", read: "Specs remain deeply short 5Y notes, but weekly net improved. Bond-price bias bearish, yield bias bullish but fading." },
  { symbol: "ZN", market: "10Y Treasury note", bias: "Bearish", prev: "Bearish", retailBias: "n/a", net: "-848.1k", weekly: "-66.9k", oi: "-14.5%", read: "Specs added to 10Y shorts. Bond-price bias bearish, yield bias bullish." },
  { symbol: "ZB", market: "30Y Treasury bond", bias: "Bearish", prev: "Bearish", retailBias: "n/a", net: "-178.7k", weekly: "-5.8k", oi: "-9.5%", read: "Long-bond specs remain net short and deteriorated. Bond-price bias bearish, yield bias bullish." },
];

let policyRates = [
  { currency: "USD", bank: "Federal Reserve", rate: "3.50-3.75%", level: "mid", decision: "Held Apr 29, 2026", next: "FOMC Jun 16-17", context: "DXY COT bearish, but hot CPI/PPI keeps USD-rate support alive." },
  { currency: "EUR", bank: "ECB", rate: "MRO 2.15% / DFR 2.00%", level: "mid", decision: "Effective Mar 2026", next: "ECB Jun 4", context: "EUR futures bullish, fading; rate differential vs USD still a headwind." },
  { currency: "GBP", bank: "Bank of England", rate: "3.75%", level: "mid", decision: "Held Apr 2026", next: "MPC Jun 18", context: "GBP futures bearish; BoE hold does not offset weak COT." },
  { currency: "JPY", bank: "Bank of Japan", rate: "0.75%", level: "low", decision: "Held Apr 28, 2026", next: "BoJ Jun 18-19", context: "JPY futures bearish; low rate keeps carry pressure, but hike risk can squeeze shorts." },
  { currency: "AUD", bank: "RBA", rate: "4.35%", level: "mid", decision: "Raised May 6, 2026", next: "RBA Jun 16", context: "AUD futures bullish; highest developed-market rate in this table supports carry." },
  { currency: "CAD", bank: "Bank of Canada", rate: "2.25%", level: "mid", decision: "Held Apr 29, 2026", next: "BoC Jun 10", context: "CAD futures bearish despite oil support; BoC risk can move USDCAD." },
  { currency: "CHF", bank: "Swiss National Bank", rate: "0.00%", level: "low", decision: "Held Mar 19, 2026", next: "SNB Jun 18", context: "CHF futures bearish; zero policy rate reduces carry appeal, but haven squeeze risk remains." },
  { currency: "NZD", bank: "RBNZ", rate: "2.25%", level: "mid", decision: "Held Apr 8, 2026", next: "RBNZ May 27", context: "NZD futures deeply bearish; OCR decision is the nearest squeeze/confirmation risk." },
  { currency: "MXN", bank: "Banco de Mexico", rate: "6.50%", level: "hot", decision: "Cut May 7, 2026", next: "Banxico Jun 25", context: "MXN futures bullish, fading; high carry still supportive but less one-way." },
  { currency: "BRL", bank: "Banco Central do Brasil", rate: "14.50%", level: "hot", decision: "Apr 29, 2026", next: "Copom Jun 17", context: "BRL futures bullish and crowded; very high carry is supportive but reversal risk is elevated." },
];

const initialHash = window.location.hash.replace("#", "");
let activeView = ["majors", "crosses", "futures", "rates", "all"].includes(initialHash) ? initialHash : "majors";
let searchTerm = "";

const bodies = {
  majors: document.querySelector("#majorsBody"),
  crosses: document.querySelector("#crossesBody"),
  futures: document.querySelector("#futuresBody"),
  rates: document.querySelector("#ratesBody"),
  policyRates: document.querySelector("#policyRatesBody"),
};

const panels = Array.from(document.querySelectorAll("[data-panel]"));
const searchInput = document.querySelector("#searchInput");
const segmentButtons = Array.from(document.querySelectorAll(".segment"));
const refreshButton = document.querySelector("#refreshButton");
const refreshStatus = document.querySelector("#refreshStatus");
const footerSource = document.querySelector("#footerSource");
const apiBase = window.location.protocol === "file:" ? "http://127.0.0.1:8765" : "";
segmentButtons.forEach((button) => {
  button.classList.toggle("active", button.dataset.view === activeView);
});

function biasClass(bias) {
  const lower = bias.toLowerCase();
  if (lower.includes("mixed")) return "mixed";
  if (lower.includes("bullish")) return "bullish";
  if (lower.includes("bearish")) return "bearish";
  return "neutral";
}

function changeClass(change) {
  const lower = change.toLowerCase();
  if (lower.includes("improved")) return "change-up";
  if (lower.includes("weaker") || lower.includes("reversed")) return "change-down";
  return "";
}

function rowMatches(row) {
  if (!searchTerm) return true;
  return Object.values(row).join(" ").toLowerCase().includes(searchTerm);
}

function emptyRow(colspan) {
  return `<tr><td class="no-results" colspan="${colspan}">NO MATCHING COT RECORDS</td></tr>`;
}

function renderMajors() {
  const rows = majors.filter(rowMatches);
  bodies.majors.innerHTML = rows.length
    ? rows.map((row) => `
      <tr>
        <td class="symbol">${row.symbol}</td>
        <td><span class="bias ${biasClass(row.bias)}">${row.bias}</span></td>
        <td><span class="bias ${biasClass(row.prev)}">${row.prev}</span></td>
        <td><span class="bias ${biasClass(row.retailBias || "n/a")}">${row.retailBias || "n/a"}</span></td>
        <td class="score">${row.score.toFixed(1)}</td>
        <td class="${changeClass(row.change)}">${row.change}</td>
        <td class="read">${row.read}</td>
      </tr>
    `).join("")
    : emptyRow(7);
}

function renderCrosses() {
  const rows = crosses.filter(rowMatches);
  bodies.crosses.innerHTML = rows.length
    ? rows.map((row) => `
      <tr>
        <td class="symbol">${row.symbol}</td>
        <td><span class="bias ${biasClass(row.bias)}">${row.bias}</span></td>
        <td><span class="bias ${biasClass(row.prev)}">${row.prev}</span></td>
        <td><span class="bias ${biasClass(row.retailBias || "n/a")}">${row.retailBias || "n/a"}</span></td>
        <td class="score">${row.score.toFixed(1)}</td>
        <td class="${changeClass(row.change)}">${row.change}</td>
        <td class="read">${row.read}</td>
      </tr>
    `).join("")
    : emptyRow(7);
}

function renderFutures() {
  const rows = futures.filter(rowMatches);
  bodies.futures.innerHTML = rows.length
    ? rows.map((row) => `
      <tr>
        <td class="symbol">${row.symbol}</td>
        <td>${row.category}</td>
        <td>${row.market}</td>
        <td><span class="bias ${biasClass(row.bias)}">${row.bias}</span></td>
        <td><span class="bias ${biasClass(row.prev)}">${row.prev}</span></td>
        <td><span class="bias ${biasClass(row.retailBias || "n/a")}">${row.retailBias || "n/a"}</span></td>
        <td class="score">${row.net}</td>
        <td class="${String(row.weekly).startsWith("+") ? "change-up" : String(row.weekly).startsWith("-") ? "change-down" : ""}">${row.weekly}</td>
        <td>${row.oi}</td>
        <td class="read">${row.read}</td>
      </tr>
    `).join("")
    : emptyRow(10);
}

function renderRates() {
  const rows = rates.filter(rowMatches);
  bodies.rates.innerHTML = rows.length
    ? rows.map((row) => `
      <tr>
        <td class="symbol">${row.symbol}</td>
        <td>${row.market}</td>
        <td><span class="bias ${biasClass(row.bias)}">${row.bias}</span></td>
        <td><span class="bias ${biasClass(row.prev)}">${row.prev}</span></td>
        <td><span class="bias ${biasClass(row.retailBias || "n/a")}">${row.retailBias || "n/a"}</span></td>
        <td class="score">${row.net}</td>
        <td class="${row.weekly.startsWith("+") ? "change-up" : "change-down"}">${row.weekly}</td>
        <td>${row.oi}</td>
        <td class="read">${row.read}</td>
      </tr>
    `).join("")
    : emptyRow(9);
}

function renderPolicyRates() {
  const rows = policyRates.filter(rowMatches);
  bodies.policyRates.innerHTML = rows.length
    ? rows.map((row) => `
      <tr>
        <td class="symbol">${row.currency}</td>
        <td>${row.bank}</td>
        <td class="rate-${row.level}">${row.rate}</td>
        <td>${row.decision}</td>
        <td>${row.next}</td>
        <td class="read">${row.context}</td>
      </tr>
    `).join("")
    : emptyRow(6);
}

function renderPanels() {
  panels.forEach((panel) => {
    const shouldShow = activeView === "all" || panel.dataset.panel === activeView;
    panel.classList.toggle("hidden", !shouldShow);
  });
}

function render() {
  renderMajors();
  renderCrosses();
  renderFutures();
  renderPolicyRates();
  renderRates();
  renderPanels();
}

function setStatus(message, type = "") {
  refreshStatus.textContent = message;
  refreshStatus.classList.toggle("ok", type === "ok");
  refreshStatus.classList.toggle("error", type === "error");
}

function applyPayload(payload, sourceLabel) {
  majors = payload.majors || majors;
  crosses = payload.crosses || crosses;
  futures = payload.futures || futures;
  rates = payload.rates || rates;
  policyRates = payload.policyRates || policyRates;
  const asOf = payload.asOf || "unknown";
  const updated = payload.updatedAt ? new Date(payload.updatedAt).toLocaleString() : "local";
  document.querySelector(".status-strip span:first-child").innerHTML = `AS OF <strong>${asOf}</strong>`;
  footerSource.textContent = `Source: CFTC futures-only COT, positions as of ${asOf}; central-bank policy rates verified 2026-05-25.`;
  setStatus(`${sourceLabel}: loaded CFTC positions as of ${asOf}. Updated ${updated}.`, "ok");
  render();
}

async function loadServerData() {
  try {
    const response = await fetch(`${apiBase}/api/data`, { cache: "no-store" });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    applyPayload(await response.json(), "Live mode");
  } catch {
    setStatus("Static snapshot loaded. Start the local refresh server, then press REFRESH to update from CFTC.");
  }
}

async function refreshData() {
  refreshButton.disabled = true;
  refreshButton.classList.add("loading");
  refreshButton.textContent = "UPDATING";
  setStatus("Refreshing latest CFTC files and recalculating COT bias...");
  try {
    const response = await fetch(`${apiBase}/api/refresh`, {
      method: "POST",
      cache: "no-store",
    });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    applyPayload(await response.json(), "Refresh complete");
  } catch (error) {
    setStatus(`Refresh failed. Start server with: python cot_refresh_server.py. ${error.message}`, "error");
  } finally {
    refreshButton.disabled = false;
    refreshButton.classList.remove("loading");
    refreshButton.textContent = "REFRESH";
  }
}

segmentButtons.forEach((button) => {
  button.addEventListener("click", () => {
    activeView = button.dataset.view;
    window.history.replaceState(null, "", `#${activeView}`);
    segmentButtons.forEach((item) => item.classList.toggle("active", item === button));
    renderPanels();
  });
});

searchInput.addEventListener("input", (event) => {
  searchTerm = event.target.value.trim().toLowerCase();
  render();
});

refreshButton.addEventListener("click", refreshData);

render();
loadServerData();
