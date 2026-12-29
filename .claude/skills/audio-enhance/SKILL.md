---
name: audio-enhance
description: Improve a voiceover with Adobe Podcast Enhance Speech through the Chrome MCP - delete old Studio projects, upload the audio (not video), Transcribe, turn on Enhance, export MP3, download it, check it lines up with the input, loudness-normalize to -14 LUFS. Use when the user says "/audio-enhance", "melhora o áudio", "passa no Adobe", "enhance no Adobe Podcast", or when /video-assemble reaches the enhance step. Runs AFTER every cut (retakes, fillers, breaths, pauses) and BEFORE sync, so the enhanced file has the same timing as the cut one.
---

# Audio enhance (Adobe Podcast)

Input: the final cut voice (`out/<deck>/voice_tight.wav` in /video-assemble). Output: `out/<deck>/voice_final.wav`.
Run shell commands from `tools/voiceover/`.

## Steps

1. **Order.** Only after all cuts. Enhance changes the sound, not the timing, so the cut timeline stays valid.
   Never enhance first and cut later: the free plan allows only 2 downloads per day.
2. **MP3 for upload.** `ffmpeg -i "$D/voice_tight.wav" -b:a 320k "$D/voice_tight.mp3"`.
   The file must sit inside the repo: the Chrome MCP refuses uploads from outside the workspace root
   (`~/Documents/x.mp3` fails with "not within any of the configured workspace roots").
   Adobe does not accept video, only audio.
3. **Open** `https://podcast.adobe.com/en/studio` with the Chrome MCP (logged-in profile).
4. **Delete old projects** (author's standing permission, 2026-12-10: delete every project on the page).
   Per project: "Project actions" button → menuitem "Delete". No confirmation dialog.
5. **New project** → button "Upload audio or video" → `upload_file` with the MP3 path.
   Wait until the block heading is the file name and a "Transcribe" button shows.
6. **Transcribe** → dialog "Detect speakers?" → "Don't detect" (one speaker).
   Takes ~3-5 min for 20 min of audio. Wait for the transcript text to show (screenshot), not for a button.
7. **Enhance**: left toolbar button "Enhance" opens a panel. Click the `switch` (snapshot role `switch`) to
   turn it on. Free plan: Speech 90%, Background 10%, not adjustable. "Only transcribed content is enhanced",
   so step 6 must finish first. Close the panel ("Close enhance panel").
   Wait until Enhance finishes processing (the panel shows no progress) before exporting: an export made
   too early comes out un-enhanced (2026-12-15), and it costs one of the 2 daily downloads.
8. **Export**: banner button "Export" → wait for the "MP3" format button and "Download final audio" → click it.
   "Preparing..." takes ~1-3 min. The file lands in `~/Downloads/<project name>.mp3` (default
   "Untitled - <Month D, YYYY>.mp3"). Free limits: projects up to 30 min, 2 downloads per day.
9. **Check and normalize.**
   - Copy to `$D/voice_adobe.mp3`. Duration must match the input within ~0.05 s (MP3 padding).
   - Check alignment: cross-correlate 10 s energy envelopes at two points (e.g. 300 s and near the end).
     Offset must be 0 ms. If not, trim the lead with `atrim` before going on.
   - Check it was enhanced: envelope correlation with the upload near 1.0 means it was not (enhanced was 0.66).
     Also expect a lower noise floor. If not enhanced, wait for processing and export again.
   - Adobe exports at ~-21 LUFS. Two-pass loudnorm to -14 LUFS / -1.5 dBTP (same chain as `clean.sh`'s last
     step) into `$D/voice_final.wav`. Report LUFS and peak.
10. Use `voice_final.wav` for `sync.py`, `sfx.sh` and the render.

## Notes

- Snapshot uids change on every load: always take a fresh snapshot before clicking.
- JS `.click()` on Adobe's React buttons sometimes does nothing; use the MCP `click` with a uid.
- If Adobe asks to log in or shows a paywall for something listed here, stop and tell the user.
- Scope: writes only to `tools/voiceover/out/` and reads `~/Downloads`. Never uploads anything but the voiceover.
