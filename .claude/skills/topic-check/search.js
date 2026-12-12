// Run with the Chrome MCP evaluate_script on a www.youtube.com tab (same-origin fetch).
// Edit QUERIES. Returns one line per video: query | title | channel | subs | views | age.
async () => {
  const QUERIES = ["limite do claude", "ia vai substituir os devs"];
  const PER_QUERY = 8;
  const vids = [];
  for (const q of QUERIES) {
    const h = await (await fetch('/results?hl=pt&gl=BR&search_query=' + encodeURIComponent(q))).text();
    const m = h.match(/var ytInitialData = (\{.*?\});<\/script>/s);
    if (!m) { vids.push({ q, t: 'PARSE FAILED' }); continue; }
    let n = 0;
    (function walk(o) {
      if (!o || typeof o !== 'object' || n >= PER_QUERY) return;
      if (o.videoRenderer) {
        const v = o.videoRenderer, r = v.ownerText?.runs?.[0];
        n++;
        vids.push({ q, t: v.title?.runs?.[0]?.text, c: r?.text,
          id: r?.navigationEndpoint?.browseEndpoint?.browseId,
          views: v.viewCountText?.simpleText, age: v.publishedTimeText?.simpleText });
        return;
      }
      for (const k in o) walk(o[k]);
    })(JSON.parse(m[1]));
  }
  const subs = {};
  await Promise.all([...new Set(vids.map(v => v.id).filter(Boolean))].map(async id => {
    try {
      //   arrives escaped in the page JSON; unescape it or "17,5 mil" parses as "17,5"
      const h = (await (await fetch('/channel/' + id + '?hl=pt&gl=BR')).text()).replace(/\\u00a0/g, ' ');
      const m = h.match(/([\d.,]+\s*(?:mil|mi|M|K)?)\s*(?:de\s*)?inscritos/i);
      subs[id] = m ? m[1].trim() : '?';
    } catch (e) { subs[id] = '?'; }
  }));
  return vids.map(v => [v.q, v.t, v.c, 'subs ' + (subs[v.id] ?? '?'), v.views, v.age].join(' | ')).join('\n');
}
