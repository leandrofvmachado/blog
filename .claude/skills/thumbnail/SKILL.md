---
name: thumbnail
description: Make a YouTube thumbnail (1280x720 PNG) for a video, from its slide deck in html/ and its transcript or post. Starts from who the viewer is and what the video opens with, proposes title + thumbnail pairs built on a curiosity hook (never misleading numbers), builds the chosen one from the approved template, renders it with headless Chrome and checks it at feed size. Use when the user says "/thumbnail", "faz a thumb", "gera thumbnails", "capa do vídeo", or asks for a thumbnail for a video or post. Writes only to html/.
---

# Thumbnail

Input: a video already made, usually `html/<Title>.html` (the /video deck) plus its
transcript (`tools/voiceover/out/<Title>/words_v*.json`, newest version: join the `w`
fields) or the post (`content/drafts/<slug>.md`). Slide text is in `cues.json` next to
the transcript.

Output: `html/thumb-<slug>.html`, `html/thumb-<slug>-1.png` and
`html/thumb-<slug>-small.png` (feed-size preview).

## Step 0: this week's channel experiment (always, before anything else)

Run `python3 tools/youtube-review/experiments.py status --skill thumbnail` from the repo root. It prints which weekly plan from
/channel-improve is live, which day of it today is, and the rules this skill must follow
this week. Those rules override any conflicting rule in this file. Write them down as your
checklist for the final self-check. If it says `PLAN EXPIRED`, tell the user in one line to
run /channel-improve, and keep applying the rules until then. No plan: skip this.

## Steps

0. **Message and tension first, in chat, before any image** (author, 2026-12-23). Write the video's
   main message in one sentence and confirm it with the author. Then name the tension: what the
   viewer believes against what the video shows. Check every phrase against the message:
   "programar não basta" was rejected because the video says "programar não é necessário".
1. **Who and why.** Name the viewer and the problem they already feel (e.g. Claude Code
   users whose usage limit runs out). The hook speaks to that problem, not to the topic.
2. **What the video opens with.** Title + thumbnail must name it (e.g. a "PROMPT CACHING"
   tag). Someone who clicks for "saving tokens" and gets 5 minutes of prompt caching
   lecture feels tricked.
3. **Curiosity hook** the video answers: an experiment the author ran, an open question,
   a habit the viewer may have, a counterintuitive result. The thumbnail opens the
   question; it does not give the answer.
4. Look at the references as images, not only at the text: the sheets in `library/` (most viewed
   thumbnails of Nate Herk and Nick Saraev, view counts in the `.top` files) and the cards linked in
   `formats.md`. Pick formats whose "the video has" line is true, and follow the composition the
   card asks for, not only its name. Propose 2-3 **title + thumbnail pairs**, one line each: title,
   format, exact words on the image, what is shown, what part of the video it covers. Each pair
   uses a different format. The title is open too: change it when the pair works better.
5. **Rough HTML draft first**, one `html/thumb-<slug>.html` with the ideas stacked, so the author
   sees the composition. Do not generate images yet. Say which image is missing; the author
   may supply it.
6. When a draft is chosen, make the final image. Photo layout: copy `template-photo.html`.
   Generate the picture in the author's Gemini tab with **no text in it**, and attach the draft PNG as
   the reference so the composition comes out right. Then put the words on top in HTML.
   Compare the result with any photo from the internet: if it came out as a near copy, ask for a
   clearly different subject and room.
7. Render: `.claude/skills/thumbnail/render.sh html/thumb-<slug>.html 1`. Look at the PNG and
   `-small.png`; fix overlaps and anything unreadable at 320x180. Open it for the author in a
   **foreground Chrome tab** and iterate.
8. Self-check (section below), on the version the author approves.

## Self-check (always, last step before the report)

Check the output against every rule step 0 printed, one line per rule: `ok`, or `fail` and
why, with evidence (slide number, word count, mm:ss). Fix the fails and check again, at most
2 rounds. What still fails goes in the report, so the author decides. Then log one `--check`
per plan change (`ok` only if all its rules pass):

```bash
python3 tools/youtube-review/experiments.py log --skill thumbnail --item "thumb-<slug>" --check "1:ok" --check "2:ok"
```

Put the checklist in the report.

## Photo layout (default, approved 2026-12-23, `template-photo.html`)

Example: `library/approved-2026-12-23-bichos.png`, video E_lYOkAoPl0, "400 mil sessões de Claude Code
mostraram o que realmente importa". Not measured yet: check its CTR before calling it proven.

- Two lines of heavy serif (Noto Serif Display 800, about 120-146px), white, key word in yellow
  `#ffd21e`, ending in a full stop. Fill the width: the first version, one line at 85px, was too small.
- Photographic subject with a face and an expression, looking at the camera. The channel is faceless:
  animals, or another subject with a face, carry the emotion.
- Finish of the xQc thumbnail: thick white sticker outline, dark blurred background, strong contrast and
  saturation, one glow color per side (teal and orange).
- The picture makes the argument by itself (a cat coding = "programar é superestimado").

## What the author steered (session of 2026-12-23)

