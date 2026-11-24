# New Project Setup Checklist

Use this checklist after cloning this repository to start a new project.

## 1. Create the project repository

- [ ] Create a new GitHub repository from this template.
- [ ] Choose visibility and access permissions deliberately.
- [ ] Confirm the default branch and repository settings.
- [ ] Clone the new repository locally.
- [ ] Verify the working tree and remote URL.

## 2. Define the project

- [ ] Choose a clear project name and description.
- [ ] Write the problem statement, goals, and non-goals.
- [ ] Identify users and important use cases.
- [ ] Define initial scope and acceptance criteria.
- [ ] Identify constraints, risks, and external dependencies.

## 3. Select the technology stack

- [ ] Select language, runtime, framework, and package manager.
- [ ] Select storage/database technologies if needed.
- [ ] Define supported versions.
- [ ] Record the decisions in `docs/ARCHITECTURE.md`.
- [ ] Add stack-specific ignore rules and verified setup commands.
- [ ] Add only the dependencies the project actually needs.

## 4. Configure the repository

- [ ] Update `README.md` with real project information.
- [ ] Update `CONTRIBUTING.md` with actual development commands.
- [ ] Add `.env.example` with placeholder values only, if configuration is needed.
- [ ] Configure GitHub branch protection/rulesets as appropriate.
- [ ] Add CI checks for the selected stack.
- [ ] Configure Issue labels, milestones, and project board if useful.
- [ ] Choose and add a license; do not assume one.

## 5. Establish engineering quality

- [ ] Define formatting and linting.
- [ ] Define type checking or static analysis where applicable.
- [ ] Add tests and document how to run them.
- [ ] Define code review expectations.
- [ ] Review security, privacy, dependency, and secret-handling practices.

## 6. First delivery

- [ ] Create a small, end-to-end vertical slice.
- [ ] Verify setup from a clean clone.
- [ ] Run all available checks and record actual results.
- [ ] Open a Pull Request and review the diff.
- [ ] Update the README and changelog.

## 7. Keep AI instructions current

- [ ] Ensure contributors and AI agents read `AGENTS.md` and `AI_GUIDE.md`.
- [ ] Add permanent project-wide AI rules to `AI_GUIDE.md`.
- [ ] Put project-specific technical decisions in the relevant documentation.
- [ ] Review this checklist as the project evolves.
