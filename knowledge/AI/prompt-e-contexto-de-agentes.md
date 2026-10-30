---
tags: [prompt-engineering]
---
# Prompt and agent context

## Thesis
With GPT-6 and Claude 5.5 class models, prompting is about three things: **quality**, **cost** and
**reliability**. The work is less about writing more and more about specifying intent and pruning the
rest. Treat the model like a senior member of staff, not an intern: state the goal and whatever it
cannot guess, and leave the path to it. Give knowledge and a goal, not a recipe.

- **Quality.** The prompt reduces guessing. The model can only meet criteria it was given, and fewer
  guesses mean more autonomy, which long-running agents need. For a complex task the prompt (or the
  instruction files behind it) should carry five things: the definition of done, the context the model
  cannot know, the boundaries, the output form, and when to stop or ask.
- **Cost.** Most of the cost is input tokens, and instruction files, tool descriptions and history are
  re-sent on every turn, so bloat is paid again on every call. Wrong or outdated rules also cause
  retries and extra turns. Newer models handle a lot on their own, so most of the gain comes from
  removing things from the prompt.
- **Reliability.** Quality is how good one output is; reliability is getting an acceptable output most
  of the time, and failing in predictable ways. The prompt helps by leaving less room to guess and by
  specifying failure behavior: what the agent does when it is stuck or hits an error (stop, ask, retry,
  report), and which instruction wins when the user and a skill conflict (the user's).

**What is stable and what is live.** The five elements are about communicating intent, which the author
expects to stay stable across models (an expectation, not tested). How much to say, and how, is
model-specific: the vendor guides say to evaluate prompts per model and workload, and instructions
written for older models can hurt newer ones. See [[evals-de-prompt]].

## Where it lives
Layers: system prompt, instruction files (AGENTS.md and skills), tool descriptions, user prompt, and
context. The user can edit only the instruction files and the user prompt. The system prompt and tool
descriptions are not editable (the one lever is removing tools). Context (history, files read, tool
results, context rot) is left for a later study.

- **AGENTS.md** (CLAUDE.md in Claude's case). A developer file so that any agent can work well in a
  repository: project overview, code rules and patterns, how to run tests, architecture, PR
  conventions, links to docs. That description is the author's. The vendor sources are narrower: short
  pointers by purpose ("use A for X, B for Y"), a precedence rule (the user's instruction wins over the
  skill's), and repo conventions. They say to leave out detailed recipes, blanket "run the tests"
  nudges and strong "ask first" wording. None of them gives a full positive list of what goes in.
- **Skills.** For repetitive tasks. They hold deep knowledge that is loaded on demand: a short SKILL.md
  whose description says when to use it, with the depth in `references/` or in shared docs it points
  to, so the context is not bloated. Knowledge and the goal, not a step-by-step recipe.
- **User prompt.** With a good skill it can be short: this run's target, its intent if it differs from
  the skill's default, and any overrides. Without a skill, a complex task needs the five elements
  stated. If the same long prompt keeps being re-pasted, move its stable parts into a skill.

## Status
The author's framing, formed in a study session on Oct 30, 2026 from vendor guides; the author has not
tested any of it in practice. The evidence is vendor-authored (internal evals). Three items were checked
against their source pages on Oct 30: the Google ADK run, the OpenAI GPT-5.6 figures and the Astra cost
sentence. The other evidence items come from the research report and have not been rechecked. Full
report, with links: `content/research/prompt-engineering-2026q4/report.md` (folder outside git).

## Evidence
- **Sep 11, 2026, OpenAI, "Rethinking skills and prompts for GPT-6 Astra".** Review skills, AGENTS.md
  and task prompts so the context does not bloat. Keep skill descriptions as short as possible, saying
  when to use the skill. For a skill with several routines, use a root document as a minimal router that
  points to supporting files (progressive disclosure). Very detailed recipes can hurt today. Replace
  "read A, B and C before every edit" with "use A for X, B for Y". Strong "ask first" wording written
  for older models can make Astra stop where you wanted it to continue; define what "done" means before
  starting. Source: developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra
- **OpenAI "Using GPT-6" guide (no date on the page).** Astra is more sensitive to instructions in
  skills and AGENTS.md; OpenAI recommends auditing those files. State that the user's instruction wins
  over the skill's. To find conflicting guidance, ask the model to quote the SKILL.md that made it stop.
  It tends to delegate little to subagents and to over-test small tasks. On cost (checked Oct 30): "In
  several evaluations, Astra achieved stronger results using substantially fewer output tokens. Its
  estimated API cost per task was lower than earlier models despite its higher per-token pricing." The
  page gives no cause, sample or method. Source: developers.openai.com/api/docs/guides/latest-model
- **OpenAI GPT-5.6 guide, "Favor leaner prompts" (separate, older page, no date; verified Oct 30,
  2026).** Quote: "In a sample of internal coding-agent eval runs, configurations with leaner system
  prompts improved evaluation scores by roughly 10–15% while reducing total tokens by 41–66% and cost
  by 33–67%." OpenAI attributes it to "removing repeated instructions and examples and simplifying tool
  descriptions", and says to "treat these ranges as directional and validate changes on representative
  tasks from your own application". It does not break the saving down by input, output or reasoning
  tokens. Source: developers.openai.com/api/docs/guides/latest-model/gpt-5.6.md
- **Sep 22, 2026, Anthropic, "Prompting Claude Opus 5.5" guide (the model's release date; the guide
  itself carries no date).** Effort is the main control, default medium; lowering effort cuts reasoning
  more reliably than an instruction in the prompt. Remove "think carefully" lines from chat prompts.
  Changing effort at the top level invalidates the cache; the per-message change (beta) keeps it. For an
  unsupervised agent, a turn that ends in text is a report, not proof that the work is finished; keep a
  checklist and stop after two or three automatic continuations. A time signal (`elapsed 340s /
  1200s`) makes subagent teams finish earlier. Paste outside text inside `<pasted_content id="...">`
  tags with the same random id at the opening and the closing. Source:
  platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5
- **Oct 13, 2026, Google Developers Blog, overnight run of Gemini 4 Argon on ADK (checked Oct 30).**
  ADK is Google's Agent Development Kit; here it is the ~200,000-line Python codebase Argon was
  pointed at, not the tool that did the work. Round 1 (about 2 hours): one paragraph with the desired
  outcome and no repo rules. It found real bottlenecks in session copying and package imports, but it
  changed ADK's public JSON schema without meaning to, ran only 216 nearby unit tests, and left the
  benchmark numbers out of its pull request. Round 2 (about 11 hours): rules in `.agents/skills` (a
  short SKILL.md pointing to `references/`), `/goal` mode (keeps the goal across compactions) and an
  explicit deliverable ("one pull request... with before/after numbers. Don't merge it."). Six
  optimizations proposed, two shipped, four rejected; all 16,892 unit tests ran. Results, measured with a
  holdout benchmark that used an instant fake model and fake tools: ADK's in-memory session preparation
  time before each model call fell about 40% in long sessions (only `InMemorySessionService`; the
  database and Redis stores are unchanged); cold package imports were 21% faster; a 158-turn run went
  from 65.6 s to 56.1 s. Google's own numbers, on a synthetic benchmark, and Google itself says a person
  will not feel 28 ms or 78 ms on a single LLM call. This does **not** isolate prompt quality: round 2
  added information, a goal mode and 5x more time, and it is one run. What it does show is that an
  unattended agent can only meet criteria it was given. Source:
  developers.googleblog.com/optimizing-a-200000-line-python-codebase-overnight-with-gemini-4-argon/
- **Sep 2, 2026, Microsoft (Azure), "Economics of Agent Optimization" part 3.** Each tool's description
  is sent on every turn; tool search cut input tokens by ~97% in large tool libraries (internal
  benchmark, product-marketing tone). I read only the start; the year of the date is inferred.

## Connections
- [[agentes-long-running]]: stopping early is the common failure; "define done", checklist, `/goal`.
- [[preco-de-inferencia]]: lean context and lower effort reduce cost; tool descriptions are paid on
  every turn.
- [[arquitetura-de-agentes]]: subagents and delegation change by model (Astra delegates less).
- [[evals-de-prompt]]: any prompt pruning is only worth it if measured.

## Open questions
- Failure behavior needs concrete examples from the author's own use (what the agent should do when
  stuck, on an error, or on a conflict).
- The "lean prompt" gains come from vendors' internal evals. The author should test them on their own
  work.
- A fair test of prompt quality would hold the information constant and change only the wording; no
  source does that.
- Context (history, compaction, context rot) is not covered yet.
- No Gemini-specific prompting guide found in the window, and no posts from Shopify, Stripe, Uber,
  Notion, Datadog or Cloudflare. Anthropic's engineering blog has no prompting post in the period (the
  context-engineering one is from Sep 29, 2025).
- Left out as outside the window: LangChain on context (Jan 28, 2026), Vercel AGENTS.md vs skills
  (Jan 27, 2026), Spotify Honk part 2 (Nov 2025).
