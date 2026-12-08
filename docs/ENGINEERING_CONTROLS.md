# Engineering Controls and Compliance Matrix

> Reusable project workbook. Tailor it to the actual product, team, technology, risk, and obligations. This file is a planning and evidence index—not a certification, legal opinion, or proof that controls work.

## 1. Purpose and operating model

Use this document to connect engineering expectations to implementation and observable evidence. Keep it lightweight for small projects and expand it when complexity, impact, contractual obligations, regulation, or safety risks justify it.

The canonical engineering rules are in [AI_GUIDE.md](../AI_GUIDE.md). This matrix records how the current project applies and verifies relevant controls. Use the [Quality Assurance and Evidence Standard](QUALITY_ASSURANCE.md) for scoring and evidence quality, and the [Policy Conflict Resolution Protocol](POLICY_CONFLICT_RESOLUTION.md) for conflicts and exceptions. Detailed procedures belong in their canonical documents, playbooks, CI configuration, test reports, runbooks, and decision records.

## 2. Documentation and control layers

| Layer | What belongs here | Typical location | Expected outcome |
|---|---|---|---|
| Principles | Durable engineering intent and decision values | AI_GUIDE.md; project charter | Shared direction |
| Standards | Mandatory, testable requirements | AI_GUIDE.md; project-specific standards | Clear acceptance conditions |
| Playbooks | Practical steps, examples, and task workflows | docs/playbooks/; runbooks | Repeatable execution |
| Automation and guardrails | CI checks, policy checks, repository protections, scripts | .github/workflows/; scripts/; platform settings | Repeatable enforcement |
| Evidence and decisions | Test reports, approvals, ADRs, risk records, release records | Issue tracker; docs/; CI artifacts | Verifiable outcomes |

Do not create all folders merely to match this table. Establish only the artifacts the project needs, and designate one canonical home for each record.

## 3. Risk-based control profile

Assign a project-level profile and, where needed, different profiles to components or changes. Consider impact on users, safety, rights, privacy, security, finances, legal obligations, critical operations, exposure, data sensitivity, and reversibility. Do not use a numeric score without defining its scales and thresholds.

| Profile | Typical context (illustrative, not automatic classification) | Expected approach |
|---|---|---|
| **Baseline** | Low-impact internal tools, prototypes, reversible changes, limited sensitive data | Essential documentation, reproducible setup, focused tests, review, secret/dependency hygiene, basic CI where available |
| **Elevated** | Customer-facing systems, meaningful personal/business data, external integrations, multiple contributors, material availability needs | Baseline plus documented threat/risk assessment, broader automated tests, security/dependency scanning, access controls, release/rollback plan, operational monitoring, control/evidence matrix |
| **Critical** | Safety-critical or rights-affecting use, regulated/highly sensitive data, high financial or operational impact, privileged infrastructure, hard-to-reverse outcomes | Elevated plus independent specialist/human review, formal approvals, stronger segregation and auditability, resilience/recovery validation, explicit residual-risk acceptance, enhanced release and incident controls |

These profiles are not legal categories and do not replace applicable laws, contracts, sector standards, or qualified advice. A project may need stricter controls than its profile suggests. Do not downgrade a profile to avoid required work.

For each material component or change, record:
- Selected profile and scope.
- Main risk drivers and assumptions.
- Mandatory controls and why they apply.
- Required reviewers and approval authority.
- Conditions that trigger reassessment or stop work.
- Residual risks and the authorized human owner.

## 4. Starter engineering control matrix

Replace examples and placeholders with project-specific records. Add rows for material obligations and remove a row only after recording why it is not applicable.

