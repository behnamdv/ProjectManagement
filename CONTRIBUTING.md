# Contributing

Thank you for contributing. This document defines the baseline workflow; project-specific commands must be added after the stack is selected.

## Before you start

- Read [AI_GUIDE.md](AI_GUIDE.md) and [AGENTS.md](AGENTS.md).
- For instantiated projects, read the completed root PROJECT_AI_RULES.md before substantive work. If missing, follow mandatory discovery and generation in AGENTS.md and AI_GUIDE.md Section 2.4.
- Read the [README](README.md) and relevant architecture/setup documentation.
- Read [the Quality Assurance standard](docs/QUALITY_ASSURANCE.md) and [the Policy Conflict Resolution Protocol](docs/POLICY_CONFLICT_RESOLUTION.md) when changing controls, instructions, or governance assets.
- Check existing Issues and Pull Requests before starting duplicate work.
- For substantial changes, agree on scope and acceptance criteria first.

## Branching

Do not work directly on the default branch unless the repository owner explicitly approves it.

Suggested branch prefixes:

- `feat/<short-description>`
- `fix/<short-description>`
- `docs/<short-description>`
- `refactor/<short-description>`
- `chore/<short-description>`

## Commits

Make small, focused commits with clear imperative messages. If the project uses Conventional Commits, follow that convention consistently.

Examples:

- `docs: clarify local setup`
- `fix: handle empty project name`
- `feat: add project export`

## Pull Requests

A Pull Request should include:

- Why the change is needed.
- What changed.
- How it was tested, including commands and actual outcomes.
- Screenshots or recordings for relevant UI changes.
- Risks, compatibility notes, migrations, and follow-up work.

Keep PRs focused. Do not merge or deploy without the required approval.

## Code ownership

The active [`.github/CODEOWNERS`](.github/CODEOWNERS) file assigns `@behnamdv` as the default owner for every file in this repository. Keep this rule aligned with the repository owner's explicit ownership decision. Add narrower path-specific owners only after the relevant GitHub users or teams are confirmed and have the required repository access. The `.github/CODEOWNERS.example` file is an optional reference for future path-specific ownership patterns; it is not enforced by GitHub.

## Quality checks

Use the commands documented by the project. Add the real lint, format, type-check, build, and test commands here when the stack is selected. Do not invent commands or report checks that were not run.

For this technology-agnostic template, run `python3 scripts/validate_docs.py` and `python3 -m unittest discover -s scripts -p 'test_*.py' -v` when changing documentation structure or the validator. CI runs these checks on Pull Requests.

## Documentation

Update documentation when behavior, setup, configuration, architecture, APIs, or workflows change.

## AI-assisted contributions

AI coding agents must read [AGENTS.md](AGENTS.md), the complete [AI_GUIDE.md](AI_GUIDE.md), and the completed root PROJECT_AI_RULES.md before making changes. If the project contract is missing or incomplete, complete owner discovery and create/review it before substantive implementation.


## Versioning and releases

- Read [the release and versioning policy](docs/RELEASING.md) before changing the current version or preparing a release.
- Treat the root `VERSION` file as the single source of truth for the current template version.
- Keep README version references, `CHANGELOG.md`, and `docs/releases/` synchronized.
- Use Semantic Versioning for the version number and a dated release name only as supplementary metadata.
- Do not claim a Git tag or GitHub Release exists until it has been created and verified.


## Versioning and releases

- Read [the release and versioning policy](docs/RELEASING.md) before changing the current version or preparing a release.
- Treat the root `VERSION` file as the single source of truth for the current template version.
- Keep README version references, `CHANGELOG.md`, and `docs/releases/` synchronized.
- Use Semantic Versioning for the version number and a dated release name only as supplementary metadata.
- Do not claim a Git tag or GitHub Release exists until it has been created and verified.
