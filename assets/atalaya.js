/* Atalaya case study: tally of tests, result charts and tooltips, in EN/ES/IT.
   Charts are drawn at the container's real width so text never shrinks on phones. */
(() => {
  const NS = "http://www.w3.org/2000/svg";
  const $ = (s, el = document) => el.querySelector(s);
  const LANG = ["es", "it"].includes(document.documentElement.lang) ? document.documentElement.lang : "en";
  // 0.58 → "0,58" in ES/IT; percentages take a space before % in Spanish only
  const num = (v, d = 2) => (v < 0 ? "−" : "") + Math.abs(v).toFixed(d).replace(".", LANG === "en" ? "." : ",");
  const pc = (s) => (LANG === "es" ? `${s} %` : `${s}%`);

  // ---------------------------------------------------------------- strings
  const S = {
    en: {
      q: ["What to buy", "How much to hold", "Where to put it"],
      rows: ["Insider purchases", "Earnings-release tone", "Value, quality, profitability", "Filing events", "Seasonality", "Short interest", "Earnings-announcement premium", "Fusion of all modules", "Text changes in 10-K and 10-Q", "Macro indicators", "Trend and volatility on the S&P 500", "Trend and momentum across asset classes"],
      fail: (n, i, t) => `${n}, test ${i} of ${t}: did not pass.`,
      pend: (i, t) => `10-K/10-Q text, test ${i} of ${t}: registered, waiting for the data.`,
      fusionFail: (i) => `Fusion, test ${i} of 7: did not pass.`,
      tip: {
        C1: "<strong>C1, short-interest ratio</strong>Ranks stocks for real (IC t 3.31, annual placebo 0.002) but loses 0.56% a month after costs.",
        C2: "Short interest, test 2 of 2: did not pass.",
        P1: "<strong>P1, announcement premium</strong>IC t 3.26 and +0.26% net per window, but the annual placebo is 0.018 (bar: 0.01).",
        U5: "<strong>U5, equal-weight fusion</strong>IC t 3.43 with deciles rising like a staircase, but placebo 0.012 and +0.08% net in the top decile.",
        U6: "Fusion with weights learned from past IC: worse than equal weights (IC t 1.40).",
        U7: "Fusion with ridge weights: worse than equal weights (IC t 1.57).",
        R1: "<strong>R1, 200-day trend</strong>The market's Sharpe ratio with half its drawdown. Useful, but not alpha.",
        R2: "<strong>R2, volatility targeting</strong>Best in 2006–2021, worse than the market in 1964–2005.",
        R3: "<strong>R3, trend × volatility</strong>Smallest drawdown in both samples, not alpha.",
        D1: "D1, 12-month trend: −11% drawdown, alpha t 1.39.",
        D2: "<strong>D2, 10-month moving average</strong>−9% worst drawdown instead of −33%. Not alpha (t 1.92), so it runs as insurance.",
        D3: "D3, trend with inverse-volatility weights: −11% drawdown, alpha t 2.09.",
        D4: "D4, cross-asset momentum: worse than equal weights.",
      },
      sum: (r, p, c, k) => `<strong>${r} tests run</strong> and ${p} waiting for data. None has passed the bar for picking stocks; ${c} came close, and ${k} rule runs as insurance.`,
      ic: {
        aria: "Information coefficient t-statistic of the strongest stock signals against the bar of 3",
        bar: "bar: t ≥ 3", placebo: "placebo",
        items: [
          ["Post-earnings drift", "+7% a year of portfolio alpha, but all ten deciles gained: survivorship bias, not ranking."],
          ["Fusion without the new pieces", "Same months and companies as the equal-weight fusion, before adding the premium, short interest and events."],
          ["Fusion, learned weights", "Weights from past IC concentrate on value, which comes and goes."],
          ["Fusion, ridge weights", "Higher average IC, much less stable month to month."],
          ["Gross profitability", "The only fundamentals measure with stable information. Not enough on its own."],
          ["Earnings tone, next day", "Predicts the opening gap: the market prices the tone in at the open."],
          ["Announcement premium", "Annual placebo 0.018, above the 0.01 bar. +0.26% net per window."],
          ["Short interest", "Passes both statistical tests; monthly turnover leaves it at −0.56% a month net."],
          ["Fusion, equal weights", "Best result so far. Annual placebo 0.012; top decile +0.73% gross, +0.08% net per quarter."],
        ],
      },
      cost: {
        aria: "Top decile of the equal-weight fusion: +0.73% gross, about 0.65 points of costs, +0.08% net per quarter",
        bars: ["Gross edge", "Trading costs", "Net"], vals: ["+0.73%", "−0.65 pts", "+0.08%"],
        tipCost: "Commission, spread and slippage on entry and exit.",
        tipRet: "Excess return over SPY per 63-session window, top decile.",
      },
      sharpe: {
        aria: "Sharpe ratio of each rule in 2006–2021 and in 1964–2005",
        names: [["Buy and hold", "Market"], ["R1 trend", "R1"], ["R2 volatility", "R2"], ["R3 trend × volatility", "R3"]],
        a: ["2006–2021", "2006–21", "where rules were designed", "designed"],
        b: ["1964–2005", "1964–2005", "never used before", "unseen"],
        tip: (a, b, dd) => `Sharpe ${a} → ${b}. Worst drawdown ${dd}.`,
      },
      alloc: {
        aria: "Annual return against worst drawdown for five allocation rules, 2007–2021",
        names: [["Equal weight", "Equal weight"], ["D4 momentum", "D4"], ["D1 12-month trend", "D1"], ["D3 trend + inverse vol", "D3"], ["D2 10-month average", "D2"]],
        y: "annual return", x: "worst drawdown →",
        tip: (r, dd, sh) => `${r}% a year, worst drawdown −${dd}%, Sharpe ${sh}.`,
      },
    },
    es: {
      q: ["Qué comprar", "Cuánto invertir", "Dónde invertir"],
      rows: ["Compras de insiders", "Tono de los resultados", "Valor, calidad y rentabilidad", "Eventos de la SEC", "Estacionalidad", "Posiciones cortas", "Prima del anuncio de resultados", "Fusión de todos los módulos", "Cambios de texto en los 10-K y 10-Q", "Indicadores macro", "Tendencia y volatilidad en el S&P 500", "Tendencia y momentum entre clases de activo"],
      fail: (n, i, t) => `${n}, prueba ${i} de ${t}: no pasó.`,
      pend: (i, t) => `Texto de los 10-K y 10-Q, prueba ${i} de ${t}: registrada, a la espera de los datos.`,
      fusionFail: (i) => `Fusión, prueba ${i} de 7: no pasó.`,
      tip: {
        C1: "<strong>C1, ratio de posiciones cortas</strong>Ordena las acciones de verdad (IC t 3,31, placebo anual 0,002), pero pierde un 0,56 % al mes después de costes.",
        C2: "Posiciones cortas, prueba 2 de 2: no pasó.",
        P1: "<strong>P1, prima del anuncio</strong>IC t 3,26 y +0,26 % neto por ventana, pero el placebo anual da 0,018 (listón: 0,01).",
        U5: "<strong>U5, fusión con pesos iguales</strong>IC t 3,43 y deciles que suben casi en escalera, pero placebo 0,012 y +0,08 % neto en el mejor decil.",
        U6: "Fusión con pesos aprendidos del IC pasado: peor que con pesos iguales (IC t 1,40).",
        U7: "Fusión con pesos de una regresión ridge: peor que con pesos iguales (IC t 1,57).",
        R1: "<strong>R1, tendencia de 200 sesiones</strong>El Sharpe del mercado con la mitad de su caída. Útil, pero no es alfa.",
        R2: "<strong>R2, gestión por volatilidad</strong>La mejor en 2006–2021 y peor que el mercado en 1964–2005.",
        R3: "<strong>R3, tendencia × volatilidad</strong>La menor caída en las dos muestras; no es alfa.",
        D1: "D1, tendencia de 12 meses: caída máxima del −11 %, t del alfa 1,39.",
        D2: "<strong>D2, media de 10 meses</strong>Peor caída del −9 % frente al −33 %. No es alfa (t 1,92), así que funciona como seguro.",
        D3: "D3, tendencia con pesos inversos a la volatilidad: caída máxima del −11 %, t del alfa 2,09.",
        D4: "D4, momentum entre activos: peor que pesos iguales.",
      },
      sum: (r, p, c, k) => `<strong>${r} pruebas hechas</strong> y ${p} a la espera de datos. Ninguna ha superado el listón para elegir acciones; ${c} se han quedado cerca y ${k} regla funciona como seguro.`,
      ic: {
        aria: "Estadístico t del coeficiente de información de las señales más fuertes frente al listón de 3",
        bar: "listón: t ≥ 3", placebo: "placebo",
        items: [
          ["Deriva tras resultados", "+7 % al año de alfa en cartera, pero los diez deciles ganaban: sesgo de supervivencia, no capacidad de ordenar."],
          ["Fusión sin las piezas nuevas", "Mismos meses y empresas que la fusión con pesos iguales, antes de añadir la prima, las posiciones cortas y los eventos."],
          ["Fusión, pesos aprendidos", "Los pesos sacados del IC pasado se concentran en el valor, que va por rachas."],
          ["Fusión, pesos ridge", "IC medio más alto, pero mucho menos estable de un mes a otro."],
          ["Rentabilidad bruta", "La única medida de fundamentales con información estable. Por sí sola no basta."],
          ["Tono, día siguiente", "Anticipa el hueco de apertura: el mercado descuenta el tono nada más abrir."],
          ["Prima del anuncio", "Placebo anual de 0,018, por encima del listón de 0,01. +0,26 % neto por ventana."],
          ["Posiciones cortas", "Supera las dos pruebas estadísticas; la rotación mensual la deja en −0,56 % neto al mes."],
          ["Fusión, pesos iguales", "El mejor resultado hasta ahora. Placebo anual 0,012; el mejor decil gana +0,73 % bruto y +0,08 % neto por trimestre."],
        ],
      },
      cost: {
        aria: "Mejor decil de la fusión con pesos iguales: +0,73 % bruto, unos 0,65 puntos de costes y +0,08 % neto por trimestre",
        bars: ["Ventaja bruta", "Costes de operar", "Neto"], vals: ["+0,73 %", "−0,65 puntos", "+0,08 %"],
        tipCost: "Comisión, diferencial y deslizamiento al comprar y al vender.",
        tipRet: "Rentabilidad por encima del SPY por ventana de 63 sesiones, mejor decil.",
      },
      sharpe: {
        aria: "Ratio de Sharpe de cada regla en 2006–2021 y en 1964–2005",
        names: [["Comprar y mantener", "Mercado"], ["R1 tendencia", "R1"], ["R2 volatilidad", "R2"], ["R3 tendencia × volatilidad", "R3"]],
        a: ["2006–2021", "2006–21", "donde se diseñaron", "diseño"],
        b: ["1964–2005", "1964–2005", "nunca usado antes", "sin usar"],
        tip: (a, b, dd) => `Sharpe ${a} → ${b}. Peor caída ${dd}.`,
      },
      alloc: {
        aria: "Rentabilidad anual frente a peor caída de cinco reglas de asignación, 2007–2021",
        names: [["Pesos iguales", "Pesos iguales"], ["D4 momentum", "D4"], ["D1 tendencia 12 meses", "D1"], ["D3 tendencia + vol. inversa", "D3"], ["D2 media de 10 meses", "D2"]],
        y: "rentabilidad anual", x: "peor caída →",
        tip: (r, dd, sh) => `${r} % al año, peor caída −${dd} %, Sharpe ${sh}.`,
      },
    },
    it: {
      q: ["Cosa comprare", "Quanto investire", "Dove investire"],
      rows: ["Acquisti degli insider", "Tono dei risultati", "Valore, qualità, redditività", "Eventi SEC", "Stagionalità", "Posizioni corte", "Premio all'annuncio dei risultati", "Fusione di tutti i moduli", "Modifiche al testo di 10-K e 10-Q", "Indicatori macro", "Trend e volatilità sull'S&P 500", "Trend e momentum tra classi di attivo"],
      fail: (n, i, t) => `${n}, test ${i} di ${t}: non superato.`,
      pend: (i, t) => `Testo di 10-K e 10-Q, test ${i} di ${t}: registrato, in attesa dei dati.`,
      fusionFail: (i) => `Fusione, test ${i} di 7: non superato.`,
      tip: {
        C1: "<strong>C1, rapporto di posizioni corte</strong>Ordina davvero i titoli (IC t 3,31, placebo annuale 0,002), ma perde lo 0,56% al mese al netto dei costi.",
        C2: "Posizioni corte, test 2 di 2: non superato.",
        P1: "<strong>P1, premio all'annuncio</strong>IC t 3,26 e +0,26% netto per finestra, ma il placebo annuale è 0,018 (soglia: 0,01).",
        U5: "<strong>U5, fusione a pesi uguali</strong>IC t 3,43 e decili che salgono quasi a scala, ma placebo 0,012 e +0,08% netto nel decile migliore.",
        U6: "Fusione con pesi appresi dall'IC passato: peggio dei pesi uguali (IC t 1,40).",
        U7: "Fusione con pesi da regressione ridge: peggio dei pesi uguali (IC t 1,57).",
        R1: "<strong>R1, trend a 200 sedute</strong>Lo Sharpe del mercato con metà del suo drawdown. Utile, ma non è alfa.",
        R2: "<strong>R2, gestione della volatilità</strong>La migliore nel 2006–2021, peggio del mercato nel 1964–2005.",
        R3: "<strong>R3, trend × volatilità</strong>Il drawdown più contenuto in entrambi i campioni; non è alfa.",
        D1: "D1, trend a 12 mesi: drawdown del −11%, t dell'alfa 1,39.",
        D2: "<strong>D2, media mobile a 10 mesi</strong>Drawdown peggiore del −9% invece del −33%. Non è alfa (t 1,92), quindi funziona come assicurazione.",
        D3: "D3, trend con pesi inversi alla volatilità: drawdown del −11%, t dell'alfa 2,09.",
        D4: "D4, momentum tra classi di attivo: peggio dei pesi uguali.",
      },
      sum: (r, p, c, k) => `<strong>${r} test eseguiti</strong> e ${p} in attesa dei dati. Nessuno ha superato la soglia per scegliere i titoli; ${c} ci sono andati vicino e ${k} regola funziona come assicurazione.`,
      ic: {
        aria: "Statistica t del coefficiente di informazione dei segnali più forti rispetto alla soglia di 3",
        bar: "soglia: t ≥ 3", placebo: "placebo",
        items: [
          ["Deriva post-risultati", "+7% annuo di alfa di portafoglio, ma tutti e dieci i decili guadagnavano: survivorship bias, non capacità di ordinare."],
          ["Fusione senza i nuovi pezzi", "Stessi mesi e aziende della fusione a pesi uguali, prima di aggiungere il premio, le posizioni corte e gli eventi."],
          ["Fusione, pesi appresi", "I pesi ricavati dall'IC passato si concentrano sul valore, che va a fasi."],
          ["Fusione, pesi ridge", "IC medio più alto, ma molto meno stabile da un mese all'altro."],
          ["Redditività lorda", "L'unica misura dei fondamentali con un'informazione stabile. Da sola non basta."],
          ["Tono, giorno dopo", "Anticipa il gap di apertura: il mercato sconta il tono già all'apertura."],
          ["Premio all'annuncio", "Placebo annuale 0,018, sopra la soglia di 0,01. +0,26% netto per finestra."],
          ["Posizioni corte", "Supera entrambi i test statistici; la rotazione mensile la porta a −0,56% netto al mese."],
          ["Fusione, pesi uguali", "Il miglior risultato finora. Placebo annuale 0,012; decile migliore +0,73% lordo e +0,08% netto a trimestre."],
        ],
      },
      cost: {
        aria: "Decile migliore della fusione a pesi uguali: +0,73% lordo, circa 0,65 punti di costi e +0,08% netto a trimestre",
        bars: ["Vantaggio lordo", "Costi di negoziazione", "Netto"], vals: ["+0,73%", "−0,65 punti", "+0,08%"],
        tipCost: "Commissioni, spread e slippage in entrata e in uscita.",
        tipRet: "Rendimento in eccesso sull'SPY per finestra di 63 sedute, decile migliore.",
      },
      sharpe: {
        aria: "Indice di Sharpe di ogni regola nel 2006–2021 e nel 1964–2005",
        names: [["Buy and hold", "Mercato"], ["R1 trend", "R1"], ["R2 volatilità", "R2"], ["R3 trend × volatilità", "R3"]],
        a: ["2006–2021", "2006–21", "dove sono state progettate", "progettazione"],
        b: ["1964–2005", "1964–2005", "mai usato prima", "inedito"],
        tip: (a, b, dd) => `Sharpe ${a} → ${b}. Drawdown peggiore ${dd}.`,
      },
      alloc: {
        aria: "Rendimento annuo rispetto al drawdown peggiore di cinque regole di allocazione, 2007–2021",
        names: [["Pesi uguali", "Pesi uguali"], ["D4 momentum", "D4"], ["D1 trend a 12 mesi", "D1"], ["D3 trend + vol. inversa", "D3"], ["D2 media a 10 mesi", "D2"]],
        y: "rendimento annuo", x: "drawdown peggiore →",
        tip: (r, dd, sh) => `${r}% annuo, drawdown peggiore −${dd}%, Sharpe ${sh}.`,
      },
    },
  }[LANG];

  // ---------------------------------------------------------------- tally
  const F = (n, name) => Array.from({ length: n }, (_, i) => ({ s: "fail", tip: S.fail(name, i + 1, n) }));
  const R = S.rows, T = S.tip;
  const TALLY = [
    { q: S.q[0], rows: [
      { name: R[0], dots: F(13, R[0]) },
      { name: R[1], dots: F(20, R[1]) },
      { name: R[2], dots: F(10, R[2]) },
      { name: R[3], dots: F(4, R[3]) },
      { name: R[4], dots: F(3, R[4]) },
      { name: R[5], dots: [{ s: "close", tip: T.C1 }, { s: "fail", tip: T.C2 }] },
      { name: R[6], dots: [{ s: "close", tip: T.P1 }] },
      { name: R[7], dots: [
        ...[1, 2, 3, 4].map((i) => ({ s: "fail", tip: S.fusionFail(i) })),
        { s: "close", tip: T.U5 }, { s: "fail", tip: T.U6 }, { s: "fail", tip: T.U7 } ] },
      { name: R[8], dots: Array.from({ length: 5 }, (_, i) => ({ s: "pending", tip: S.pend(i + 1, 5) })) },
    ] },
    { q: S.q[1], rows: [
      { name: R[9], dots: F(10, R[9]) },
      { name: R[10], dots: [{ s: "fail", tip: T.R1 }, { s: "fail", tip: T.R2 }, { s: "fail", tip: T.R3 }] },
    ] },
    { q: S.q[2], rows: [
      { name: R[11], dots: [{ s: "fail", tip: T.D1 }, { s: "kept", tip: T.D2 }, { s: "fail", tip: T.D3 }, { s: "fail", tip: T.D4 }] },
    ] },
  ];

  const attr = (s) => s.replace(/"/g, "&quot;");
  function renderTally() {
    const box = $("#tally-body");
    if (!box) return;
    let run = 0, close = 0, kept = 0, pending = 0;
    box.innerHTML = TALLY.map((g) => `<div class="tally-q"><h3>${g.q}</h3>${g.rows.map((r) =>
      `<div class="tally-row"><span class="tally-name">${r.name}</span><span class="tally-dots">${r.dots.map((d) => {
        if (d.s === "pending") pending++; else run++;
        if (d.s === "close") close++;
        if (d.s === "kept") kept++;
        return `<button type="button" class="dot ${d.s}" data-tip="${attr(d.tip)}" aria-label="${attr(d.tip.replace(/<\/strong>/g, ". ").replace(/<[^>]+>/g, ""))}"></button>`;
      }).join("")}</span></div>`).join("")}</div>`).join("");
    const sum = $("#tally-sum");
    if (sum) sum.innerHTML = S.sum(run, pending, close, kept);
  }

  // ---------------------------------------------------------------- svg helpers
  function svg(w, h, label) {
    const s = document.createElementNS(NS, "svg");
    s.setAttribute("viewBox", `0 0 ${w} ${h}`);
    s.setAttribute("width", w);
    s.setAttribute("height", h);
    s.setAttribute("role", "img");
    s.setAttribute("aria-label", label);
    return s;
  }
  function el(parent, tag, attrs = {}, text) {
    const e = document.createElementNS(NS, tag);
    for (const [k, v] of Object.entries(attrs)) if (v !== undefined) e.setAttribute(k, v);
    if (text !== undefined) e.textContent = text;
    parent.appendChild(e);
    return e;
  }
  function hatch(s) {
    const defs = el(s, "defs");
    const p = el(defs, "pattern", { id: "hatch", width: 6, height: 6, patternUnits: "userSpaceOnUse", patternTransform: "rotate(45)" });
    el(p, "rect", { width: 6, height: 6, fill: "#eef0f5" });
    el(p, "line", { x1: 0, y1: 0, x2: 0, y2: 6, stroke: "#9aa1b8", "stroke-width": 2 });
  }
  // keep labels at least `gap` apart vertically, preserving order
  function dodge(items, gap, lo, hi) {
    const s = [...items].sort((a, b) => a.y - b.y);
    for (let i = 1; i < s.length; i++) if (s[i].y - s[i - 1].y < gap) s[i].y = s[i - 1].y + gap;
    const over = s.length ? s[s.length - 1].y - hi : 0;
    if (over > 0) s.forEach((d) => (d.y -= over));
    for (let i = s.length - 2; i >= 0; i--) if (s[i + 1].y - s[i].y < gap) s[i].y = s[i + 1].y - gap;
    if (s.length && s[0].y < lo) { const d = lo - s[0].y; s.forEach((x) => (x.y += d)); }
    return items;
  }

  // ---------------------------------------------------------------- 1. information coefficient t
  const ICT = [
    { t: 0.68 }, { t: 1.04 }, { t: 1.40 }, { t: 1.57 }, { t: 1.8 }, { t: 2.7 },
    { t: 3.26, c: "close", p: 0.018 }, { t: 3.31, c: "close", p: 0.002 }, { t: 3.43, c: "close", p: 0.012 },
  ].map((d, i) => ({ ...d, n: S.ic.items[i][0], tip: S.ic.items[i][1] }));
  function chartIC(box) {
    const W = box.clientWidth, narrow = W < 520;
    const L = narrow ? 0 : 210, R = narrow ? 44 : 92, row = narrow ? 46 : 32, top = 26;
    const H = top + ICT.length * row + 30;
    const s = svg(W, H, S.ic.aria);
    const x = (t) => L + (t / 4) * (W - L - R);
    for (const t of [0, 1, 2, 3, 4]) {
      el(s, "line", { class: t === 0 ? "c-axis" : "c-grid", x1: x(t), x2: x(t), y1: top - 6, y2: H - 24 });
      el(s, "text", { class: "c-tick", x: x(t), y: H - 6, "text-anchor": "middle" }, t);
    }
    el(s, "line", { class: "c-bar-line", x1: x(3), x2: x(3), y1: 6, y2: H - 24 });
    el(s, "text", { class: "c-bar-txt", x: x(3) - 6, y: 14, "text-anchor": "end" }, S.ic.bar);
    ICT.forEach((d, i) => {
      const cy = top + i * row + (narrow ? 28 : row / 2);
      const g = el(s, "g", { "data-tip": `<strong>${d.n}: t ${num(d.t)}</strong>${d.tip}`, tabindex: 0 });
      if (narrow) el(g, "text", { class: "c-lab" + (d.c ? " strong" : ""), x: 0, y: cy - 12 }, d.n);
      else el(g, "text", { class: "c-lab" + (d.c ? " strong" : ""), x: L - 12, y: cy + 4.5, "text-anchor": "end" }, d.n);
      el(g, "line", { class: "c-stem " + (d.c || ""), x1: x(0), x2: x(d.t), y1: cy, y2: cy });
      el(g, "circle", { class: "c-pt " + (d.c || ""), cx: x(d.t), cy, r: 6 });
      if (d.p) el(g, "text", { class: "c-note", x: x(d.t) + 11, y: cy + 4.5 }, narrow ? `p ${num(d.p, 3)}` : `${S.ic.placebo} ${num(d.p, 3)}`);
      el(g, "rect", { class: "hit", x: 0, y: cy - row / 2, width: W, height: row });
    });
    return s;
  }

  // ---------------------------------------------------------------- 2. gross vs net
  function chartCost(box) {
    const W = Math.min(box.clientWidth, 520), H = 250, top = 24, base = 200, L = 8;
    const s = svg(W, H, S.cost.aria);
    hatch(s);
    const y = (v) => base - (v / 0.8) * (base - top);
    const bw = Math.min(110, (W - L * 2) / 3 - 24), gx = (W - L * 2) / 3;
    const bars = [{ a: 0, b: 0.73, c: "close" }, { a: 0.08, b: 0.73, c: "cost" }, { a: 0, b: 0.08, c: "close" }];
    el(s, "line", { class: "c-axis", x1: 0, x2: W, y1: base, y2: base });
    bars.forEach((d, i) => {
      const cx = L + gx * i + gx / 2, k = S.cost.bars[i], v = S.cost.vals[i];
      const g = el(s, "g", { "data-tip": `<strong>${k}: ${v}</strong>${i === 1 ? S.cost.tipCost : S.cost.tipRet}`, tabindex: 0 });
      el(g, "rect", { class: "c-rect " + d.c, x: cx - bw / 2, y: y(d.b), width: bw, height: Math.max(2, y(d.a) - y(d.b)), rx: 4 });
      el(g, "text", { class: "c-val", x: cx, y: y(d.b) - 8, "text-anchor": "middle" }, v);
      el(g, "text", { class: "c-lab", x: cx, y: base + 22, "text-anchor": "middle" }, k);
      el(g, "rect", { class: "hit", x: cx - gx / 2, y: 0, width: gx, height: H });
      if (i < 2) el(s, "line", { class: "c-grid", x1: cx + bw / 2, x2: cx + gx - bw / 2, y1: y(i === 0 ? 0.73 : 0.08), y2: y(i === 0 ? 0.73 : 0.08) });
    });
    return s;
  }

  // ---------------------------------------------------------------- 3. Sharpe, two samples
  const SHARPE = [
    { a: 0.58, b: 0.37, c: "ref", dd: [55, 49] },
    { a: 0.55, b: 0.50, c: "kept", dd: [26, 35] },
    { a: 0.71, b: 0.29, c: "", dd: [35, 34] },
    { a: 0.62, b: 0.40, c: "", dd: [21, 18] },
  ].map((d, i) => ({ ...d, n: S.sharpe.names[i][0], s: S.sharpe.names[i][1] }));
  function chartSharpe(box) {
    const W = box.clientWidth, narrow = W < 480;
    const lw = narrow ? 84 : 170, H = 300, top = 44, bot = 262;
    const x1 = lw + (narrow ? 18 : 40), x2 = W - lw - (narrow ? 18 : 40);
    const s = svg(W, H, S.sharpe.aria);
    const y = (v) => bot - ((v - 0.2) / 0.6) * (bot - top);
    const A = S.sharpe.a, B = S.sharpe.b, k = narrow ? 1 : 0;
    el(s, "text", { class: "c-lab strong", x: x1, y: 16, "text-anchor": "middle" }, A[k]);
    el(s, "text", { class: "c-note", x: x1, y: 32, "text-anchor": "middle" }, A[2 + k]);
    el(s, "text", { class: "c-lab strong", x: x2, y: 16, "text-anchor": "middle" }, B[k]);
    el(s, "text", { class: "c-note", x: x2, y: 32, "text-anchor": "middle" }, B[2 + k]);
    el(s, "line", { class: "c-axis", x1, x2: x1, y1: top - 4, y2: bot + 6 });
    el(s, "line", { class: "c-axis", x1: x2, x2, y1: top - 4, y2: bot + 6 });
    const la = dodge(SHARPE.map((d) => ({ y: y(d.a) })), 17, top, bot + 8);
    const lb = dodge(SHARPE.map((d) => ({ y: y(d.b) })), 17, top, bot + 8);
    [2, 3, 1, 0].forEach((i) => {
      const d = SHARPE[i], name = narrow ? d.s : d.n, strong = d.c ? " strong" : "";
      const dd = `${pc("−" + d.dd[0])} / ${pc("−" + d.dd[1])}`;
      const g = el(s, "g", { "data-tip": `<strong>${d.n}</strong>${S.sharpe.tip(num(d.a), num(d.b), dd)}`, tabindex: 0 });
      el(g, "line", { class: "c-line " + d.c, x1, x2, y1: y(d.a), y2: y(d.b) });
      el(g, "circle", { class: "c-pt " + d.c, cx: x1, cy: y(d.a), r: 5.5 });
      el(g, "circle", { class: "c-pt " + d.c, cx: x2, cy: y(d.b), r: 5.5 });
      el(g, "text", { class: "c-lab" + strong, x: x1 - 12, y: la[i].y + 4.5, "text-anchor": "end" }, `${name} ${num(d.a)}`);
      el(g, "text", { class: "c-lab" + strong, x: x2 + 12, y: lb[i].y + 4.5 }, `${num(d.b)} ${name}`);
      el(g, "path", { class: "hit", d: `M${x1 - lw} ${la[i].y - 9} H${x1} L${x2} ${y(d.b) - 9} H${W} V${lb[i].y + 9} H${x2} L${x1} ${y(d.a) + 9} H${x1 - lw} Z` });
    });
    return s;
  }

  // ---------------------------------------------------------------- 4. return vs drawdown
  const ALLOC = [
    { dd: 33, r: 6.0, sh: 0.53, c: "ref", dx: -10, dy: -12, a: "end" },
    { dd: 30, r: 6.5, sh: 0.47, c: "", dx: 10, dy: -10, a: "start" },
    { dd: 11, r: 4.4, sh: 0.60, c: "", dx: 12, dy: -8, a: "start" },
    { dd: 11, r: 4.3, sh: 0.74, c: "", dx: 12, dy: 16, a: "start" },
    { dd: 9, r: 4.8, sh: 0.68, c: "kept", dx: 12, dy: -12, a: "start" },
  ].map((d, i) => ({ ...d, n: S.alloc.names[i][0], s: S.alloc.names[i][1] }));
  function chartAlloc(box) {
    const W = box.clientWidth, H = 316, L = 44, R = 18, top = 40, bot = 268;
    const s = svg(W, H, S.alloc.aria);
    const x = (dd) => L + (dd / 36) * (W - L - R);
    const y = (r) => bot - ((r - 3.5) / 3.5) * (bot - top);
    for (const r of [4, 5, 6, 7]) {
      el(s, "line", { class: "c-grid", x1: L, x2: W - R, y1: y(r), y2: y(r) });
      el(s, "text", { class: "c-tick", x: L - 8, y: y(r) + 4, "text-anchor": "end" }, pc(r));
    }
    for (const dd of [0, 10, 20, 30]) el(s, "text", { class: "c-tick", x: x(dd), y: bot + 20, "text-anchor": "middle" }, pc(dd ? "−" + dd : 0));
    el(s, "line", { class: "c-axis", x1: L, x2: W - R, y1: bot, y2: bot });
    el(s, "text", { class: "c-note", x: W - R, y: bot + 40, "text-anchor": "end" }, S.alloc.x);
    el(s, "text", { class: "c-note", x: 0, y: 14 }, S.alloc.y);
    const narrow = W < 460;
    ALLOC.forEach((d) => {
      const g = el(s, "g", { "data-tip": `<strong>${d.n}</strong>${S.alloc.tip(num(d.r, 1), d.dd, num(d.sh))}`, tabindex: 0 });
      el(g, "circle", { class: "c-pt " + d.c, cx: x(d.dd), cy: y(d.r), r: d.c === "kept" ? 8 : 6.5 });
      el(g, "text", { class: "c-lab" + (d.c ? " strong" : ""), x: x(d.dd) + d.dx, y: y(d.r) + d.dy, "text-anchor": d.a }, narrow ? d.s : d.n);
      el(g, "circle", { class: "hit", cx: x(d.dd), cy: y(d.r), r: 18 });
    });
    return s;
  }

  // ---------------------------------------------------------------- mount + tooltips
  const CHARTS = { ic: chartIC, cost: chartCost, sharpe: chartSharpe, alloc: chartAlloc };
  function drawAll() {
    document.querySelectorAll("[data-chart]").forEach((box) => {
      const fn = CHARTS[box.dataset.chart];
      if (!fn) return;
      box.querySelector("svg")?.remove();
      box.prepend(fn(box));
    });
  }

  function tips() {
    let tip = null, host = null;
    const show = (target, ev) => {
      const h = target.closest(".tip-host");
      if (!h) return;
      if (host !== h) { tip?.remove(); tip = document.createElement("div"); tip.className = "tip"; tip.setAttribute("role", "tooltip"); h.appendChild(tip); host = h; }
      tip.innerHTML = target.dataset.tip;
      const hb = h.getBoundingClientRect();
      let px, py;
      if (ev && ev.clientX) { px = ev.clientX - hb.left; py = ev.clientY - hb.top; }
      else { const tb = target.getBoundingClientRect(); px = tb.left + tb.width / 2 - hb.left; py = tb.top - hb.top; }
      const tw = tip.offsetWidth, th = tip.offsetHeight;
      const left = Math.min(Math.max(px - tw / 2, 4), hb.width - tw - 4);
      let top = py - th - 14;
      if (top < 0) top = py + 18;
      tip.style.left = left + "px";
      tip.style.top = top + "px";
      tip.classList.add("on");
    };
    const hide = () => tip?.classList.remove("on");
    document.addEventListener("pointermove", (e) => {
      const t = e.target.closest?.("[data-tip]");
      if (t) show(t, e); else hide();
    });
    document.addEventListener("focusin", (e) => { const t = e.target.closest?.("[data-tip]"); if (t) show(t); });
    document.addEventListener("focusout", hide);
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") hide(); });
  }

  renderTally();
  drawAll();
  tips();
  let rt, lastW = window.innerWidth;
  window.addEventListener("resize", () => {
    if (window.innerWidth === lastW) return;
    lastW = window.innerWidth;
    clearTimeout(rt);
    rt = setTimeout(drawAll, 120);
  });
})();
