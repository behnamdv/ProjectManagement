# Versioning and Release Policy

## Current template version

The root [`VERSION`](../VERSION) file is the single source of truth. The current baseline is **1.0.0**, named **December 2026**. The version number and release date are separate: Semantic Versioning communicates compatibility/change magnitude; the date is a human-readable release label.

This version identifies the reusable template repository. A repository created from this template starts from these files but should establish its own product version and release policy.

## Semantic Versioning

Use `MAJOR.MINOR.PATCH`:

- **MAJOR** — incompatible changes to mandatory contracts, template structure, or documented workflows; provide migration guidance.
- **MINOR** — backward-compatible capabilities, guidance, or template assets.
- **PATCH** — backward-compatible corrections and clarifications.

Use a prerelease suffix (for example, `1.1.0-rc.1`) only when an explicitly identified pre-release is intended. Do not present a prerelease as stable.

## Required release artifacts

For each official release, maintain:

1. Root `VERSION` file.
2. A dated section in `CHANGELOG.md`.
3. Release notes at `docs/releases/vX.Y.Z.md`.
4. Consistent version/release references in all maintained README languages.
5. An immutable Git tag named `vX.Y.Z`.
6. A GitHub Release associated with that tag, including the release notes.

A version string in a file is not itself a Git tag or a GitHub Release. Verify each publication artifact independently. Never move or reuse a published tag.

## Release readiness and evidence

Before publishing:

- Review the complete diff and confirm that the release scope is intentional.
- Run the documentation validator, validator unit tests, and any other applicable checks.
- Confirm local links and required files, including release notes.
- Review mandatory onboarding instructions and all README language variants for consistency.
- Record the exact commit, test commands, outcomes, and known limitations.
- Do not call a release production-ready, audited, certified, or universally complete without evidence appropriate to that claim.

After publishing, verify the tag target, GitHub Release page, release assets/notes, and CI status for the tagged revision. If available tooling or permissions do not support tag/release creation, report the limitation plainly and leave publication incomplete rather than implying success.

## Changelog discipline

Keep `[Unreleased]` for changes not yet published. On release, move only verified changes into the dated version section and leave an empty Unreleased section for future work. Include meaningful additions, changes, fixes, security notes, migration implications, verification evidence, and limitations.

## Current release

- Version: **1.0.0**
- Release name: **December 2026**
- Release date: **2026-12-08**
- Release scope: first explicitly versioned baseline of this reusable project-management and AI engineering template.
- Limitations: this release designation does not imply independent security audit, compliance certification, or universal production readiness.
