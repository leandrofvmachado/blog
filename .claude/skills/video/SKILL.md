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

## Opening and sources (graduated from /channel-improve, 2026-12-18)

- **Opening** (kept: @30s retention rose, see reports/plan-2026-12-18.md): write the first 30s
  word for word in the report: the title's promise in the viewer's words, then why trust you
  (your own test or number, if there is one), then the route ("são 3 partes"). Slide 1 = the
  promise or the answer, never context or an analogy; route slide at ~0:40. No warm-up or
  disclaimer slides at the start. If the title asks a question or promises a fix, the short
  answer is on a slide reached before 3:00 (~first 20% of slides).
- **Sources** (kept: named sources per video rose, same report): 2-3
  "fonte" slides per video: who, where, year, what was measured, N, one line on what it does
  not prove. Write each source's spoken name in the report so the author says it once,
  clearly. Drop any source the author would have to qualify on air. Check every slide fact
  before recording: the author must never say a slide is wrong.

## The point of the video

- The author talks. The slide shows. **Never put the post's sentences on a slide.**
  A slide holds a title (a short claim) and visual elements: bars, timelines, blocks,
  charts, before/after, counters, short labels.
- Ask for each section of the post: *what is happening behind this?* Draw that
  mechanism. Example: "the cache is a prefix" becomes a row of blocks where everything
  after the changed block turns red.
- Be generous with elements. A slide can carry a lot, because it is revealed in steps
  and the author can stop and explain each step.
- Simple: flat colors, one accent. No gradients, no glow, no 3D, no parallax, no background music in the deck.
- **The motion does what the sentence says.** Before drawing a step, finish this line: "when the author says X, the
  viewer sees X happen". If the element only fades in, look for a better motion. In Motion style this is a required
  list, not advice: see "Act list".
- Numbers on screen must be right. Check prices and facts (e.g. the `claude-api` skill
  for Claude prices). If the post has a `TODO` the video depends on, make a dashed
  placeholder slide and say so in the report.
- Follow the post's language (usually pt-BR).
- Do not copy another video's structure (see memory: no source structure).

## Build for what the author will say (from the 2026-12-23 video)

Compared on "Você não precisa saber programar": research report → dictation → draft → 46-slide deck →
recording. The deck had to be rebuilt to 64 slides after the recording. What happened:

| Seen | Rule |
|---|---|
| The four "o que fazer" slides whose idea was not in the dictation were not spoken, nor was the next-video slide. The fifth ("anote onde ela te corrige") came from the dictation and was spoken | An idea the author did not dictate will probably not be said. List it in the report as a **line to say**. If this week's plan requires the slide, keep it and still give the line; otherwise add it only if the author agrees |
| The author left the draft to give opinions: the models since Opus 3, 12 × 5 adding up over weeks, two ways to improve, Apple and the iPhone | Expect it after a strong number and at the end of a part. Leave a light slide there (the number, large, with 2-3 steps), not a dense diagram; /video-assemble draws the opinion after the recording |
| "Quem corrige quem" was a point the author questioned twice during the research. In the recording it came out reversed and was cut | The author's questions in the research show what is hard to explain. Those points get the clearest slide, with the direction written on it, and a ready sentence in the report |
| A condition got lost in speech: "1 em cada 5 abandona" holds only for sessions that hit a problem | Put the condition on the slide next to the number, in few words. Give hard names and how to say them in the report |
| Block D of the research (where the thesis breaks) was marked ALTA and never reached the dictation. The author left it out on purpose | What is missing from the dictation was not useful or not on the topic. Do not add it, list it or warn about it |

**Research (before building).** Find the report the video came from: the path in the dictation, or the
newest `../knowledge-base/rodadas/relatorio-*.html` on the topic. None: skip this. Use it to check facts,
sources and conditions of what the author did dictate, never to suggest what is missing (author, 2026-12-23).
An optional short interview about the author's choices is welcome, one question at a time; it never blocks the deck.
Read also the author's own messages in the research session, if found
(`~/.claude/projects/-home-leandro-machado-Documents-projects-knowledge-base/*.jsonl`, search for the source URL).

