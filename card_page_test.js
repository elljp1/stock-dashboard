/* Main page (card layout): every displayed stock gets a card with its own chart of actual closes and
 * the forecast points for the chosen period. Checks, on the built index.html with real data and on
 * dashboard.html with synthetic forecasts:
 *  - it boots, with the stock buttons in the user's order and one card per stock
 *  - each period: the open card's high/low results equal the plotted points, every plotted point
 *    is labelled on its chart with its price and its time (day) or date, and the timing stays honest
 *  - one click on a stock button selects and opens that stock
 *  - tap / hover and arrow keys read out a date and price; leaving hides the readout
 *  - invalid or offline updates keep the old data; a good update recovers
 *  - no claim of an edge, no dark mode */
const fs = require("fs");
const { JSDOM } = require("jsdom");

const DISPLAYED = ["TSLA", "HOOD", "META", "QQQ", "JPM", "GOOGL", "GC=F", "SPCX"];
const fails = [], check = (c, m) => { if (!c) fails.push(m); };
const delay = ms => new Promise(r => setTimeout(r, ms));
const rect = { left: 0, top: 0, width: 360, height: 270, right: 360, bottom: 270, x: 0, y: 0 };

function boot(html, fetchImpl) {
  const errors = [];
  const dom = new JSDOM(html, { runScripts: "dangerously", pretendToBeVisual: true, url: "https://elljp1.github.io/stock-dashboard/",
    beforeParse(w) {
      w.fetch = fetchImpl || (() => new Promise(() => {}));
      w.Element.prototype.scrollIntoView = function () {};
      w.SVGElement.prototype.getBoundingClientRect = () => rect;
      w.addEventListener("error", e => errors.push(String((e.error && e.error.stack) || e.message)));
    } });
  return { dom, w: dom.window, d: dom.window.document, errors };
}

/* synthetic forecast for one ticker (real page data otherwise) */
const data = fs.readFileSync("data.js", "utf8").split("\n").filter(l => !l.startsWith("const HILO = ")).join("\n");
const ALL = new Function(data + ";return DATA_ALL;")();
const T = DISPLAYED.find(t => ALL[t]);
const side = (price, time) => ({ price, lo: price - 2, hi: price + 2, time, pBar: 0.3, window: { centre: "10:30", p60: 0.6 } });
function hiloFor(resolved) {
  return { generatedAt: new Date().toISOString(), model: "hilo-2", targetSession: "2026-10-12",
    latest: { [T]: { premarket: { kind: "premarket", session: "2026-10-12", model: "hilo-2", lastBar: "2026-10-09 15:45",
      issuedAt: new Date().toISOString(), dataCutoff: "2026-10-09T16:00:00-04:00",
      high: side(110, "09:30"), low: side(100, resolved ? "15:45" : "09:30"),
      timing: { early: { time: "09:30", pBar: 0.6, p60: 0.8 }, late: { time: "15:45", pBar: 0.2, p60: 0.4 },
                pHighFirst: resolved ? 0.7 : 0.5, resolved } } } },
    periods: { [T]: { W: { start: "2026-10-12", end: "2026-10-16", high: null, low: null },
                      M: { start: "2026-10-01", end: "2026-10-31", high: { price: 123.45, date: "2026-10-06" }, low: { price: 90.5, date: "2026-10-01" } },
                      Y: { start: "2026-01-01", end: "2026-12-31", high: { price: 150, date: "2026-03-02" }, low: { price: 60, date: "2026-07-29" } } } },
    ledger: { ok: true, records: 1 }, history: [] };
}
const synthetic = hilo => fs.readFileSync("dashboard.html", "utf8")
  .replace('<script src="data.js"></script>', "<script>" + data + "\nconst HILO = " + JSON.stringify(hilo) + ";</script>");

