// Self-check for the render clock in the /video template, alone and under the /reels overlay.
//   node test_clock.mjs
import { chromium } from 'playwright-core';
import { readFileSync } from 'node:fs';
import assert from 'node:assert';
const S = '../../.claude/skills/';
const slides = `<section class="slide cur"><h1>a</h1><p id="n" data-step="1">0</p><script>addEventListener('step',({detail:{st}})=>{if(st===1){let k=0;setInterval(()=>n.textContent=++k,100)}})</script></section>`;
const deck = readFileSync(S + 'video/template.html', 'utf8').replace('{{TITLE}}', 't').replace('{{SLIDES}}', () => slides);
const browser = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome' });
const page = await browser.newPage();
await page.setContent(deck);
const got = await page.evaluate(async () => {
  await __tick(); await __tick(0); __now(0); go(1);          // a bare call must not start or break the clock
  await new Promise(r => requestAnimationFrame(r));
  const before = n.textContent; await __tick(1.05); return [before, n.textContent];
});
assert.deepEqual(got, ['0', '10']);                  // 1.05 virtual seconds = 10 ticks of 100 ms
const reel = { hook: 'h', cta: 'c', dur: 5, ctaSec: 1, beats: [], chunks: [], states: [{ t: 0, slide: 1, step: 0 }, { t: 1, slide: 1, step: 1 }] };
const errors = []; page.on('pageerror', e => errors.push(e.message));
await page.goto('about:blank');
await page.setContent(deck.replace('</body>', () => `<script>const REEL=${JSON.stringify(reel)};</script>${readFileSync(S + 'reels/overlay.html', 'utf8')}</body>`));
const inReel = await page.evaluate(async () => { await __tick(0); await __tick(1); await __tick(2.05); return n.textContent; });
assert.deepEqual([errors, inReel], [[], '10']);      // the overlay drives the steps, the deck clock drives the timers
await browser.close();
console.log('clock ok');
