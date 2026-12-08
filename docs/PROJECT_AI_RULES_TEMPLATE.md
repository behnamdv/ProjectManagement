# Project-Specific AI Rules — Project Charter and Engineering Contract

> **Status: Draft template.** Do not treat this unfilled template as an approved project contract. After repository onboarding and a sufficiently complete owner interview, copy and populate this structure into the repository root as PROJECT_AI_RULES.md. Remove irrelevant instructions, retain explicit TBD items, and obtain owner confirmation for the initial baseline.

## Document control
| Field | Value |
|---|---|
| Project name | TBD |
| Status | Proposed / Owner-confirmed |
| Version / revision | TBD |
| Last updated | TBD |
| Project owner / decision authority | TBD |
| Related repository revision | TBD |

## 1. Purpose, problem, and intended outcome
- Problem being solved:
- Why the project is needed:
- Intended outcomes and benefits:
- Product vision / north star:
- Success measures and baseline (do not invent targets):

## 2. Users, actors, and context
| User / actor | Goals and responsibilities | Permissions / boundaries | Key needs |
|---|---|---|---|
| TBD | TBD | TBD | TBD |

Describe operating context, user environments, accessibility needs, and relevant stakeholders.

## 3. Goals, non-goals, and scope
### In scope
- TBD
### Explicitly out of scope
- TBD
### Constraints and assumptions
- Confirmed constraints:
- Unverified assumptions:
- External dependencies:
- Budget, schedule, team, platform, and operational constraints:

## 4. Workflows and functional requirements
Describe primary end-to-end workflows, actors, triggers, inputs, outputs, alternate paths, errors, permissions, and expected outcomes.

| Requirement ID | Capability / behavior | Priority | Rationale / source | Acceptance criteria | Status |
|---|---|---|---|---|---|
| FR-001 | TBD | TBD | TBD | TBD | Proposed |

Ideas are not committed requirements until confirmed by the owner.

## 5. Quality attributes and non-functional requirements
| ID | Attribute | Required outcome / target | Rationale | Verification |
|---|---|---|---|---|
| NFR-001 | Security and privacy | TBD | TBD | TBD |
| NFR-002 | Reliability and availability | TBD | TBD | TBD |
| NFR-003 | Performance and scalability | TBD | TBD | TBD |
| NFR-004 | Accessibility and usability | TBD | TBD | TBD |
| NFR-005 | Maintainability and operability | TBD | TBD | TBD |
| NFR-006 | Compatibility and portability | TBD | TBD | TBD |
| NFR-007 | Cost and resource limits | TBD | TBD | TBD |

Consider only relevant categories and record rationale for exclusions.

## 6. Data, integrations, and trust boundaries
- Data entities, classification, sensitivity, ownership, and sources:
- Data flows, storage, retention, deletion, backup, and residency:
- External systems, APIs, event sources/destinations, and suppliers:
- Authentication, authorization, tenant boundaries, and trust boundaries:
- Secrets and credential handling:
- Privacy, consent, contractual, and regulatory obligations:
- Unresolved questions:

## 7. Architecture and technology decisions
Record only decisions actually made. Keep proposals separate from accepted decisions and link material decisions to ADRs.

| Area | Decision | Status (proposed/accepted) | Rationale / alternatives | ADR / owner |
|---|---|---|---|---|
| Architecture style | TBD | TBD | TBD | TBD |
| Runtime / framework | TBD | TBD | TBD | TBD |
| Data storage / messaging | TBD | TBD | TBD | TBD |
| Hosting / deployment | TBD | TBD | TBD | TBD |
| Observability | TBD | TBD | TBD | TBD |

Verify technology versions against current official sources at implementation time as required by AI_GUIDE.md.

## 8. Security, safety, and risk controls
- Threat model scope, assets, actors, entry points, and trust boundaries:
- Abuse cases and credible threats:
- Risk ratings, mitigations, residual risks, and accountable human owners:
- Human approval requirements and prohibited actions:
- Data protection and AI-provider restrictions:
- Incident, escalation, recovery, and disable/rollback expectations:

The AI MUST NOT accept residual risk, approve its own exceptions, or make decisions reserved for an authorized human.

## 9. Delivery, operations, and support
- Environments and deployment model:
- Release, rollback, migration, and recovery expectations:
- Monitoring, logs, metrics, traces, alerts, and runbooks:
- Support ownership, service expectations, and maintenance:
- Capacity, cost, and resource assumptions:
- Delivery milestones and dependencies:

## 10. Verification and Definition of Done
Trace each material requirement: **Requirement → acceptance criteria → design/implementation → tests → review/approval → delivery evidence**.

Define project-specific tests, required quality gates, review expectations, accessibility/performance/security checks, and operational-readiness evidence. Apply the test-category evaluation in AI_GUIDE.md; explain not-applicable, deferred, and blocked categories. Code being written or an AI agent claiming completion is not sufficient evidence of Done.

## 11. Project-specific AI operating rules
- Required repository/context reading before work:
- Required planning and communication:
- Project-specific architecture and coding constraints:
- Domain terminology and invariants:
- Data handling and prohibited disclosures:
- Tool, environment, and permission boundaries:
- Actions requiring explicit human approval:
- Required review, test, and evidence practices:
- Stop-work and escalation triggers:

These rules supplement and may be stricter than AI_GUIDE.md; they MUST NOT weaken it or higher-priority requirements.

## 12. Decisions, open questions, and change history
### Confirmed decisions
| ID | Decision | Decision owner | Date | Evidence / ADR |
|---|---|---|---|---|
| D-001 | TBD | TBD | TBD | TBD |

### Open questions
| ID | Question / missing information | Impact if unresolved | Owner | Status |
|---|---|---|---|---|
| Q-001 | TBD | TBD | TBD | TBD |

### Change history
| Revision | Date | Change | Author | Owner approval / status |
|---|---|---|---|---|
| 0.1 | TBD | Initial draft from discovery interview | AI-assisted | Proposed |

## 13. Owner confirmation
- [ ] Project owner reviewed scope, requirements, assumptions, and non-goals.
- [ ] Open questions and unverified assumptions are visible.
- [ ] Human-owned decisions and approvals are accurately recorded.
- [ ] This is the current canonical project-specific AI contract.
- Confirmation identity / role:
- Confirmation date:
- Confirmed revision:

**Until the owner confirms the initial baseline, this document remains proposed.** The AI may continue safe discovery and documentation, but must not silently treat proposed requirements or decisions as approved.
