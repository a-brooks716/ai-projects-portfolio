# OpenWorks | Practical AI for Northwest Houston small businesses

**Ashlyn Brooks & Zach Brooks · Cypress Digest / FrontPage Marketing · Cypress, Texas**

[Existing AI portfolio](../../README.md) · [Cypress Digest](https://www.cypressdigest.com/) · [Events Guide](https://events.cypressdigest.com/) · [FrontPage Marketing newsletter](https://frontpagemarketing.beehiiv.com/)

We are a husband-and-wife team building an independent local publication and a marketing business in Northwest Houston. We have spent our time doing two things that matter for OpenWorks: teaching people how to put AI to work and using AI to solve the real operational problems of a small business. Ashlyn's enterprise experience shows that she can teach nontechnical teams to adopt AI and keep using it. Our work at Cypress Digest shows that we understand the constraints, relationships and responsibilities of the business owners we would serve.

**Our proposal:** use the relationships we have already established through Cypress Digest to invite independently owned small businesses into free, hands-on AI sessions, build one solution around a task the owner chooses, and leave each owner with the knowledge and documentation to run it without us. The objective is capability transfer, not selling a subscription to our agency.

## The evidence in one place

| Enterprise AI enablement (Ashlyn's original portfolio) | Local operating evidence (Cypress Digest) |
| --- | --- |
| 29 of 29 people adopting new AI skills/tools at 30 days | 6,980 active newsletter subscribers as of Dec. 14, 2026 |
| 10 marketing and sales professionals coached hands-on | +1,203 net subscribers in Beehiiv's last-three-month window |
| 12+ improvement findings resolved across four live workflow audits | 54.04% open rate and 6.75% click rate in that same reporting window |
| 15 hours saved per PMM who used the annual planning skill | 26,866 cumulative email deliveries across the four Dec. 1–11 issues |
| 22 attendees at monthly company-wide AI updates | 19 signup submissions requesting 62 guest spots for one local event (Dec. 4) |

Enterprise results are self-reported in Ashlyn's existing project documentation; the local figures were retrieved from connected Beehiiv and Notion records on Dec. 14, 2026. These are different populations and measures, not independent audits. Deliveries are not distinct people, guest spots are not attendance, and audience growth is not a causal estimate of AI's impact. See [measurement and source notes](evidence/README.md). Aggregate business/partner metrics require owner and, where appropriate, partner clearance before public posting.

## Why Northwest Houston

Our newsletter and events guide serve residents and businesses in Cypress and the surrounding communities of Katy, Tomball, Spring and Brookshire. We already work with organizations across hospitality, wellness, real estate, healthcare-adjacent services, home services and retail. Recent published issues include recurring local business features, event promotion and real estate listings. For example, non-subscriber renders of our December 1–11 issues show features or mentions involving Life Time Cypress, Blair real estate, Hailey's Italian, Dr. Hardeman, Bountiful Boards, Purrs and Dr. Boutris. The recurring event signup and reporting records add evidence of direct business collaboration. These are examples of public editorial/marketing visibility and working relationships, not testimonials or signed OpenWorks commitments. Those existing relationships make a local invitation more credible than a cold pitch. We do not claim that those partners have agreed to participate in OpenWorks, nor that every current partner is eligible for the small-business pilot. We would invite eligible independent owners, including non-advertisers, and give them equal access. Houston is a listed pilot market; exact service geography would be confirmed with OpenAI.

## Start here: three examples for reviewers

1. [Event registration and partner handoff](case-studies/14-partner-event-rsvp/README.md) — a working community event signup pipeline, with 19 form submissions and 62 requested guest spots for its first December campaign; subsequent event forms show repeat collaboration. Demonstrates customer acquisition, practical operations, collaboration and privacy-aware handoff.
2. [Enterprise AI enablement and coaching](delivery/claude-to-gpt-crosswalk.md) — Ashlyn's original coaching, workflow audits, reusable knowledge and 30-day adoption, translated into a small-business teaching method.
3. [Local newsletter and partner performance](case-studies/12-gpt-newsletter-production/README.md) and [reporting](case-studies/16-partner-reporting/README.md) — real published outputs and measurable audience delivery, with a repeatable way to teach small teams how to operate their own marketing.

## Expanded GPT / cross-platform case studies

The original ten Claude and cross-platform case studies remain in their existing folders. The following extension documents GPT-assisted work, describes how a similar workflow can be taught to a local owner, and identifies what is verified versus what still needs measurement. Some workflows combine Claude, ChatGPT and third-party tools; we do not relabel earlier Claude work as OpenAI work or claim unsupported end-to-end automation.

| # | Project | Primary transferable skill | Evidence status |
| --- | --- | --- | --- |
| 11 | [Knowledge and editorial quality system](case-studies/11-knowledge-and-editorial-system/README.md) | Reusable business context, standards and approvals | Owner-described GPT workflow; release internals not audited |
| 12 | [GPT newsletter production](case-studies/12-gpt-newsletter-production/README.md) | Recurring communications, draft-to-review | Published outputs and delivery verified; attribution not isolated |
| 13 | [Weekly events guide](case-studies/13-events-guide/README.md) | Research, deduplication, structured updates | Published launch verified; latest event count owner-reported |
| 14 | [Partner event RSVP](case-studies/14-partner-event-rsvp/README.md) | Lead capture and human handoff | Aggregate signup records verified; attendance unknown |
| 15 | [Social creative and comment-to-DM](case-studies/15-social-campaigns/README.md) | Channel-specific content, opt-in conversion | Operating campaign workflow; exact automation configuration not inspected |
| 16 | [Partner reporting](case-studies/16-partner-reporting/README.md) | Repeatable cross-channel reporting | Reports sent; underlying partner figures subject to consent |
| 17 | [Analytics reconciliation](case-studies/17-analytics-reconciliation/README.md) | Explain measurement, diagnose drop-offs | Owner-described client issue; illustrative demo only |
| 18 | [Sponsor commitments and listing rotation](case-studies/18-sponsor-operations/README.md) | Operational checklists and inventory rules | Published placements verified; adherence rate not measured |
| 19 | [Source-led partner educational content](case-studies/19-source-led-content/README.md) | Fact checking, review and responsible use | Published examples verified; medical advice excluded |
| 20 | [Shared inbox triage](case-studies/20-inbox-triage/README.md) | Classify, draft, escalate | Workflow requirements defined; ongoing deployment not verified |
| 21 | [Prospect research and outreach](case-studies/21-prospect-research/README.md) | Fit assessment, evidence-led outreach | Original Claude projects 09–10; GPT adaptation blueprint |
| 22 | [FrontPage education newsletter](case-studies/22-business-education/README.md) | Owner education, consent and nurture | Publication verified; automation performance not verified |
| 23 | [Specialized agents and workflow governance](case-studies/23-agent-governance/README.md) | Repeatability, scoped automation and failure recovery | Owner-described tooling and proposed handoff pattern |

## A repeatable architecture, with the owner in control

```mermaid
flowchart LR
    A[Owner chooses task] --> B[Approved facts and source data]
    B --> C[ChatGPT-assisted draft or analysis]
    C --> D[Deterministic checks and human review]
    D --> E{Approved?}
    E -->|No| F[Correct or escalate]
    F --> C
    E -->|Yes| G[Owner-authorized action or handoff]
    G --> H[Owner independent run]
    H --> I[30-day outcome check]
```

This is our proposed delivery architecture, not a diagram of an audited production service. It reflects the knowledge, approval and handoff discipline already demonstrated in the original portfolio.

## What we would do as OpenWorks Partners

- [Delivery model and first 90 days](delivery/README.md): minimum time commitment, community intake, owner-selected tasks, documentation, follow-up and outcome tracking. Proposed plan, not a statement that we are already selected.
- [Claude-to-GPT crosswalk](delivery/claude-to-gpt-crosswalk.md): links to all ten original projects and how their design lessons transfer to ChatGPT.
- [Community outreach and independence](delivery/community-outreach.md): existing relationships without pay-to-play, accessible workshops, conflict controls.
- [Sector-specific build menu](delivery/sector-playbooks.md): practical, bounded projects for restaurants, retail, home services, real estate and professional services.
- [Responsible AI and data handling](delivery/responsible-ai.md): permission, privacy, human approval, source checking, shutdown and handoff.
- [First hands-on workshop](workshops/01-first-workshop.md) and [three-month curriculum](workshops/README.md): session plan, exercises, prompts and an independence check.
- [Reusable intake and measurement templates](templates/README.md): owner-facing forms, project record and 30-day follow-up.
- [Runnable synthetic examples](demos/README.md): deterministic demonstrations of event deduplication, RSVP aggregation and metrics reporting. These are explanatory reference implementations, not exported production software.

## What success looks like

A business owner leaves with a working, understandable solution to a problem they selected, a written operating guide, a safe way to review the output, and the ability to repeat the task without our help. We measure changes in time, errors or other owner-selected outcomes against a baseline rather than promising revenue or engagement. We intend to bring that same hands-on adoption discipline Ashlyn developed in enterprise marketing to independent local businesses.

## Program fit and disclosure

OpenAI's [OpenWorks program](https://openai.com/openworks/) and [application FAQ](https://help.openai.com/en/articles/20001724-how-to-apply-to-openworks-and-follow-up-on-your-application) describe hands-on help, practical skill building, a monthly workshop and at least four full days each month helping local businesses. Our proposed plan is designed around those expectations. Final time commitments, contracting entity and coverage must be confirmed by both founders. We are applicants, not OpenAI partners; this portfolio implies no endorsement or selection. No private attendee records, employer materials, customer credentials or live connector configuration are included.
