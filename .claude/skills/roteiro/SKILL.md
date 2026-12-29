---
name: roteiro
description: 'Diagnose, write or practise the story of a video, so it reads as one story instead of a list of facts. Four modes: diagnose a script, write a documentary narration from research, read the author''s own published YouTube video from its transcript (is the title''s promise paid, when, which story is hidden), and train the author to tell a topic before recording. Use when the user says "/roteiro", "olha esse roteiro", "o que deu ruim no roteiro", "escreve o roteiro do documentário", "/roteiro <link>", "analisa o roteiro do meu vídeo", "/roteiro treino", "roteiro com treino", "vou treinar esse tema", or when a script feels like a list. Story only; footage, voice and render belong to /documentario, the spoken opening to /hook, the retention curve to /retencao, the choice of topic to /topic-check.'
---

# Roteiro

Four modes. **Diagnose** (a script exists): find what breaks the story and show the repair. **Write** (only research exists):
build the chain first, then the narration. **My video** (a video the author recorded and published): read the transcript and
find where the story pays and where it hides. Default to diagnose when given a script, and to my video when given a link or id
from the author's channel. **Training** (`/roteiro treino`): the author practises telling a topic before recording it. Diagnosing never edits the script or the video.

If the subject is not AI, AI must be in the story from the start, not a chapter at the end.

## Step 0: this week's channel plan (always, before anything else)

Run `python3 tools/youtube-review/experiments.py status --skill roteiro` from the repo root. It prints the live plan from
/channel-improve and the rules for this skill. Use them on scripts for videos not yet recorded: in Diagnose and
Write, report `ok` or `falha` per rule with the line that proves it. In Training, check them only after the author's own try,
and still raise one point per message. In My video, use them only for a video published since the plan started.
If it says `PLAN EXPIRED`, tell the user in one line to run /channel-improve, and keep applying the rules until then.
No plan: skip this.

## The viewer comes first
A script can pass every story principle and still answer a question nobody watching has. Settle this before the chain.

**Who watches:** someone who already uses AI, agents included, in daily life, for their own benefit. They think in systems and are
curious, but AI is hard to follow: too many subjects at once. Not a beginner, so do not explain what a chatbot is. Not an
insider, so do not assume they know the labs, the benchmarks or the jargon.

**What they do not care about:** who won. Rankings, lab against lab, open against closed, launches and company news are context.
They stay only where they explain something the viewer uses, pays for, decides or fears.

**The viewer test**, on the script's one question:
1. Would this person ask it about their own life or work, in these words? "Quem ganhou, o aberto ou o fechado?" fails.
   "Preciso pagar pela IA mais cara?" passes.
2. At the end, what do they understand, decide or do differently? Write it in one sentence. "Fica sabendo que..." alone fails.
3. Does each part help answer it? A part that only updates the scoreboard is cut, or becomes one line of context.

Passing does not mean a tutorial or advice: a story that explains something they live with passes too. Never promise a benefit
that the research does not support.

## The six principles
1. **Chain.** Between any two beats, the link is "portanto" or "mas". If only "e então" fits, the link is missing or the beat
   is spare. Chronological order is fine; order without cause is not. Test: swap two beats. If nothing breaks, it is a list.
2. **Promise.** One question opens early and closes at the end. Each part gives a piece of the answer. Do not give the final
   answer in the first line. The question must pass the viewer test.
3. **Scene before context.** Open on something understood at a glance where one thing does not fit. It makes the viewer ask;
   then the context arrives as the answer. A statistic or a history date is not a scene.
4. **Few people.** At most 3 or 4 people to follow. Group the examples that show the same idea, keep the best, cut the rest or
   mention them without a name. The group must be specific ("tirar a pessoa do meio"), not a topic ("a IA evoluiu").
5. **Event, then reflection.** After a key scene, stop and say what it shows ("repara que..."). One plain idea, not a punchline.
6. **Context, not simplification.** Every new name or term gets, in the same breath, what it is and why it matters now. A name
   that does not deserve that sentence leaves the script. Explain once, then trust the viewer.

## Limits
- **Never invent a cause.** Every "portanto" needs a source in the research. Same time is not cause. Mark each link
  `[fonte]` or `[a confirmar]`; an unconfirmed link does not go into narration as fact.
- Reflection explains what the facts already show. Opinion and thesis are the author's: write `[autor: ...]`, do not supply one.
- No invented scenes, quotes, numbers, feelings or motives. Facts the author left out were left out on purpose.
- Do not copy the structure of a reference video. Use the principles.
- No ranking teases, fake urgency or clickbait.

