# Evidence register | December 14, 2026

[Back to portfolio](../README.md)

This register distinguishes first-party system records, original portfolio self-reports, owner-described work and proposed work. It is not an independent audit. Figures are a dated snapshot; they should not be silently updated or reused without confirming scope. No attendee-level data, confidential employer material, raw client email, financial details, private contracts, access tokens or identifiers are included. Clear aggregate figures with the owners and obtain partner permission where applicable before adding them to a public repository.

## Source ledger

| ID | Assertion / source | Method and scope | Limit / permission |
| --- | --- | --- | --- |
| E01 | [Original GitHub portfolio](https://github.com/a-brooks716/ai-projects-portfolio/blob/main/README.md), all ten project README files | Read README and each individual project via GitHub connector, Dec. 14. Original results remain attributed to Ashlyn's prior portfolio. See [crosswalk](../delivery/claude-to-gpt-crosswalk.md). | Self-reported; no private employer source data audited. Original project 07 already identifies both ChatGPT and Claude; do not recast all prior work as GPT. |
| E02 | 29 of 29 30-day adoption; 10 coached; 22 monthly update attendees; 12+ findings resolved across four audits; 15 hours saved per PMM using planning skill | Original repo README and enterprise projects 04–06. | Self-reported; no extrapolation or addition across overlapping time-saving measures. |
| E03 | 6,980 active subscribers; +1,203 net; 1,462 new, 259 churned; 54.04% open rate; 6.75% click rate | Beehiiv publication stats, Cypress Digest, `last_3_months`, America/Chicago, accessed Dec. 14. Active subscriber count is current, not period growth. [Metrics CSV](publication-snapshot.csv). | First-party platform data; not a count of unique local residents or proof of AI causation. Do not restate platform rates with an invented denominator. |
| E04 | 314 published posts listed; newsletter and educational article output | Beehiiv published list, page 1 of 12 entries, total 314, accessed Dec. 14. Verified publication dates/titles for Dec. 1, 4, 8, 11 issues; Dec. 4 holiday-stress article; Dec. 14 allergist profile; Nov. 22 events launch. | Published posts include newsletters and articles; total is not number of newsletter issues. Output existence not proof of editorial or clinical accuracy. |
| E05 | Four Dec. 1–11 issues: 26,866 delivered; 14,084 summed per-issue unique opens; 1,304 total clicks | Beehiiv batch post stats; four issue records; non-subscriber text renders inspected for featured partner/event names. [Issue-level CSV](newsletter-issues.csv). | Cumulative issue metrics, not unique people across issues. Rates are platform-reported. Individual issue stats may change over time. |
| E06 | Events guide launch Nov. 22; owner-reported 159 entries in Dec. 14–20 guide | Beehiiv publication list verified launch. Owners supplied week count in campaign brief. Public [events guide](https://events.cypressdigest.com/) could not be loaded through the web retrieval tool in this review. | 159 not independently verified; do not claim fully automated ingestion or zero duplicates. |
| E07 | Dec. 4 Movie on the Deck: 19 submission rows, 19 distinct normalized emails, 62 requested party slots | Notion event partnership database; aggregate-only SQL count, distinct normalized email count, sum of party-size field, Dec. 14. | Requests, not tickets sold, confirmed or actual attendance. Partner clearance before public release. |
| E08 | Dec. 11 Family Paint + Sip: 2 rows, 2 distinct normalized emails, 6 requested slots | Same aggregate-only query on its Notion event database, Dec. 14. | No attendance result; do not hide smaller campaigns or cherry-pick performance. |
| E09 | Dec. 19 Winter Wonderland: 2 rows, 2 distinct normalized emails, 5 requested slots as of Dec. 14 | Same aggregate-only query on its Notion event database, Dec. 14. This event was still in the future. | Interim snapshot, not final demand. No attendance claim. [Event CSV](event-registration-snapshot.csv). |
| E10 | 7,050 Instagram followers, 6,463 Facebook followers on Nov. 30; 179,778 Instagram views during Nov. 1–30 | Metricool Cypress Digest brand, IGEV01 followers (last dated observation), FBEV17 followers (last dated observation), IGEV05 daily views (sum across 30 in-period dates); excludes returned Oct. 31 row. [Daily views CSV](instagram-november-views.csv). | Views include organic and paid content/profile displays, not unique reach or conversions. Never add the two follower counts as unique people. No causal GPT attribution. |
| E11 | Recurring partner reports and event handoff communications | Partners inbox search for December event RSVP and November report threads. Dec. 3 sent reports to roofing and food businesses; Dec. 2/4 host acknowledgments and late-registration coordination; Dec. 8 Paint & Sip handoff acknowledged. | Correspondence confirms working relationships and workflow artifacts, not renewal, sentiment or attendance; do not publish messages, contact records or individual performance metrics. |
| E12 | Owner-described GPT workflows and design requirements | Cypress Digest production history and explicit owner briefs: edition design, direct event links, no-repeat rule, GPT specialist roles, creative references, RSVP keywords, inbox labels, analytics response, marketing workflows. | Not an audit of deployed plugin source, timing, connector permissions, actual send behavior or production logs. Mark implementation and measurement gaps in each case. |
| E13 | FrontPage Marketing educational newsletter exists | Beehiiv publication listing; [public newsletter](https://frontpagemarketing.beehiiv.com/), accessed Dec. 14. Description concerns local search, reviews and advertising. | Does not verify lead magnet delivery, automation activation, subscriber counts or results. |
| E14 | OpenWorks partner requirements and Houston market | [Program page](https://openai.com/openworks/) and [application FAQ](https://help.openai.com/en/articles/20001724-how-to-apply-to-openworks-and-follow-up-on-your-application), accessed Dec. 14. | Program conditions can change. Partner status, stipend, geographic assignment and selection are not guaranteed. |

## Reproduction notes (authorized business owners only)

- Beehiiv: open Cypress Digest publication analytics; select last three months and America/Chicago; record active subscribers and period metrics. Use the four newsletter issue titles and dates in the CSV to retrieve post stats. Export aggregate rows only.
- Notion: locate `Life Time Cypress | Event partnership` and each dated RSVP database. Use counts without exporting individual rows: `COUNT(*)`, `COUNT(DISTINCT LOWER(TRIM(email)))`, `SUM(party_size)` against the actual schema. The SQL field labels are `Email address` and `How many people are coming, including you?`. Distinct email values are not proof of distinct persons. Deduplicate by approved campaign rules when operationally necessary.
- Metricool: Cypress Digest brand, Nov. 1–30, 2026, Central time. Use last in-range observation for follower metrics; sum IGEV05 daily view counts, excluding out-of-range rows. Export aggregate rows only. No combined unique reach is calculated.
- Gmail: search authorized Partners inbox for dated RSVP handoff and November-report subjects. Preserve only redacted descriptions and obtain explicit permission before any partner quote or named case study. No mail URLs are included in the public folder.
- GitHub: preserve the original ten READMEs; the new folder links back to the repository rather than copying confidential enterprise material.

## Definitions and reporting boundaries

| Metric | How to read it | What not to claim |
| --- | --- | --- |
| Active subscribers | Current Beehiiv list size | Unique local households or workshop attendees |
| Net subscribers | New subscribers minus churn for provider reporting window | Incremental AI impact |
| Delivered | Delivered emails summed per issue | Unique people over multiple issues |
| Unique opens | Provider's unique opens within each issue | Verified human readers across multiple issues; privacy/open tracking can affect measurement |
| Total clicks | Provider's total clicks for selected issues | Website sessions, paid leads, sales or unique people |
| Verified click metric | Provider-labeled metric, reported separately | Same definition as a GA session |
| Followers | Last platform-specific account count | Distinct people across Instagram and Facebook |
| Views | Platform displays; can repeat and include paid views | Unique reach, click-through or paid leads |
| RSVP submission / spots | Form row / party-size requested | Confirmed guests or check-ins |
| Enterprise adoption | Original portfolio's 30-day cohort metric | Adoption for OpenWorks participants |

## What we would still measure

Use [the outcome tracker](../templates/outcome-tracker.csv) and [project record](../templates/project-record.md) to capture equivalent before/after tasks, actual review time, errors, reuse at 30 days, support needs, owner feedback and approval. A partner's willingness to take part, testimonial, attendance and any revenue improvement must be documented separately. Do not make those claims based on an existing advertising relationship.
