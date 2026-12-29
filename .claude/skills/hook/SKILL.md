---
name: hook
description: Write the spoken opening (hook) of a YouTube video, under 30 seconds, from a short summary of what the video covers. The hook repeats the title, states the payoff, proves it with one real number or result, and previews the parts in order so viewers stay; it never uses cheap retention tricks and never adds a thesis the author did not give. Use when the user says "/hook", "cria o hook", "faz a abertura do vídeo", "write a hook", or gives a video summary and asks for an opening. Prints the hook in chat; writes no files.
---

# Hook

Input: a short summary of the video (goal + the parts it covers). Sometimes a post or deck.
Output: one hook in Portuguese, ready to read aloud, plus a short check block.

## Step 0: this week's channel plan (always, before anything else)

Run `python3 tools/youtube-review/experiments.py status --skill hook` from the repo root. It prints the live plan from
/channel-improve and the rules for this skill. They win over a conflicting rule in this file, except the
"Never" list. Check the hook against each one and add a line per rule to the `Conferir:` block.
If it says `PLAN EXPIRED`, tell the user in one line to run /channel-improve, and keep applying the rules until then.
No plan: skip this.

## Length
Under 30 s spoken, about 2.5 words/s: **50-75 words**. Count them. The biggest drop on the retention
graph is in the first 30 seconds.

## Structure (from YouTube strategists, not from the author's past videos)
Based on Nate Curtiss's 5-step intro, YouTube Creators ("preview the core payoff in your intro to set
clear expectations and improve watch time") and Paddy Galloway's "confirm the click".

1. **Repeat the title (first 5 s, ~12 words).** Say the title's promise in spoken form, so the viewer
   knows they clicked the right video. No title yet: use the goal in the summary.
2. **Show the payoff.** What the viewer will know or be able to do by the end, e.g. "no fim desse vídeo
   você vai saber exatamente quanto vale o seu negócio". Say it from the viewer's side and stay inside
   the goal the author gave.
3. **Prove it.** One real number or result is enough: the author's own, or the most concrete sourced
   fact in the video. None available: write `[prova: ...]`.
4. **Quick roadmap.** Name the parts in the author's order, a few words each, saying what each one shows.
5. **Straight into the video.** End on the roadmap and go to part 1. No life story, channel intro or
   greeting.

Tone: "você", short sentences, casual, no hype.

## Never
- Add a thesis, tension, paradox or "these numbers don't add up" the author did not state.
- Invent the video's goal or a closing question. The goal is the one in the summary, word for word in spirit.
- Reorder the parts or add a framework for them unless asked.
- Ranking teases: "o número 4 é o melhor", "o último vai te surpreender", "fica até o final".
- Clickbait: "você não vai acreditar", "ninguém está falando disso", "isso muda tudo".
- Fake urgency or exaggerated adjectives.
- Numbers without a source. The author's numbers win over `knowledge/AI/`. Grep `knowledge/AI/` only
  for the proof; missing: write `[prova: ...]`. Never invent a figure or a reason.
- Copying the structure of a source video.

## Steps
1. Read the goal and parts. Unclear goal: ask, one question.
2. Get the title and pick the proof (most concrete, sourced). Check `knowledge/AI/` for it.
3. Write the hook. Count words.
4. Print the hook, `Palavras: N (~N/2.5 s)`, and `Conferir:` each number with its source.
5. Ask one question: what to change.
