---
tags: [estudar, sales]
---
# AI in sales

Main entry for this part of the knowledge base: how AI works inside sales, with the sales side and the AI side explained together. Start with the map below.

## Map
- `sales-funnel-steps.md`: the ten steps from picking the customer to renewal, two paths (outbound, inbound) that merge at qualification and the meeting, and the AI tier for each step.
- `sales-by-company-size.md`: how selling and AI help change as the company grows. Notes: `company-start.md` (founder sells), `first-seller.md` (one seller), `few-sellers.md` (few sellers, one or two products), `complete-sales-team.md` (all roles: head of sales, SDR, AE, manager, RevOps).
- `sales-use-cases.md`: ideas to test in Brazil (outbound, inbound, other types of sales).
- `../references/hormozi-100m-scaling-roadmaps.md`: company stages for every area, used as a reference only.
- `ai-sales-tools.md`: which AI sales products work on which funnel step. The funding list stays below.
- Sales metrics have no note yet. The numbers below are the current record.

## Thesis
AI changed the cheap, repetitive parts of selling (research, drafting, routing, note-taking, CRM updates, fast replies). It did not replace the parts where a buyer needs judgment, trust, and value framing. Sales teams that win redesign the workflow around that split. They do not bolt a "do everything" agent onto the old one.

Author's reading across company sizes (2026-11): AI helps most before the meeting and around it (prospecting, outreach, inbound handling, notes, CRM) and least in negotiation and closing, where the human stays. In small companies AI mostly writes the data. As the CRM grows it becomes an intelligence layer that reads it (dashboards, quality flags, upsell and demand signals). The story is a small team doing more with less, not a team replaced.

## Status
Supported by analyst surveys and operator reports, but most numbers come from vendors or people who sell AI systems. No independent benchmark found for outbound reply rates, forecasting, or proposals. Research date: 2026-11-09. Full report with all links: `content/research/ai-in-sales/report.md` (local only, gitignored).

## Task map: sales stage, what AI does, limit
| Stage | AI today | Limit |
|---|---|---|
| Lead sourcing and enrichment | Good (Clay-style) | Bad contact data: one rep reports 40% bounce rates |
| Prospect research | Strong fit (Gartner lists it as AI-suited) | Needs connected, clean data |
| Outreach (write, send, follow up) | Works at volume | Meeting rates stay about 0.2% to 2% of leads; needs separate domains and SPF/DKIM/DMARC |
| Cold calling | Voice agents exist | Legal limits on AI voice; calls meet AI screeners |
| Inbound (route, qualify, reply fast) | Best-supported use | Needs clean firmographic data and enough traffic |
| Discovery and needs | Summaries, objection tags | Buyers rate reps 39 points higher on "understood their needs" |
| Demo, proposal, RFP | Vendor claims only | No independent study found |
| Negotiation, closing | Little | Buyers rate reps 28 points higher on advancing the deal, 32 on confidence |
| CRM and admin | Highest practitioner ROI | Time-saved figures are vendor-only |
| Coaching, forecasting | Tools exist | No outcome evidence read |

Gartner's own split: AI suits "account research, personalized messaging, signal monitoring and next best actions"; sellers stay stronger on "empathy, judgment, contextual understanding and value framing".

## Which sales types fit
- **Inbound B2B:** best fit. SaaStr's rule of thumb: under about 10-20k site visitors a month, an inbound agent is probably not worth it.
- **Outbound with a proven playbook:** good. "The ultimate goal here is to clone the best person on your team."
- **Cold outbound from zero:** weak. "If you haven't gotten any outbound to work buying an AI to do it... it's not going to help you."
- **Small accounts, churned customers, old leads, re-engagement:** good. Salesforce's own agents contacted 130,000 leads and created 3,200 opportunities in four months (about 2.5%, self-reported).
- **Enterprise, complex:** support role only (research, signals, next steps). Humans validate and negotiate.
- **Ecommerce / B2C:** strong company-reported numbers (Amazon Rufus: shoppers 60% more likely to buy, "over $10 billion in annual incremental sales"; Adobe: AI-referred shoppers convert 31% more). These compare engagers with non-engagers, so selection effects are likely. Buyer-side AI traffic is not a seller-side agent.
- My inference, not sourced: low-ticket, high-volume, fast decisions fit best; long multi-stakeholder deals fit least.

## True vs hype
- "AI SDRs replace SDRs": mostly hype. SDR job posts are down 21%, but AI-native companies more than doubled SDR headcount. One rep replaced a 12-person SDR team with one AI SDR and calls it "dogshit" (single anecdote).
- "Reps who use AI win more": association, not proof. Gong, Gartner, and Salesforce all report lifts (26-50% win rate, 2.6x growth, 1.7x), and all are vendors or analysts selling to sales leaders.
- "Buyers want no humans": false. 67% prefer a rep-free experience and 69% still validate AI answers with reps. Buyers say GenAI and reps are about equally likely to mislead (51% vs 49%).
- "Cold outbound is dead": opinion only. No measured data found.
- "A company cut 100 inbound SDRs for AI": unverified. The company is named only by Reddit commenters.