**Lines to say (in the report, never on a slide).** At most 6, in the author's voice, ready to read aloud:
the actions that close the parts, the hard points above, and the last line naming the next video. Ask the
author to read them before recording: a line that was not recorded cannot be fixed in the edit.

## Pace (author, 2026-12-06): this is YouTube, not a lecture

- Fades 0.25-0.5s (step reveal 0.25s, photo crossfade 0.5s, slide fade-in 0.3s, title letters
  0.5s with 22ms stagger). The 1-1.6s fades of the first photo-style video were too slow.
- **No more than ~5s without something changing on screen** (author, 2026-12-15; was 10s). Each change gets a
  soft SFX (`data-sfx="pop"`, see /video-assemble). Give each slide enough steps,
  and add motion that runs by itself (a belt that speeds up, blinking figures, a hammer
  striking, water leaking) so a long explanation never sits on a still frame.
- **Avoid "click and a sentence appears" slides.** Show the idea as a drawing being built
  live: the author's example was the general's army meeting a stronger army, then the
  blacksmith forging new weapons, drawn as stick figures. Words on screen are short labels.
- **Show the real thing, not a metaphor drawing** (author, 2026-12-15). Ask why the author says the sentence
  and put the thing itself on screen: real logos (Wikimedia/Simple Icons SVG), product screenshots, the source
  page, a photo of the person named, a fitting meme. "Muletas para modelos antigos" was drawn as posts under a
  beam and rejected; the right one was Opus 4 → 4.5 → 5 → 5.5 cards, each struck out as the next replaces it.
  List every photo and logo credit in the report: they go in the YouTube description, not on a slide.
- Calm still applies (memory: video calm motion): straight elements, no bounce, no tilted
  stickers. Fast cuts and live drawings, not noise.

## Five styles: use Motion unless there is a reason not to

- **Motion style** (`motion/`, **default**, approved 2026-12-30: "100 times better"): data, ideas, explanations.
  Flat black, big condensed type, one thing per screen. See below.
- **Diagram style** (the older default): light, flat, charts and blocks. Only when the author asks for it.
- **Photo style** (`photo/`): conversation and opinion posts with nothing to diagram
  (lists of products, personal takes, "what I use"). A chart every slide gets boring
  there. The author approved this style on 2026-11-28 for "Tecnologias das quais eu sou ateu".
- **Mixed style** (`mixed/`, approved 2026-12-06 for "Aprender a aprender"): opinion or
  philosophy posts that still have analogies and mechanisms. Photo slides only as breathers
  (split layout, 1-2 short lines, about 1 in 3 slides); everything else is a dark drawn scene.
  An all-photo deck read as "a university presentation" to the author. See below.
- **Documentary style** (`doc/`, 2026-12-21, the xQc video): a real story told with clips, tweets and
  screen replays. See below.

### Motion style

Working example: `motion/build_example.py` + `motion/motion.css` (the opening of "400 mil sessões" and the bar race).
Copy the script to the scratchpad, swap the scenes, keep the helpers, run it from the repo root with
`"html/<Title>.html" "<Title>"`. It assembles the deck itself, so skip step 4 of "How to build".
Never reuse the example's scenes as they are: they show how to think, each video needs its own.

**Look**
- Background flat `#0d0d0d`. Not the charcoal gradient (rejected: looks dirty), not navy, not light.
- Bricolage Grotesque condensed 800 for titles and numbers. No Times-like serif. No handwriting, real or font (rejected: hard to read).
- One accent, yellow `#f2c14e`, only for the thing that matters. Everything else near-white or gray.
- One element dominates each screen (a number of 300-400 px). Labels at least 48 px and near-white; only the source line is smaller.
- Small logo at the top right. No pills, no cards around everything, lots of empty space.

