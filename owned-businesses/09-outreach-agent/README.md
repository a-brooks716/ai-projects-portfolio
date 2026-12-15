# 09 · FrontPage Local Marketing Cold Outreach Agent

**A Claude agent that decides who to pitch, when and how, with the goal of booking discovery calls for my local marketing agency. Nothing goes out without my approval.**

| Context | Role | Status | Stack |
|---|---|---|---|
| FrontPage Local Marketing (FPLM), North Houston | Founder; designed and built the agent | Built Dec 2026; in early use | Claude skills, Apollo, HubSpot, Gmail, Local Falcon, Google Sheets |

## Problem

Outreach was inconsistent: no clear target list, no follow-up rhythm, and no way to tell which niches were worth the time. Writing every email from scratch made it impossible to keep a steady pace next to client work.

## Use case

- Me, filling the agency pipeline with local service businesses (home services, health and beauty)
- Turning soft first touches into discovery calls

## How it works

- **Niche ranking and scoring:** each prospect is scored 0–10, and only those scoring **7+** are pitched.
- **Gap check:** visibility across search, social and AI is checked on the same day before any claim goes into a pitch.
- **Short emails:** four lines, no links and no pricing in the first touch, with follow-ups on **day 3 and day 9**.
- **Send rules:** Tuesday to Thursday, 9 a.m. to noon Central, 15 per day by default.
- **Approval gate:** the agent writes Gmail drafts only. Approved prospects are queued in Apollo and logged in HubSpot.
- **Handoffs:** it passes warm replies to the pitch builder ([10](../10-pitch-builder)).

## Output

- Scored prospect lists, Gmail drafts, copy-ready DMs and follow-up schedules
- A tracking sheet with each prospect triaged

## Metrics

| Metric | Result |
|---|---|
| First list triaged | **19 contacts** → 4 best fit, 3 maybe, 4 hold, 8 excluded |
| Score threshold to pitch | **7+ / 10** |
| Reply rate | *to capture* |
| Discovery calls booked | *to capture* |

## Assets to add

- [ ] Sanitized sample email sequence
- [ ] Funnel snapshot after the first 30 days
