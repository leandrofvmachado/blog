---
name: video-assemble
description: Turn a recorded voiceover plus a slide deck from html/ (the /video skill format) into a finished YouTube MP4. Cleans the audio (lead silence, pauses, EQ, loudness -14 LUFS), cuts the author's "corta aqui" retakes, always cuts filler "é"s and sniffs/hard breaths, syncs each slide step to the phrase the author says, adds a discreet whoosh on slide changes, renders 1920x1080 in headless Chrome, and can write the YouTube description with chapters. Use when the user says "/video-assemble", "monta o vídeo", "junta o áudio com os slides", "I have the audio and the HTML", or asks to merge a voiceover with a deck and export for YouTube. Runs AFTER the /video skill and the author's recording; it does not design slides.
---

# Video assemble

Voiceover audio + deck `html/<Title>.html` → `~/Documents/<slug>-youtube.mp4`.

Tools live in `tools/voiceover/` (run everything from there):

| Script | Does |
|---|---|
| `clean.sh [--strong] <raw> <voice.wav>` | trim lead silence to 0.3s, trim pauses >0.6s to 0.35s, highpass, denoise, EQ, compress, peak limit, 2-pass loudnorm -14 LUFS. `--strong`: RNNoise denoise (`models/std.rnnn`), declick, de-esser |
| `fillers.py list <voice.wav>` | transcribe with hesitations written out, list filler candidates |
| `fillers.py cut <voice.wav> <out.wav> <timeline.json or -> <start>...` | cut picked fillers, crossfade, shift timeline |
| `.venv/bin/python trim.py breaths <voice.wav> [out.json]` | list sniffs/hard breaths (unvoiced 1-3.6 kHz noise next to silence), also ones Whisper glued onto a word |
| `.venv/bin/python test_trim.py` | self-check for trim.py; run after changing it |
| `.venv/bin/python trim.py cut <in> <out> [--pad s] [--shift f.json ...] <s-e \| breaths.json>...` | cut ranges (retakes, breaths), snap to quiet, fade, shift `t`/`start`/`s`/`e` in each `--shift` file |
| `node deck.mjs cues <deck> <cues.json>` | list every step change with the text it reveals |
| `.venv/bin/python sync.py <audio> <cues.json> <timeline.json>` | Whisper word timestamps + align cues; `~` = not found, interpolated |
| `sfx.sh <voice.wav> <timeline.json> <final.wav>` | soft whoosh (-12 dB) 0.3s before each slide change |
| `node deck.mjs render <deck> <timeline.json> <audio> <out.mp4> [--start s --end s]` | frame-exact render, chunked, resumable |

Don't use `make.sh`: it waits for keyboard input.

The deck must expose the /video template globals `slides`, `maxStep`, `go`, `hud`.
Steps come from `data-step`. Narration lines use the `.ln` class.

## Step 0: this week's channel experiment (always, before anything else)

Run `python3 tools/youtube-review/experiments.py status --skill video-assemble` from the repo root. It prints which weekly plan from
/channel-improve is live, which day of it today is, and the rules this skill must follow
this week. Those rules override any conflicting rule in this file. Write them down as your
checklist for the final self-check. If it says `PLAN EXPIRED`, tell the user in one line to
run /channel-improve, and keep applying the rules until then. No plan: skip this.

## Steps

Set `D="out/<deck name>"` and keep every file for this video in it (`mkdir -p "$D"`).

1. **Find inputs.** Ask for the audio path and the deck only if they are unclear. Probe the audio with
   ffprobe (duration, loudness) and tell the user in one line.
2. **Clean.** `./clean.sh <raw> "$D/voice.wav"`. Report length before/after, LUFS and peak.
   If the author wants stronger enhancement, also run `./clean.sh --strong <raw> "$D/voice_strong.wav"`,
   cut the same 20s from both into `ab_voice.wav`/`ab_voice_strong.wav`, report the noise floor
   (`astats` RMS trough) and let the author pick by ear. Use the chosen file as `voice.wav`.
