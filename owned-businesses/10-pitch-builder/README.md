# 10 · Prospect Pitch Builder

**A Claude skill that turns a business name and email into a researched, visibility-scanned pitch: a brief for my approval, then a print-ready one-pager and a call script.**

| Context | Role | Status | Stack |
|---|---|---|---|
| Sales prep for Cypress Digest and FPLM | Founder; designed and built the skill | In use | Claude skills, Local Falcon, web research |

## Problem

Good pitches need research on the business, its competitors, its local search visibility and which offer fits. Doing that by hand took long enough that most prospects got a generic pitch, and without a script I tended to ramble on calls.

## Use case

- Me, before a sales call or a walk-in visit
- Turning warm replies from the outreach agent ([09](../09-outreach-agent)) into booked deals

## How it works

- **Research:** the skill looks up the business, the contact, competitors and likely pain points.
- **Visibility scan:** it runs a Local Falcon scan to show where the business ranks locally.
- **Offer match:** it pulls current offers and pricing fresh from the partner site, never from old notes.
- **Approval step:** I review the brief before it builds anything else.
- **Deliverables:** a print-ready one-pager and a detailed call script with answers to common objections.

## Output

- A prospect brief covering fit, contact, competitors, pain points, offer and how to pitch
- A print-ready one-pager
- A call script with objection handling

## Metrics

| Metric | Result |
|---|---|
| Inputs needed | **2** (business name and email) |
| Prep time per prospect, before vs. after | *to capture* |
| Close rate on pitches built this way | *to capture* |

## Assets to add

- [ ] Sample brief and one-pager for a fictional business
