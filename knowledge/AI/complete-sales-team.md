---
tags: [estudar, sales]
---
# Complete sales team

Fourth company size in `sales-by-company-size.md`. Builds on `few-sellers.md`: the AI work there still applies (CRM as an intelligence layer, the sales team owns the tools). This note covers what changes when every role exists: head of sales, SDR, AE, manager, RevOps. Steps are in `sales-funnel-steps.md`.

"Complete" means all roles exist, at any headcount. Sources: `content/research/sales-team-structure-ai/report.md` (local only, gitignored). Most numbers come from surveys or vendors. Marked **(reasoning)** = the author's logic with the AI, not a finding.

## Shape of a big team
- Salesforce's own sales org: 13,000 AEs, 1,700 SDRs, 6,000 solution engineers (block label inferred). About 7.6 AEs per SDR.
- ICONIQ: the AE is about 45% of sales headcount at sales-led firms. Team structure "has stayed consistent year-over-year"; the collapse stories are the leading edge.
- SDRs shrink, AEs and builder roles grow. 36% of SaaS companies cut SDRs, 28% grew AEs (SaaStr, citing a survey). Glean still has 100+ SDRs.
- Vercel (corrected): its **inbound** SDR team went from 10 to 1 person checking an agent, and nine moved to outbound. Conversion held flat. "1.25" is that one person plus about 20% of another. It is one function, not all SDRs.

## Principle
Set goals and guardrails, then let people decide how they use agents. The one rule: everyone uses agents. Nothing goes out unchecked. **(reasoning)** Reward outcomes (pipeline, wins, selling time), not agent usage.

## Roles
### Head of sales
Executive role: forecasts, reports to the CEO, sets quotas, hires, steps into big deals. Gartner: 70% of CSOs own the AI return, only 13% of CEOs rate them AI-savvy.
Do:
1. Make agent use the one rule, with goals and guardrails. Let people choose how.
2. Guide usage by spreading what works. Glean's managers track which rep-built agents work best. ICONIQ: reps prototype, RevOps scales.
3. Use AI for forecasting, CEO reporting and patterns across segments and reps **(reasoning)**. Bain: heads of sales commit 20% of their time to the change.
4. Own the AI return and report it. Gartner: 72% of organizations fail to reinvest the saved time.

Don't: mandate one tool, check usage without checking results, reward usage alone, trust an AI forecast or report unchecked.

### SDR
Research, inbound, outbound. One Atlassian SDR cut research to "about a tenth of the time" and went from 5-6 calls a week to 20 (10 interviews, self-reported).
Do: AI account research; hand inbound chat and routing to an agent; use the freed time for calls and outbound.
Don't: send AI-written emails without review; let agents run outbound alone (Salesforce: 130,000 leads, 3,200 opportunities, about 2.5%); pile on tools (Atlassian SDRs report overload).

### AE
Owns discovery onward. AI is weak inside the deal: SaaStr, "Inside the deal, nothing runs well yet" and "Nobody has built a good AI Account Executive". The AE's edge is judgment and creativity.
Do: AI prep before the meeting; follow-up, notes and CRM after it; creative assets for the account (a short video per stakeholder, different angles for CFO, user, risk) **(reasoning)**; put the saved time into deals.
Don't: hand the deal to an agent; send anything to a buyer without checking facts.

### Manager
Leads a team of reps, coaches, checks pipeline, reports a real number up. Gartner: the "junk drawer" role; over half of managers do work unlike their job description; 63% of CSOs want managers selling. Salesforce: 46% of sellers rarely get feedback.
Do:
1. Define what "good" is: playbook, call scorecard, coaching routine **(reasoning)**.
2. Use call review so every rep gets feedback.
3. Coach AI use and inspect usage (Bain); track which rep-built agents work best (Glean).

Don't: leave the role as a junk drawer; use AI scores to rank or police people. Reps should see the same scorecard and use it to improve **(reasoning)**.

### RevOps
Runs the system sales works in: CRM and tools, data, lead process, reports, often comp and territories. The tech and analyst of the team, but not an engineer. In an AI team it leans technical: Bain calls the leader "the sales AI product owner", with agentic workflow engineers next to reps.
Do: formalize and scale the agents reps prototype (ICONIQ); build and maintain the tools that apply the manager's playbook; keep the CRM data clean and audit agent output **(reasoning)**.
Don't: scale a rep's prototype without testing; add agents without measuring. Gartner: 20% of organizations report a 50%+ negative AI return.

### Manager and RevOps together
**(reasoning)** Loop: the manager spots a repeated problem in coaching; RevOps checks the data to confirm it is team-wide; they build one fix (scorecard, research brief, follow-up template); SDRs and AEs use it; the manager checks whether results improved. The fix must solve a problem reps feel, or it becomes unused tooling.

## Risks
- Gartner predicts agent sprawl: agents outnumber sellers 10 to 1 by 2028, and fewer than 40% of sellers will say productivity improved (prediction).
- Gartner: AI saves 4.8 hours a week per seller; 72% of organizations reinvest little of it. 25% report a 50%+ return, 20% a 50%+ loss.
- Sellers spend about 40% of their time selling (Salesforce survey). The rest is admin.

## Open
- Not found: any study of top-down vs bottom-up AI adoption in sales; manager outcome data; AI forecasting accuracy; institutional-knowledge (playbook, onboarding) evidence.
- Brazil/LatAm: no named big-team case.
- Richardson survey seen only in a LinkedIn post by the vendor; report not read. Vercel cost conflicts ($5K vs $1K), not used.
- The role Do/Don't lists marked **(reasoning)** need testing with a real team.

## Connections
- `sales-by-company-size.md`: the size list.
- `few-sellers.md`: the size before this one.
- `ai-in-sales.md`: the hub; the Roles section there has the job-post numbers.
- `job-market.md`: not yet cross-checked; the shrinking SDR role overlaps.
