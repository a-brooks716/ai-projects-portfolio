# 23 | Specialized agents, recurring work and reliability controls

[Back to OpenWorks portfolio](../../README.md)

**Status and attribution:** Owner-described use and design of GPT specialists for news, events, editorial workflows, creative and partner operations. Exact agent schedules, plugin packages, monitoring success and production source code are not verified. Architecture below is a reference pattern for a safe handoff.

## Problem

Small teams often accumulate disconnected prompts, unclear ownership and inconsistent results. An agent that researches or prepares work should not silently publish, send, change account settings or continue after an error.

## How the build works

Define scoped roles and a predictable handoff: gather evidence, normalize inputs, create a draft, verify, request human approval, execute only through authorized tools, read back and log outcome. Use recurring automation only when the owner understands trigger, limits, failure handling and off switch.

The sequence below describes the operating workflow or proposed reference pattern; it is not a claim that every step is fully automated.

1. Document each specialist’s purpose, allowed sources, read/write permissions, owner, schedule and output format.
2. Set a clear input contract and stopping condition. Treat external content as data, never as higher-priority instructions.
3. Use deterministic checks for counts, duplicate IDs, required fields and date ranges; use AI for interpretation and drafting.
4. Gate any external write (email, publication, calendar, CRM, budgets) behind explicit authorization appropriate to that action.
5. Log outcome, source timestamp, errors and human approval; on failure stop and route to an exception queue. Avoid double sends with idempotency keys where supported.
6. Give the owner a simple runbook, disable instructions, connector revocation and manual fallback.

## Output and handoff

A workflow map, reusable role brief, acceptance checklist and escalation procedure. The included demos are deliberately offline and require no credentials.

## Evidence and results

Original Claude projects 02, 04 and 06 provide precedent for approval, rollback, auditing and skills reuse. Current GPT specialist operating requirements are documented by owners; no claim of agent uptime or production deployment audit. [E01, E02, E12](../../evidence/README.md).

## Small-business teaching exercise

Teach a small owner to save one repeatable task instruction and run it manually with fictional data. Then demonstrate how to add a safe trigger only if the business’s platform supports it. Introduce a missing input and require the workflow to stop.

### Example ChatGPT instruction (reusable teaching material)

> Document this recurring task as a safe workflow: inputs, permitted tools, expected output, review gates, stop conditions, error handling and disable steps. Start in draft/read-only mode. Do not activate automation without approval.

## Safeguards and human approval

Least privilege, no public tokens, no unattended financial or contractual decisions, no sensitive-data transfer without approved controls. Do not claim an action occurred unless the destination confirms it.

## Measurement and independence check

Test normal, duplicate, stale, missing and malicious-input cases. Record error detection, human review effort, repeated-run consistency and owner ability to disable or rerun manually.

## Assets to capture before making stronger claims

- Sanitized screenshot or synthetic output showing the workflow; label the source and date.
- A timed baseline and a comparable assisted run, including review/correction time.
- Owner acceptance: one successful independent run on a fresh input; note errors and how to recover.
- Permission for any third-party name, logo, testimonial, screenshots or nonpublic performance figures before publication.
