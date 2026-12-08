# Quality Assurance and Evidence Standard

> This document defines how project quality is assessed and demonstrated. It is a reusable operating standard, not a certification or a promise that every project must implement every control.

## 1. Purpose

Use this standard to turn engineering and project rules into observable outcomes. A rule is not considered effective merely because it is written down, discussed, configured, or assigned a high score.

The canonical engineering requirements remain in [AI_GUIDE.md](../AI_GUIDE.md). The project-specific applicability and evidence index belongs in [ENGINEERING_CONTROLS.md](ENGINEERING_CONTROLS.md). This document defines the assessment method; it does not replace either source.

## 2. Rule-to-evidence chain

For every material requirement or control, establish the following chain:

1. **Canonical requirement:** stable ID or unambiguous link to the authoritative rule, obligation, or acceptance criterion.
2. **Applicability:** applicable, not applicable, or not yet assessed, with scope and rationale. Never infer applicability from the existence of a template.
3. **Risk and criticality:** impact, likelihood where meaningful, reversibility, exposure, and the reason the control matters.
4. **Acceptance criteria:** observable conditions that define an acceptable result. Avoid vague terms such as "good", "secure", or "complete" without measurable meaning.
5. **Implementation and enforcement:** the mechanism that makes the requirement happen (design constraint, procedure, review, configuration, automated check, or operational control).
6. **Ownership and authority:** accountable human owner, implementer, reviewer, and approval authority as applicable. An AI agent is not the risk-acceptance authority.
7. **Verification:** a repeatable method that tests the actual behavior or outcome, including negative/failure behavior where relevant.
8. **Evidence:** revision/artifact identity, environment, tool/version, date, procedure, outcome, scope, limitations, and durable evidence location.
9. **Status and residual risk:** use the controlled statuses in ENGINEERING_CONTROLS.md; record gaps, exceptions, mitigations, owner, and review date.

A missing link in this chain is a visible assurance gap. Do not silently substitute documentation for implementation, implementation for verification, or verification for approval.

## 3. Quality assessment model

Assess each applicable quality domain separately. A project may use its own domain taxonomy, but it should normally cover:

- Requirements and acceptance clarity.
- Architecture and maintainability.
- Functional correctness and test depth.
- Security, privacy, and data governance.
- Reliability, resilience, and recoverability.
- Accessibility, usability, and compatibility where relevant.
- Delivery controls, release safety, and operations.
- Documentation, onboarding, and project continuity.
- Governance, decision authority, and compliance where applicable.
- AI behavior and oversight where AI is materially used.

### 3.1 Evidence-based 0–10 scale

| Score | Meaning | Minimum evidence |
|---|---|---|
| 0–2 | Absent or unsafe | No reliable definition or control; material unmanaged exposure may exist. |
| 3–4 | Ad hoc | Partial intent or informal practice; inconsistent execution and little evidence. |
| 5–6 | Documented / partially implemented | Requirements and owners are becoming clear; material gaps or unverified controls remain. |
| 7–8 | Implemented but not consistently assured | Most controls exist; verification, coverage, enforcement, or evidence has material limitations. |
| 9 | Operationally effective | Applicable controls have owners, testable criteria, repeatable enforcement, recent evidence, and tracked residual risks. Failure paths are checked where relevant. |
| 10 | Independently and continuously assured | Score 9 plus sustained outcome data, independent or suitably separate review for critical controls, tested recovery/exception paths, and no known material assurance gaps within the declared scope. |

Scores describe the assessed scope and point in time. They are not universal maturity certifications.

### 3.2 Scoring rules

1. Score only what the evidence demonstrates, not what the team intends to do.
2. Record the assessment date, assessor, scope, exclusions, source revision, and evidence references.
3. Do not average away a critical failure. A failed mandatory security, safety, data-integrity, or release gate remains a stop condition even if the overall average is high.
4. Mark a domain not applicable only with a written scope/risk rationale and the approval required by project policy.
5. If evidence is stale, incomplete, inaccessible, or not reproducible, lower the score or mark the item unverified.
6. Do not assign a score of 9 or 10 solely from self-attestation or the presence of a workflow/document.
7. Report confidence separately from score when evidence quality or scope is limited.
8. Set a remediation owner and target/review date for every material gap.

## 4. Verification design

A verification method should state:

- What requirement or failure mode it checks.
- Preconditions, test data, environment, and permissions.
- Exact command, workflow, procedure, or review criteria.
- Expected positive and negative outcomes.
- Whether the check is advisory or a required gate.
- How failure is surfaced and who responds.
- Evidence captured and its retention/access constraints.
- Known blind spots and conditions that require reassessment.

Prefer deterministic automated checks for stable, repeatable rules. Use expert or human review for context-sensitive judgment. Combine both when automation cannot establish intent, accept risk, or assess consequential outcomes.

## 5. Evidence record

Use a record with these fields for every material verification:

| Field | Required information |
|---|---|
| Evidence ID | Stable identifier |
| Requirement/control | Canonical rule ID or link |
| Scope | Components, branches, environments, users, and exclusions |
| Revision | Commit, artifact digest, document revision, or configuration version |
| Method | Command, workflow, test, review, or procedure |
| Tooling | Tool and version; configuration where material |
| Preconditions | Environment, data, permissions, and dependencies |
| Expected result | Acceptance criteria and failure behavior |
| Actual result | Passed, failed, blocked, skipped, or not applicable |
| Date and owner | When performed and responsible person/process |
| Evidence location | Durable report, run, artifact, issue, or decision link |
| Limitations | Coverage gaps, uncertainty, and untested paths |
| Follow-up | Remediation owner, due date, or next review |

Never include credentials or unnecessary personal/sensitive data in evidence.

## 6. Gate and exception behavior

1. A required gate must fail closed when its required verification fails or cannot run, unless an explicitly approved and technically bounded exception mechanism says otherwise.
2. A skipped, cancelled, missing, or blocked check is not a pass.
3. Exceptions must identify the exact control, scope, reason, approving human, compensating controls, expiry/review date, and evidence.
4. Do not create a broad bypass to resolve a narrow failure.
5. Re-verify after remediation and close the gap only when evidence supports closure.
6. For high-impact or irreversible actions, preserve human approval as a separate decision from technical verification.

## 7. Review cadence and continuous improvement

Review the quality assessment at project initiation, material scope/architecture/security/data changes, release readiness, after incidents or escaped defects, and at a cadence proportionate to risk.

Use trends such as escaped defects, flaky tests, change failure rate, recovery results, unresolved vulnerabilities, accessibility findings, documentation drift, and repeated delivery friction. Define baselines and targets with the accountable owner; do not invent universal thresholds.

The goal is effective controls and better outcomes—not maximizing scores, check counts, or process overhead.

## 8. Related canonical documents

- [AI engineering rules](../AI_GUIDE.md)
- [Engineering controls matrix](ENGINEERING_CONTROLS.md)
- [Policy conflict resolution](POLICY_CONFLICT_RESOLUTION.md)
- [Architecture decision record template](decisions/ADR_TEMPLATE.md)
- [Repository assurance record](REPOSITORY_ASSURANCE.md)
