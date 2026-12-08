# Quality Scorecard

> Evidence-based assessment of this template repository. Scores are reasoned assessments of the declared scope, not independent certification. A score is not a substitute for control evidence.

## 1. Assessment metadata

- **Assessment date:** 2026-12-08
- **Baseline revision assessed:** 2bef0c5d2cdefb0039d94c2a9ffd1021e73edce3
- **Latest improvement:** [PR #3](https://github.com/behnamdv/ProjectManagement/pull/3), merged as `2bef0c5d2cdefb0039d94c2a9ffd1021e73edce3`.
- **Latest PR validation:** [Actions run 47997344221](https://github.com/behnamdv/ProjectManagement/actions/runs/47997344221) — success; validator, 12 unit tests, and Python compilation passed.
- **Prior improvement evidence:** [PR #1](https://github.com/behnamdv/ProjectManagement/pull/1) and [PR #2](https://github.com/behnamdv/ProjectManagement/pull/2) were merged.
- **Scope:** template documentation, policy structure, ADR and architecture templates, local Markdown validation, validator unit tests, workflow configuration, branch protection summary, and required status-check metadata.
- **Assessment method:** the [Quality Assurance and Evidence Standard](QUALITY_ASSURANCE.md).
- **Confidence:** high for observed file contents and recorded CI outcomes; moderate for GitHub branch settings; low/not assessed for security settings not readable through the available integration.

## 2. Scored items

All scored items in this table are above 8/10. Scores reflect the quality and evidence within the stated scope; they do not mean every downstream project created from this template automatically has the same maturity.

| Item | Score | Confidence | Evidence and remaining limitation |
|---|---:|---|---|
| AI rules clarity and operationalization | 8.7/10 | High | AI_GUIDE.md now defines rule-to-evidence expectations, quality assessment, governance-asset testing, and canonical links. The guide remains substantial (911 lines); future modularization should preserve all requirements. |
| Policy conflict resolution | 9.0/10 | High | Dedicated protocol defines authority, classification, containment, human decision authority, exceptions, and durable records. It has not yet been exercised in a live project conflict. |
| Quality assurance and evidence model | 9.1/10 | High | Defines the rule-to-evidence chain, 0–10 rubric, scoring safeguards, gate behavior, evidence schema, and review cadence. Project-specific application is still required. |
| Architecture template | 8.8/10 | High | Covers system boundaries, quality attributes, optional technology layers, data flows, security, operations, decisions, and verification without assuming a stack. Actual project architecture is intentionally TBD. |
| ADR template and decision governance | 9.0/10 | High | Includes status, authority, alternatives, trade-offs, risks, implementation, verification, review triggers, and history. No project-specific ADR has yet been accepted. |
| Documentation validator | 8.6/10 | High | Checks required files, inline and reference-style local links, heading anchors, repository traversal, nested-parenthesis destinations, and fenced code blocks; includes 12 positive/negative unit tests. External-link availability and full CommonMark parsing remain outside scope. |
| CI workflow security and repeatability | 9.2/10 | High | PR and main runs succeeded; action is pinned to a verified immutable checkout v7.0.1 commit; permissions are read-only and checkout credentials are not persisted. Workflow coverage is intentionally documentation-focused. |
| Repository assurance transparency | 8.4/10 | Moderate | Records observed state, evidence, scope, exclusions, unknowns, and follow-up. Some GitHub administrative settings remain inaccessible to the current integration; this scorecard is a point-in-time template assessment, not an independent audit. |
| Main branch protection and required check metadata | 8.5/10 | Moderate | GitHub reports main protected and the Documentation validation check required with enforcement for everyone. Detailed protection settings returned 403; a deliberately failing PR has not been used to independently prove the platform's merge-blocking behavior. |

## 3. Not scored: evidence or authority unavailable

These items are deliberately not assigned a numeric score. Assigning a value without direct evidence would violate the scoring standard.

| Item | State | Evidence needed / owner action |
|---|---|---|
| Private vulnerability reporting | Not verified | Repository owner: inspect Settings → Security and analysis → Private vulnerability reporting; enable and verify the monitored route if available. |
| Secret scanning and push protection | Not assessed | Repository owner: inspect available security features and record actual enabled state and scope. |
| Dependabot alerts and updates | Not assessed | Repository owner: inspect dependency graph and update settings; tailor to actual project dependencies. |
| CodeQL / code scanning | Not assessed | Assess after a concrete project stack and language profile are selected. |
| Full branch-protection details | Partially verified | Repository owner: inspect the main rule in Settings → Branches because the integration cannot read the detailed endpoint. |
| Independent human review | Not assessed | Requires a qualified reviewer other than the author for changes where independent review is required. |

## 4. Decision and next review

1. The scored documentation, templates, validator, and CI areas are assessed above 8/10 within their declared scope. This does not assign passing scores to unverified administrative security settings or prove independent operational effectiveness.
2. Do not treat unscored administrative controls as passing or as having a score above 8. They remain open evidence gaps.
3. Reassess after repository security settings are verified, branch-protection details are confirmed, or material changes are made to the rules, validator, workflow, or template structure.
4. For projects cloned from this template, create a new project-specific scorecard or assessment record. Do not copy these scores as if they were evidence about the new repository.
