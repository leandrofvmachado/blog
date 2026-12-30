---
name: video-assemble
description: Turn a recorded voiceover plus a slide deck from html/ (the /video skill format) into a finished YouTube MP4. Cleans the audio (lead silence, pauses, EQ, loudness -14 LUFS), cuts the author's "corta aqui" retakes, always cuts filler "é"s and sniffs/hard breaths, syncs each slide step to the phrase the author says, adds a discreet whoosh on slide changes, renders 1920x1080 in headless Chrome, and can write the YouTube description with chapters. Use when the user says "/video-assemble", "monta o vídeo", "junta o áudio com os slides", "I have the audio and the HTML", or asks to merge a voiceover with a deck and export for YouTube. Runs AFTER the /video skill and the author's recording; it does not design slides.
---

# Video assemble

Voiceover audio + deck `html/<Title>.html` → `~/Documents/<slug>-youtube.mp4`.

Tools live in `tools/voiceover/` (run everything from there):

| Script | Does |
|---|---|
| `python3 audacity.py <raw.wav> [project]` | export the voice straight from Audacity's project file, even unsaved and open (one mono track) |
| `clean.sh [--strong] <raw> <voice.wav>` | trim lead silence to 0.3s, trim pauses >0.6s to 0.35s, highpass, denoise, EQ, compress, peak limit, 2-pass loudnorm -14 LUFS. `--strong`: RNNoise denoise (`models/std.rnnn`), declick, de-esser |
| `fillers.py list <voice.wav>` | transcribe with hesitations written out, list filler candidates |
| `fillers.py cut <voice.wav> <out.wav> <timeline.json or -> <start>...` | cut picked fillers, crossfade, shift timeline |
| `.venv/bin/python trim.py breaths <voice.wav> [out.json]` | list sniffs/hard breaths (unvoiced 1-3.6 kHz noise next to silence), also ones Whisper glued onto a word |
| `.venv/bin/python trim.py insert <in> <out> [--shift f.json ...] <at=seconds>...` | put silence in the voice so a clip plays alone, shift the files |
| `python3 phrases.py <timeline.json> <phrases.json>` | set each step's time from a phrase he says; prints the gaps |
| `python3 clips.py <deck> <timeline.json> <mix.wav> <out.wav> [--loud slide=LUFS] [--sfx f.wav@t=dB]` | mix the deck's clip audio and one-off sounds under the voice |
| `python3 check.py before <deck> <timeline.json> <voice.wav>` / `check.py after <mp4> <voice.wav>` | the gate: lists every failed rule, exits 1. A full `deck.mjs render` runs `before` by itself |
| `node acts.mjs <deck>` | list the slides where words only come in and nothing acts out the sentence; the gate runs it too |
| `python3 watch_render.py "$D"` | one progress line per minute for a detached render, then DONE or FAILED |
| `test_trim.py`, `test_audacity.py`, `test_check.py`, `node test_clock.mjs` | self-checks; run after changing trim.py, audacity.py, check.py, or the template/overlay clock |
| `.venv/bin/python trim.py cut <in> <out> [--pad s] [--shift f.json ...] <s-e \| breaths.json>...` | cut ranges (retakes, breaths), snap to quiet, fade, shift `t`/`start`/`s`/`e` in each `--shift` file |
| `node deck.mjs cues <deck> <cues.json>` | list every step change with the text it reveals |
| `.venv/bin/python sync.py <audio> <cues.json> <timeline.json>` | Whisper word timestamps + align cues; `~` = not found, interpolated |
| `sfx.sh <voice.wav> <timeline.json> <final.wav> [bed.wav]` | soft whoosh (-12 dB) 0.3s before each slide change, plus each step's `data-sfx` (`pop`/`tick`/`fill`/`drop`/`type:N`, syntax `kind[:arg][@delay]`, several per step comma-separated); with `bed.wav`, mixes the music ducked under the voice |
| `.venv/bin/python bed.py <out.wav> <dur> <track.mp3>@<start> ...` | music bed, one looped track per part, crossfaded, at -28 LUFS |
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

