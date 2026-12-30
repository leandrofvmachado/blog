// Contact frames of single slides on the render's virtual clock, without rendering the video.
//   node shots.mjs <deck.html> <timeline.json> <outdir> <slide,slide,...> [seconds between frames, default 0.8]
import { chromium } from 'playwright-core';
import { readFileSync, mkdirSync } from 'node:fs';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
const [, , deck, tlp, out, list, gap = '0.8'] = process.argv;
const tl = JSON.parse(readFileSync(tlp)); mkdirSync(out, { recursive: true });
const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome' });
const todo = list.split(',').map(Number);
await Promise.all([0, 1, 2, 3].map(async () => {
  for (let n; (n = todo.shift());) {
    const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
    await p.route(/\.mp4/, r => r.abort());  // clips are not loaded: this is for drawn scenes, and it keeps the check fast
    await p.goto(pathToFileURL(resolve(deck)).href + '#' + n, { waitUntil: 'load', timeout: 60000 });
    await p.evaluate(() => { document.fonts.ready; hud.classList.add('hide'); const m = new WeakMap();
      window.__seek = t => { for (const a of document.getAnimations()) { if (!m.has(a)) { m.set(a, t); a.pause(); } a.currentTime = (t - m.get(a)) * 1000; } }; });
    const ev = tl.filter(e => e.slide === n), t0 = ev[0].t, end = tl.find(e => e.slide === n + 1)?.t ?? ev.at(-1).t + 4;
    const pts = ev.map(e => ({ t: e.t, go: e.step > 0 }));
    ev.forEach((e, i) => { const to = ev[i + 1]?.t ?? end; for (let t = e.t + .25; t < to - .1; t += +gap) pts.push({ t, shot: 1 }); pts.push({ t: to - .04, shot: 1 }); });
    pts.sort((a, c) => a.t - c.t); let k = 0;
    for (const q of pts) {
      await p.evaluate(([g, t]) => { if (g) go(1); __seek(t); }, [q.go, q.t]);
      if (q.shot) await p.screenshot({ path: `${out}/${String(n).padStart(2, '0')}-${String(k++).padStart(2, '0')}.jpg`, type: 'jpeg', quality: 80 });
    }
    await p.close();
  }
}));
await b.close();
