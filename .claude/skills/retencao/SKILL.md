---
name: retencao
description: Diagnose why one YouTube video loses viewers. Reads its retention curve (API or YouTube Studio through Chrome), tests whether the drop is real or just few views, matches each drop to the words and the image on screen at that second, checks title + thumbnail against the opening, and proposes one fix for this video and one test for the next. Use when the user says "/retencao", "problema de retenção", "por que o pessoal está saindo do vídeo", "analisa a retenção", "a galera sai no começo", or shares a retention graph. One video at a time; the weekly plan for the whole channel is /channel-improve and the numbers routine is /youtube-review. It diagnoses; it never edits the video, title or thumbnail.
---

# Retenção

Answer three things, in this order: **is there a problem, where is it, why there**. The user's guess
(hook, thumbnail) is a hypothesis to test, not the conclusion.

The repo is public: channel numbers go only in chat and in `tools/youtube-review/reports/`
(gitignored). Never put them in this file.

## 1. Get the curve

Work in a scratch dir. Transcripts and thumbnails, for the video and 1-2 others to compare:
```bash
.claude/skills/channel-improve/scripts/transcripts.sh <scratch> <id>...
python3 tools/youtube-review/retention.py <id> <scratch>
```
The API lags 1-2 days. For a newer video the script says so; read Studio through the Chrome MCP:
1. Use a Studio tab the author already has open. A new tab may land on another Google account
   ("Ops! Algo deu errado", "você não tem permissão").
2. Move by clicking inside Studio (Conteúdo > the video > Insights > **Engajamento**), not by URL.
3. Run `scripts/studio-curve.js` with `evaluate_script` (`sourcePath`, and `filePath` to a `.json`
   in the scratch dir), then `retention.py <id> <scratch> --studio <file>`. If `filePath` is refused
   or wraps the JSON in text, save only the object.
4. Also copy from the page: average view duration, average % viewed, impressions, CTR, traffic
   sources. Put the author's tab back where it was.

The curve has 100 points, so one point is 1% of the video (about 8 s in a 14 min video): seconds are
approximate. The daily report's "kept @30s" reads one point later than the Studio chart, so it is a
little higher; compare only numbers from this script with each other.

The daily routine (`review.py`, 09:00) already posts one retention line per recent long video to Slack
`#videos`. That line is the alarm; this skill is the diagnosis.

No Chrome: ask for a screenshot of "Momentos importantes da retenção".

## 2. Is it real?

- The script prints `n` (people in the curve) and compares 0:30 with the channel. "Not proven" means
  say so in the first lines of the answer, and call every cause a hypothesis. With n under ~30, one
  drop is 1-3 people.
- One weak video proves little; the same drop at the same kind of moment in 2-3 videos is a pattern.
- Average % viewed falls with length. Compare seconds kept, not only the percentage.
- Low CTR is a different problem (fewer people enter), not a retention problem. Say which one costs
  this video more.

## 3. Shape of the curve: where to look

| Shape | Look at |
|---|---|
| Steep fall in 0:00-0:15 | Click not confirmed: title/thumbnail against the first sentence and first frame |
| Fall in 0:15-0:45, then flat | The rest of the hook: who it excludes, agenda, methodology before any payoff |
| Cliff at one second | That sentence or cut: a bio, a disclaimer, a subscribe ask, end of a clip |
| Slow slope all the way | Pace and structure: use the /roteiro principles |
| Flat after the fall | The content works for who stays. Do not touch the middle |
| Bump | Rewatched or skipped to: what people came for. Could it come earlier? |

## 4. Why there: read three things together, for 0:00-0:45

1. **Promise.** Look at the thumbnail that is live now (it can differ from the one in `html/`, and an
   A/B test may be running). Write in one line what someone expects after title + thumbnail, and
   who that person is.
2. **Words.** Transcript, line by line. For each: does it confirm the click, raise the stakes, give
   something, or cost patience? Use the rules in `.claude/skills/hook/SKILL.md` and principles 1-2 of
   `.claude/skills/channel-improve/references/principles.md`. Then find when the title's promise is
   first paid (mm:ss).
3. **Image.** Frames of the first minute, one every 3 s:
   ```bash
   ~/.local/bin/yt-dlp -q -f 'bv[height<=480]' --download-sections '*0-60' -o <scratch>/open.mp4 https://youtu.be/<id>
   ffmpeg -v error -y -i <scratch>/open.mp4 -vf "fps=1/3,scale=426:-1,tile=4x5" -frames:v 1 <scratch>/open.png
   ```
   Empty or static frames, text too small for a phone, a look that breaks with the thumbnail.

Common causes, to check and not to assume:
- The opening speaks to a different person than the one the thumbnail attracted.
- A number arrives before the viewer knows what it measures.
- The agenda opens with method ("como mediram") instead of what the viewer gets.
- The answer to the title comes after minute 3, with nothing given before.
- The best scene comes first and then the video stops to introduce someone.

Rank the causes. Each needs the second, the quote or frame, and the number of people lost there. A cause
with no drop next to it goes last or out.

## 5. Fix

- **This video:** what can change after publishing is the title, the thumbnail and trims in the Studio
  editor. If a trim would help, give exact mm:ss in and out, and read the joined sentence aloud: it must
  make sense. Do not change title and thumbnail for a retention reason if they also carry the CTR.
- **Next video:** one change only, so the result has one cause, written as a rule someone can check.
  Give the metric and target against the channel (kept at 0:30, or at 0:45). Rewriting the opening
  follows the /hook rules: no invented thesis, no ranking teases, no numbers the author did not give.
- If `experiments.py status` shows a live plan, say whether the test fits it or waits for the next one.
- Jokes, tangents and research left out are the author's choice. Never list them as the problem.

## 6. Answer

In Portuguese, short, in chat: **Veredito** (is it real, how many people) · **Onde** (seconds) · **Por quê**
(ranked, with quotes) · **Este vídeo** · **Próximo vídeo** · **O que não dá para afirmar**. Save the same
text to `tools/youtube-review/reports/retencao-<id>-<YYYY-MM-DD>.md`. Then ask one question.