## Diagnose
1. Read the whole script and its research (`fatos.md`, `descricao.txt`, sources in the draft).
2. Write the current chain: one line per beat, with the real link before it (PORTANTO / MAS / E ENTÃO). Count each kind.
3. Count the named people, and the names and terms that arrive without context.
4. Run the viewer test, then judge the six principles, each with the line that proves it. Say what works too, and keep it.
   When the question fails the test, that is the worst problem: put it first, and give the better question the same facts can answer.
5. Rebuild, using only facts already in the research: the promise in one question, the opening scene, the new chain in 6-10
   links with `[fonte]` or `[a confirmar]`, the 3-4 people who stay, and what is cut or grouped.

Report in Portuguese, under 700 words, plain language, in this order: **Veredito** (two sentences) · **O que quebra** (worst
first, each with a quoted line) · **O que funciona** · **Corrente nova** · **Quem fica, o que sai** · **A confirmar**.

**Several scripts to choose from:** run the viewer test on each, one line per script, and recommend one with the reason. Judge the
question and the facts, not how finished the text is. If none passes, say so and name the one whose facts can answer a better question.

## Write
1. From the research, write 2 or 3 candidate questions in the viewer's words. For each: what the viewer takes away, and whether the
   facts can answer it. Recommend one and let the author choose before you write. If the author already chose, or asked for the
   finished video without stops, pick the best one and say which.
2. Do step 5 above on the research with that question. No scene or answer in the research: say so and name what to look for.
3. Write the narration from the chain, one line per step, saying what is on screen. Short spoken sentences.
4. Run the diagnosis on your own text, viewer test included. Fix every "e então" before delivering.

## My video
The author talks over slides, with their own voice. A list, a joke or a tangent is a choice, not a defect: never propose cutting
them or capping a part's length. Principle 4 (few people) does not apply. The other five do, read as below.

1. Get the transcript and read it in full (one or more ids):
   ```bash
   .claude/skills/channel-improve/scripts/transcripts.sh <scratch_dir> <id>...
   ```
   Captions are automatic: a wrong name or number may be the caption's error, not the author's. Get the live title too:
   `~/.local/bin/yt-dlp --no-warnings --skip-download --ignore-no-formats-error --print "%(title)s|%(duration)s" https://youtu.be/<id>`
2. **Promise.** Write the question the title asks. Find the sentence that answers it: quote, mm:ss and % of the runtime. Say
   "não responde" when no sentence does; a related subject is not an answer. Say whether the question passes the viewer test.
3. **Best moment.** The concrete case, number or turn that would make someone stay. Quote it with mm:ss. Say what comes before
   it, and whether that part is needed to understand it. If it is not, the moment could come earlier.
4. **Chain.** One line per part, with PORTANTO / MAS / E ENTÃO before it. For a list, look for the story hidden in the items:
   does one cause or contradict another? Use only links the author says or the video's sources support; mark the rest
   `[a confirmar]`. No hidden story: say so, a list can stay a list.
5. **Context.** Terms and names that arrive without saying what they are, with mm:ss.

Several videos: do each one, then name only what repeats in most of them.

Report in Portuguese, plain language, up to 200 words per video: **Veredito** · **O título é cumprido?** · **Melhor momento** ·
**História escondida** · **O que funciona** · **Próximo vídeo** (one change, written as a rule someone can check). A published
video is not rewritten: the lesson goes to the next one. The repo is public: channel numbers stay in chat or in
`tools/youtube-review/reports/`, never in this file.

## Training
This mode is practice in presenting a topic in a way that holds people. The goal is to stop needing this
skill. So the author builds the story and you coach: never hand over an order, an opening or a rewrite before their own try.

The log is `tools/youtube-review/data/treino.md` (gitignored; create it if missing). It holds the current focus (one weakness),
a dated line per session or video with the evidence, and the maps. Read it first.

**Before recording**
1. Say the current focus in one line. Ask for the topic, told in about 1 minute, dictated, as if to a friend. Any study
   material the author brings is for checking facts, not for you to build the story from.
2. Answer as a listener, quoting their words: where you would keep listening, where you would leave and why. Then **one** point
   to improve, the focus first. Use the six principles, without lecturing on them. Do not rewrite.
3. They try again, 2-3 tries in all. Say what got better compared with the last try, or that it did not. Show your own version
   only if they ask, and only after a try.
4. Turn the last try into the map: 4-7 short lines, their order and their words, nothing added. Save it in the log with the topic.

One question or one point per message. Dictation has slips and repeated words: ignore them, this trains the story.

**After publishing**
5. Run "My video" on it and compare with the saved map: what stayed, what got lost while talking, what good thing came up
   on the spot. No map: just run "My video".
6. Add one line to the log. A focus is done when it is absent from 3 videos in a row; then pick the weakness that repeats most.
   Say so when a principle no longer needs training, and when none does: the skill can be thrown away.