1. **Find inputs.** "Tá no Audacity": `python3 audacity.py "$D/raw.wav"`. Ask for the audio path and the deck only if they are unclear. Probe the audio with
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
   its text in the report. Self-corrections inside a sentence ("se você, o ferreiro, o seu ferreiro") stay,
   unless he asks for a more fluid take ("dá uma consertada"): then also cut repeated clauses and tangled half-sentences.
   Take cut points only from the `medium` model's word times: `small` ate two words in the xQc video.
   After cutting, transcribe the whole cut file again and read it.
3c. **Sniffs and hard breaths** (always). `trim.py breaths <voice>` then
   `trim.py cut <voice> <voice_next> --pad 0.2 <breaths.json>` (`--pad 0.2` keeps a pause so phrases don't run
   together). Make a 5s before/after clip of the loudest one for the author. Then re-transcribe the whole cut
   audio and diff the words against the previous version (difflib on normalized words). Expected noise in the
   diff: digits vs words ("cem cá"/"100k"), dropped repeats and "é"s, self-corrections ("duraria, perdão").
   For any other missing word, compare the span length before/after: same length means the audio is intact.
   If the timeline already exists, pass it with `--shift`.
4. **Sync.** `node deck.mjs cues <deck> "$D/cues.json"`, then run `sync.py --model medium` on the voice, writing to `"$D/timeline.json"`
   (run it in background, transcription takes minutes; output to `"$D/sync.log"`).
   Read the log. For `~` lines or wrong times, print the transcript with timestamps from
   `"$D/timeline.words.json"` and set each step's `t` from a phrase the author actually says.
   Reuse `norm`/`similar` from `sync.py` to find a phrase after a given time.
   Each step should appear about 0.15s before its phrase.
   Drawn scenes (SVG, photo slides) give `cues.json` little or no text, so half the steps come back `~`.
   Decks of clips and tweets are the same (8 of 64 found in the xQc video). Then write `"$D/phrases.json"`, one phrase he
   says per `slide.step`, and run `phrases.py`. Read the phrases from `timeline.words.json`: Whisper misspells names.
   **Place by content, not by the connecting words.** Before choosing the phrase, ask which slide holds what he is
   reading. "Agora mais um resuminho" was still the same tweet, and switching there took it away mid-read.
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
4a. **Clips that must play alone** (cold open, a punchline, a result he points at). For every slide with a clip, compare
   the time it gets with the second when the thing happens in the clip. Too short: `trim.py insert` silence into the voice
   (`--shift` timeline and words), then set that step's `t` by hand so the clip starts and ends where it should. A sound at the end of the
   clip goes in with `clips.py --sfx`. Do this before building the bed and SFX: it moves everything after it.
