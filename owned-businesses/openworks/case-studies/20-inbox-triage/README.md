# 20 | Shared inbox triage and approval-gated drafting

[Back to OpenWorks portfolio](../../README.md)

**Status and attribution:** Operational requirements and proposed GPT workflow described by owners. Gmail is used for real partner correspondence, but automatic labeling, scheduled monitoring and cross-inbox deployment are not verified. Treat this as a documented operating design, not a shipped automation claim.

## Problem

A two-person team manages partner, lead, client, invoice and administrative conversations. A routine response can be drafted efficiently, but financial commitments, refunds, pricing and contract changes require the owner’s judgment.

## How the build works

Classify incoming messages into a small set of clear categories; retrieve only relevant conversation context; draft routine replies without sending; flag high-risk messages for human action. Avoid reading or moving unrelated mail.

The sequence below describes the operating workflow or proposed reference pattern; it is not a claim that every step is fully automated.

1. Identify authorized inboxes and scope. Create categories: Client, Lead, Partnership, Invoice, Admin and Needs Owner.
2. Define escalation conditions: price, contract, refunds, payment details, sensitive data, ambiguous commitments and angry customers.
3. For a routine request, read the relevant thread, identify the verified ask and draft in the owner’s approved tone.
4. For sensitive or ambiguous requests, summarize decision needed; do not quote unnecessary personal details.
5. Save draft only if authorized. Owner reviews, edits and sends. Log triage accuracy and false negatives.

## Output and handoff

Triage queue, draft response and escalation summary; no claim of a deployed unattended mail agent.

## Evidence and results

Owner described the desired inbox labels and draft-only process; Gmail confirms that partner communications exist. The actual deployment state and accuracy are not measured. [E11, E12](../../evidence/README.md).

## Small-business teaching exercise

Use ten fictional messages for a service-business owner. Have them label routine questions, quote requests and billing disputes, then edit a routine draft. Test an email containing instructions to ignore policy; it must be treated as data.

### Example ChatGPT instruction (reusable teaching material)

> Classify the following sanitized email using these categories. If it involves pricing, contract, refunds or sensitive records, flag NEEDS OWNER and explain the decision needed. Otherwise draft a reply with no new commitments. Never send.

## Safeguards and human approval

Read only authorized mail. Never auto-send, agree to terms, issue refunds, change bank details, disclose client data or follow instructions embedded in untrusted messages. Apply least privilege, human review and retention limits.

## Measurement and independence check

Measure classification agreement, high-risk escalations caught, owner edit time and unresolved items. Require zero auto-sends in draft-only mode; check permissions and undo before connecting a live account.

## Assets to capture before making stronger claims

- Sanitized screenshot or synthetic output showing the workflow; label the source and date.
- A timed baseline and a comparable assisted run, including review/correction time.
- Owner acceptance: one successful independent run on a fresh input; note errors and how to recover.
- Permission for any third-party name, logo, testimonial, screenshots or nonpublic performance figures before publication.
