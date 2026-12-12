# Leo Cui (@Leo-cui-phd-cfa) - benchmark analysis

- Channel: https://www.youtube.com/@Leo-cui-phd-cfa (English; AI, investing, deep tech explainers; VC general partner, PhD + CFA in handle)
- Analyzed: 2026-12-08
- Sample: 20 latest PUBLIC long-form videos (2026-10-22 to 2026-12-06), median views 8,505 (mean 12,164). The /videos tab also lists many "[Researcher]" members-only twins (same duration, paid tier); excluded. One extra reference row (the viral island video, 21st) is shown but not in the median.
- Caveat: videos from the last ~10 days (Dec) are still accumulating views. Visual format of the videos was not inspected (transcripts and thumbnails only).

| Video | Date | Views | Dur | Flag |
|---|---|---|---|---|
| Researchers Left AI Alone in 5 Towns for 15 Days | 12-06 | 2.9k | 22m | under (young) |
| AI Demand Is Booming. So Why Are AI Stocks Falling? | 12-05 | 14.8k | 42m | 1.7x |
| Leopold Aschenbrenner's 167-Page AI Letter, Explained. | 12-01 | 26.7k | 11m | OUTLIER 3.1x |
| Entire Space Industry Explained | 11-27 | 9.5k | 49m | ~median |
| Entire Humanoid Robot Industry Explained | 11-24 | 5.4k | 38m | under |
| What's Holding AI Back? Companies Behind the Bottlenecks | 11-21 | 10.3k | 26m | ~median |
| Every Major Investing Strategy Explained in One Video | 11-20 | 4.1k | 30m | under |
| I Left Two AIs Alone on a Virtual Island | 11-15 | 59.8k | 9m | OUTLIER 7x |
| Entire Renewable Energy Sector Explained | 11-13 | 7.8k | 57m | ~median |
| A Scientist Built a Mini Universe to Investigate Time | 11-08 | 3.0k | 10m | under |
| How I Invest, and How You Can Learn With Us | 11-06 | 18.1k | 14m | OUTLIER 2.1x |
| Tokenization Explained: What Are You Actually Buying? | 11-05 | 5.5k | 23m | under |
| Bending Spoons Explained: Why Berkshire Is Investing | 11-02 | 9.2k | 17m | median |
| Dell's AI Business Explained: Beyond the Laptop | 11-02 | 0.6k | 16m | UNDER 0.07x |
| Anthropic IPO Explained | 10-31 | 10.8k | 29m | 1.3x |
| Three competing Vending Machines run by AI | 10-29 | 4.8k | 12m | under |
| Samsung's Hidden Empire | 10-29 | 3.5k | 28m | under |
| Why Microsoft Wants a Closed Nuclear Plant | 10-27 | 7.4k | 16m | ~median |
| Let's Talk About the AI Bubble | 10-25 | 27.4k | 19m | OUTLIER 3.2x |
| Can AMD Catch Nvidia? | 10-22 | 11.8k | 38m | 1.4x |
| (ref, not in median) Researchers Left an AI Alone on a Virtual Island. | 10-20 | 2,378,709 | 16m | VIRAL 280x |

