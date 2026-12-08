# New Project Setup Checklist

Use this checklist after creating a new repository from this template and cloning that new repository locally.

## 1. Create the project repository

- [ ] Create a new GitHub repository from this template.
- [ ] Choose visibility and access permissions deliberately.
- [ ] Confirm the default branch and repository settings.
- [ ] Clone the new repository locally.
- [ ] Verify the working tree and remote URL.

## 2. Mandatory AI onboarding and project discovery

- [ ] Connect/configure an AI assistant or coding agent that can read repository instructions; this capability is required for the AI-guided workflow.
- [ ] Ensure the agent reads AGENTS.md, the complete AI_GUIDE.md, README.md, CONTRIBUTING.md, docs/PROJECT_SETUP.md, and relevant documentation before substantive work.
- [ ] If root PROJECT_AI_RULES.md is absent or incomplete, require the agent to interview the owner about the product, users, workflows, capabilities, scope, acceptance criteria, constraints, integrations, data, security/privacy, quality, operations, risks, and delivery expectations.
- [ ] Do not begin substantive product implementation until discovery is sufficient.
- [ ] Generate a populated root PROJECT_AI_RULES.md using [the project-specific AI rules template](PROJECT_AI_RULES_TEMPLATE.md); do not treat an empty template as project-specific.
- [ ] Review the draft with the owner and record confirmed, proposed, and TBD decisions.
- [ ] Require every AI agent to read and follow both AI_GUIDE.md and PROJECT_AI_RULES.md before substantive work.

## 3. Define the project

- [ ] Choose a clear project name and description.
- [ ] Write the problem statement, goals, and non-goals.
- [ ] Identify users and important use cases.
- [ ] Define initial scope and acceptance criteria.
- [ ] Identify constraints, risks, and external dependencies.

## 4. Discover and select the technology stack

- [ ] Follow the technology-neutral process in [the Stack Bootstrap Playbook](playbooks/STACK_BOOTSTRAP.md).
- [ ] Review the [Stack Profile Catalog](playbooks/STACK_PROFILE_CATALOG.md) for relevant domain guidance; treat profiles as optional references, not preselected implementations.
- [ ] Record requirements, constraints, evaluation criteria, alternatives, risks, and the rationale for the selected approach.
- [ ] Select only the technology layers the project actually needs; explicitly record categories that are not applicable.
- [ ] Define supported versions and record technology decisions in `docs/ARCHITECTURE.md`.
- [ ] Add stack-specific ignore rules and verified setup commands; validate setup from a clean checkout.
- [ ] Add only the dependencies the project actually needs.
- [ ] Activate only relevant stack-specific tools, examples, and CI checks; do not enable unrelated profile material.

## 5. Configure the repository

- [ ] Update `README.md` with real project information.
- [ ] Update `CONTRIBUTING.md` with actual development commands.
- [ ] Add `.env.example` with placeholder values only, if configuration is needed.
- [ ] Configure GitHub branch protection/rulesets as appropriate; verify actual PR blocking behavior and required status-check names, not only that protection is enabled.
- [ ] Replace the template's default `.github/CODEOWNERS` entry with confirmed owners for the new repository; do not retain the template owner's handle by accident.
- [ ] Review repository security settings, including private vulnerability reporting, secret scanning/push protection, Dependabot, and code scanning where available and applicable. Record unavailable or unverified settings honestly.
- [ ] Initialize or update `docs/REPOSITORY_ASSURANCE.md` with the new repository's observed settings, revision, evidence, exclusions, and follow-up actions.
- [ ] Select a risk-based control profile and initialize `docs/ENGINEERING_CONTROLS.md` with applicable requirements, owners, verification methods, evidence locations, and known gaps.
- [ ] Add CI checks for the selected stack; make required checks enforceable through branch protection/rulesets where supported and authorized.
- [ ] Add only stack-appropriate automation (format, lint, type/static analysis, tests, build, dependency/secret checks, and other risk-driven gates); document actual commands and verify them from a clean checkout.
- [ ] Configure Issue labels, milestones, and project board if useful.
- [ ] Choose and add a license; do not assume one.

## 6. Establish engineering quality

- [ ] Define formatting and linting.
- [ ] Define type checking or static analysis where applicable.
- [ ] Add tests and document how to run them.
- [ ] Define code review expectations and identify required independent/specialist review for elevated or critical risks.
- [ ] Use [the Quality Assurance and Evidence Standard](QUALITY_ASSURANCE.md) to map material rules to applicability, acceptance criteria, enforcement, verification, and durable evidence.
- [ ] Use [the Policy Conflict Resolution Protocol](POLICY_CONFLICT_RESOLUTION.md) to define precedence, stop-work, escalation, and exception handling.
- [ ] Copy [the ADR template](decisions/ADR_TEMPLATE.md) for material architecture decisions and record human approval explicitly.
- [ ] Identify applicable API governance, software supply-chain, accessibility, architecture fitness, data governance, AI governance, and cost-management controls; record applicability or rationale for exclusion in the control matrix.
- [ ] Review security, privacy, dependency, and secret-handling practices.

## 7. First delivery

- [ ] Create a small, end-to-end vertical slice.
- [ ] Verify setup from a clean clone.
- [ ] Run all available checks and record actual results and evidence in the control matrix or linked reports.
- [ ] Verify required CI gates, repository protections, and exception handling; distinguish configured checks from checks proven to run and block as intended.
- [ ] Test both passing and failing PR check behavior in a safe test PR; confirm a failed required check actually blocks merging.
- [ ] Open a Pull Request and review the diff.
- [ ] Update the README and changelog.

## 8. Establish version and release governance

- [ ] Read [the release and versioning policy](RELEASING.md).
- [ ] Treat the root `VERSION` file as the current template version; do not confuse it with the version of a product created from this template.
- [ ] Maintain a changelog and dated release notes for material template releases.
- [ ] Use Semantic Versioning consistently and document breaking changes and migration guidance.
- [ ] Verify release CI evidence and the existence of Git tags/GitHub Releases separately; do not infer publication from a version string in a file.

## 9. Keep AI instructions current

- [ ] Ensure contributors and AI agents read `AGENTS.md` and `AI_GUIDE.md`.
- [ ] Add permanent project-wide AI rules to `AI_GUIDE.md`.
- [ ] Put project-specific AI rules and requirements in the root PROJECT_AI_RULES.md; keep architecture details and technical decisions in their canonical documents and link them.
- [ ] Review this checklist as the project evolves.