4b. **Motion pass** (always, author's rule 2026-12-15). Something meaningful must change on screen at least
   every 5 s, each change with a soft SFX (`data-sfx` on the step element). After sync, list every gap over
   5 s in `timeline.json` and fill it with a step tied to the phrase said there.
   - Show the real thing behind the sentence, from first principles: real logos, product screenshots,
     the source page, a photo of the person named, a fitting meme. Never a literal drawing of a metaphor
     (rejected: "muletas" drawn as posts under a beam; wanted: Opus 4 → 4.5 → 5 → 5.5 cards, each struck
     out as the next replaces it). Never a cliché icon.
   - Calm motion with the 12 animation principles (easing, anticipation, overlap, follow-through). No bounce.
   - Big ideas the author names get an emphasis overlay: dim layer over the whole window, typewriter text,
     key-click SFX (`type:N`). Example: slide 1 of `html/O que deixa seu prompt caro.html`.
   - Do one slide, render a preview with music and SFX, get approval, then do the rest in one script that
     works from a backup (`.before-motion.html`) so it can be re-run. Renumber `data-step`, `data-out` and
     `data-states` together. Every photo and logo credit goes in the description, not on a slide.
   - A gap left over 5 s on purpose (a clip that plays alone) needs its reason in `"$D/check.json"`; the render refuses
     the others. Same file: the step where the title's question or promise is paid, which must come before 3:00.
     `{"answer": "6.1", "allow": {"3.2": "clip plays alone, 8 s"}}`. Never write a reason only to pass: report each one.
4c. **Acting pass** (Motion style, always; do it after 4b). The deck was built before the recording, so its motions do not know the words yet.
   Take `$D/acts.md` (from /video; write it from the deck and transcript if missing) and update it to what the author really said.
   For each line, find the key word in `timeline.words.json` and set the motion's delay (`--d`) to that word's start minus the
   step's `t`: the apps fall on "horas", not when the slide opens. Work from a backup (`.before-acting.html`). A screen that is empty for more than 0.5 s
   while the author talks needs something from the start. If the voice speed changes later, divide the delays by the same factor.
   Then `node acts.mjs <deck>` must print `[]` (or each slide left has a reason in `check.json` `still`), and look at frames 0.25 s apart around each act.
5. **Music and SFX.** Make the music in the author's Gemini tab (Lyria, Chrome MCP): one prompt per part of
   the video, from the feeling of that part's text. Download with "Baixar faixa" → "Somente áudio Música em
   MP3" into `$D/music/`. Build `bed.py "$D/bed.wav" <dur> p1.mp3@0 p2.mp3@<part 2 start> ...`, then
   `./sfx.sh "$D/voice_final.wav" "$D/timeline.json" "$D/final_m.wav" "$D/bed.wav"`.
   Level: the bed sits at -28 LUFS, 14 dB under the voice, with light ducking (ratio 2.5). The author found
   -31 LUFS inaudible and asked for 30% less than -25 (2026-12-21). Include music and SFX in the first preview, so the
   author judges the whole mix.
   **Clip audio:** `deck.mjs` renders silent frames, so a deck with `<video>` needs
   `clips.py <deck> "$D/timeline.json" "$D/final_m.wav" "$D/final_mc.wav"` as the last mix. Clips sit at -28 LUFS under the voice;
   raise the slides where the voice stops with `--loud 1=-19`. Mux `final_mc.wav`.
6. **Preview.** Always render the opening (0:00 to the end of the first part's title), plus the slides from 4a.
   A mistake in the opening once reached the author after a full render. Then render 20-30s around a tricky slide with `--start/--end` to `out/preview.mp4`.
   Make a contact sheet with ffmpeg `select=...,tile=2x2` and read it. Check that text and photos appear on the right words.
7. **Full render.** It runs `check.py before` first and renders nothing if a rule fails: fix the cause, not the gate. Takes about 2.5x the audio length. Launch it detached so it survives the session:
   `setsid nohup node deck.mjs render <deck> "$D/timeline.json" "$D/final.wav" "$D/video.mp4" > "$D/render.log" 2>&1 < /dev/null & disown`.
   If it gets interrupted, the same command resumes from the finished chunks.
   Delete `video.mp4.parts` if the timeline or audio changed. Check progress with `tr '\r' '\n' < "$D/render.log" | tail -1`.
   Watch it with a Monitor running `watch_render.py "$D"` (author: every minute, not a 30-min wakeup).
   `FAILED, clips may be frozen` in the log: run it again (only those chunks are redone); if it repeats, re-encode the clip.
   Chunk keys depend on the audio length, so render with the same audio file as the previews
   (`voice_final.wav`) and mux the music mix in at the end:
   `ffmpeg -i video.mp4 -i final_m.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest video_m.mp4`.
   Run only one render: two renders clobber the same chunk `.tmp.mp4`.
8. **Verify and deliver.** Run `python3 check.py after <final mp4> "$D/voice_final.wav"` (duration, decode, loudness); do not deliver if it fails.
   Look at a sheet with
   one frame every 10 s, not 4 samples, and at every clip that plays alone. You cannot hear the mix: say so in the report. Copy the video to `~/Documents/<slug>-youtube.mp4` and remove `video.mp4.parts`.
9. **Description** (offer it): chapters from timeline `step==0` entries, each at `t-1s` as `m:ss`.
   The first chapter must be `0:00`. Use short pt-BR chapter titles. Add 2-3 lines of intro in the author's voice (`post-write-agent/writing-profile.md`).
   Add the sources and credits from the /video report (the deck has no Fontes slide). Save to `~/Documents/<slug>-descricao.txt`.
   YouTube chapters need 10 s each: merge or drop shorter ones and say which.
   Sources: one line each, `Author/outlet, "Title", date: URL`, URLs taken from the post's links.
   When a slide shows one of the author's own videos, link it: the ids are the keys of
   `tools/youtube-review/data/state.json` (search by title). Format from earlier descriptions in `~/Documents/*-descricao.txt`.

10. **Self-check** (section below), on the final transcript (`timeline.words.json` after all cuts).
    Always also report (graduated from /channel-improve 2026-12-18, kept: see
    reports/plan-2026-12-18.md): does 0:00-0:30 restate the title's promise (quote it)?
    mm:ss and % of runtime where the title's question or fix is paid (must be < 3:00); warm-ups
    or disclaimers in the first 30s; named sources (who + where/year said clearly), logged as
    `--value sources=N`; vague ones ("uma pesquisa", "estudos mostram") and slips like "o slide
    está errado" (cut them if possible).

**Publish day** (author, 2026-12-29; replaces the 4-5 day spacing): long videos go out on Monday,
Wednesday and Friday, never two on one day, with no minimum gap in days. Read the newest long-video date in
`tools/youtube-review/data/state.json` (ask the author if a newer one is missing there) and report the next
free slot. Log which cycle question the video answers (`tools/radar/data/cycle.json`, numbered in order
1-12, 0 if none) as `--value question=N` in the self-check log.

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
- **Memory:** run one heavy job at a time (render, `medium` transcription). When ffmpeg compares or combines two files,
  put `-t` on both inputs: with one side unbounded it buffered 14 GB and killed the session (2026-12-23). Wrap one-off
  heavy commands in `systemd-run --user --scope -p MemoryMax=4G -p MemorySwapMax=0`.
- Keep scripts and checks in `$D`, not in the scratchpad: a reboot clears it.
- Don't overwrite the raw audio. Generated files go in `$D` and `~/Documents`.
- Report every audio edit with numbers: seconds cut, LUFS, peak.
- Audio order: clean → retakes → fillers → breaths → long pauses → enhance (/audio-enhance skill, Adobe Podcast) → sync → silences for clips (4a) → bed and SFX → clip audio.
  Long pauses: runs under -40 dB longer than 0.5 s, cut with `trim.py cut` leaving 0.3 s. The author's own pauses survive
  `clean.sh` when the room noise sits above its -32 dB gate. After any cut made once the timeline exists, shift it (`--shift`) and re-run SFX.
  `--shift` takes one file per flag: `--shift "$D/timeline.json" --shift "$D/timeline.words.json"`.
- A late cut (after shorts exist) goes to a new voice file (`voice_v2.wav`) and the old timeline is kept
  (`timeline.v1.json`): `reels.json` points at the old voice and old times, and the shorts must still rebuild.
  Then shift the description chapters after the cut too.
- To wait on a detached render, save its PID (`echo $! > "$D/render.pid"`) and loop on `kill -0`; `pgrep -f` matches the waiting shell itself.
  With `setsid`, `$!` is the setsid PID, which exits at once; read the node PID with `pgrep -n -f "deck.mjs render"` from a separate command.
  Never run `pkill -f <pattern>` in a command whose own text contains the pattern: it kills its own shell (exit 144).
- In the report, give the video's full absolute path on its own line.

## Post to Slack
When the work is finished, post a short summary in Portuguese to `#videos` as the "Edição" agent:
the video's title, its full path, its final length and the audio edits in one line. One post per finished run, not per step or revision.

```bash
python3 tools/slack/post.py "Edição" videos :scissors: <<'MSG'
*Title of the summary*
...
MSG
```

Slack formatting: `*bold*`, no `#` headings or tables. No private data or tokens. If the post
fails, say so in the report; it never blocks the work.