**Act list** (required, before writing any scene). Using the look without the acting is the known failure: the first
"25 jeitos" deck (2026-12-30) had the black, the font and the yellow, but its text screens only had words sliding in,
and 25 had to be redone. So write `acts.md` in the scratchpad, one line per screen, *including the short screens between clips*:

| slide.step | the author says | the viewer sees happen |
|---|---|---|
| 1.2 | "só para ver as horas" | every app falls off the phone, only the clock stays |
| 12.0 | "caiu de 195 mil para 33 mil" | the number drops and its bar shrinks with it |
| 51.1 | "vi no Google… no ChatGPT" | Google is deleted, ChatGPT is typed in its place |

- The right column needs a verb for the thing itself: falls, is deleted, splits, fills, closes, is printed. "Appears",
  "slides in", "fades in" and "the text shows" are not acts: redo the line.
- Act out what the sentence says, with the author's own image. Do not add a claim or a metaphor they did not say.
- A real clip or screenshot counts as the act. On a still page or tweet, mark the line being told as it is told.
- When the clips are the slides, the screens between them get the same care. That is where it failed.
- Then run `node tools/voiceover/acts.mjs "html/<Title>.html"`: it lists the slides where words only come in. Fix them all.
  The full render refuses such a slide too, unless `check.json` `still` has a reason; never write one only to pass.
  The script cannot tell if the act fits the sentence, so read the act list against the preview frames yourself.
- Put the act list in the report. /video-assemble times the acts to the recorded words.

**Motion**: match the kind of sentence to an action.

| The author says | The viewer sees |
|---|---|
| a huge amount | one item close up, pull back to a wall of them while the number climbs (`.wall`, `.cnt`) |
| two numbers are close | two pins slide on the same ruler, then a zoom into the gap (`.mkr`, `.zm1`, `.sgm`) |
| one is N times the other | the small bar is copied onto the big one and fits N times (`.mv`) |
| doubt, not knowing what to ask | someone types, deletes, tries again (`.ty`) |
| an error nobody notices | the green check stays while the right answer drops in below (`.err`) |
| what separates people | one group splits in two (`.mvv`) |
| it becomes clear | a tangle turns into a straight line (`.kn`) |
| someone built something | blocks fall and form an app (`.fall`) |
| one thing, repeated many times | one block becomes a grid (`.pk`) |

- Words come in one by one (`W()`), on the beat of the voice. New scenes whip in (`.in`), 0.4 s.
- A list of parts is never one list: each part gets its own screen with its own small action (`ch()`).
- Numbers count up with `@property --n` in CSS, which follows the render clock. No `requestAnimationFrame`.
- A real image (page, photo, screenshot) still beats a drawing when the sentence is about a real thing.
- Label invented examples "exemplo ilustrativo", and do not present decorative walls or dots as study data.

**Check**: a still image does not show this style. Render a preview with `deck.mjs render --start/--end`, look at frames
about 0.25 s apart around each step, and send the author the MP4 with real narration when it exists.
Class names from another deck's CSS can clash (it happened with `.pin`, `.zoom`, `.five`): start from `template.html`, never from an old deck.

### Documentary style

Working example, the whole deck: `doc/build_example.py` + `doc/replay.py` (terminal replays). Its media stays in
`html/media/xqc/` (`session.json` is the sample log for the replay). Copy the folder to `html/media/<slug>/`, swap the slides, keep the helpers (`clip`, `stills`, `shot`,
`pt`, `divider`, `slide`).

- **Stage:** charcoal background, footage inside a rounded frame (never full-bleed), thin serif titles, source line
  under the frame. The channel logo (`html/media/xqc/canal.jpg`) sits on the right with a slow float, in the place of
  a camera. Not sound waves: a loop unrelated to the voice was rejected.
- **Dividers:** full-screen typewriter text between parts.
- **Clips:** `<video src preload="auto" playsinline [data-step] [data-out]>`. The template plays them at 25% volume and
  restarts the active one on every step. Look at a contact sheet of each clip, and note at which second the thing
  happens. When a clip is the proof of the sentence, its slide lasts until that second: the voice stops and the clip
  plays alone. Mark those slides in the report for /video-assemble. (The cold open first shipped with 3.4 s of a
  9 s clip, so the roll never appeared.)
