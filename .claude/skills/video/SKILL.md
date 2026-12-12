---
name: video
description: Turn a post or draft into a simple slide video (one HTML file) that the author records with their own voice-over. Each slide reveals its elements step by step (arrow key / space), so the author controls the pace and can stop on any slide to explain. The slides show charts, diagrams, comparisons and small animations of what is behind the text; they do not repeat the text. Use when the user says "/video", "make a video for this post", "transforma em vídeo", "slides para gravar", or points at a content file and asks for a video. Writes only to html/.
---

# Video

Turn a content file (usually `content/drafts/<slug>.md` or `content/posts/<slug>.md`)
into a slide deck the author records with voice-over.

Output: `html/<Post Title>.html`, one self-contained file, no dependencies.

## Step 0: this week's channel experiment (always, before anything else)

Run `python3 tools/youtube-review/experiments.py status --skill video` from the repo root. It prints which weekly plan from
/channel-improve is live, which day of it today is, and the rules this skill must follow
this week. Those rules override any conflicting rule in this file. Write them down as your
checklist for the final self-check. If it says `PLAN EXPIRED`, tell the user in one line to
run /channel-improve, and keep applying the rules until then. No plan: skip this.

## The point of the video

- The author talks. The slide shows. **Never put the post's sentences on a slide.**
  A slide holds a title (a short claim) and visual elements: bars, timelines, blocks,
  charts, before/after, counters, short labels.
- Ask for each section of the post: *what is happening behind this?* Draw that
  mechanism. Example: "the cache is a prefix" becomes a row of blocks where everything
  after the changed block turns red.
- Be generous with elements. A slide can carry a lot, because it is revealed in steps
  and the author can stop and explain each step.
- Simple style, not modern: flat colors, one accent, plain sans font, fades and bars
  that grow. No gradients, no glow, no 3D, no parallax, no background music.
- Numbers on screen must be right. Check prices and facts (e.g. the `claude-api` skill
  for Claude prices). If the post has a `TODO` the video depends on, make a dashed
  placeholder slide and say so in the report.
- Follow the post's language (usually pt-BR).
- Do not copy another video's structure (see memory: no source structure).

## Pace (author, 2026-12-06): this is YouTube, not a lecture

- Fades 0.25-0.5s (step reveal 0.25s, photo crossfade 0.5s, slide fade-in 0.3s, title letters
  0.5s with 22ms stagger). The 1-1.6s fades of the first photo-style video were too slow.
- **No more than ~10s without something changing on screen.** Give each slide enough steps,
  and add motion that runs by itself (a belt that speeds up, blinking figures, a hammer
  striking, water leaking) so a long explanation never sits on a still frame.
- **Avoid "click and a sentence appears" slides.** Show the idea as a drawing being built
  live: the author's example was the general's army meeting a stronger army, then the
  blacksmith forging new weapons, drawn as stick figures. Words on screen are short labels.
- Calm still applies (memory: video calm motion): straight elements, no bounce, no tilted
  stickers. Fast cuts and live drawings, not noise.

## Three styles: pick one per post

- **Diagram style** (default, the rest of this file): technical posts with a mechanism
  to draw (cache, tokens, prompts). Light, flat, charts and blocks.
- **Photo style** (`photo/`): conversation and opinion posts with nothing to diagram
  (lists of products, personal takes, "what I use"). A chart every slide gets boring
  there. The author approved this style on 2026-11-28 for "Tecnologias das quais eu sou ateu".
- **Mixed style** (`mixed/`, approved 2026-12-06 for "Aprender a aprender"): opinion or
  philosophy posts that still have analogies and mechanisms. Photo slides only as breathers
  (split layout, 1-2 short lines, about 1 in 3 slides); everything else is a dark drawn scene.
  An all-photo deck read as "a university presentation" to the author. See below.

### Mixed style

Working example, the whole video: `mixed/build_example.py` (reuses `photo/photo.css` and
`photo/fonts/`) + `mixed/mm.js`. Copy it to the scratchpad, swap the slides, keep the helpers:
`fig()` (stick figure with optional armor/sword, feet at x,y), `tx()`, `scene()` (dark slide
with a full-stage SVG), `slide()`/`ph()`/`stack()` for the photo breathers.

