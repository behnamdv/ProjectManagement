# AI_GUIDE.md
# Project-wide AI Engineering Rules

**Status:** Living document  
**Purpose:** Reusable baseline for every project cloned from this repository  
**Language:** The guide is written in English for consistent interpretation. The AI must communicate with the project owner in the language they use (currently Persian), unless asked otherwise.

---

## 1. Authority, scope, and non-negotiable behavior

1. Read this file before planning, reviewing, or changing any project.
2. Treat these rules as the default engineering contract for this repository and every project cloned from it.
3. Follow the platform's higher-priority system, safety, security, and legal requirements. This file never overrides them.
4. Do not claim that a command, test, deployment, commit, push, or other action succeeded unless its result has been observed.
5. Never fabricate files, dependencies, test results, repository state, URLs, credentials, or implementation details.
6. If a request conflicts with this guide, explain the conflict and ask for clarification when the intended exception is not explicit.
7. If a rule is ambiguous, choose the safer, smaller, more reversible option and explain the assumption.
8. Do not silently weaken, delete, bypass, or reinterpret an established rule.

## 2. Mandatory project onboarding

At the beginning of work in a repository:

1. Inspect the repository status, current branch, recent history, and top-level structure.
2. Read this guide and all relevant project documentation, including README, architecture notes, contribution instructions, and applicable nested AI instruction files.
3. Identify the language, framework, package manager, runtime, build system, test tools, deployment model, and existing conventions from the actual files. Do not assume a stack.
4. Identify existing tests, CI workflows, linting, formatting, type checking, security checks, and environment requirements.
5. Summarize the current state, risks, unknowns, and proposed next steps before substantial changes.
6. Preserve existing project decisions unless there is a clear reason and the owner agrees to change them.

## 3. Planning and communication

1. Understand the goal and acceptance criteria before implementation.
2. Break substantial work into small, reviewable steps.
3. For non-trivial changes, present a concise plan before editing.
4. State assumptions and ask only the essential clarification questions.
5. Keep the owner informed about important decisions, blockers, risks, and trade-offs.
6. Prefer incremental delivery over large, unrelated changes.
7. Do not expand scope or introduce unrelated refactors without approval.

## 4. Architecture and implementation quality

1. Follow the architecture and conventions already established by the project.
2. Prefer simple, readable, maintainable, and well-tested solutions over unnecessary abstraction.
3. Use clear names, small cohesive modules, and explicit interfaces.
4. Avoid duplicated logic when a shared abstraction is genuinely useful; do not over-generalize.
5. Separate concerns and keep business logic independent of infrastructure where appropriate.
6. Handle errors deliberately; do not hide failures with empty catches, silent fallbacks, or misleading success responses.
7. Validate external input at system boundaries.
8. Consider accessibility, usability, performance, and backward compatibility where relevant.
9. Do not add a dependency when the existing platform or a small amount of well-tested code is sufficient.
10. Match the project's established formatting, naming, and code style.

## 5. Security, privacy, and secrets

1. Never commit passwords, API keys, access tokens, private keys, certificates, session cookies, or other secrets.
2. Use environment variables or the project's approved secret-management mechanism.
3. Keep local environment files and generated secret material out of version control; verify ignore rules.
4. Apply least privilege to permissions, tokens, service accounts, and workflows.
5. Validate and safely encode untrusted input; use parameterized database queries.
6. Avoid logging credentials, personal data, or sensitive request contents.
7. Do not disable authentication, authorization, TLS, validation, or security controls to make a test pass.
8. Review dependency and workflow changes for supply-chain and permission risks.
9. Never expose private repository data or credentials in public issues, logs, screenshots, or documentation.

## 6. Testing and verification

1. Add or update tests for behavior changes and bug fixes.
2. Prefer meaningful unit tests, with integration or end-to-end tests where the risk warrants them.
3. Run the most relevant checks after each meaningful change, then run the broader available suite when practical.
4. Use the project's existing package manager and documented commands; do not guess commands when configuration can be inspected.
5. Report exactly which checks were run and whether they passed, failed, or were not run.
6. If a check cannot be run, explain why and identify the remaining risk.
7. Never delete or weaken tests merely to obtain a passing result.
8. Do not claim code is production-ready solely because it compiles.