- **Tweets:** real screenshot, zoom (`data-z`) on the line he talks about. Long tweets need reading time.
- **English on screen:** keep it and type the Portuguese version on a card (`pt()`), at most ~1.6 s of typing.
- No recap "map" screens, no "reconstituição" badge, no Fontes slide.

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
- **Credits** (Unsplash photographers, each headline's outlet + date): in the report, for the YouTube description.
  No closing Fontes/credits slide (author, 2026-12-21).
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

1. Read the content file in full, then the raw dictation (`content/drafts/dictation/<slug>-raw.md`) and the
   research report ("Build for what the author will say"). List the sections and, for each one, the one idea a
   viewer must *see*. Usually 10–16 slides.
2. Write the slides as `<section class="slide">` blocks into a scratchpad file.
   Diagram style uses the classes from `template.html` (read it first): `.box b-blue|b-red|b-green|b-gray|b-ink`,
   `.card`, `.row`, `.col`, `.big`, `.mute`, `.small`, colors `--blue --red --green --yellow`.
   The stage is 1920×1080 px; use px freely. Charts are inline SVG with hand-computed
   coordinates (compute series with a small `node` script, paste the path).
3. Steps:
   - `data-step="n"`: element appears at step n (fade + slide up).
   - add `class="grow"` for bars that grow from the left, `growup` from the bottom.
   - SVG line: `<path class="draw" pathLength="1" data-step="n">` draws itself.
   - `data-out="n"`: element disappears at step n (to swap one state for another).
   - One step = one thing the author will say. Order the steps the way the story is told.
4. Assemble (Motion style: its script already does this):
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
6. Report: path, **lines to say**, the act list (Motion style; also save it as `tools/voiceover/out/<deck name>/acts.md`), slide list (one line each), placeholders, unconfirmed numbers, credits with URLs, and the slides
   where a clip must play alone.
7. Self-check (section below).

## Self-check (always, last step before the report)

Check the output against every rule step 0 printed, one line per rule: `ok`, or `fail` and
why, with evidence (slide number, word count, mm:ss). Fix the fails and check again, at most
2 rounds. What still fails goes in the report, so the author decides. Then log one `--check`
per plan change (`ok` only if all its rules pass):

```bash
python3 tools/youtube-review/experiments.py log --skill video --item "<Title>" --check "1:ok" --check "3:fail:only 1 fonte slide"
```

Put the checklist in the report. An `ok` for a closing action or the next video means the slide exists, not that
it will be said: write "slide ok, fala depende da gravação" next to it.

## Motion and the render clock

The template's script puts `setTimeout`, `setInterval` and `<video>` on the virtual clock when `deck.mjs` renders, and CSS
animations are seeked too. So typing and replays built on timers are safe. `requestAnimationFrame`,
`performance.now()` and `Date.now()` are not: they run in real time and drift. A slide may define `window.__tick(vt)`
before the template's script; it is called first on each frame.
After changing the template's script: `cd tools/voiceover && node test_clock.mjs`.

## Playing / recording

Open the file in a browser, press `F` for full screen. `→`/space/click = next step,
`←` = back, `H` hides the small counter. The URL hash keeps the slide (`#5`).
The author records the screen (e.g. OBS) while talking.

## Scope

- Only writes `html/<Title>.html`, the act list in `tools/voiceover/out/<deck name>/` and scratchpad files. Never edits the post.
- Never runs git.

## Post to Slack
When the work is finished, post a short summary in Portuguese to `#videos` as the "Criação" agent:
the deck's title, its full path, the number of slides and anything the author must check before recording. One post per finished run, not per step or revision.

```bash
python3 tools/slack/post.py "Criação" videos :art: <<'MSG'
*Title of the summary*
...
MSG
```

Slack formatting: `*bold*`, no `#` headings or tables. No private data or tokens. If the post
fails, say so in the report; it never blocks the work.