## Money (last 12 months)
- **Nooks:** $500M from General Catalyst's Customer Value Fund (press release 2026-11-04). Non-dilutive growth capital, no valuation. Company claims 2,000+ customers, 3x growth, 135% net revenue retention (ARR undisclosed). Primary source read.
- **Clay:** $115M Series D at $7.1B (2026-09), double its $3.1B of Aug 2025. Revenue undisclosed.
- **Rox:** $1.2B valuation, led by General Catalyst (~2026-03, not confirmed by the companies). Dealroom: about 150x its projected $8M ARR.
- **Lightfield:** $47M Series A, a16z (2026-09-09). CRM built for agents. Its pitch: "Agents don't fail because the models aren't capable. They fail because the data they work with is incomplete." 5,000+ signups, not paying customers.
- **Alta:** $25M Series A (2026-07-08, Israel). Press release admits "pipelines remain flat, lead quality has fallen, and reply rates have dropped" from generic AI outreach (company claim).
- **Avarra:** $17M Series A (2026-10-06). Sales training and avatars: upskill reps, do not automate. Claims ARR +400%.
- **Actively:** $45M Series B. **Customer support and marketing agents:** Sierra $950M at $15B, Parloa $350M at $3B, Hightouch $150M at $2.75B.
- **Monaco:** $50M Series B, Benchmark (2026-05-12). Full-stack AI sales platform for startups, "hundreds of customers" in public beta. No revenue disclosed.
- **Attention:** $30M Series B, RTP Global (2026-06-23). Moves from recording calls to taking actions (follow-ups, CRM updates), but only those the rep approves. Claims ARR 4x, 500+ customers.
- **WINN.AI:** $18M Series A, Insight (2026-02-11). Live call guidance. "We let AI handle the 'science' of the sale so the rep is free to master the 'art' of the connection."
- **Letter AI:** $40M Series B, Battery (2026-02). Sales enablement, four months after a $10.6M Series A.
- **Tracker page only:** Airspeed $20M A (2026-06), Bland $50M C (voice agents, 2026-06). Originals not read.
- **Outside the 12 months:** Regie.ai $30M B (Feb 2025), Unify $40M B (Jul 2025).
- **Pattern:** every vendor number here (ARR growth, win-rate lifts) comes from the company's own release.
- **Method:** the `funding-radar` skill (branch `claude/practical-albattani-7i4ngf`) finds rounds on aifunding.me and reads the original announcement. That tracker misses some companies (Rox, Monaco, Attention, Unify, 11x), so its silence is not proof.
- **Totals:** Crunchbase says sales, marketing and CRM funding is about $8B a year versus $20B+ at the 2021-22 peak, mostly to AI companies. Themes: outbound and agents (11x, Nooks, Monaco, Attention), AI-native CRM (Lightfield, Rox), enablement and live coaching (Letter AI, WINN.AI, Avarra), voice agents. The biggest checks go to support agents, not sales.
- **Read:** valuations run ahead of revenue and capital is getting new shapes (Nooks' revenue-share). Vendor revenue (for example Salesforce Agentforce) shows demand, not buyer ROI.

## Roles
SDR job posts down 21%, all GTM posts down 15%, but "3-in-5 open GTM roles are AEs or solution engineers" and GTM engineering headcount doubled to 400+. Customer support shows the clearest replacement (posts down 37%; AI-native firms run support with 67% smaller teams). Gartner: the best organizations redesign seller workflows, not just add AI.

## Connections
Not yet cross-checked for overlap or contradiction:
- `job-market.md`: the entry-level shrink and "managing agents" thesis show up in sales too.
- `specialist-vs-generalist.md` and `agentes-em-producao.md`: narrow agents beating "do everything" agents repeats here ("The narrow ones. The do everything agents just made cleanup work for us.").
- `funil-de-capacidade.md`: the task table above is a capability map for one function.

## Open
- **Verify on the source:** Salesforce Agentforce ARR ($800M), the FCC AI-voice ruling, the 11x controversy, the later Crunchbase total ($7.5B), the Reuters Nooks story, and BCG's "6% reached autonomous end-to-end sales" (October 2026). All were snippet or aggregator only.
- **No independent evidence found for:** AI outbound reply-rate benchmarks, forecasting accuracy, proposal/RFP gains, speed-to-lead lift when the responder is AI, hallucination rates in sales.
- **Not covered:** Substack, X, LinkedIn, Brazil/LatAm. McKinsey and Ars Technica were blocked.
- **Study questions:** What share of a real sales week is the "AI-suited" column? What does a human playbook need to contain before an agent can copy it? Where does the 0.2% to 2% meeting rate break even against SDR cost?
