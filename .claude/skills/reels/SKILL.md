---
name: reels
description: Cut 2-3 vertical YouTube Shorts (1080x1920, 30-60s) out of a finished long video, reusing its deck and the author's cleaned voiceover. Each short gets a curiosity hook headline, word-by-word captions, a camera that punches in and pans to what appears on each step, something new on screen at least every 3s (zoom + outline), SFX on every move, a generated lofi bed ducked under the voice, tightened pauses, 1.1x voice, a progress bar and a "vídeo completo no canal" pill. Use when the user says "/reels", "faz os shorts", "cria reels do vídeo", "cortes para o YouTube Shorts", or asks for shorts out of a post's video. Runs AFTER /video-assemble (needs final.wav + timeline). Never uploads.
---

# Reels

Input: a video already assembled by /video-assemble:
`html/<Title>.html` (deck) and `tools/voiceover/out/<Title>/` with `final.wav`,
`timeline.json`, `timeline.words.json`. Run from the repo root.

Output: `~/Documents/<slug>-short-<n>.mp4` and `~/Documents/<slug>-shorts.txt`
(title + description per short). Work files: `html/reel-<slug>-<n>.html`,
`<dir>/reels.json`, `<dir>/reel-<n>.{wav,mp4}`.

## Author's rules (2026-12-04)

- **30-60s per short.** Under 30s reads as a teaser; over 60s hurts. Each short is a
  complete idea: problem + why + what to do. Join segments from different minutes to
  close the idea (e.g. the claim at 3:17 + the worked example at 7:17).
- **Something happens at least every 3s**: a step reveal, a slide change, or a beat.
  `reel.py` fills any gap > 3s with beats every 2.4s.
- **One effect per event, never stacked** (author, 2026-12-04: v2 put an outline on top of
  a camera move and it was too much). Vocabulary, in rotation:
  - slide change: `push` (new slide enters from the right), `rise` (from below), `pull`
    (starts closer, pulls back);
  - step reveal: the camera glides to what appeared, nothing else;
  - beat: `zoomin` (to a revealed element), `spot` (the whole 1080x1920 frame darkens except one hole around the focus; captions stay on top and turn light; camera holds),
    `zoomout` (back to the whole slide). `outline` exists only for a real highlight, set by hand.
- **Margins**: framed content keeps 80px from the stage edges; the stage edges fade out.
- **Sound on every move**: whoosh on slide change, soft pop on step reveal, light swish on
  beats, a low impact at 0:00. Lofi hip hop under everything, ducked by the voice.
- **No dead air**: pauses cut to ~0.12s, voice 1.1x. A drawn-out word (e.g. "umaaa") isn't
  silence and survives the cut; if one opens a clip, start the clip later.
- **First frame is the thumbnail**: never open on an empty slide (reel.py forces step >= 1).

## How it works

`reel.py` copies the deck and injects `overlay.html`: the 16:9 deck sits in a 1080x840
band; above it a tag, the hook and the current slide title; below it the captions. The
page drives itself from the clock (`__tick(vt)` from `deck.mjs render --size 1080x1920`),
so the clip's slide/step states, camera and captions are exact per frame. The slide's own
`h2`/`.ttl` is hidden and shown as the label above the band (so zoom never crops it).

Audio (`reel.py`): voice pieces from the voice file without whooshes (auto-picked: the
`voice*.wav` 6s shorter than `final.wav`), pauses cut, `atempo` 1.1, + SFX (synthesized
once into `<dir>/sfx_*.wav`) + music (`lofi.py`, our own synthesis, no license issue; or
`"music": "<file>"` in the spec) through `sidechaincompress`, then loudnorm -14 LUFS.

Camera (`overlay.html`): frames always fit the target inside an 80px margin (zoom 0.56-1.3),
using only what is visible on the slide. "The whole slide" counts the photo frame (`.frame`)
and the static parts of a drawn scene (`svg.dg` children without `data-step`), not only the
revealed steps; before 2026-12-06 a photo slide framed just its text column (empty dark frames
for seconds) and a drawn scene cropped its fixed figures. Spot targets must already be inside the frame and
carry text. No tilt, no bounce, no stickers, no idle drift.

## Steps

1. **Find the video.** Default: the newest folder in `tools/voiceover/out/` that has
   `final.wav`. Print the transcript with timestamps from `timeline.words.json`
   (`w`, `start`), grouped by 8s gaps.
2. **Pick 2-3 clips.** Each one must stand alone and open a question the clip itself
   answers: a counterintuitive claim, a concrete failure, a before/after.  Start on a word that opens a sentence, end on a full stop.
   A clip may join segments (problem from minute 1 + fix from minute 8) as
   `"segments": [[a,b],[c,d]]`. Prefer the post's sharpest ideas, not its intro.
   Target 30-60s after the 1.1x speed-up (raw length / 1.1); reel.py prints a NOTE outside it.
3. **Hook per clip** (the headline on top, about 6 words, key phrase in `<b>`): same rules
   as the thumbnail skill — curiosity from the viewer's problem, never a promise the clip
   doesn't keep, no unanchored numbers. `tag` = the topic in one word.
4. **Caption fixes.** Read the words inside each clip. Whisper mistakes go in `fixes`
   (word -> word, applies to every clip). When unsure, re-transcribe the span:
   ```bash
   ffmpeg -v error -y -ss <s> -t 5 -i "<dir>/final.wav" -ar 16000 -ac 1 q.wav
   tools/voiceover/.venv/bin/python -c "from faster_whisper import WhisperModel as M;print([x.text for x in M('medium',compute_type='int8').transcribe('q.wav',language='pt')[0]])"
   ```
5. Write `<dir>/reels.json` (format in `reel.py` docstring) and build:
   `python3 .claude/skills/reels/reel.py "<dir>/reels.json"` — it prints one render
   command per clip. Render each (about 4x clip length). Delete `<mp4>.parts` before a
   re-render if the page changed.
6. **Check.** Contact sheet per clip and look at it:
   `ffmpeg -v error -y -i reel-<n>.mp4 -vf "fps=1/2.5,scale=216:-1,tile=8x2" -frames:v 1 sheet.png`.
   Look for: first frame readable (it is the Shorts thumbnail), no stretch > 3s without
   change, captions matching speech, important elements cropped by the pan, CTA over content,
   dark near-empty frames (the camera framed a lone text line on a photo or drawn slide).
   Caption words Whisper got wrong on names go in `fixes` with each punctuation variant
   (`"Feima"`, `"Feima,"`, `"Feima."` → Feynman).
   Check audio: `ffmpeg -i reel-<n>.wav -af ebur128=peak=true -f null -` (about -14 LUFS).
7. **Deliver.** Copy to `~/Documents/<slug>-short-<n>.mp4`. Write
   `~/Documents/<slug>-shorts.txt`: per short a title (under 70 chars, curiosity, pt-BR,
   ends with `#shorts`), 2 lines of description in the author's voice, and a line pointing
   to the full video. Open the folder or files for the author.

## Rules

- Never upload to YouTube, never commit. The author posts (link each short to the full
  video with YouTube's "related video" field).
- Never re-record the voice; only the cuts above (pauses, speed) are made here.
- Don't change the source deck; only `html/reel-*.html` copies.
- Captions are the author's words; only fix transcription mistakes, never reword.