(async () => {
  /* 1. the built page boots on real data */
  {
    const html = fs.readFileSync("index.html", "utf8");
    check(!/prefers-color-scheme:\s*dark/.test(html), "the page must not switch to dark mode");
    const { w, d, errors } = boot(html);
    await delay(300);
    const chips = [...d.querySelectorAll("#gTk button[data-t]")].map(b => b.dataset.t);
    check(JSON.stringify(chips) === JSON.stringify(DISPLAYED), "unexpected stock button order: " + chips.join(", "));
    const cards = [...d.querySelectorAll("#cards .tk")].map(c => c.dataset.t);
    check(JSON.stringify(cards) === JSON.stringify(DISPLAYED), "one card per displayed stock, same order: " + cards.join(", "));
    check(d.querySelectorAll("#cards svg.chart").length === DISPLAYED.length, "every card needs its chart");
    check(d.querySelectorAll("#gPeriod button").length === 4, "period picker must offer D W M Y");
    const act = d.getElementById("act").textContent;
    check(/Setup now|No setup now/.test(act), "setup card did not render");
    check(/Dip: |Pop: |Closest: /.test(act) && !/Projected (high|low)/.test(act), "setup card must follow the dip/pop rule, not projected turns: " + act.slice(0, 120));
    check(!/proven edge|trade this|REAL EDGE/i.test(d.body.textContent), "labels must not claim an edge or instruct trading");
    // every stock, every period: open card results equal the plotted points
    for (const t of DISPLAYED) {
      d.querySelector(`#gTk button[data-t="${t}"]`).click();
      check(w.eval("CUR") === t, "one click must select " + t);
      const card = d.querySelector(`.tk[data-t="${t}"]`);
      check(card && card.querySelector(".res"), t + ": a selected stock's card must open");
      for (const per of ["D", "W", "M", "Y"]) {
        d.querySelector(`#gPeriod button[data-p="${per}"]`).click();
        const v = w.__gView, res = d.querySelector(`.tk[data-t="${t}"] .res`);
        if (!v.rec) { check(/No forecast|unavailable/.test(res.textContent), t + " " + per + ": missing-forecast state not shown"); continue; }
        for (const s of ["high", "low"]) {
          check(Number(res.querySelector(`[data-side="${s}"]`).dataset.price) === v[s].price, `${t} ${per} ${s}: result must equal the plotted point`);
          check(v.fc.includes(v[s]), `${t} ${per} ${s}: result must be a plotted forecast point`);
        }
      }
      // readout: hover, keyboard, leave
      const svg = d.querySelector(`.tk[data-t="${t}"] svg.chart`), tip = d.getElementById("chartTooltip");
      svg.onpointermove({ clientX: 180, clientY: 130 });
      check(/\d{4}-\d{2}-\d{2}/.test(tip.textContent) && /\$/.test(tip.textContent), t + ": hover readout needs a date and a price: " + tip.textContent);
      svg.onpointerleave();
      check(tip.style.display === "none", t + ": leaving the chart must hide the readout");
      svg.onkeydown({ key: "ArrowLeft", preventDefault() {} });
      check(/Actual daily close/.test(tip.textContent), t + ": arrow keys must step through actual closes");
    }
    check(errors.length === 0, "runtime errors: " + errors.join(" | "));
  }

  /* 2. synthetic forecast: labels and honest timing, every period */
  for (const resolved of [false, true]) {
    const { w, d } = boot(synthetic(hiloFor(resolved)));
    await delay(150);
    d.querySelector(`#gTk button[data-t="${T}"]`).click();
    for (const per of ["D", "W", "M", "Y"]) {
      d.querySelector(`#gPeriod button[data-p="${per}"]`).click();
      const v = w.__gView, labs = w.__gLabels || [], res = d.querySelector(`.tk[data-t="${T}"] .res`);
      check(labs.length === v.fc.length && v.fc.every(p => labs.some(l => l.point === p)), per + ": every plotted prediction needs a chart label");
      check(labs.filter(l => l.main).length === 2, per + ": the two summary numbers must be the emphasised labels");
      for (const l of labs) {
        check(l.text.startsWith("$" + l.point.price.toFixed(2)), per + ": label price differs from the point: " + l.text);
        if (per === "D" && l.point.src === "day")
          check(resolved ? / (9:30a|3:45p)$/.test(l.text) : / 9:30a\/3:45p\?$/.test(l.text), "day label timing wrong (resolved=" + resolved + "): " + l.text);
        else check(l.text.endsWith(" " + Number(l.point.date.slice(5, 7)) + "/" + Number(l.point.date.slice(8, 10))), per + ": label must carry its date: " + l.text);
      }
      const turns = v.fc.filter(p => p.src === "turn");
      check(turns.length <= 5 && turns.every(p => p.date > v.lastClose && (per === "D" || p.date <= v.span[1])), per + ": turns outside the period or more than five");
      if (per === "D") {
        check(v.high.src === "day" && v.low.src === "day", "day results must stay the day forecast");
        const whens = [...res.querySelectorAll(".when")].slice(0, 2).map(e => e.textContent.trim());
        if (resolved) check(whens[0] === "9:30a" && whens[1] === "3:45p" && !/order \?/.test(res.textContent), "resolved order must time high and low: " + whens);
        else check(whens.every(x => x === "") && /1st ≈9:30a · 2nd ≈3:45p/.test(res.textContent) && /order \?/.test(res.textContent), "unresolved order must show the early/late pair only");
      }
      if (per === "M") check(/so far/.test(res.textContent) && /123\.45/.test(res.textContent) && /proj\. pt/.test(res.textContent), "month view must show projected points and the separate so-far actual");
    }
    // another stock has no synthetic forecast: its open card says so
    const other = DISPLAYED.find(t => t !== T);
    d.querySelector(`#gTk button[data-t="${other}"]`).click();
    check(/No forecast yet/.test(d.querySelector(`.tk[data-t="${other}"] .res`).textContent), "stock without a forecast must say so");
  }

  /* 3. update: invalid and offline keep the data; a good payload recovers */
  {
    const payload = fs.readFileSync("data.js", "utf8");
    let response = payload, offline = false;
    const { w, d, errors } = boot(fs.readFileSync("index.html", "utf8"),
      async () => { if (offline) throw Error("offline"); return { ok: true, status: 200, text: async () => response }; });
    await delay(200);
    const before = w.eval("JSON.stringify(DATA_ALL)");
    response = 'const DATA_ALL = {"TSLA":{"price":1}};';
    await d.getElementById("gUpd").onclick();
    check(w.eval("JSON.stringify(DATA_ALL)") === before && d.getElementById("gUpd").className === "bad", "invalid payload must not replace data and must be flagged");
    offline = true; await d.getElementById("gUpd").onclick();
    check(w.eval("JSON.stringify(DATA_ALL)") === before, "offline update must keep data");
    offline = false; response = payload; await d.getElementById("gUpd").onclick();
    check(d.getElementById("gUpd").className !== "bad" && !d.getElementById("gUpd").disabled, "a good update must recover");
    check(d.querySelectorAll("#cards .tk").length === DISPLAYED.length, "cards must survive an update");
    check(errors.length === 0, "runtime errors during update: " + errors.join(" | "));
  }

  if (fails.length) { console.error("CARD PAGE TEST FAILED:\n - " + fails.join("\n - ")); process.exit(1); }
  console.log("card page test OK: boots with every stock as a card, D/W/M/Y results equal plotted points, every prediction labelled, honest timing, readout, safe updates");
  process.exit(0);
})().catch(e => { console.error(e); process.exit(1); });
