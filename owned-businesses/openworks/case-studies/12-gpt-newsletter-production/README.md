# 12 | GPT-assisted newsletter production and edition design

[Back to OpenWorks portfolio](../../README.md)

**Status and attribution:** In use in a hybrid Claude/ChatGPT editorial workflow; Beehiiv published issues and aggregate metrics directly retrieved. Do not attribute the full workflow or audience growth solely to GPT.

## Problem

Publishing local news twice weekly means juggling new stories, direct links, dates, sponsor placements, editorial independence, mobile readability and different Tuesday/Friday reader intent. The original Claude builder established the draft-to-review workflow; GPT-assisted editorial production expanded edition-specific research, copy and design review.

## How the build works

Tuesday is oriented toward local updates, weather and useful information; Friday emphasizes weekend plans. A consistent template lets the team change issue content without rebuilding the layout. GPT helps assemble researched story briefs, compare previous issues and refine copy. Beehiiv remains the publishing system, and the team reviews and decides when to send.

The sequence below describes the operating workflow or proposed reference pattern; it is not a claim that every step is fully automated.

1. Freeze the issue date, edition type, required partner placements and editorial sections.
2. Collect local source links and verify event date, cost, availability and organizer; compare against recent issue history to avoid repeats unless materially updated.
3. Draft a short neighborly opener and actionable stories; label commercial placements and use approved assets.
4. Populate a Beehiiv draft; inspect mobile/desktop rendering, links, sponsor rotation and preview text.
5. Human approval for sending; after publication capture aggregate issue stats and log errors or missed placements.

### Workflow diagram (documented pattern, not exported production configuration)

```mermaid
flowchart LR
    A[Issue brief] --> B[Research and approved placements]
    B --> C[Draft]
    C --> D[Source and layout review]
    D --> E[Beehiiv draft]
    E --> F[Owner approval and send]
    F --> G[Issue-level metrics]
```

## Output and handoff

A reviewed newsletter draft, live publication after manual approval, source/placement checklist and reporting record.

## Evidence and results

Four published issues Dec. 1, 4, 8 and 11, 2026 were retrieved from Beehiiv. Across those issues, 26,866 cumulative email deliveries, 14,084 cumulative unique-open counts (sum per issue), and 1,304 total email clicks. Publication snapshot: 6,980 active subscribers; last three months 54.04% opens, 6.75% click rate, +1,203 net subscribers. Per-issue stats and measurement caveats in [E03–E05](../../evidence/README.md). Earlier builder: [07](../../../07-newsletter-builder/README.md).

## Small-business teaching exercise

Teach a small shop to build a weekly email using three approved updates and one call to action. Use a prior issue as a style example; check offer dates, links and unsubscribe handling. Owner creates the following week’s draft without assistance.

### Example ChatGPT instruction (reusable teaching material)

> Create a draft for [edition/date] using only the attached sources and approved placements. Return an opener, scannable sections, direct URLs, a list of any unverified details and a send-readiness checklist. Do not send.

## Safeguards and human approval

Never send on an AI suggestion alone. Avoid invented stories, unverified claims or sponsor influence over independent coverage; use only opt-in mailing lists and platform unsubscribe controls.

## Measurement and independence check

Record before/after time for four comparable issues, corrections after review, missing links and missed placements. Publication-level audience results demonstrate the distribution channel, not causal AI lift.

## Assets to capture before making stronger claims

- Sanitized screenshot or synthetic output showing the workflow; label the source and date.
- A timed baseline and a comparable assisted run, including review/correction time.
- Owner acceptance: one successful independent run on a fresh input; note errors and how to recover.
- Permission for any third-party name, logo, testimonial, screenshots or nonpublic performance figures before publication.