| ID | Control objective / requirement | Applicability and risk | Implementation / automation | Owner | Verification method and frequency | Evidence location / reference | Status / gap / due date |
|---|---|---|---|---|---|---|---|
| GOV-01 | Requirements have acceptance criteria and traceability | TBD | Requirements and issue workflow | TBD | Review requirement-to-test links at each milestone | TBD | Not assessed |
| ARC-01 | Architecture decisions and constraints are recorded | TBD | Architecture overview and ADRs | TBD | Architecture review on material change | TBD | Not assessed |
| ARC-02 | Important architecture qualities have observable fitness checks where practical | TBD | Automated tests, policy checks, or review criteria | TBD | Run checks in CI or at design/release review | TBD | Not assessed |
| SEC-01 | Threats, trust boundaries, and sensitive data flows are assessed | TBD | Threat model and secure design controls | TBD | Review at design and material change | TBD | Not assessed |
| SEC-02 | Secrets and privileged access are protected | TBD | Secret store, least privilege, secret scanning | TBD | Automated scans and access review | TBD | Not assessed |
| SUP-01 | Dependencies and build inputs are governed | TBD | Lockfiles, vulnerability checks, provenance/SBOM/signing where justified | TBD | CI checks and periodic review | TBD | Not assessed |
| TST-01 | Requirements and critical behavior are verified | TBD | Layered automated/manual test strategy | TBD | CI, acceptance, and release checks | TBD | Not assessed |
| QUA-01 | Quality attributes and accessibility needs are addressed | TBD | Quality plan, accessibility checks, performance budgets where applicable | TBD | Test/review at defined lifecycle points | TBD | Not assessed |
| OPS-01 | Service health and operational risks are observable | TBD | Logs, metrics, traces, health checks, alerts, runbooks | TBD | Operational readiness and alert tests | TBD | Not assessed |
| REL-01 | Releases are controlled and recoverable | TBD | CI/CD gates, release records, rollback/forward plan | TBD | Pre-release approval and post-release verification | TBD | Not assessed |
| DAT-01 | Data lifecycle and governance obligations are met | TBD | Classification, access, retention, deletion, backup controls | TBD | Data/control review and recovery tests | TBD | Not assessed |
| FIN-01 | Material cloud, license, and service costs are visible | TBD | Budgets, usage alerts, cost allocation where relevant | TBD | Periodic cost review | TBD | Not assessed |
| AI-01 | AI use cases have proportionate governance and oversight | TBD | AI inventory, risk assessment, evaluations, human review | TBD | Before adoption and material change | TBD | Not assessed |
| CHG-01 | Material changes and exceptions are authorized | TBD | Change records, approvals, branch/release protections | TBD | Review before affected action | TBD | Not assessed |

### Status definitions

- **Not assessed:** applicability and current state have not yet been evaluated.
- **Applicable / not implemented:** required control is identified but absent.
- **Implemented / not verified:** a mechanism exists but effectiveness has not been demonstrated.
- **Verified:** defined verification was completed for the stated scope and evidence is available.
- **Not applicable:** a reasoned scope/risk explanation is recorded and approved where required.
- **Exception approved:** an authorized human approved a bounded exception with rationale, compensating controls, owner, and review/expiry date.

A configured scanner, workflow, policy, or document is not automatically a verified control. Record the scope and limitations of each verification. Use the [Quality Assurance and Evidence Standard](QUALITY_ASSURANCE.md) to assess evidence freshness, repeatability, failure behavior, and domain scores; never let an average conceal a critical failed control.

## 5. Verification evidence record

For each important verification, capture enough information to inspect or reproduce the result:

| Field | Record |
|---|---|
| Control / requirement ID | TBD |
| Scope and exclusions | TBD |
| Source revision / artifact identity | TBD |
| Check, tool, and version | TBD |
| Environment and configuration | TBD |
| Date and responsible person/process | TBD |
| Command, workflow, or procedure | TBD |
| Outcome and findings | TBD |
| Evidence link / report location | TBD |
| Limitations, follow-up, and owner | TBD |

Do not store secrets or unnecessary personal/sensitive data in evidence. Restrict access and retention as appropriate.

## 6. Specialist domains to assess when relevant

Do not adopt every domain mechanically. During discovery and material change review, assess applicability and document the decision for:

- API and event governance: versioning, compatibility, authentication, rate limits, schemas, deprecation, and ownership.
- Software supply-chain security: dependency provenance, SBOM, artifact integrity/signing, build isolation, and trusted publishing.
- FinOps: cost ownership, budgets, forecasts, usage visibility, and optimization for material cloud/service spend.
- Accessibility governance: applicable standards, user needs, test coverage, ownership, and remediation.
- Architecture fitness functions: executable or reviewable checks for architectural constraints and quality attributes.
- Product discovery: user research, problem validation, assumptions, and outcome measures.
- Localization and internationalization: supported locales, formats, time zones, content workflows, and right-to-left behavior.

A domain marked not applicable should have a brief rationale. Reassess when the product, users, data, scale, operating model, or obligations change.

## 7. Review cadence and ownership

1. Name a human owner for the matrix and the material control domains.
2. Review applicability and gaps at project initiation, before material releases, after significant incidents, and when context or obligations change.
3. Assign owners and target dates to material gaps; escalate critical gaps before affected work proceeds.
4. Keep exceptions explicit, bounded, and time-limited where possible. Record the approving human, rationale, compensating controls, and reassessment date.
5. At project/phase closure, record remaining gaps, accepted risks, evidence handover, and ongoing control ownership.
6. Never claim full compliance or certification from this template alone. State the assessed scope, evidence, exclusions, and unresolved items.

## 8. Project-specific decisions

- **Selected control profile:** TBD
- **Matrix owner:** TBD
- **Canonical issue/risk tracker:** TBD
- **Evidence repository/location:** TBD
- **Review cadence:** TBD
- **Applicable external obligations and standards:** TBD
- **Known exclusions and rationale:** TBD