3. **Fillers** (always; not optional, don't ask — author's rule 2026-12-01): `fillers.py list "$D/voice.wav"`. Pick only
   drawn-out "é"/"hum" or ones next to a pause. Never pick the verb "é" ("é isso", "é um").
   Show the picks with their context, then run `fillers.py cut "$D/voice.wav" "$D/voice_cut.wav" - <starts>`.
   Use `voice_cut.wav` from here on.
   Check each joint: transcribe ±2.5s around it in the original and the cut audio, then compare.
   Whisper needs 16 kHz input, so resample first; at 48 kHz the check is useless.
   Drop any cut that ate a real word, then redo the cut.
3b. **Retakes** (always). The author says "corta aqui" (sometimes "falo de novo") after a botched take and then
   repeats it. Find each in the transcript (`fillers.py list` output or a Whisper pass), cut from the start of
   the botched take to the start of the repeat: `trim.py cut <in> <out> <s-e> ...`. Pick the cut points from
   word starts; the tool snaps them to the quietest spot. Check each joint by transcription as above.
   **Also cut false starts the author did not flag** (author, 2026-12-06): read the whole transcript for a
   sentence that trails off and is restarted ("existe uma pirâmide… que é a pirâmide de… Para nós estamos
   aprendendo… existe uma que a gente chama de pirâmide de Glasser") or a broken clause abandoned for a new
   one ("é uma pirâmide que, na teoria, que eles falam, se você está fazendo uma certa tipo… Você já deve ter
   visto"). Cut from the start of the abandoned take to the start of the one he finishes. List each cut with
   its text in the report. Self-corrections inside a sentence ("se você, o ferreiro, o seu ferreiro") stay.
3c. **Sniffs and hard breaths** (always). `trim.py breaths <voice>` then
   `trim.py cut <voice> <voice_next> --pad 0.2 <breaths.json>` (`--pad 0.2` keeps a pause so phrases don't run
   together). Make a 5s before/after clip of the loudest one for the author. Then re-transcribe the whole cut
   audio and diff the words against the previous version (difflib on normalized words). Expected noise in the
   diff: digits vs words ("cem cá"/"100k"), dropped repeats and "é"s, self-corrections ("duraria, perdão").
   For any other missing word, compare the span length before/after: same length means the audio is intact.
   If the timeline already exists, pass it with `--shift`.
4. **Sync.** `node deck.mjs cues <deck> "$D/cues.json"`, then run `sync.py` on the voice, writing to `"$D/timeline.json"`
   (run it in background, transcription takes minutes; output to `"$D/sync.log"`).
   Read the log. For `~` lines or wrong times, print the transcript with timestamps from
   `"$D/timeline.words.json"` and set each step's `t` from a phrase the author actually says.
   Reuse `norm`/`similar` from `sync.py` to find a phrase after a given time.
   Each step should appear about 0.15s before its phrase.
   Drawn scenes (SVG, photo slides) give `cues.json` little or no text, so half the steps come back `~`.
   Then map every `(slide, step)` to a phrase the author says, in a small script: a dict of phrases, and a
   `find(phrase, after)` over `timeline.words.json` (accent-insensitive, prefix match per word) that walks
   forward from the previous step's time, `t = start - 0.15`. Faster and safer than fixing lines one by one.
   If the author spoke a slide's items in a different order than the deck, swap the `data-step`/`data-out`
   values in the HTML. Back up the HTML first and tell the user.
   Then re-run `cues`. The timeline must stay strictly increasing.
   **Interactive slides** (an `<iframe srcdoc>` simulator, a slider the author drags while recording): the render
   only sees what the steps do, so add hidden step markers (`<i data-step="n" data-win="100" data-mark="..." hidden>`)
   and a slide script that listens to the deck's `step` event (`dispatchEvent(new CustomEvent('step',{detail:{s,st}}))`
   in `render()`; the /video template has it) and drives the iframe (same origin, so `iframe.contentWindow`
   functions work). Ease any motion with a Web Animation on a hidden element and read its computed opacity in
   `window.__tick`; `deck.mjs render` calls `__tick()` after every seek, so motion follows the virtual clock.
   Mark what the author points at ("lá embaixo", a table row) with calm highlights: a tinted row, an outline,
   a few circles. Past ~30 marks, recolor instead of drawing circles. Example: slide 20 of `html/Prompt Caching.html`.
5. **SFX.** `./sfx.sh "$D/voice.wav" "$D/timeline.json" "$D/final.wav"`. Keep it discreet.
6. **Preview.** Render 20-30s around a tricky slide with `--start/--end` to `out/preview.mp4`.
   Make a contact sheet with ffmpeg `select=...,tile=2x2` and read it. Check that text and photos appear on the right words.
7. **Full render.** Takes about 2.5x the audio length. Launch it detached so it survives the session:
   `setsid nohup node deck.mjs render <deck> "$D/timeline.json" "$D/final.wav" "$D/video.mp4" > "$D/render.log" 2>&1 < /dev/null & disown`.
   If it gets interrupted, the same command resumes from the finished chunks.
   Delete `video.mp4.parts` if the timeline or audio changed. Check progress with `tr '\r' '\n' < "$D/render.log" | tail -1`.
   Use Monitor or a wakeup instead of polling.
8. **Verify and deliver.** Check duration and frame count with ffprobe, then decode with `ffmpeg -v error -i video.mp4 -f null -`.
   Sample 4 frames into a sheet and look at it. Copy the video to `~/Documents/<slug>-youtube.mp4` and remove `video.mp4.parts`.
9. **Description** (offer it): chapters from timeline `step==0` entries, each at `t-1s` as `m:ss`.
   The first chapter must be `0:00`. Use short pt-BR chapter titles. Add 2-3 lines of intro in the author's voice (`post-write-agent/writing-profile.md`).
   Add credits from the deck's credit slide. Save to `~/Documents/<slug>-descricao.txt`.

10. **Self-check** (section below), on the final transcript (`timeline.words.json` after all cuts).

Thumbnail and titles are separate asks. Last time the thumbnail was an HTML file in `html/thumb-<slug>.html`,
screenshotted with `google-chrome --headless --window-size=1280,720 --screenshot=...`.

## Self-check (always, last step before the report)

Check the output against every rule step 0 printed, one line per rule: `ok`, or `fail` and
why, with evidence (slide number, word count, mm:ss). Fix the fails and check again, at most
2 rounds. What still fails goes in the report, so the author decides. Then log one `--check`
per plan change (`ok` only if all its rules pass):

```bash
python3 tools/youtube-review/experiments.py log --skill video-assemble --item "<deck name>" --video <youtube id if known> --check "1:fail:answer at 4:10" --check "3:ok" --value sources=3
```

Put the checklist in the report.

## Rules

- Never upload to YouTube. Never commit.
- Don't overwrite the raw audio. Generated files go in `$D` and `~/Documents`.
- Report every audio edit with numbers: seconds cut, LUFS, peak.
- Audio order: clean → retakes → fillers → breaths → long pauses → enhance (/audio-enhance skill, Adobe Podcast) → sync.
  Long pauses: runs under -40 dB longer than 0.5 s, cut with `trim.py cut` leaving 0.3 s. The author's own pauses survive
  `clean.sh` when the room noise sits above its -32 dB gate. After any cut made once the timeline exists, shift it (`--shift`) and re-run SFX.
  `--shift` takes one file per flag: `--shift "$D/timeline.json" --shift "$D/timeline.words.json"`.
- A late cut (after shorts exist) goes to a new voice file (`voice_v2.wav`) and the old timeline is kept
  (`timeline.v1.json`): `reels.json` points at the old voice and old times, and the shorts must still rebuild.
  Then shift the description chapters after the cut too.
- To wait on a detached render, save its PID (`echo $! > "$D/render.pid"`) and loop on `kill -0`; `pgrep -f` matches the waiting shell itself.
