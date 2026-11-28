// Atlas interactions: readout on hover/focus, technique filter, jump highlight.
(function () {
  const atlas = document.querySelector(".atlas");
  if (!atlas) return;

  const marks = Array.from(atlas.querySelectorAll(".mark"));
  const readout = atlas.querySelector(".readout");
  const defaultHTML = readout.innerHTML;
  const count = atlas.querySelector(".chip-count");
  const countTpl = atlas.dataset.countTemplate || "{n}";
  const chips = Array.from(atlas.querySelectorAll(".chip"));
  let active = null;

  function show(mark) {
    if (active) active.classList.remove("is-active");
    active = mark;
    mark.classList.add("is-active");
    readout.replaceChildren();
    const p = document.createElement("p");
    const title = document.createElement("span");
    title.className = "r-title";
    title.textContent = mark.dataset.title;
    const meta = document.createElement("span");
    meta.className = "r-meta";
    meta.textContent = "  " + mark.dataset.meta;
    const text = document.createElement("span");
    text.className = "r-text";
    text.textContent = mark.dataset.text;
    p.append(title, meta, text);
    readout.append(p);
  }

  function reset() {
    if (active) active.classList.remove("is-active");
    active = null;
    readout.innerHTML = defaultHTML;
  }

  marks.forEach((m) => {
    m.addEventListener("mouseenter", () => show(m));
    m.addEventListener("focus", () => show(m));
    m.addEventListener("mouseleave", () => { if (document.activeElement !== m) reset(); });
    m.addEventListener("blur", reset);
  });

  chips.forEach((chip) => {
    chip.addEventListener("click", () => {
      const tag = chip.dataset.tag;
      const already = chip.getAttribute("aria-pressed") === "true";
      const next = already || !tag ? "" : tag;
      chips.forEach((c) => c.setAttribute("aria-pressed", String(c.dataset.tag === next)));
      let n = 0;
      marks.forEach((m) => {
        const hit = !next || m.dataset.tags.split(" ").includes(next);
        m.classList.toggle("match", hit);
        if (hit) n++;
      });
      atlas.classList.toggle("filtering", Boolean(next));
      count.textContent = countTpl.replace("{n}", n);
    });
  });

  // Small screens: the chart scrolls sideways; start at the recent end.
  const scroller = atlas.querySelector(".atlas-scroll");
  if (scroller && scroller.scrollWidth > scroller.clientWidth) {
    scroller.scrollLeft = scroller.scrollWidth;
  }

  // Briefly highlight the entry a chart mark (or any in-page link) jumps to.
  function flash() {
    const id = decodeURIComponent(location.hash.slice(1));
    const el = id && document.getElementById(id);
    if (!el || el.tagName === "SECTION" || id === "top" || id === "main") return;
    el.classList.remove("flash");
    void el.offsetWidth;
    el.classList.add("flash");
  }
  window.addEventListener("hashchange", flash);
})();
