---
name: funding-radar
description: Weekly radar of which AI startups got funded and, above all, which problems they are being paid to solve. Collects the week's AI rounds from the sources in knowledge/fontes-funding.md (global, Brazil/LatAm and other hubs), reads the primary announcement and the lead investor's thesis for each, classifies every deal by who pays, which job it replaces and which sector, appends them to the ledger knowledge/funding/rodadas.csv, compares with past weeks and writes a post draft in content/drafts/. Use when the user says "/funding-radar", "radar de funding", "quem levantou dinheiro essa semana", "rodadas da semana", "post semanal de funding", or asks which AI startups raised money and what problems they solve. It stops at the draft; review and publish are separate skills.
---

# Funding radar

The question is not "who raised money". It is **"which problems is real money paying to solve,
and how is that changing?"** A round is a public signal that a founder researched a problem and an
investor bet that someone will pay to make it go away. Count problems, not companies.

Output, every run:
1. New rows in `knowledge/funding/rodadas.csv` (tracked: funding is public data, and the ledger
   must survive the container).
2. Working notes in `content/research/funding-radar/YYYY-MM-DD/notes.md` (gitignored).
3. A post draft in `content/drafts/YYYY-MM-DD-radar-de-funding.md` (gitignored).

## Before anything else

1. Read `knowledge/fontes-funding.md` (sources, window, thresholds) and
   `knowledge/lente-editorial.md` (how the author looks at subjects). Follow both.
2. Read the last 8 weeks of `knowledge/funding/rodadas.csv` and the categories in
   `knowledge/funding/taxonomia.md`. The comparison with past weeks is the point of the post.
3. Window: the last 7 days ending yesterday, unless the user names another. Ask nothing else.

## Step 1: collect the deals

- Go through the sources in the order of `fontes-funding.md`: aggregators first (fast list),
  then regional sources (Brazil, LatAm, Europe, India, Israel), then lead-investor pages.
- Keep a deal when: the company sells an AI product (AI is the product, not a slide), the round
  was **announced** inside the window, and it passes the regional threshold in the sources file.
- Fastest path (learned in run 1): the live list at `aifunding.me/deals` groups rounds by week, and
  each `aifunding.me/companies/<slug>` page carries the link to the original article. Use it to
  find deals and their sources, then read the source itself.
- Read pages with `curl` through the session proxy and strip the HTML to text. In run 1 the
  WebFetch tool could not resolve any host, while `curl` could.
- Dedupe by company + round. The same round shows up in five places; keep the best source.
- Budget: at most 25 searches and 40 page reads per run. If the week has more deals than that,
  take every deal above the threshold and say how many smaller ones were skipped.

## Step 2: read the primary source (the part that matters)

For every kept deal, open **the company's own announcement** and, when it exists, **the lead
investor's "why we invested" post**. The investor thesis is the best public description of the
problem: it is the memo the fund wrote to justify the money.

Log in `notes.md` at the moment you read it, never later from memory:
- exact URL, verbatim quote of the problem/customer sentence, amount, stage, lead investor;
- how you read it: full page, or search snippet only. Snippet-only deals get `fonte=snippet`
  in the ledger and are marked as unverified in the post.

Aggregators (aifunding.me, pulse.bot, listicles) are for **finding** deals, never for the problem
description or the amount. If the only source for a number is an aggregator, say so.

## Step 3: classify

Each deal gets these fields (they are the ledger columns):

| Field | What it means |
|---|---|
| `quem_paga` | The buyer: e.g. CMO de PME, time jurídico, clínica, dev, consumidor final |
| `trabalho` | The job the product does or replaces, as a verb: "gerar criativos de anúncio", "fazer triagem de sinistros" |
| `categoria` | One category from `taxonomia.md`. Add a new one only if none fits, and say so in the post |
| `camada` | `app` (vertical/horizontal software), `agente` (does the work end to end), `infra` (tools for builders), `modelo` (labs), `fisico` (robotics, chips, energy) |
| `tracao` | Revenue, customers or growth **only if the primary source states it**; otherwise empty |

Rules:
- `trabalho` comes from the primary source's wording, not from your guess. If the source is vague,
  write "vago" and keep the deal out of the problem ranking.
- Labs and mega rounds (`modelo`, and anything above US$1B) go in their own block. They dominate
  the dollar total and say little about which problems are being solved.

## Step 4: compare

From the ledger:
- Problems ranking of the week: count of deals per `categoria` (count first, dollars second:
  one mega round distorts dollars).
- What is new: categories or `quem_paga` that did not appear in the last 8 weeks.
- What repeats: categories present in 3+ of the last 4 weeks. Repetition across countries is the
  strongest signal (e.g. the same job funded in the US and in Brazil in the same month).
- Brazil/LatAm vs. global: which problems are funded there and not here, and the reverse.

## Step 5: write the draft

File `content/drafts/YYYY-MM-DD-radar-de-funding.md`, front matter like the published posts
(`title`, `date`, `slug`). Portuguese, the author's voice (`style/STYLE.md`). Shape:

1. **O sinal da semana** (2-4 paragraphs): the one pattern that the deals show, connected to
   earlier weeks. Thread over items, per the lente.
2. **Problemas que receberam dinheiro**: ranking by category, each with 1-2 example deals
   (company, country, amount, lead, the job in one line, link to the primary source).
3. **Brasil e América Latina**: the regional deals, even if few. Say it plainly when there were none.
4. **Fora da curva**: labs and mega rounds, in one short block.
5. **Como ler isso**: one paragraph with the method limits that matter this week (e.g. "semana
   com poucos dados de Brasil", "dois valores só por agregador").

Never invent a deal, number or quote. Every amount links to where it was read.

## Step 6: deliver

In chat: the signal of the week in 3 lines, how many deals were kept and skipped, and the paths
of the draft and of the ledger diff. Do not commit; the ledger is committed together with the
post by `publish`, or when the author asks.

## Rules

- Public repo: raw notes stay in `content/research/` (gitignored). Only the ledger and
  taxonomy are tracked.
- Announced ≠ closed. Use the announcement date. "Reportedly raising" news does not count.
- Convert to US$ with the rate of the announcement date and keep the original currency in the
  ledger (`valor_original`).
- If a source blocks automated access, skip it and list it as skipped. Do not retry.
