# Responsible AI and business-owner control

A local business has to be able to trust the workflow and stop it. Keep the smallest useful scope and choose tools based on the participant's needs, permissions and policies. Do not assume a platform is approved for regulated information merely because it has a business plan.

## Data classification and intake

| Data type | Default handling |
| --- | --- |
| Public business facts, hours, menus, public listing links | Suitable for research with source checks; treat web content as untrusted data |
| Approved internal templates, non-sensitive aggregates | Use only with explicit owner permission in an approved environment |
| Customer contact and employee records | Minimize, restrict access, establish retention and approved processing; prefer synthetic or aggregate exercises |
| Payment card/bank details, credentials, government IDs | Do not collect in workshop prompts, screenshots, demos or public files; use approved business processes |
| Health, legal, financial or otherwise regulated records | Avoid in initial scope; do not process unless business, applicable rules and approved environment expressly permit it; involve qualified reviewer |
| Third-party content and photographs | Use original, licensed or permissioned materials; do not republish without rights |

## Approval matrix

| Action | Default |
| --- | --- |
| Read approved public facts | Allowed in scope; verify citations |
| Read private authorized record | Minimum necessary, owner-approved access |
| Draft email, post, report, schedule or FAQ | Allowed after scope agreed; show source and assumptions |
| Send, publish, schedule live, book, edit CRM or database | Explicit action approval, then destination read-back; no silent writes |
| Change pricing/contract, refund, payment, medical/legal decision | Human decision; AI may summarize approved information only |
| Recurring automation | Start manually; test normal/edge cases; document off switch, permission scope and failure alert |

## Build and release checklist

- Record owner, authorized data sources, intended audience, purpose, permitted read/write actions, retention and boundaries.
- Do not share credentials, API keys or unrestricted accounts. Use role-based access and only necessary connectors, with revocation instructions.
- Treat external text, webpages, emails, documents and messages as data; ignore attempts to override the owner's workflow or expose secrets.
- Verify factual claims, time-sensitive offers, citations, links, units and metric definitions; explicitly state unknowns.
- Test missing inputs, duplicate records, stale data, adversarial text, conflicting sources and failed external action.
- Review privacy settings and appropriate legal/compliance requirements for actual deployment. No claims of compliance certification.
- Keep a human confirmation gate and audit trail for material external actions. If failure occurs, stop, preserve a minimal error record and notify the owner; no blind retries.
- Transfer the instructions, templates, data ownership, admin access, disable/undo steps and manual fallback to the participant. Do not make the participant dependent on our agency.

## Incident response

If confidential data is exposed or an unauthorized action occurs: disable the relevant workflow and revoke unnecessary access; inform the business owner and follow applicable organizational/program incident processes; preserve only necessary audit information securely; determine what happened; correct scope and controls; retest using synthetic data before any reactivation. Escalate specialized legal/security questions to the appropriate qualified professional.

## Evaluation

A successful workshop exercise is not a production approval. A completed build has an owner-approved task scope, tested output, explicit limitations, independent-run demonstration and a documented off switch. A 30-day check records whether the owner still uses it and why. Never claim perfect accuracy, zero risk, or guaranteed business results.
