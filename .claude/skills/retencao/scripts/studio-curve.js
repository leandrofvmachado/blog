() => {
  // Reads the retention chart of the open Studio "Engajamento" tab (no API lag).
  const found = [];
  const walk = (root) => root.querySelectorAll("*").forEach((e) => {
    if (e.shadowRoot) walk(e.shadowRoot);
    if (e.tagName !== "path" || !/line-series/.test(e.getAttribute("class") || "")) return;
    const ticks = [...e.closest("svg").querySelectorAll(".tick")].map((t) => ({
      text: t.textContent.trim(),
      xy: (t.getAttribute("transform") || "").match(/[\d.]+/g).map(Number),
    }));
    const pct = ticks.filter((t) => /%$/.test(t.text));
    const time = ticks.filter((t) => /^\d+(:\d\d)+$/.test(t.text));
    if (!pct.length || !time.length) return;
    found.push({
      id: (location.pathname.match(/video\/([\w-]{11})/) || [])[1],
      top: Math.max(...pct.map((t) => parseFloat(t.text))),
      zero_y: Math.max(...pct.map((t) => t.xy[1])),
      width: Math.max(...time.map((t) => t.xy[0])),
      end: time.at(-1).text,
      d: e.getAttribute("d"),
    });
  });
  walk(document);
  return found[0] || "no retention chart: open the Engajamento tab, or too few views";
}