- Scenes in the example, as a vocabulary: armies marching in (`mL`/`mR`), soldiers falling,
  a blacksmith hammering with sparks (`ham`, `spk`), weapons flying from the anvil to the army
  (`fly`, with `--fx/--fy` start offsets), 12 people sucked into a laptop (`suck`), a belt of
  cards that speeds up per step (`belt`), blinking people (`blink`), a level marker that won't
  settle (`swing`), chips crossing a human/automatable bar (`data-mv` + `data-ws`), blocks that
  bounce off vs stack up (`bnc`, `drop`), a badge that cycles and falls (`cyc4`, `fall`), old tool
  struck and replaced (`old`, `strk`, `nw`), a pyramid crossed out, a staircase climbed, a leaky
  bucket vs a filling one (`thru`, `fillup`), a car drifting with corrections (`drift`, `cdn`, `cup`).
- **Mind map** = a graph that forms by itself in ~11s when the slide enters (`mm.js`, canvas):
  dots appear, link to neighbours, each cluster merges into one bigger node, arrows link the
  clusters, new dots attach. No text boxes (the author rejected a labeled box diagram).
  Labels the author names while speaking come in on steps (hidden `<i data-step>` markers).
- Dark slides need `.slide.dk.cur{display:block}`; a bare `.dk{display:block}` overrides the
  template's `display:none` and stacks every dark slide on top of each other.
- Illustrative labels you invent (topic chips, jargon words) are fine; list them in the report.

### Facts on slides

A definition, quote or number the author says goes on screen with its real source, found on
the web (e.g. the learning definition from Ormrod, Encyclopedia of the Sciences of Learning,
Springer 2012). Never ship a "fonte: TODO" placeholder for something that can be looked up.
If the author's wording matches no source, use the closest sourced wording and say so.

### Photo style

Working example, the whole video: `photo/build_example.py` + `photo/photo.css`
(fonts in `photo/fonts/`). Copy the script to the scratchpad, swap the slides, keep the
helpers (`ph`, `ttl`, `stack`, `stamp`, `card`, `chip`, `chips`, `slide`).

