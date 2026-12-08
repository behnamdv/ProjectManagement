# ProjectManagement — Open-Source Software Project Management & Engineering Template

> **Template version: 1.0.0** · **Release: December 2026** · [Release notes](docs/releases/v1.0.0.md)

> **Template version: 1.0.0** · **Release: December 2026** · [Release notes](docs/releases/v1.0.0.md)

**Start your next software project with clarity—not scattered notes, unclear ownership, or guesswork.** ProjectManagement is a reusable, technology-agnostic GitHub template for software project management, software engineering, project planning, delivery governance, quality assurance, security practices, technical documentation, and AI-assisted development.

Use it to give people and AI coding agents a shared, practical way to plan work, record decisions, manage risks, verify changes, and explain what is actually complete.

[Use this template](https://github.com/behnamdv/ProjectManagement/generate) · [Getting started](docs/PROJECT_SETUP.md) · [AI engineering guide](AI_GUIDE.md) · [Engineering controls](docs/ENGINEERING_CONTROLS.md)

[![Documentation validation](https://github.com/behnamdv/ProjectManagement/actions/workflows/docs-validation.yml/badge.svg)](https://github.com/behnamdv/ProjectManagement/actions/workflows/docs-validation.yml)

## Read this in your language

| Language | README |
|---|---|
| English | **[README.md](README.md)** |
| فارسی | [راهنمای فارسی](README.fa.md) |
| Deutsch | [Deutsche README](README.de.md) |
| Español | [README en español](README.es.md) |
| 简体中文 | [简体中文说明](README.zh-CN.md) |

## Mandatory AI-assisted project onboarding

**An AI assistant or coding agent that can read this repository is a prerequisite for the AI-guided workflow.** Before implementation, the agent must read AI_GUIDE.md, inspect the repository, and interview the owner about the actual project. It then creates a populated root PROJECT_AI_RULES.md from [the project-specific rules template](docs/PROJECT_AI_RULES_TEMPLATE.md). Every AI agent must follow both the baseline guide and that project-specific contract before substantive work. The repository provides mandatory instructions, but cannot technically force an external AI product to connect or obey them; configure an agent that supports repository instructions.

## What is this template?

A software project can become difficult to manage when goals live in chat messages, decisions are undocumented, responsibilities are unclear, quality checks are inconsistent, or AI tools work without reliable project context.

This repository provides a structured starting point to make that work easier to understand and verify. It helps teams answer:

- **What are we building, for whom, and why?** Define goals, scope, requirements, user needs, and acceptance criteria.
- **Who owns each decision and task?** Make responsibilities, dependencies, milestones, risks, and approvals visible.
- **Why did we choose this technology or architecture?** Record options, trade-offs, constraints, and architecture decisions.
- **How do we know a change works?** Plan relevant tests, reviews, CI checks, and evidence before calling work complete.
- **How do we protect the project?** Consider security, privacy, secrets, data lifecycle, dependencies, and operational risks.
- **How should AI coding agents work?** Give them explicit instructions, project context, guardrails, and human approval boundaries.
- **What is actually finished?** Distinguish planned, documented, implemented, tested, verified, and accepted work.

The goal is simple: **less guesswork, clearer collaboration, traceable decisions, and more trustworthy delivery.**

## What is included?

| Area | What you get |
|---|---|
| AI-assisted software engineering | [AI_GUIDE.md](AI_GUIDE.md) defines project-wide engineering rules, onboarding expectations, safety boundaries, verification, and truthful reporting for AI-assisted work. |
| AI agent onboarding | [AGENTS.md](AGENTS.md) defines mandatory first-contact discovery; [PROJECT_AI_RULES_TEMPLATE.md](docs/PROJECT_AI_RULES_TEMPLATE.md) structures the project-specific AI contract generated after owner interview. |
| Project planning and setup | [PROJECT_SETUP.md](docs/PROJECT_SETUP.md) guides the creation and adaptation of a new project from this template. |
| Technology selection | [STACK_BOOTSTRAP.md](docs/playbooks/STACK_BOOTSTRAP.md) helps discover needs and choose a suitable stack without prescribing a language or framework. |
| Stack examples | [STACK_PROFILE_CATALOG.md](docs/playbooks/STACK_PROFILE_CATALOG.md) contains optional examples for different project types. |
| Engineering governance | [ENGINEERING_CONTROLS.md](docs/ENGINEERING_CONTROLS.md) is a starter matrix for controls, owners, verification methods, and evidence. |
| Quality and assurance | [QUALITY_ASSURANCE.md](docs/QUALITY_ASSURANCE.md), [QUALITY_SCORECARD.md](docs/QUALITY_SCORECARD.md), and [REPOSITORY_ASSURANCE.md](docs/REPOSITORY_ASSURANCE.md) describe assessment methods, recorded results, and assurance limitations. |
| Architecture decisions | [ARCHITECTURE.md](docs/ARCHITECTURE.md) and the [ADR template](docs/decisions/ADR_TEMPLATE.md) help document architecture and important technical choices. |
| Collaboration | GitHub issue templates, a pull request template, and [CONTRIBUTING.md](CONTRIBUTING.md) support consistent contributions and reviews. |
| Security guidance | [SECURITY.md](SECURITY.md) explains the repository's baseline vulnerability-reporting process. |
| Automated documentation checks | [docs-validation.yml](.github/workflows/docs-validation.yml) runs documentation validation and validator tests. |

## How to use it

1. **Create your own repository** with GitHub's [Use this template](https://github.com/behnamdv/ProjectManagement/generate) feature.
2. **Connect an AI coding assistant** that can read repository instructions.
3. **Complete mandatory AI onboarding:** the agent reads the repository and AI_GUIDE.md, interviews you about the project, then creates root PROJECT_AI_RULES.md from the [project-specific rules template](docs/PROJECT_AI_RULES_TEMPLATE.md).
4. **Review and confirm the project baseline.** Every AI agent must follow both AI_GUIDE.md and the completed PROJECT_AI_RULES.md before substantive work.
5. **Choose your technology deliberately.** Use the stack discovery playbook; this template does not force a programming language, framework, database, cloud, or CI provider.
6. **Adapt the documentation and controls** to your real project, owners, obligations, and delivery process.
7. **Add and run the checks your stack needs:** formatting, static analysis, tests, security checks, build, and CI/CD as applicable.
8. **Keep evidence current.** Record what was implemented, what was tested, what passed, what remains open, and who accepted material risks.

For the guided setup, start with [docs/PROJECT_SETUP.md](docs/PROJECT_SETUP.md).

## Who is it for?

- Software developers, engineers, and technical leads
- Project managers and delivery managers
- Startups, small teams, and larger engineering organizations
- Teams using GitHub Issues, Pull Requests, and GitHub Actions
- Teams adopting AI coding assistants or autonomous coding agents
- Anyone who wants a reusable software project template with clearer planning, documentation, quality, security, and delivery practices

## Designed to be technology-agnostic

This is a **template and set of working agreements—not a ready-to-run application**. It intentionally does not choose a programming language, runtime, framework, database, cloud provider, or product architecture for you. Select only what your project needs, verify current supported versions from official sources, and activate only the controls that are relevant.

Templates and checklists are starting points, not proof that a control has been implemented, tested, or approved. This repository does not claim automatic compliance certification or guarantee that every GitHub security setting is enabled. Verify each control for the project where you use it.

## Repository map

- `AI_GUIDE.md` — project-wide AI and engineering rules
- `AGENTS.md` — mandatory AI onboarding and coding-agent entry point
- `PROJECT_AI_RULES.md` — generated project-specific AI contract (created after owner discovery)
- `docs/PROJECT_AI_RULES_TEMPLATE.md` — structure for that project-specific contract
- `docs/PROJECT_SETUP.md` — new-project setup checklist
- `docs/ENGINEERING_CONTROLS.md` — engineering control and evidence matrix
- `docs/QUALITY_ASSURANCE.md` — quality and evidence assessment method
- `docs/QUALITY_SCORECARD.md` — recorded template quality assessment
- `docs/REPOSITORY_ASSURANCE.md` — repository verification evidence and limitations
- `docs/ARCHITECTURE.md` — architecture documentation
- `docs/decisions/ADR_TEMPLATE.md` — architecture decision record template
- `docs/playbooks/` — technology discovery and stack guidance
- `.github/` — issue, pull request, ownership, and workflow templates
- `scripts/` — documentation validation tools and tests

## Search terms

Software project management template, software engineering template, GitHub project template, project planning, project delivery, engineering governance, AI coding agent instructions, AI-assisted software development, quality assurance, software testing strategy, secure software development, technical documentation, architecture decision records, risk management, GitHub Actions, technology-agnostic project template.

## Contributing and security

Read [CONTRIBUTING.md](CONTRIBUTING.md) before proposing changes. For security concerns, follow [SECURITY.md](SECURITY.md); do not publish secrets or sensitive vulnerability details in public issues.

---

**Ready to build with more clarity?** [Create your own project from this template](https://github.com/behnamdv/ProjectManagement/generate) and adapt the guide to the way your team works.
