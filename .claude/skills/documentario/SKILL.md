---
name: documentario
description: Make a finished, narrated documentary video (MP4, Brazilian AI voice, about 10-20 min) from a topic, using real footage and photos with free licences, X posts, news pages and price/data charts instead of animations. Goes from the idea (often a message in Slack #documentarios) to the final file with description, chapters and credits. Use when the user says "/documentario", "faz um documentário", "documentário sobre X", or picks an idea from #documentarios. For slides the author narrates himself, use /video. Never uploads, never commits.
---

# Documentário

Output: `~/Documents/<Título>.mp4`, fully narrated. The author approves by **watching the finished video**, never a
script, so do not stop to ask for script approval. He may record commentary over it later: it must stand alone.

## What the author wants
- Tell stories through people and events, with posts and reactions, not a list of facts. Jokes stay.
- The audience is smart, interested in AI, and often lacks the context: every new name or term gets one sentence of what it is
  and why it matters now. Explain once.
- Real images over animations: clips, photos, pages, posts. A chart only when the numbers are the story.
- Follow the emphasis he gives in the request. What he asks to keep small stays under a minute or two.
- No invented thesis, number or "first time ever". Separate fact, report from anonymous sources, and hypothesis in the
  narration itself. Say what nobody has shown yet.
- Visual rules: the `/video` doc style (framed footage on charcoal, logo tile, typewriter dividers, no pills, no recap
  map, no Fontes slide). Something changes about every 5-9 s.
- Story: the viewer test, then the six principles of `/roteiro` (Write mode). The viewer's question is settled before the script. Opening: a scene where one thing does not fit, then the film's single
  question as the title. It closes in the last part.
- **Key visual:** before writing, pick one real object or event that explains the abstract idea, and return to it through the
  film (Bitcoin v3: a robot opening a safe on stage = what a shortcut is).
- What goes on screen, best first: the thing happening; an expert talking for 5-10 s; a document, post or photo that proves the
  line; a real object that explains; a chart when the number is the story; stock footage last. Test: if the image would fit any
  other video, change it.

## Steps
1. **Brief.** Read the idea in Slack `#documentarios` and the request. Work in `tools/voiceover/out/<slug>/`, media in
   `html/media/<slug>/` (posts in `tw/`).
2. **Research.** Dated facts with a source each, in `out/<slug>/fatos.md`. Open the primary source for the central claims.
   Look for the turn in the story, and for Brazilian reactions.
3. **Footage.** Run from the repo root:
   - YouTube with the Creative Commons filter: `youtube.com/results?search_query=<termo>&sp=EgIwAQ%3D%3D`. Preview at 360p,
     `folha.sh video.mp4 folha.jpg 40 8` to find the seconds, then `clipes.sh <media> lista.txt` (checks the licence,
     cuts, mutes, crops). A CC tag on a **re-upload** of a TV show or film is not valid: skip it. Skip clips that
     contain other people's archive footage when there is a choice.
   - Real voices stand in for interviews: 2 to 4 per film, 5-10 s, from CC talks. Time the words with faster-whisper, save
     `<media>/nome.wav` (22050 Hz mono) and the matching clip, then use `'@nome'` as that step's narration with
     `fala(quem, tradução)` over the clip. Start the clip 0.15 s before the audio, one clip per step (a clip restarts at every step). Name the speaker only when the source does,
     and say when they have a stake (a competitor). Real objects and events come first, stock clips last.
   - Photos: `commons.py busca "termo"`, then `commons.py baixa <media> nome="Título.jpg"` (writes `CREDITOS.txt`).
   - X posts: `posts.mjs <media>/tw nome=id ...` also writes `textos.txt`. Quote only text visible in the print; the
     post is cut at "Mostrar mais". A print whose image did not load has a grey block: capture again or crop it.
   - Pages: `paginas.mjs <media> nome=url@@trecho ...`. The phrase is marked in yellow; it must sit in one text node. Narrow text
     columns: capture with `paginas640.mjs <pasta> <lista>` (one `nome@@url@@trecho` per line). Look at the result: late loading can scroll the phrase away.
   - Look at every clip on a sheet before using it: montage clips change subject every second.
4. **Write `roteiro.py`** with `/roteiro` (Write mode). Copy the shape of `tools/voiceover/out/btc-2026-v3/roteiro.py`, or of
   `exemplo_roteiro.py` if that one is gone. One line of narration per step; the
   picture on screen must be what the line says. Helpers are documented in `filme.py`.
5. **Build:** `cd tools/voiceover && .venv/bin/python ../../.claude/skills/documentario/filme.py out/<slug>`.
   Names the voice gets wrong go in `DIGA` (this film) or `say.json` (every film).
6. **Check, before rendering:**
   - `node passos.mjs out/<slug>` (mise Node 20+): must print `passos batem: true`; look at every `st/folha-N.jpg`.
   - Transcribe `voice_raw.wav` with faster-whisper (split in 3-minute parts) and read it against the script.
   - Re-check each number, quote, like count and date in the script against the source.
7. **Render:** `setsid nohup systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 bash final.sh out/<slug> "<Título>" &`
   Voice, music, SFX, render and joining. Status in `out/<slug>/done`. Watch it with Monitor and report every minute or so.
   It runs `check.py` before rendering (deck and timeline match, no screen held over 9 s, loudness) and again on the MP4
   (duration, decode, loudness); `FALHA checagem` stops it, with the reasons in its output. Fix them. A hold that is
   on purpose needs its reason in `out/<slug>/check.json`: `{"allow": {"12.1": "original voice plays whole"}}`.
   Do not rebuild the deck while it renders. After a script change, render with a new `V=v2`.
8. **Check the MP4:** `blackdetect` and a sheet of frames (`final.sh` already checked duration, decode and loudness).
9. **Deliver:** the MP4, `descricao.txt` (under 5000 characters: summary, `capitulos.txt`, sources, credits) and the script in
   `content/drafts/`. Say plainly which parts are hypothesis and that nobody listened to the audio. Posts from X and news
   pages are quotations, not freely licensed.

## Pitfalls
- Disk: a film needs about 1.5 GB free. Check `df -h /` first. With the author's OK, old render parts go to
  `/mnt/windows/linux-archive/` (copy, compare checksums, then remove).
- Artifact upload: 32 MB per file, so encode a light 720p copy; the full MP4 stays in `~/Documents`.
  `leve.sh <filme.mp4> <pasta>/artefato/filme.mp4` makes the copy; `pagina.py <pasta>` writes the page and `descricao.txt` from `pagina_texto.py`.
- Never run `rm` in the middle of the work (each one asks the author for permission). Clean up at the end, if at all.
- One render at a time on this machine (15 GB RAM); `final.sh` waits its turn. Never render segments in parallel.
- Voice: Piper `cadu`, local and free. Kokoro sounded like a foreigner speaking Portuguese. Gemini TTS is paid: ask first.
- `node`/`python` through the mise shims can hang: put `~/.local/share/mise/installs/node/<versão>/bin` in PATH and use
  `/usr/bin/python3` or `tools/voiceover/.venv/bin/python`.
- YouTube 403 or "format not available": Node must be in PATH for yt-dlp; retry later. Commons 429: keep the 4 s pause.
- Requests go out with a generic User-Agent, never the author's name, email or project. X in his Chrome: read only, own tab.
