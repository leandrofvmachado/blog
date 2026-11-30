---
tags: [estudar, marketing]
---
# Agents running the inbound lead gen loop

Part of `ai-in-marketing.md`. This is a thesis from discussion (extrapolation), not research findings.

## Thesis
Anyone would want agents running inbound lead generation: it is a repetitive loop with fast feedback. For a small company it matters most, because it gets a marketing team it could never hire. Since everyone will have the agents, the advantage comes from how well the loop is steered and how fast it learns.

## Scope
- **Small companies only,** for now.
- **Paid ads and social media, in one loop:** the optimization part is very similar in both.
- **Search (SEO, GEO) is out,** for now.

## The loop
1. **Research:** what the audience asks, what competitors run.
2. **Produce:** posts and ad variants.
3. **Publish and test.**
4. **Read the numbers:** kill losers, double down on winners. Back to step 1.
5. **Handle leads:** capture, reply in seconds, qualify, hand to sales.

## Consideration in the loop
The same loop continues after awareness. AI acts alone inside limits the person sets, reviewing results (weekly, for example).

| Part | AI does | Person sets or approves |
|---|---|---|
| Follow-up content | Writes, adapts, schedules | Real cases and claims; new claims or customer stories need approval |
| Retargeting (ads shown again to people who already interacted) | Variants, audiences, pauses losers, shifts spend | Budget cap, offer (discounts and vouchers included) |
| Landing pages | Builds, tests, keeps the winner | Price, promise, guarantees |
| Behavior signals | Tracks, scores, triggers the next action | What counts as interest; privacy and consent rules |

With little traffic, tests cannot tell a winner from luck, so the agent should not act on a handful of clicks.

### Replies: semi-automated
For comments and DMs, AI suggests the reply and the person approves it.

- Save the edits and rejections, not only approvals: they show the skill what was wrong.
- Record whether the other person answered and moved forward, so the skill learns what works and not only what the approver likes.
- A type of reply can go automatic once it stops needing edits (price, opening hours). Complaints and objections stay manual.
- Cost: speed, since the reply waits for the person.
- Questions from comments and DMs feed the next posts and ads.

## Capture in the loop
AI does the work; the person decides what goes out.

| Part | AI does | Person |
|---|---|---|
| Lead magnet | Suggests ideas, creates and posts the chosen one | Picks; checks it is worth the contact data |
| Forms and pages | Builds and tests them | Which data to ask for |
| Conversational capture (DMs, click-to-WhatsApp) | Suggests replies, asks a few questions, offers meeting times | Same semi-automated replies as in consideration; takes hard cases |
| Enrichment and CRM | Fills, logs, routes | Consent and privacy rules (LGPD) |

Enriched data can be wrong: do not state it back to the lead as fact.

A chat can capture and qualify in one step, so capture starts merging with qualification (`lead-qualification.md`).

## Nurture in the loop
For contacts who are not ready to buy. Messages follow what each person did or asked, instead of one fixed sequence. For a small company the biggest gain is probably consistent follow-up.

| Part | AI does | Person |
|---|---|---|
| Sequences and newsletter | Writes, adapts, schedules | Point of view, real cases, claims |
| Segmentation | Groups contacts by behavior and conversations | Which groups matter |
| Timing and next message | Decides when to send and what | Frequency cap, opt-out rules |
| Replies | Suggests | Same semi-automated approval |
| Readiness | Scores, flags, passes to qualification | What "ready" means |

The agent needs a frequency cap, consent and an easy way out: too many or fake-sounding messages cause opt-outs, and WhatsApp can block numbers.

## Qualification in the loop
Happens continuously, inside the conversation, so the founder talks only to leads worth it. The checks are in `lead-qualification.md`.

| Part | AI does | Person |
|---|---|---|
| Fit | Enriches, compares with the ideal customer | Defines the ideal customer |
| Engagement and score | Tracks and scores | What counts and the threshold |
| Missing answers (need, budget, timing) | Asks in the chat | Handles sensitive or high-value leads |
| Hand-off | Routes, summarizes the conversation, offers meeting times | Accepts or rejects the lead |
| Rejection | Sends back to nurture | Reviews a sample of rejected leads |

- A wrong rule silently throws away good buyers: do not let the agent drop anyone for good before a sample has been checked.
- Feed back which leads bought, so the score learns from sales.
- With few leads, use simple rules instead of a scoring model, and read every lead.

## Hand-off in the loop
Delay and lost context mostly disappear. In a small company where the founder markets and sells, the hand-off is from agent to person. Sales continues at `../sales-funnel-steps.md`.

| Part | AI does | Person |
|---|---|---|
| Summary | Writes what the lead asked, saw and said | Reads it before the meeting |
| Routing and booking | Assigns, offers times, books | Availability and routing rules |
| Reminders | Sends, reschedules | Takes over if the lead has doubts |
| Feedback | Collects outcomes, updates the score | Records honestly why a lead was lost |

- The agent stops and the person takes over when the lead is ready to buy, negotiates price, complains or asks for a human. Tell the lead who is now talking.
- Feedback closes the loop: what sold changes the ads, content and score.

## What the human keeps
- The offer.
- The audience.
- The voice.
- The budget limit.
- What is allowed to be said.

## Connections
- `inbound-scorecards.md`: the numbers for step 4.
- `awareness-step.md`: the work this loop automates.
- `marketing-by-company-size.md`: where small companies sit.
- `ai-in-marketing.md`: the hub.
- `lead-qualification.md`: the checks in step 5.
- `awareness-levels.md`: which buyer level each piece aims at.
- `../sales-funnel-steps.md`, step 3 (inbound): where sales takes over.
