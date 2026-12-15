# 14 | Local partner event registration and guest handoff

[Back to OpenWorks portfolio](../../README.md)

**Status and attribution:** Working partner signup workflow using Notion forms/databases, newsletter and social promotion, and Gmail coordination; GPT assisted content and setup according to owner workflow history. Aggregate database counts retrieved directly; no attendance or downstream membership conversion evidence.

## Problem

A local fitness and lifestyle partner wanted non-members to know about community events and needed a reliable way to collect requests and coordinate confirmations. A social post alone does not produce an organized attendee list, and manual replies can create missed registrations.

## How the build works

Turn an event brief into a clear landing page, collect minimal registration information in an owner-approved form, communicate the distinction between request and confirmation, consolidate submissions, and hand the list to the event host for actual ticket confirmation. Reuse the flow for subsequent events with new terms and dates.

The sequence below describes the operating workflow or proposed reference pattern; it is not a claim that every step is fully automated.

1. Confirm host, date, cost, non-member eligibility, capacity and restrictions before any copy is drafted.
2. Build event-specific landing page and form; collect only contact information and party size needed by the host. For an adults-only event include a suitable eligibility confirmation.
3. Prepare channel-specific CTA and link; where supported, configure a comment-keyword flow after approval. Do not collect attendee email in public comments.
4. Read new form submissions; deduplicate, validate party size and record a request status. Draft confirmations or host updates without promising entry.
5. Share the restricted list with the authorized partner representative; partner confirms admission. Close registration when full or expired; remove stale promotional links.
6. After the event, request aggregate check-in counts and compare with submissions if the host can share them.

### Workflow diagram (documented pattern, not exported production configuration)

```mermaid
flowchart TD
    A[Approved event brief] --> B[Landing page and promotion]
    B --> C[Opt-in request form]
    C --> D[Restricted RSVP records]
    D --> E[Validate and review]
    E --> F[Authorized host handoff]
    F --> G[Host confirms admission]
    D --> H[Aggregate requests only]
    G --> I[Optional separate check-in counts]
```

## Output and handoff

Branded registration experience, restricted RSVP database, host handoff, approved public promotion and aggregate report. [Synthetic RSVP demo](../../demos/README.md) models validation without contacting anyone.

## Evidence and results

Notion database snapshot on Dec. 14: Dec. 4 Movie on the Deck: 19 form submissions, 19 distinct normalized email values, 62 requested guest spots; Dec. 11 Family Paint + Sip: 2 submissions, 6 spots; Dec. 19 Winter Wonderland: 2 submissions, 5 spots as of Dec. 14 (event not yet held). Gmail records corroborate ongoing coordination and host confirmations; the actual number who attended is unknown. [E07–E09](../../evidence/README.md). Named campaign and aggregate partner-related figures are subject to permission before public posting; no contact records are included.

## Small-business teaching exercise

Teach an independently owned bakery to create an opt-in tasting signup and owner-controlled confirmation flow. Test duplicate submissions, capacity reached, and incorrect party size. Owner runs a second signup campaign and explains the difference between request and confirmed reservation.

### Example ChatGPT instruction (reusable teaching material)

> Using this approved event brief, draft a landing page and form field list. State eligibility, cost and that the host confirms requests. Flag any missing capacity rules. Provide a restricted handoff checklist; do not send, register or reveal attendee data.

## Safeguards and human approval

Do not publish attendee PII, use shared public database links, automatically approve reservations or use RSVP contacts for unrelated marketing without consent. Only authorized host receives necessary records. Do not imply the host is an eligible OpenWorks recipient or a program participant.

## Measurement and independence check

Track submission records, distinct normalized contact count, requested spots, confirmed spots and actual check-ins separately. Capture owner minutes spent on follow-up, failure count, cancellation handling and independent repeatability.

## Assets to capture before making stronger claims

- Sanitized screenshot or synthetic output showing the workflow; label the source and date.
- A timed baseline and a comparable assisted run, including review/correction time.
- Owner acceptance: one successful independent run on a fresh input; note errors and how to recover.
- Permission for any third-party name, logo, testimonial, screenshots or nonpublic performance figures before publication.
