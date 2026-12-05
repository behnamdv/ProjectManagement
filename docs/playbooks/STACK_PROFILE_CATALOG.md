# Stack Profile Catalog

> Optional domain-oriented starting points for technology discovery. These are not complete architectures, endorsements, compatibility guarantees, or preconfigured stacks. A project may combine domains or fit none of these examples.

## How to use this catalog

1. Start with product requirements and the Stack Bootstrap Playbook, not with a category label.
2. Select one or more relevant profiles as discovery prompts only.
3. Evaluate concrete technologies using current official documentation, supported-version policies, security posture, licensing, team capability, cost, and lifecycle.
4. Record the actual chosen stack and rationale in the project architecture/ADRs.
5. Add only relevant dependencies, tooling, workflows, and controls; verify them before treating them as operational.

## Domain profiles

| Profile | Typical concerns to evaluate | Common verification areas |
|---|---|---|
| Backend services and APIs | Service boundaries, API contracts, identity, authorization, data consistency, queues, caching, resilience, observability | Unit/integration/contract/API tests, security tests, load tests, migration tests, health checks |
| Frontend web applications | Browser support, rendering model, accessibility, state, routing, performance, localization, API integration | Component/E2E/accessibility tests, browser compatibility, performance, security headers and dependency checks |
| Full-stack applications | Frontend/backend contracts, shared types/schemas, authentication flows, end-to-end environments, deployment topology | Contract/integration/E2E tests, authorization, migration and release compatibility |
| Mobile applications | iOS/Android targets, device capabilities, offline behavior, app signing, store distribution, privacy permissions, upgrade paths | Device/OS compatibility, UI/E2E, accessibility, offline/resilience, privacy and release checks |
| Desktop applications | OS integration, packaging, auto-update, local data, permissions, signing/notarization, accessibility | Installation/upgrade/uninstall, OS compatibility, security, data migration, crash/recovery tests |
| Data engineering and analytics | Data contracts, lineage, quality, orchestration, privacy, retention, reproducibility, cost | Schema/contract/data-quality tests, pipeline integration, access and recovery checks |
| AI/ML systems and agents | Dataset/model provenance, evaluation, drift, bias, privacy, model/provider lifecycle, prompt/tool security, human oversight | Data validation, model evaluations, robustness, safety, security/privacy, monitoring and rollback |
| Embedded, IoT, and edge | Hardware constraints, real-time behavior, power, connectivity, firmware updates, physical safety, device identity | Hardware-in-loop, timing/resource, fault/recovery, update integrity, compatibility and safety validation |
| Games and interactive media | Target devices, frame-time budgets, asset pipeline, input, networking, multiplayer fairness, content updates | Platform compatibility, performance, gameplay/system, network resilience, asset/build validation |
| CLI tools and developer utilities | Shell/OS compatibility, argument and config UX, exit codes, packaging, automation safety | Unit/contract, cross-platform, installation/upgrade, usability and security tests |
| Libraries, SDKs, and frameworks | Public API stability, semantic compatibility, packaging, supported runtimes, documentation, downstream consumers | API/contract, compatibility matrix, package integrity, examples and consumer tests |
| Blockchain and distributed protocols | Consensus/trust assumptions, key custody, protocol compatibility, transaction finality, irreversible operations, economic risks | Protocol/contract tests, threat modeling, simulation, upgrade and recovery tests; independent specialist review where risk warrants |
| Scientific and high-performance computing | Numerical correctness, reproducibility, parallelism, hardware acceleration, data provenance, resource scheduling | Numerical/reference tests, reproducibility, performance, scale and environment compatibility |

## Cross-cutting decisions

Regardless of domain, assess where relevant:

- Identity, authentication, authorization, tenant isolation, and secrets.
- Data ownership, classification, quality, lineage, retention, deletion, backup, and recovery.
- API/event/schema governance and backward compatibility.
- Accessibility, localization, internationalization, and right-to-left support.
- Dependency, build, artifact, container, and infrastructure supply-chain security.
- Observability, incident response, service ownership, and support lifecycle.
- Cost visibility, licensing, vendor dependence, portability, and exit strategy.
- AI governance, human oversight, evaluation, and safe fallback.
- Regulatory, contractual, safety, and sector-specific obligations.

## Profile record starter

For each profile adopted by a project, record:

- **Profile/domain and scope:** TBD
- **Why it applies:** TBD
- **Selected technologies and supported versions:** TBD
- **Official documentation and lifecycle references:** TBD
- **Key architecture constraints and interfaces:** TBD
- **Required developer setup and commands:** TBD
- **Required quality/security checks:** TBD
- **CI/CD and release requirements:** TBD
- **Operational ownership and support:** TBD
- **Known risks, exclusions, and assumptions:** TBD
- **Decision owner and review date/triggers:** TBD

Do not mark a profile as implemented or verified merely because it appears in this catalog.
