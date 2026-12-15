# 03 · Partner Implementation Tracker

**A backward-dated scheduling engine for partner implementations across seven products. Five anchor dates drive every downstream deadline, and automatic jeopardy flags roll up to program status.**

| Context | Role | Status | Stack |
|---|---|---|---|
| Enterprise partner programs, seven-product portfolio | Designed and shipped | Shipped | Claude-assisted build, spreadsheet/app logic |

## Problem

Partner implementations were tracked ad hoc. When a date moved, nothing recalculated the deadlines that depended on it, and date changes and stakeholder context had no structured place to live. Teams learned a program was late after it was already late.

## Use case

- Product marketing and program teams running enterprise partner launches
- Leadership wanting status across every program at a glance

## How it works

- **Five anchor dates per implementation:** every downstream milestone is calculated backward from them.
- **Automatic recalculation:** change an anchor and every dependent deadline moves with it.
- **Jeopardy flags:** each milestone is scored, and the results roll up to **On Track / In Jeopardy / Behind Schedule** at the program level.
- **Change log:** date changes and stakeholder notes are kept with the program instead of in scattered email threads.

## Output

- A live status view per program and across the portfolio
- Early warning on milestones at risk

## Metrics

| Metric | Result |
|---|---|
| Products covered | **7** |
| Anchor dates driving every deadline | **5** |
| Status tiers rolled up automatically | **3** |
| Replaced | Ad hoc tracking with no structured home for date changes |
| Late milestones caught early | *to capture* |

## Assets to add

- [ ] Screenshot of the status rollup with sample data
- [ ] Diagram of how the five anchors cascade to milestones
