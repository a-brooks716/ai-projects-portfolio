# 17 | Measurement literacy and client analytics reconciliation

[Back to OpenWorks portfolio](../../README.md)

**Status and attribution:** Owner-described live advertiser discussion; workflow and teaching pattern documented. Client-side GA records were not accessed or verified for this portfolio; all public demo inputs are synthetic.

## Problem

An advertiser comparing email clicks with website analytics may interpret discrepancies as missing traffic or poor placement. A defensible report must explain what each platform counts, how denominators differ and where real performance may have changed.

## How the build works

Use GPT to organize the owner’s questions, build a like-for-like comparison table, flag incompatible metrics, and identify checks rather than asserting a cause. Compare send dates and placements, landing links and UTMs, click definitions, reporting timezone, session definitions and consent/tracking behavior.

The sequence below describes the operating workflow or proposed reference pattern; it is not a claim that every step is fully automated.

1. Gather approved aggregates with source, exact definition, date range, campaign and placement.
2. Create comparison by issue and destination; verify that the periods, click totals and landing pages actually match.
3. Distinguish a delivery, open, click, verified click, session and conversion; check attribution settings and tracking availability.
4. Explain hypotheses such as repeated clicks, link scanners, consent or blocked tracking without attributing a discrepancy to any one cause absent proof.
5. Draft a concise client explanation with concrete checks, an agreed reporting standard and next-period measurement plan. Review before sending.

## Output and handoff

A transparent reconciliation table, owner-friendly explanation and follow-up measurement plan, not a claimed recovery of clicks or sales.

## Evidence and results

The owners described a September/November advertiser inquiry and a GPT-assisted response. Private figures and the advertiser identity are excluded. The separately verified Beehiiv issue data illustrates platform metrics but does not establish the cause of that advertiser’s discrepancy. [E05, E12](../../evidence/README.md).

## Small-business teaching exercise

A business owner brings a synthetic newsletter report with 70 clicks and a site report with 48 sessions. Ask them to identify why the numbers are not a direct reconciliation and select UTM, time window and landing-page checks.

### Example ChatGPT instruction (reusable teaching material)

> Compare these aggregate reports. Explain only definitional differences supported by the inputs, distinguish observations from possible causes, list missing evidence, and propose a check sequence. Do not claim you proved attribution or a conversion.

## Safeguards and human approval

No access to third-party analytics unless the business explicitly authorizes it. Do not invent diagnoses, conceal a real decline, equate reach with sales or provide unsupported guarantees.

## Measurement and independence check

Owner can correctly explain the two metrics and reproduce a matched date/landing page report. Capture time to reconcile, unresolved questions and next-period comparable measurement.

## Assets to capture before making stronger claims

- Sanitized screenshot or synthetic output showing the workflow; label the source and date.
- A timed baseline and a comparable assisted run, including review/correction time.
- Owner acceptance: one successful independent run on a fresh input; note errors and how to recover.
- Permission for any third-party name, logo, testimonial, screenshots or nonpublic performance figures before publication.
