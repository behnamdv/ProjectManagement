# Architecture

> Replace this template with the actual architecture. Do not document planned components as if they already exist. Mark unused areas as not applicable with a short rationale; do not invent components to fill the template.

## 1. Context and constraints

Describe the product, problem, users, operating context, constraints, assumptions, scale, and important functional/non-functional requirements.

## 2. System boundary and overview

Add a high-level description or diagram of the actual system. Identify what is inside and outside the system boundary, actors, external systems, trust boundaries, and important dependencies.

## 3. Architecture drivers and quality attributes

| Driver / quality attribute | Requirement or target | Rationale / source | Verification |
|---|---|---|---|
| Security / privacy | TBD | TBD | TBD |
| Availability / resilience | TBD | TBD | TBD |
| Performance / scalability | TBD | TBD | TBD |
| Accessibility / usability | TBD | TBD |
| Maintainability / evolvability | TBD | TBD | TBD |
| Portability / compatibility | TBD | TBD | TBD |
| Cost / resource constraints | TBD | TBD | TBD |

Do not invent numeric targets. Record owner-approved targets and how they will be measured.

## 4. Technology and platform decisions

Select only the categories the project actually needs. Record exact versions, support lifecycle, rationale, alternatives, constraints, and links to accepted ADRs.

| Area | Selected technology / version | Rationale / ADR | Applicability |
|---|---|---|---|
| Language / runtime | TBD | TBD | TBD |
| Framework / application platform | TBD | TBD | TBD |
| Package / build tooling | TBD | TBD | TBD |
| Data storage / messaging | TBD | TBD | TBD |
| Hosting / deployment | TBD | TBD | TBD |
| CI / quality tooling | TBD | TBD | TBD |
| Observability | TBD | TBD | TBD |
| Other domain-specific layers | TBD | TBD | TBD |

## 5. Components and interfaces

Describe each actual component, responsibility, ownership, runtime boundary, interface, dependency, and failure behavior. Include APIs, events, protocols, device interfaces, or data contracts where relevant.

## 6. Data architecture and flows

Describe important data classes, sources, transformations, storage, transfers, recipients, retention, deletion, backup, lineage, and trust boundaries. Link to the data inventory/governance record where maintained.

## 7. Security, privacy, and threat considerations

Document authentication, authorization, tenant/data isolation, secrets, encryption/key management, external trust boundaries, abuse cases, threat-model reference, residual risks, and owners.

## 8. Deployment and operations

Document environments, configuration, infrastructure ownership, observability, health checks, alerts, backup/restore, recovery, release/rollback, support model, and operational dependencies.

## 9. Architecture decisions

Record material decisions in individual ADRs under [docs/decisions/](decisions/), using the [ADR template](decisions/ADR_TEMPLATE.md). Keep this overview aligned with accepted decisions and the implementation.

## 10. Verification and known gaps

Link architecture fitness checks, compatibility/security/performance tests, operational readiness evidence, and unresolved constraints. Distinguish verified properties from assumptions and planned work.