- **Layout (default, author's choice 2026-11-28):** text column on the left, photo in a
  rounded frame on the right that slides in, not full screen (`SPLIT = True` in the
  script). `SPLIT = False` gives full-bleed photos with text over them.
- **Look:** dark, one photo per topic with slow Ken Burns (zoom + pan),
  slow crossfade when the photo changes on a step, light grain, dark corner shade for text.
- **Type:** Bricolage Grotesque condensed, uppercase, for titles (letters rise from a
  mask); Instrument Serif italic for the short spoken lines. Never a handwritten or
  "marker" font: the author found it ugly. Avoid overused fonts (Inter, Roboto, Montserrat).
- **Per topic:** title, then one short line per step in the same spot (each replaces the
  last), photos that change with the story, and a verdict stamp that slams in at the end
  (top-right, so it never covers the lines).
- **Motion that carries meaning:** phone notifications dropping in, a battery draining,
  real headlines flying in, a glitch on the photo for "hacked", radar rings for tracking,
  an equalizer for sound, price cards side by side, chips popping in sequence.
  One motion per idea, not decoration.
- **Photos:** stock photos, never product shots on white. Unsplash free license
  (`?license=free`, skip Plus/premium) is the first choice. It needs the Chrome MCP:
  the site has a bot check that blocks curl and headless Chromium. From an Unsplash tab, load
  `/s/photos/<query>?license=free` in hidden iframes and read `figure img` + the `/@user`
  link (photographer). Download `<src>?w=2000&q=78&fm=jpg`. Make contact sheets with
  `montage` and look before picking. Fallback without Chrome: Openverse API
  (`api.openverse.org/v1/images/?q=...&license_type=commercial`), lower quality.
- **Real headlines:** when the post cites a fact or news, open the source article in
  Chrome, hide fixed/sticky bars and popups (never delete DOM nodes: it can break the
  page), scroll the `h1` into view, screenshot, crop with `convert -crop`. Only use
  articles already checked for the post. Name them `hl_*.jpg`: they go in as `<img>`.
- **Credits slide** at the end: Unsplash photographers and each headline's outlet + date.
- Invented UI (notifications, app names) is fine as illustration; say so in the report.
- Big file (photos are base64, ~13 MB): fine for local recording.
- Check: the forced-steps screenshot hides `data-out` swaps, so screenshot chosen
  states with `?s=<step>#<slide>`. Make the check copy with:
  ```bash
  sed 's#</body>#<style>*{transition:none!important}.cur .ph,.cur .ttl .l>span,.bat.on .fill,.stamp.on,.chips.on .chip{animation-duration:.01s!important;animation-delay:0s!important}</style><script>const n=+new URLSearchParams(location.search).get("s")||0;for(let k=0;k<n;k++)dispatchEvent(new KeyboardEvent("keydown",{key:"ArrowRight"}))</script></body>#' "html/<Title>.html" > check.html
  chromium --headless=new --hide-scrollbars --window-size=1920,1080 --virtual-time-budget=6000 --screenshot=s.png "file://$PWD/check.html?s=3#5"
  ```
  A slide that comes out black in one capture is usually timing: shoot it again before
  fixing anything.

## How to build

1. Read the content file in full. List the sections and, for each one, the one idea a
   viewer must *see*. Usually 10–16 slides.
2. Write the slides as `<section class="slide">` blocks into a scratchpad file.
   Use the classes from `template.html` (read it first): `.box b-blue|b-red|b-green|b-gray|b-ink`,
   `.card`, `.row`, `.col`, `.big`, `.mute`, `.small`, colors `--blue --red --green --yellow`.
   The stage is 1920×1080 px; use px freely. Charts are inline SVG with hand-computed
   coordinates (compute series with a small `node` script, paste the path).
3. Steps:
   - `data-step="n"`: element appears at step n (fade + slide up).
   - add `class="grow"` for bars that grow from the left, `growup` from the bottom.
   - SVG line: `<path class="draw" pathLength="1" data-step="n">` draws itself.
   - `data-out="n"`: element disappears at step n (to swap one state for another).
   - One step = one thing the author will say. Order the steps the way the story is told.
4. Assemble:
   ```bash
   python3 -c "import sys;t=open('.claude/skills/video/template.html').read();s=open(sys.argv[1]).read();open(sys.argv[2],'w').write(t.replace('{{TITLE}}',sys.argv[3]).replace('{{SLIDES}}',s))" <slides.html> "html/<Title>.html" "<Title>"
   ```
5. Check it. Make a copy that forces every step on, screenshot each slide with headless
   Chromium and look at the images for overlaps, clipping and empty slides:
   ```bash
   sed 's#</body>#<script>document.querySelectorAll("[data-step]").forEach(e=>e.classList.add("on"));document.querySelectorAll("[data-out]").forEach(e=>e.classList.add("off"))</script><style>*{transition:none!important}</style></body>#' "html/<Title>.html" > check.html
   chromium --headless=new --hide-scrollbars --window-size=1920,1080 --virtual-time-budget=500 --screenshot=sN.png "file://$PWD/check.html#N"
   ```
   `montage` (ImageMagick) puts several screenshots in one image. Fix and re-check.
   Headless screenshots lie about CSS animations (delayed `animation`s and transitions are
   caught mid-way, so finished scenes look broken). To check animated scenes, use the Chrome
   MCP in a **foreground** tab (a background tab hangs on screenshots): open the deck, then in
   `evaluate_script` set the template globals directly, `i=<slide-1>; st=0; render();` and raise
   `st` with ~0.7s waits, wait 2-3s, `take_screenshot`. Or render a short preview with
   `tools/voiceover/deck.mjs render --start/--end`, which follows the virtual clock.
   When the author's recording changed a part (new examples, new order), transcribe it and
   redo those slides from what was said before /video-assemble.
6. Report: path, slide list (one line each), placeholders and unconfirmed numbers.
7. Self-check (section below).

## Self-check (always, last step before the report)

Check the output against every rule step 0 printed, one line per rule: `ok`, or `fail` and
why, with evidence (slide number, word count, mm:ss). Fix the fails and check again, at most
2 rounds. What still fails goes in the report, so the author decides. Then log one `--check`
per plan change (`ok` only if all its rules pass):

```bash
python3 tools/youtube-review/experiments.py log --skill video --item "<Title>" --check "1:ok" --check "3:fail:only 1 fonte slide"
```

Put the checklist in the report.

## Playing / recording

Open the file in a browser, press `F` for full screen. `→`/space/click = next step,
`←` = back, `H` hides the small counter. The URL hash keeps the slide (`#5`).
The author records the screen (e.g. OBS) while talking.

## Scope

- Only writes `html/<Title>.html` and scratchpad files. Never edits the post.
- Never runs git.
