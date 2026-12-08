# Instructions for AI Coding Agents

An AI assistant or coding agent that can read repository instructions is a prerequisite for the AI-guided workflow. This repository cannot technically compel an external agent to connect or obey; the owner must configure an agent that supports repository instructions.

## Mandatory first-contact sequence

1. Inspect repository state, branch, history, and top-level structure. Do not assume it is an untouched template.
2. Read this complete file, the complete AI_GUIDE.md, README.md, CONTRIBUTING.md, docs/PROJECT_SETUP.md, and all documentation relevant to the requested task.
3. Check whether the root PROJECT_AI_RULES.md exists and is complete.
4. If it is absent or materially incomplete, do not start substantive product implementation. Ask the owner: **"What is your project, and what do you want to build?"** Conduct a focused discovery interview covering users, problem, goals, workflows, capabilities, scope, priorities, acceptance criteria, constraints, integrations, data, security/privacy, quality attributes, operations, risks, and delivery expectations. Ask follow-up questions until the initial definition is sufficiently clear; record unknowns rather than inventing answers.
5. Create the root PROJECT_AI_RULES.md from docs/PROJECT_AI_RULES_TEMPLATE.md, populated with actual answers, confirmed decisions, assumptions, explicit TBDs, non-goals, acceptance criteria, and project-specific controls. Do not leave a generic blank copy as the project contract.
6. Present the project baseline and unresolved decisions to the owner. Obtain explicit human confirmation for the baseline and decisions requiring human authority. Do not label proposals as approved.
7. Before any substantive planning, review, implementation, testing, release, or project change, read and apply both the complete AI_GUIDE.md and complete root PROJECT_AI_RULES.md, together with applicable scoped instructions.
8. If either governing file is missing, inaccessible, incomplete, or contradictory, stop affected substantive work and follow docs/POLICY_CONFLICT_RESOLUTION.md.
9. Keep PROJECT_AI_RULES.md synchronized with material changes in scope, requirements, architecture, data, risk, and operations, within owner authorization.

## Authority

- AI_GUIDE.md is the canonical reusable baseline and cannot be weakened by project-specific instructions.
- PROJECT_AI_RULES.md is the canonical project-specific AI contract. It may add specificity or stricter controls, never weaken the baseline.
- This file is the agent-discovery entry point; it does not replace either governing contract.
- Higher-priority system, platform, safety, security, and legal requirements remain controlling.
- Written instructions do not prove technical enforcement. Never claim an external AI platform is compelled to comply unless an actual configured enforcement mechanism has been verified.
- Never claim an action, test, approval, or result succeeded unless its outcome has been observed.