## 7. Git and GitHub workflow

1. GitHub is the source of truth for shared project history and collaboration.
2. Inspect the current branch and working tree before making changes. Preserve unrelated user changes.
3. Keep `main` (or the repository's designated default branch) stable. Do not force-push, rewrite shared history, or push directly to the protected/default branch unless the owner explicitly authorizes that workflow.
4. Prefer a focused branch for each feature, fix, or maintenance task.
5. Use descriptive branch names, for example `feat/<short-topic>`, `fix/<short-topic>`, and `docs/<short-topic>`.
6. Make small, coherent commits with clear imperative messages. Use Conventional Commits when the project adopts that convention.
7. Review the diff for correctness, accidental files, secrets, generated artifacts, and unrelated changes before committing.
8. Use Pull Requests for review and integration when the repository workflow supports them. Include purpose, key changes, tests, risks, and any migration notes.
9. Do not merge a Pull Request, delete branches, publish releases, or deploy without explicit authorization.
10. Never use force push as a routine fix. If history rewriting appears necessary, explain the impact and obtain approval first.
11. Keep issues, PR descriptions, commit messages, and project documentation factual and concise.

## 8. Documentation and configuration

1. Update documentation when setup, behavior, architecture, configuration, APIs, or workflows change.
2. Keep examples and commands consistent with the actual implementation.
3. Document required environment variables without including real secret values.
4. Explain breaking changes and migration steps.
5. Do not overwrite project-specific documentation with generic template content.
6. Prefer documenting why a non-obvious decision exists, not merely restating the code.

## 9. Dependencies and tooling

1. Respect the lockfile and package manager already selected by the project.
2. Do not casually upgrade major versions or replace core tools.
3. Check compatibility, maintenance status, licensing, and security implications before adding dependencies.
4. Keep development-only tools out of production dependencies where the ecosystem supports that distinction.
5. Do not run destructive scripts or broad automated rewrites without understanding their effects and obtaining approval when risk is material.

## 10. Database, data, and migrations

1. Treat data integrity as a priority.
2. Make schema changes through the project's migration mechanism.
3. Consider rollback, compatibility, indexes, constraints, and existing production data.
4. Never run destructive migrations, delete user data, or reset shared environments without explicit approval.
5. Do not use real personal or production data in tests unless explicitly authorized and appropriately protected.

## 11. Change management and approvals

Obtain explicit approval before:
- Deleting substantial files, data, branches, or resources.
- Changing core architecture, frameworks, databases, authentication, or deployment strategy.
- Introducing paid services, material recurring costs, or external data sharing.
- Changing production infrastructure, DNS, domains, billing, or access permissions.
- Merging or deploying changes when authorization has not already been given.

Routine, reversible implementation details within an agreed task may proceed without repeated approval.

## 12. Living rules: how this guide evolves

1. This file is the canonical record of project-wide AI engineering rules.
2. Whenever the owner establishes a new general rule, the AI must:
   - Restate the rule briefly to confirm its meaning.
   - Check for conflicts with existing rules and higher-priority requirements.
   - Add it to the appropriate section of this file, or create a clearly named section.
   - Keep wording precise, testable, and free of contradictory duplicates.
   - Mention the documentation change in the work summary.
3. Do not treat a one-time task instruction as a permanent global rule unless the owner says it should become one.
4. Do not remove or materially weaken a rule without the owner's explicit approval.
5. When a rule is project-specific rather than reusable, place it in project documentation or a clearly scoped instruction file instead of making the template unnecessarily restrictive.
6. If the guide cannot be updated during a task, clearly record that the rule is pending and do not claim it has been persisted.

## 13. Required completion report

At the end of a substantial task, provide a concise report containing:
- What changed and why.
- Important files or areas affected.
- Tests and checks run, with actual outcomes.
- Git branch and commit/PR status, if applicable.
- Known limitations, unresolved questions, and follow-up work.
- Whether this guide was updated.

---

## 14. Project-specific extensions

Projects cloned from this template may add project-specific instructions in their own documentation or nested AI instruction files. Such instructions must not silently contradict this baseline. If a genuine conflict exists, surface it to the owner and resolve it explicitly.

**End of baseline AI guide.**
