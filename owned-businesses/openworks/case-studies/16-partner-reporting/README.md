# 16 | Monthly sponsor and small-business performance reporting

[Back to OpenWorks portfolio](../../README.md)

**Status and attribution:** Original Claude report builder plus GPT-assisted Beehiiv / Metricool analysis, copy and partner report design. Sent-report correspondence verified in Gmail; individual partner performance data omitted pending permission.

## Problem

Paying local advertisers need a clear record of what they received. Pulling placement data, link clicks, social performance and web metrics by hand is slow and can lead to misleading totals or inconsistent definitions.

## How the build works

Create an evidence-led report from authorized source exports. Identify each actual placement before aggregating; separate newsletter delivered emails, link-specific clicks, unique verified clicks, social views and website sessions. Present a concise business narrative with limitations instead of promising a result.

The sequence below describes the operating workflow or proposed reference pattern; it is not a claim that every step is fully automated.

1. Use the partner agreement or placement ledger to establish reporting scope and date range.
2. Retrieve the relevant Beehiiv issue and link metrics; verify destination URLs and identify repeated placements.
3. Retrieve channel/format-specific social metrics from Metricool or platform exports, preserving dates and definitions.
4. Reconcile metric names and units; do not sum people across channels. Flag unavailable web, attribution or ad data.
5. Assemble a branded report with separate metrics, sources, highlights, next action and caveats.
6. Human review and approved send; save a dated sanitized output and evidence summary.

### Workflow diagram (documented pattern, not exported production configuration)

```mermaid
flowchart LR
    A[Placement ledger] --> D[Match dates and placements]
    B[Beehiiv metrics] --> D
    C[Metricool exports] --> D
    D --> E[Separate metric definitions]
    E --> F[Draft report]
    F --> G[Owner review]
    G --> H[Approved partner delivery]
```

## Output and handoff

One partner-facing performance summary, internal reconciled metric table and action recommendations. [Synthetic reporting demo](../../demos/README.md) illustrates calculations without client data.

## Evidence and results

Original [08 Partner performance reports](../../../08-partner-reports/README.md) describes monthly reports. Dec. 3, 2026 sent-mail records show November reports sent to local roofing and food businesses. Current business-wide audience/issue metrics were checked separately, not attributed to individual advertisers. [E01, E05, E11](../../evidence/README.md).

## Small-business teaching exercise

Teach a local home-services owner to combine a month of newsletter ad results and their own website metrics in a sheet. Show that a delivery is not a unique person, a click is not a sale, and a missing metric is not zero.

### Example ChatGPT instruction (reusable teaching material)

> Build a monthly summary from the attached aggregate exports. Group by source and exact metric definition; keep deliveries, unique clicks, views and sessions separate. State missing values, limitations and one evidence-based next step. Do not send.

## Safeguards and human approval

Only share owner-approved data with that business. No account IDs, invoices, subscriber rows, individual partner metrics or screenshots with identifiers in public materials. Do not guarantee clicks, leads or revenue.

## Measurement and independence check

Measure hours to prepare a cycle, source coverage, calculation discrepancies, correction rate and the owner’s ability to independently reconcile one report. Renewal impact requires a defined comparison and separate evidence.

## Assets to capture before making stronger claims

- Sanitized screenshot or synthetic output showing the workflow; label the source and date.
- A timed baseline and a comparable assisted run, including review/correction time.
- Owner acceptance: one successful independent run on a fresh input; note errors and how to recover.
- Permission for any third-party name, logo, testimonial, screenshots or nonpublic performance figures before publication.
