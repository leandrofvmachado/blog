// Turns chosen slides of a /video deck into animated GIFs (one per slide, steps played in order).
//   node gifs.mjs <deck.html> <outDir> <prefix> <slide,slide,...>
import { chromium } from 'playwright-core';
import { execFileSync } from 'node:child_process';
import { mkdirSync, writeFileSync, rmSync } from 'node:fs';
import { resolve, join } from 'node:path';
import { pathToFileURL } from 'node:url';

const [, , deckPath, outDir, prefix, list] = process.argv;
const W = 960, H = 540, FPS = 12;
const browser = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome' });
const page = await browser.newPage({ viewport: { width: W, height: H } });
for (const n of list.split(',').map(Number)) {
  // hash-only goto does not reload the page, so jump by setting the deck state directly
  await page.goto(pathToFileURL(resolve(deckPath)).href + '#1', { waitUntil: 'load' });
  await page.evaluate(async k => { await document.fonts.ready; hud.classList.add('hide'); i = k - 1; st = 0; render(); }, n);
  await page.waitForTimeout(600);
  const tmp = join(outDir, `f${n}`); rmSync(tmp, { recursive: true, force: true }); mkdirSync(tmp, { recursive: true });
  const frames = [];
  const shot = async d => { const f = join(tmp, `${String(frames.length).padStart(4, '0')}.png`); await page.screenshot({ path: f }); frames.push([f, d]); };
  const steps = await page.evaluate(() => maxStep(slides[i]));
  await shot(0.6);
  for (let s = 1; s <= steps; s++) {
    await page.evaluate(() => go(1));
    const draws = await page.evaluate(k => slides[i].querySelectorAll(`.draw[data-step="${k}"]`).length, s);
    const t0 = Date.now(), len = draws ? 2000 : 600;
    while (Date.now() - t0 < len) { await shot(1 / FPS); await page.waitForTimeout(1000 / FPS - 30); }
    frames.at(-1)[1] = s === steps ? 3.5 : 0.7; // pause on each step, long hold at the end
  }
  const concat = frames.map(([f, d]) => `file '${f}'\nduration ${d}`).join('\n') + `\nfile '${frames.at(-1)[0]}'\n`;
  writeFileSync(join(tmp, 'list.txt'), concat);
  const out = join(outDir, `${prefix}-${n}.gif`);
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', join(tmp, 'list.txt'),
    '-vf', 'fps=12,split[a][b];[a]palettegen=max_colors=64:stats_mode=diff[p];[b][p]paletteuse=dither=none:diff_mode=rectangle', out]);
  rmSync(tmp, { recursive: true, force: true });
  console.log(out);
}
await browser.close();
