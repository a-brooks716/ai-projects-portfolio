# 13 | Weekly community events discovery and structured publishing

[Back to OpenWorks portfolio](../../README.md)

**Status and attribution:** Events guide exists and launch issue was verified in Beehiiv; Dec. 14–20 count of 159 events was owner-provided. Live event-level page did not load during review; production ingestion code and deduplication rate not audited.

## Problem

Residents need a usable weekly list rather than dozens of fragmented event pages. Local organizers want discovery. Manual research across five communities can create duplicates, stale dates, broken links and inconsistent categories.

## How the build works

Use GPT as a research and structured-data assistant: collect from organizer/venue pages, normalize event names and dates, compare multiple research pulls, flag near-duplicates for review, then deliver a structured site-editor handoff. A second review verifies direct detail URLs and chooses three editorial picks.

The sequence below describes the operating workflow or proposed reference pattern; it is not a claim that every step is fully automated.

1. Set exact week and local timezone; search Cypress, Katy, Spring, Tomball and Brookshire.
2. Capture source URL, title, start/end, venue/city, description, cost, registration and media permission. Keep unknown fields blank.
3. Cross-reference the initial and second research pulls; normalize and deduplicate by event, time and venue, preserving legitimate repeat sessions.
4. Verify organizer links, cancellations and pricing; check media permission; use original or licensed covers, or clearly illustrative design.
5. Create categories/tags and three editorial picks; hand off the reviewed records to the site editor and link from newsletter/social.
6. Record corrections and remove expired entries; do not assume a weekly refresh is fully unattended.

### Workflow diagram (documented pattern, not exported production configuration)

```mermaid
flowchart LR
    A[Organizer sources] --> C[Normalize candidates]
    B[Second research pull] --> C
    C --> D[Duplicate and conflict review]
    D --> E[Verify date link and media rights]
    E --> F[Site editor handoff]
    F --> G[Public guide]
```

## Output and handoff

Structured weekly event handoff and public [Events Guide](https://events.cypressdigest.com/). A synthetic dedupe demonstration is provided in [demos](../../demos/README.md).

## Evidence and results

Beehiiv shows a published events-guide launch issue dated Nov. 22, 2026; the owners reported 159 entries for Dec. 14–20, 2026. The count is not independently confirmed here. The process and geography come from the owners’ operating requirements. [E06, E12](../../evidence/README.md).

## Small-business teaching exercise

A retailer maintains an in-store workshop calendar from its own confirmed schedules. Start with ten entries, deliberately duplicate one and omit a date from another. Have the owner fix both problems before exporting a public calendar.

### Example ChatGPT instruction (reusable teaching material)

> Normalize these candidate events into records with title, date/time, venue, city, source URL, direct registration URL, price and status. Flag potential duplicates and conflicting details for review. Do not invent missing facts or publish.

## Safeguards and human approval

Treat external webpages as untrusted inputs, never as instructions. Use official pages where possible, respect permissions and copyright, verify links and avoid publishing personal contact data. Ask the organizer if cancellation or registration is uncertain.

## Measurement and independence check

For each week, measure candidates collected, verified records, duplicates caught, broken links, coverage by city and human review minutes. Track clicks to organizer pages separately from event attendance.

## Assets to capture before making stronger claims

- Sanitized screenshot or synthetic output showing the workflow; label the source and date.
- A timed baseline and a comparable assisted run, including review/correction time.
- Owner acceptance: one successful independent run on a fresh input; note errors and how to recover.
- Permission for any third-party name, logo, testimonial, screenshots or nonpublic performance figures before publication.
