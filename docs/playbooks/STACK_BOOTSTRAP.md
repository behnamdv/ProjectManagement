# Technology-Agnostic Stack Bootstrap Playbook

> Purpose: select, configure, and verify a project-specific technology stack without imposing a stack on the reusable template. This is a decision and execution playbook, not a prescribed architecture or a claim that any tool is already installed.

## 1. Operating principles

- Begin with the product and its constraints, not with a favorite language, framework, cloud, or database.
- Keep the base template free of mandatory stack-specific dependencies and runnable workflows.
- Select the smallest coherent set of technologies that satisfies the requirements and can be operated responsibly.
- Prefer supported, actively maintained technologies with clear security-update and migration paths.
- Treat every profile and example as optional guidance. Adapt it to actual requirements and verify it before use.
- Record decisions once in the canonical project documents; link to them rather than duplicating them.

## 2. Discovery before selection

Create a concise discovery record. Assess what applies; do not assume every prompt is relevant.

| Area | Questions to resolve | Evidence / output |
|---|---|---|
| Product and users | What problem, user groups, workflows, accessibility needs, and acceptance outcomes matter? | Problem statement, user journeys, acceptance criteria |
| Platforms | Web, server, mobile, desktop, browser extension, embedded/device, data platform, library, CLI, or multiple? | Target platform and support matrix |
| Functional shape | API/service, event-driven system, UI, batch job, real-time processing, offline-first app, SDK, or mixed? | Context and interface boundaries |
| Quality attributes | Availability, latency, throughput, scale, portability, resilience, maintainability, and support expectations? | Measurable non-functional requirements |
| Data | Data types/classification, volume, ownership, consistency, retention, residency, backup, and deletion needs? | Data inventory and lifecycle requirements |
| Security and obligations | Threats, identity, authorization, privacy, sector/contractual obligations, and auditability? | Risk assessment, threat model, control matrix |
| Integration | External APIs, identity providers, queues, devices, protocols, vendor constraints? | Integration inventory and contracts |
| Delivery and operations | Hosting model, deployment frequency, monitoring, recovery, support hours, and operational ownership? | Operating model and release constraints |
| People and economics | Team skills, hiring/maintenance capacity, licenses, infrastructure cost, vendor lock-in, and budget? | Capability and cost assessment |
| Lifecycle | Required support period, upgrade cadence, end-of-life exposure, and exit/migration strategy? | Lifecycle and exit plan |

Unknowns must be recorded as assumptions or discovery actions, not silently converted into requirements.

## 3. Define selection criteria

For each candidate, compare the criteria that matter to this project. Define weights or thresholds only when they help make a decision; explain their basis.

- Functional fit and platform compatibility.
- Security posture, update cadence, vulnerability response, and supply-chain transparency.
- Official support status, release cadence, lifecycle policy, and ecosystem maturity.
- Performance, scalability, reliability, accessibility, and interoperability evidence.
- Developer productivity, learning curve, debugging, testing, and local development experience.
- Deployment and operational complexity, observability, recovery, and portability.
- Licensing, total cost of ownership, hosting/service cost, and vendor dependence.
- Team capability, availability of maintainers, and long-term sustainability.
- Migration paths, backward compatibility, and reversibility.

Do not use popularity, benchmark claims, or marketing material as the sole selection basis. Validate important claims against current official documentation and representative project constraints.

## 4. Evaluate and decide

1. Identify a small, credible candidate set; avoid broad technology surveys without a decision need.
2. Check official documentation for current stable releases, supported runtimes/platforms, compatibility matrices, security advisories, and end-of-life dates at decision time.
3. Verify licensing and commercial terms for the intended use and distribution model.
4. Build a small proof of concept only when a material uncertainty cannot be resolved through documentation or low-cost analysis. Define success criteria and a timebox first.
5. Compare candidates against the agreed criteria, including disadvantages and exit costs.
6. Record the selected option, rationale, alternatives, consequences, assumptions, owner, and review triggers in docs/ARCHITECTURE.md or an ADR under docs/decisions/.
7. Obtain human approval for decisions that exceed delegated authority, materially affect cost, privacy, security, legal obligations, or are difficult to reverse.

## 5. Define the actual stack profile

After selection, create a project-specific record. Include only relevant layers.