| The author said | Rule |
|---|---|
| "por que não se inspirou nos formatos que alimentei?" | Open the cards and follow their composition. Naming the format is not using it |
| "não quero esses desenhos pra thumb" | No flat vector people, charts or diagrams as the final image. Photographic |
| "nada a ver com o tema do vídeo" (wall of screens, calculator, broken keyboard) | No metaphor that needs explaining. Someone who knows only the title must see the link |
| "absolutamente não chamativo" | One big, strange or funny focal point. Pretty and dark is not enough |
| "antes de fazer no Gemini, faz aqui com html" | Draft in HTML, generate later |
| "é esse realmente o tema do vídeo?" | Check the phrase against the main message before showing it |
| "não gosto disso, não sei o porquê" (two windows, ✗ and ✓) | Generic: it fits any AI video. Use something real or specific to this one |
| "código e expertise são coisas abstratas, a melhor thumb seria rosto + frase" | Abstract topic: face with expression + short phrase |
| "é a questão de repetir título e thumb" | The two never say the same thing. The thumbnail gives the opinion, the title gives the proof or the open question |
| "deixar o texto maior, pode fazer 2 linhas" | Big text in two lines beats one thin line |
| "adiciona uns efeitos, como na thumb do xqc" | Outline, glow, contrast and saturation are part of the finish |
| "manda essa imagem de exemplo pra ele não errar" | Attach the draft to Gemini as reference |

When the author plays with an idea ("bora fazer uma na brincadeira"), build it: that one won.

## Chart layout (approved, `template.html`)

Older layout. Use it only when the author asks for a chart.


- Top-left: dark **tag** with the topic the video opens with (uppercase, short).
- (While a plan rule caps thumbnail words, the cap wins over the sentence below: keep the tag + 1-4 words.)
- Below it: **one sentence** saying what the video does for the viewer, in plain words,
  e.g. "experimento para descobrir **a melhor janela** para economizar tokens". The key
  phrase in blue. No separate big headline on top of it: one text, not two.
- Bottom: a **chart from the video** (real data, no $ values), one point marked in red,
  axis with 2-3 labels only.
- One thin **arrow** from the key phrase to the marked point.

## Rules

- **Never misleading.** No promise the viewer won't get by watching (e.g. "10× cheaper"
  when they already use caching without knowing). Hard no.
- **No big unanchored numbers.** A dollar value means nothing without context; a shape
  (a U-curve, two bars) with words beats a figure.
- A bare diagram with no words leaves zero context. Chart layout: tag + sentence. Formats
  from `formats.md`: the format's few words, plus the topic tag when those words and the
  drawing do not already name the topic.
- One focal point: arrow, label and highlight color all lead to the same spot.
- The words on the image and the title each add something; neither repeats the other.
- 1280x720, in the video's language (usually pt-BR).
- Chart layout only: **background not black** (does not need to be white): warm light `#ece5d6`, ink
  `#1d1d1f`, red `#c8432b` for the marked point, blue `#2f5fd0` for the chart line and
  key phrase. Font: Bricolage Grotesque (bold, condensed).
- Chart layout only: flat shapes; no gradients or glow. Every layout: no emoji, tilted stickers or shock faces.
- 64px+ margins; keep key text off the bottom-right corner (video duration badge).
- Chart curves: compute points from the data (log x-axis for window sizes) and keep
  Bézier control points inside each segment, or the line loops and kinks.
- Fonts live in `fonts/` next to this file; the HTML links them by relative path, so
  the HTML must stay in `html/`.

Approved example: `template.html` = Prompt Caching (2026-12-02), title
"Por que a compactação no Claude mudou pra 400k?".

## Second layout: collage (`template-collage.html`, approved 2026-12-06)

For opinion/skill videos with no chart. The author brought a reference ("learn sh*t fast":
dark grid, yellow border, a character on the left, objects scattered on the right) and chose
this over the light single-drawing version, which he didn't like.

- Dark grid background (`#0b0b0b`, 64px grid), thick yellow border (`#ffd21e`), rounded.
  This overrides "background not black" only for this layout.
- Top: one line, the key word in yellow (e.g. "**indispensável** na era da IA"). It names how
  important the skill is without saying which skill: the title answers nothing either
  ("A skill que vale em qualquer cenário da IA"), the video says it in its first seconds.
- Left: the stick-figure character, a little funny (mortarboard, hand on chin, side-eye,
  raised brow, "hmm…" thought bubble), about 30% smaller than the first try.
- Right: 3-4 drawings from the video's own scenes, upright, not tilted (army with armor,
  12 people with only 2 lit, the mind-map graph, the "IA" car on the road). Keep them small
  enough to leave air; the author removed a fifth one (problem → check) as too much.
- Never paste a meme face or a real person's photo.
- Iterate in small asks: the author adjusts sizes and positions one by one.

## Post to Slack
When the work is finished, post a short summary in Portuguese to `#videos` as the "Thumbnail" agent:
the approved PNG as the image, with the chosen title and the thumbnail text. One post per finished run, not per step or revision.

```bash
python3 tools/slack/post.py "Thumbnail" videos :frame_with_picture: html/thumb-<slug>-1.png <<'MSG'
*Title of the summary*
...
MSG
```

Slack formatting: `*bold*`, no `#` headings or tables. No private data or tokens. If the post
fails, say so in the report; it never blocks the work.