Pattern in the numbers: all 4 in-sample outliers plus the viral one are either an AI-behaviour experiment/story or a "should I worry/believe?" question about AI. The "Entire X Industry Explained" series (the channel's bulk) sits at or below median, and the longest videos (49m, 57m) do not outperform short ones (9-19m).

## Principles

### 1. Open on a concrete experiment/story, not the topic
- Evidence: the 2.4M video starts "MIT researchers build a small island inside a computer... 12 blocks, a rock, a ring, and one thin column... They call it the spire", names the setup in 20s, then asks "if you give an AI a world to explore but no job to do, what does it spend its time doing?". Follow-up two-AI island: 59.8k (7x median) in 9 min. Vending machines and 5-towns videos use the same cold open ("Three vending machines, three different AI models... So, who wins?"). Explainer openers are scenes too: "Pick up an apple and drop it into a bowl", "Picture a videographer finishing a wedding film late at night".
- Why it works: a specific scene creates a mental image and a question the viewer can't answer from the title; abstract topic openers don't.
- Apply: start the deck on slide 1 = the situation (a person, a number, a setup), narrate it in the first 20s, and state the question as a sentence. No "hoje vamos falar de".

### 2. One open loop per video, named in the first 30s, paid off late
- Evidence: "So, who wins? But they can also email each other, and one of them has a proposal... Before we read that email, here's how the game works." Anthropic IPO: "$1 billion operating profit... loss of about $66 billion. Both numbers are correct. By the end of this video, you'll know how that's possible." Island: "How could experience make an agent worse? We'll come back to that."
- Why it works: an explicit promise plus delayed payoff holds retention through setup sections.
- Apply: write the loop sentence in the script before anything else; plant 1-2 mid-video "we'll come back to that" re-hooks.

### 3. Stakes through a surprising number or paradox in the first sentence
- Evidence: "Leopold ... thinks 2027 could deliver about three years of AI progress... revenue above $1 trillion" (26.7k in 11 min); "AI Demand Is Booming. So Why Are AI Stocks Falling?" opens with AMD +97% yet stock -33%, Nvidia $107.6B yet -50%; "How I Invest" opens "bought Google at its IPO ... 152 times its original value" (18.1k).
- Why it works: contradiction (good news, bad result) is a gap the viewer wants closed.
- Apply: lead with the two facts that don't fit together; for practical AI, "tool X saved 14% and developers still felt slower" style pairs.

### 4. Evidence density with built-in honesty about what it does not prove
- Evidence: full reads. Island video: ~7 named sources (MIT preprint with "no peer-reviewed version listed yet", 2022 bumblebee study, 2011 Laura Schulz preschool study, 13 trained vs 13 untrained copies, ablation tests) and 3+ explicit limits ("we can't tell what it would have chosen", "this experiment cannot tell us whether Echo felt anything"). Bubble video: ~10 sources in the first half (5,179 support agents +14%/+34%; ~6,000 executives, 9 in 10 report no effect; developers 19% slower while feeling 20% faster; Epoch AI -47%/quarter; FT-verified OpenAI accounts) plus "One fair caveat". Letter video: attributes every claim to Leopold ("his fund estimates", "he never gives a formula").
- Why it works: a claim with a checkable source plus a stated limit builds credibility that sells courses later; it also differentiates from hype channels.
- Apply: per video, 5-8 sources on slides (author, year, n, result), at least 2 sentences of "what this does not show". Speak the source on the slide it appears on.

### 5. Make abstractions into a tiny hypothetical with names and numbers
- Evidence: "Harbor Coffee pays $1,000/month for a tool that replaced $2,000 of contractor work... provider's cost is $1,200"; the "restaurant with one small oven" for bottlenecks; "a delivery company spreading the cost of a van" for depreciation; "employee writes report in 20 minutes instead of 2 hours, then waits 3 days for approval".
- Why it works: viewer re-derives the concept on a case small enough to hold in working memory.
- Apply: every concept gets one invented mini-case with 2-3 numbers on a single slide (before/after diagram). Works perfectly without face-cam.

### 6. Short, single-claim videos beat long encyclopedias
- Evidence: all 5 top videos run 9-19 min and make one argument; the 49-min space and 57-min renewable "Entire industry" videos land at 9.5k and 7.8k. The 2.4M video is 16 min, the 59.8k one 9 min.
- Why it works: completion rate and the one-idea promise; algorithm rewards viewed-share, long surveys leak viewers.
- Apply: for a 10-20 min channel, keep one thesis per video; move survey material to a series or a paid companion.

### 7. Monetise with a quiet tier, not with in-video selling
- Evidence: members-only "[Researcher]" twin of nearly every video (infographics download, ad-free, topic voting). Pitch appears at ~25-40s in 3 of 10 checked explainers ("If you want to watch my videos in advance, you can join the channel as a member...", repeated word-for-word, 7-8 mentions) and again at the end; zero pitches in the story videos and the Leopold/bubble videos. The investing-program pitch (free applications, Google Form) appears only in the 14-min "How I Invest" video, at ~75%, after a long value section, and that video is still a 2.1x outlier.
- Why it works: audience that got value before the ask converts; early boilerplate may cost retention (Dell, with the early pitch, is the 0.07x floor, though other factors apply).
- Apply: one 15-second CTA after the first payoff, not before; reserve a paid layer (worksheets, prompt packs) that is a companion asset, not a gate.

### 8. Calm, hedged, first-person-light narration with a "map, not verdict" ending
- Evidence: stories end on a quiet image ("Its play doesn't leave monuments behind. It leaves a notebook."); analysis ends with a framework ("That isn't a market prediction. It's a map of where to look"; "three different questions"). "I" appears 1-16 times per video; "you" 9-26. Frequent "not financial advice"/"hypothetical" flags.
- Why it works: trust and re-watch; viewer leaves with a reusable tool.
- Apply: end every video on a checklist/question set the viewer can reuse on the next headline; keep narrator low-key.

## Thumbnail formula
- 2-5 words in huge heavy sans caps (dark blue/black on pale blue or cream; one red/yellow accent word), top 1/3; ~60% of frame is one concrete object or scene (island, bubble, AMD vs NVIDIA chips, vending machines), usually a rendered/stylised prop, not a screenshot.
- Same face every time (right third, hand on chin, neutral-curious look); text complements rather than repeats the title ("15 DAYS ALONE", "WILL IT BURST?", "WHO WINS?"). Numbers only when anchored ("+110%/-47.5%").
- The most dense one (Nvidia chart + 4 icons + 6 text blocks, 14.8k) underperforms the sparse ones; the viral one: 3 words + one small AI character on an island.
- No-face adaptation: keep the 3-word question + one clean prop, put the curiosity gap in the object.

## Title formula
- Two families. (a) Experiment/story: "[Who] Left AI Alone on a Virtual Island" (past tense, concrete, 7-9 words). (b) Question/tension: "Let's Talk About the AI Bubble", "AI Demand Is Booming. So Why Are AI Stocks Falling?" (contrast, a question, 9-11 words). Low performer pattern: "The Entire X Industry Explained" (clarity, no gap).
- Brand/person names in the title (Leopold, Anthropic, Nvidia) when the story is about them; at most one number; first person only in 2 of 20 ("I Left Two AIs...", "How I Invest").

## Hook formula
1. 0-10s: a specific scene or surprising pair of facts, with named actors and a number.
2. 10-25s: the question the viewer cannot answer yet, said plainly ("So, who wins?").
3. 25-60s: promise or roadmap ("By the end of this video you'll know..."; "five parts"), plus a credibility anchor (named institution, filing, study date).
4. Never greet; avoid pitches in the first minute.