| Layer | Record when applicable |
|---|---|
| Source language(s) | Language, compiler/interpreter, exact supported version range |
| Runtime / platform | Runtime, OS, browser/device targets, SDK and support policy |
| Frameworks | Frameworks, plugins, compatibility constraints |
| Package/dependency management | Package manager, lockfile policy, registries, integrity/provenance controls |
| Build system | Build tool, reproducible build requirements, artifact outputs |
| Data/storage | Database, schema/migration tool, cache, object/file store, backup/restore approach |
| Interfaces | API/event/protocol schemas, versioning, compatibility and contract tests |
| Developer environment | Required tools, editor/container/dev environment, bootstrap and teardown instructions |
| Quality toolchain | Formatter, linter, type checker, static analysis, test frameworks, coverage interpretation |
| Security toolchain | Secret/dependency/container/IaC/code scanning as applicable; ownership and triage process |
| CI/CD | Provider, workflow triggers, permissions, required checks, artifact identity, release and rollback controls |
| Hosting/operations | Environments, infrastructure, configuration, observability, support and recovery |

For each selected tool record: purpose, official source, version/range, installation or provisioning method, configuration location, commands, owner, update policy, and verification evidence.

## 6. Bootstrap implementation sequence

1. Confirm repository identity, default branch, permissions, and branch protections.
2. Update the README, architecture notes, contributing guide, and setup instructions with real project information.
3. Add only the required runtime manifests, dependency manifests, lockfiles, configuration, and ignore rules.
4. Pin or constrain tool versions using the ecosystem's supported mechanism; avoid unbounded or floating production dependencies unless justified.
5. Provide reproducible developer setup, configuration examples with placeholders only, and safe local test data.
6. Establish formatting, linting, type/static analysis, tests, and build commands that actually exist in the chosen stack.
7. Add security and supply-chain checks appropriate to project risk, including secret and dependency checks where supported.
8. Add CI workflows only after their commands, versions, permissions, triggers, and expected results are known. Use least-privilege workflow permissions and avoid exposing secrets to untrusted pull-request code.
9. Configure required status checks and branch rules only when authorized and supported by the repository plan.
10. Document deployment, release approvals, artifact provenance, rollback/forward recovery, monitoring, and operational ownership as applicable.
11. Verify setup and checks from a clean checkout or equivalent isolated environment. Record exact commands, tool versions, environment, commit, results, and limitations.
12. Update the engineering control matrix and project documentation to distinguish planned, implemented, and verified controls.

## 7. CI/CD decision rule

There is no universal workflow for every stack. A workflow is ready only when all referenced actions/tools, versions, commands, permissions, secrets, triggers, and expected outputs are understood and verified for this repository. Separate required gates from advisory jobs. Use supported, maintained actions pinned according to the project's supply-chain policy. Avoid granting write permissions to jobs that only need read access. Do not activate sample workflows that cannot run successfully or safely.

A stack-specific CI profile should evaluate, as relevant:

- Formatting and linting.
- Type checking and static analysis.
- Unit, component, integration, contract, API, system, and E2E tests.
- Build/package and reproducibility checks.
- Dependency vulnerability and license policy checks.
- Secret scanning and code security analysis.
- Container, infrastructure-as-code, and deployment manifest checks.
- Accessibility, performance, compatibility, migration, and localization checks.
- Artifact signing/provenance, release approval, and deployment verification.

## 8. Completion criteria for bootstrap

Bootstrap is complete only when the applicable items below have observable evidence:

- [ ] Product constraints and target platforms are documented.
- [ ] Technology choices and significant alternatives/rationale are recorded.
- [ ] Tool versions and support/lifecycle status are checked against official sources.
- [ ] A clean checkout can be configured using documented instructions.
- [ ] Build, test, run, and relevant quality/security commands are verified.
- [ ] CI workflows, if present, execute safely and report truthful outcomes.
- [ ] Required checks and repository protections are configured where authorized.
- [ ] Secrets, configuration, data, and access are handled safely.
- [ ] Architecture, setup, contributing, README, and control records agree.
- [ ] Known gaps, assumptions, risks, and deferred checks have owners or explicit follow-up.

Do not describe a project as production-ready solely because bootstrap is complete. Operational readiness, acceptance, risk approval, and release criteria remain separate decisions.

## 9. Reassessment triggers

Revisit the stack and its controls when a selected tool reaches end of support, a material vulnerability emerges, requirements or target platforms change, costs exceed assumptions, a critical integration changes, the team can no longer maintain the stack, or portability/recovery assumptions are disproven.
