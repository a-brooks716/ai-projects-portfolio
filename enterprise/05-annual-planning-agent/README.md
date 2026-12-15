# 05 · Annual Marketing Planning Agent

**A Claude agent that gives every product team's annual marketing plan the same structure, taking it from scoping and executive sign-off through to adoption.**

| Context | Role | Status | Stack |
|---|---|---|---|
| Annual planning for a marketing function | Scoped, won executive sign-off, built, rolled out | V1 live; V1–V3 roadmap defined | Claude, Claude Code, MCP connectors, HubSpot data |

## Problem

Each product marketer built their annual plan from scratch, in a different format, from data pulled by hand. That cost days per person, and leadership couldn't compare one plan with another.

## Use case

- PMMs building annual plans for their product areas
- Marketing leadership reviewing and comparing plans across products

## How it works

- **Scoping first:** requirements were gathered with stakeholders, and V1 was signed off at the executive level.
- **Blocker caught early:** requirements work surfaced a HubSpot data-filtering problem that would have broken the build, and it was resolved before development started.
- **Standard plan structure:** the agent guides each PMM through the same sections, using product context and campaign data.
- **Phased roadmap:** V1 standardizes the plans, and V2 and V3 extend the agent's scope.

## Output

- A consistently structured annual plan for each product area
- Plans leadership can compare side by side

## Metrics

| Metric | Result |
|---|---|
| Time saved | **15 hours per PMM who used it** |
| Week-one adoption | **4 product marketers** |
| Product areas planned | **5** |
| Executive sign-off | **Yes** (V1 scope) |
| Build-breaking data issue caught before build | **1** (HubSpot filtering) |

## Assets to add

- [ ] Sanitized plan template the agent fills in
- [ ] Roadmap slide: V1 → V2 → V3
