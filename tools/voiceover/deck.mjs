// Drives a slide deck from html/ (the /video skill format) in headless Chrome.
//   node deck.mjs cues   <deck.html> <cues.json>
//     Lists every step change, in order, with the text that appears on it.
//   node deck.mjs render <deck.html> <timeline.json> <audio> <out.mp4> [--fps 30] [--start s] [--end s]
//     Plays the deck on the timeline's times and muxes the voiceover into an MP4.
//     Resumable: run the same command again after an interruption.
//     A full render first runs check.py and stops if it fails; a --start/--end preview does not.
//     --size 1080x1920 renders a vertical page (the /reels skill); default 1920x1080.
// Rendering is frame by frame on a virtual clock (all CSS animations are paused and seeked),
// so the output never drops frames, however slow the machine is.
import { chromium } from 'playwright-core';
import { spawn, execFileSync } from 'node:child_process';
import { writeFileSync, readFileSync, existsSync, mkdirSync, renameSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { resolve, dirname, delimiter } from 'node:path';
import { pathToFileURL, fileURLToPath } from 'node:url';

const CHROME = process.env.CHROME || '/usr/bin/google-chrome';
const [, , mode, deckPath, ...rest] = process.argv;
const opt = (name, def) => { const k = rest.indexOf('--' + name); return k < 0 ? def : +rest[k + 1]; };
const [W, H] = (rest.includes('--size') ? rest[rest.indexOf('--size') + 1] : '1920x1080').split('x').map(Number);

async function openDeck() {
  const browser = await chromium.launch({ executablePath: CHROME });
  const page = await browser.newPage({ viewport: { width: W, height: H } });
  await page.goto(pathToFileURL(resolve(deckPath)).href + '#1', { waitUntil: 'load', timeout: 120000 });
  await page.evaluate(() => document.fonts.ready);
  return { browser, page };
}

if (mode === 'cues') {
  const { browser, page } = await openDeck();
  const cues = await page.evaluate(() => {
    // text nodes joined with spaces, so "meu uso<em>e o meu gosto</em>" reads as two phrases
    const txt = e => e.classList.contains('ttl') ? e.textContent.replace(/\u00a0/g, ' ').trim() : textOf(e);
    const textOf = e => { const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT), p = [];
      while (w.nextNode()) p.push(w.currentNode.textContent);
      return p.join(' ').replace(/\u00a0/g, ' ').replace(/\s+/g, ' ').trim(); };
    return slides.flatMap((s, i) => {
      const out = [];
      for (let k = 0; k <= maxStep(s); k++) {
        // step 0 = slide enters: its title; step n = what appears on step n,
        // only the narration lines (.ln) when the step has one (notifications, cards are decoration)
        let els = k === 0 ? [...s.querySelectorAll('.ttl,.credit>div:first-child')]
                          : [...s.querySelectorAll(`[data-step="${k}"]`)].filter(e => !e.classList.contains('ph'));
        if (els.some(e => e.classList.contains('ln'))) els = els.filter(e => e.classList.contains('ln'));
        // data-sfx on a step's elements ("pop", "type:<chars>", "tick@.5", ...) asks sfx.sh for those sounds, comma-joined
        const sfx = [...s.querySelectorAll(`[data-step="${k}"][data-sfx]`)].map(e => e.dataset.sfx).join(',');
        out.push({ slide: i + 1, step: k, text: els.map(txt).filter(Boolean).join(' | '), ...(sfx && k ? { sfx } : {}) });
      }
      return out;
    });
  });
  writeFileSync(rest[0], JSON.stringify(cues, null, 1));
  console.log(`${cues.length} step changes -> ${rest[0]}`);
  await browser.close();
}

