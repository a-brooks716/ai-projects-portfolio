# 02 · Automated Onboarding Scheduler

**An agent that books a two-week, 88-session new-hire curriculum with a single approval, a job that used to mean rebuilding the calendar by hand, hour by hour, for every hire.**

| Context | Role | Status | Stack |
|---|---|---|---|
| Sales onboarding at a B2B SaaS company | Built and shipped; coordinated Sales, Ops and technology stakeholders | Live-tested, in production | Claude, calendar integration |

## Problem

Every new hire's onboarding was built by hand, one session at a time: 88 sessions over two weeks, each with its own owner, time slot and calendar conflicts. Building each schedule took hours, mistakes were common, and the work started over for every hire.

## Use case

- Sales Ops or the hiring manager onboarding a new rep
- Three curriculum variants depending on the role being onboarded

## How it works

- **Curriculum as data:** all 88 sessions are encoded with owners, durations, order and dependencies.
- **One-approval booking:** the agent proposes the full schedule, a person approves it once, and the agent books every session.
- **Conflict checks:** it checks each presenter's calendar for existing meetings before booking.
- **Daylight-savings drift detection:** it catches sessions that would land at the wrong local time when a schedule crosses a DST change.
- **Rollback:** a full undo if anything needs to be rebooked.

## Output

- A conflict-checked two-week onboarding calendar, booked end to end
- A schedule summary for the new hire and their manager

## Metrics

| Metric | Result |
|---|---|
| Sessions scheduled per hire | **88** over **2 weeks** |
| Curriculum variants supported | **3** |
| Human steps to book a hire | **1 approval** (previously a manual build, hour by hour) |
| Status | **In production** |
| Hours saved per hire | *to capture* |

## Assets to add

- [ ] Flow diagram: curriculum → proposal → approval → booking → rollback
- [ ] Screenshot of a booked week, with names blurred
