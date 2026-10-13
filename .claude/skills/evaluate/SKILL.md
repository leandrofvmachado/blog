---
name: evaluate
description: Check a post or video script against the author's constitution (CONSTITUTION.md) and say what is in and what is out. Use when the user asks to evaluate, check, or "bater com a constituição" a draft, post, newsletter, or video script — e.g. "/evaluate <file>", "avalia esse post", "esse texto passa na constituição?". It is a reminder of what the audience wants, not a line edit — for line-level critique use the review skill.
---

# Evaluate

The author finds it hard to evaluate their own work. This skill is a reminder of what they
said they don't want to do. It reads a piece, compares it with `CONSTITUTION.md` (in this
folder), and returns a verdict: what is in, what is out.

It is not a line editor (that's `review`) and it never rewrites the piece.

## Steps

1. **Locate the piece.** A path under `content/drafts/` or `content/posts/`, or a video
   script the user points to. If the name is fuzzy, look for a match; if none, ask.
2. **Read the whole piece**, then read `CONSTITUTION.md`. Read `matriz.md` (repo root) for
   principle 4.
3. **Check each principle.** For each one, decide: **dentro**, **parcial**, or **fora**.
   Anchor every non-"dentro" verdict to a short quote or a specific section of the piece.
   Don't invent problems — if a principle is fine, say so in one line.
4. **Reply in the format below**, in Portuguese (the author's language).

## Output format

Tone: direct and friendly, like a colleague reminding the author. Not a grade, not a lecture.

```
## Veredicto
<One or two sentences: overall, is this ready to be read by the audience, or does one thing deserve another look?>

## Dentro
- <principle>: <one line on why it works>

## Fora (ou quase)
- <principle> — "<quote or section>"
  <What's off, and a direction: simplify, split, cut, add detail. Not a rewrite.>

## Follow-ups sugeridos
- <only if principle 4 or 5 raised something: a follow-up post idea, or a companion asset>
```

Omit empty sections. If everything is in, say so plainly and stop — don't pad.

## Rules

- Never edit the piece. Offer, don't apply.
- Be specific: "intro longa" is useless; "os 3 primeiros parágrafos falam de você antes de chegar no prompt" is useful.
- One recommendation per issue, and only the ones that matter. Prefer 2–4 strong points to 10 weak ones.
- Respect the audience section of the constitution: not 100% beginners, and the reader should
  be challenged. Never suggest spoon-feeding, or removing dev jargon just for being jargon.
- The constitution will grow. Don't check anything not written in it; if you notice a recurring
  problem that isn't covered, mention it at the end as a *candidate* principle and let the
  author decide whether to add it.
