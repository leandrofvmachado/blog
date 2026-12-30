// Lists slides where nothing acts: no picture, clip or iframe, and things only enter (words rise, a block slides or fades in).
//   node acts.mjs <deck.html>      -> JSON [{slide, text}], [] when every slide acts
// It proves that something is drawn and moves, not that it matches the sentence: that is the act list in the /video skill.
import { chromium } from 'playwright-core';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
const browser = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome' });
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
await page.route(/\.(mp4|webm|mp3)(\?|$)/, r => r.abort());   // only the tag matters, not the clip
await page.goto(pathToFileURL(resolve(process.argv[2])).href + '#1', { waitUntil: 'load', timeout: 60000 });
const still = await page.evaluate(() => {
  const ENTRY = new Set(['ain', 'aw', 'wd', 'fi', 'mfi', 'drift', 'kb']);   // whip in, words, fades, slow zoom
  const acts = (a, s) => { const e = a.effect?.target;
    if (!e || !s.contains(e) || e.closest('.lg')) return false;
    return a.animationName ? !ENTRY.has(a.animationName) : !['opacity', 'transform'].includes(a.transitionProperty); };
  const out = [];
  slides.forEach((s, i) => {
    let ok = !!s.querySelector('video,iframe,animate,animateMotion,animateTransform');
    for (let k = 0; k <= maxStep(s); k++) {
      if (i || k) go(1);
      ok ||= [...s.querySelectorAll('img')].some(m => m.offsetWidth > 200);   // only the current slide has a size
      ok ||= document.getAnimations().some(a => acts(a, s));
    }
    if (!ok) out.push({ slide: i + 1, text: s.textContent.replace(/\s+/g, ' ').trim().slice(0, 60) });
  });
  return out;
});
console.log(JSON.stringify(still));
await browser.close();