else if (mode === 'render') {
  const [timelinePath, audio, outPath] = rest;
  const fps = opt('fps', 30);
  const events = JSON.parse(readFileSync(timelinePath, 'utf8'));
  const audioLen = +execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', audio]).toString();
  const start = opt('start', 0);
  const end = opt('end', Math.max(audioLen, events.at(-1).t + 4) + 1);

  // Shorts (--size) have their own rhythm and rules, so only a full 16:9 video goes through the gate.
  if (!rest.includes('--size') && start <= 0 && end >= events.at(-1).t) {
    try {
      execFileSync('/usr/bin/python3', [fileURLToPath(new URL('check.py', import.meta.url)), 'before', deckPath, timelinePath, audio],
        { stdio: 'inherit', env: { ...process.env, PATH: dirname(process.execPath) + delimiter + process.env.PATH } });
    } catch { console.error('not rendered: check.py failed'); process.exit(1); }
  }

  // Video is rendered in chunks cut at slide changes (a new slide starts its animations from
  // zero anyway, so the cut is seamless). Finished chunks are kept: an interrupted render
  // resumes from the first missing one. Audio is muxed once at the end.
  const cuts = [start];
  for (const e of events) if (e.step === 0 && e.t > cuts.at(-1) + 60 && e.t < end - 30) cuts.push(e.t);
  cuts.push(end);
  const partsDir = outPath + '.parts';
  mkdirSync(partsDir, { recursive: true });
  const key = `${fps}-${start}-${end}-${createHash('md5').update(JSON.stringify(events)).update(readFileSync(deckPath)).digest('hex').slice(0, 8)}`;
  const parts = [], frozen = [];
  const t0 = Date.now();
  for (let c = 0; c < cuts.length - 1; c++) {
    const part = `${partsDir}/${key}-${String(c).padStart(3, '0')}.mp4`;
    parts.push(part);
    if (existsSync(part)) continue;
    const miss = await renderChunk(cuts[c], cuts[c + 1], part + '.tmp.mp4');
    if (miss) {  // keep it to look at, but not as a finished chunk: the next run renders it again
      renameSync(part + '.tmp.mp4', part + '.frozen.mp4');
      frozen.push(`${miss} clip seeks timed out between ${cuts[c].toFixed(0)}s and ${cuts[c + 1].toFixed(0)}s: ${part}.frozen.mp4`);
      continue;
    }
    renameSync(part + '.tmp.mp4', part);
    console.log(`\rchunk ${c + 1}/${cuts.length - 1} done: ${cuts[c + 1].toFixed(0)}s / ${end.toFixed(0)}s  (${((Date.now() - t0) / 1000).toFixed(0)}s elapsed)`);
  }
  if (frozen.length) {
    console.error(`\nFAILED, clips may be frozen. Run again to redo only these chunks; if it repeats, re-encode the clip:\n${frozen.join('\n')}`);
    process.exit(1);
  }
  writeFileSync(`${partsDir}/list.txt`, parts.map(p => `file '${resolve(p).replace(/'/g, "'\\''")}'`).join('\n'));
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', `${partsDir}/list.txt`,
    '-ss', String(start), '-t', String(end - start), '-i', audio,
    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', outPath]);
  console.log(`-> ${outPath}`);

  async function renderChunk(from, to, file) {
    const { browser, page } = await openDeck();
    await page.evaluate(() => {
      hud.classList.add('hide');
      // Virtual clock: each animation is paused at birth and seeked to (now - birth).
      const birth = new WeakMap();
      window.__seek = vt => {
        for (const a of document.getAnimations()) {
          if (!birth.has(a)) { birth.set(a, vt); a.pause(); }
          a.currentTime = (vt - birth.get(a)) * 1000;
        }
        // SMIL (<animate>, <animateMotion>) runs on its own clock: pin every <svg> to the virtual time too
        for (const s of document.querySelectorAll('svg')) { s.pauseAnimations?.(); s.setCurrentTime?.(vt); }
      };
    });
    const cdp = await page.context().newCDPSession(page);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', String(fps), file],
      { stdio: ['pipe', 'inherit', 'inherit'] });
    const write = buf => new Promise(r => ff.stdin.write(buf) ? r() : ff.stdin.once('drain', r));
    // first event (slide 1 step 0) is the initial state, so it needs no go()
    let next = 1;
    // global frame numbers, so chunks add up to exactly the full length
    for (let f = Math.round(from * fps); f < Math.round(to * fps); f++) {
      const vt = f / fps;
      let n = 0;
      while (next < events.length && events[next].t <= vt) { next++; n++; }
      await page.evaluate(([n, vt]) => { window.__now?.(vt); for (let k = 0; k < n; k++) go(1); __seek(vt); return window.__tick?.(vt); }, [n, vt]);
      const { data } = await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: 92, optimizeForSpeed: true });
      await write(Buffer.from(data, 'base64'));
      if (f % (fps * 10) === 0) process.stdout.write(`\r${vt.toFixed(0)}s / ${end.toFixed(0)}s  (${((Date.now() - t0) / 1000).toFixed(0)}s elapsed)`);
    }
    const miss = await page.evaluate(() => window.__seekMiss || 0);
    ff.stdin.end();
    await new Promise((ok, ko) => ff.on('close', c => c ? ko(new Error('ffmpeg exit ' + c)) : ok()));
    await browser.close();
    return miss;
  }
}

else {
  console.error('usage: node deck.mjs cues <deck.html> <cues.json> | render <deck.html> <timeline.json> <audio> <out.mp4> [--fps 30] [--start s] [--end s] [--size WxH]');
  process.exit(1);
}
