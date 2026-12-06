# Versioning

This repository follows Semantic Versioning 2.0.0 (`MAJOR.MINOR.PATCH`).

- **MAJOR**: incompatible change to skill names, trigger fronts, install paths, or documented behavior.
- **MINOR**: backward-compatible new skill or documented capability.
- **PATCH**: documentation, test, or internal changes that do not change skill behavior.

Current historical consolidation release proposal: **1.0.0** (not published; pending human acceptance).

Proposed engineering development track: **0.1.0-alpha.1**. This is a provisional brand-development version, not a published version or tag. The working brand name Contextis is not cleared; canonical repository and skill names remain unchanged. See [engineering acceptance](docs/ENGINEERING_ACCEPTANCE.md) for independently verified CI results and remaining release gates.

Rationale: the consolidated repository keeps all three existing skill names and the `iterative-retrieval` `SKILL.md` byte-for-byte, so existing installs and triggers remain compatible. The addition of the complete upstream history and documentation is an additive, public-facing change, so the initial consolidated release is 1.0.0 rather than a patch.

## Release criteria

A release tag is created only after all of the following are true:

1. The [Final Acceptance Report](ACCEPTANCE_REPORT.md) is reviewed and accepted by a human.
2. The draft PR `consolidation/iterative-retrieval-v1` is reviewed and merged.
3. Runtime triggering has been verified in the hosts available to the maintainer. As of 2026-12-06, OpenCode passed; Codex and Claude Code are **NOT VERIFIED** (no accessible model / expired OAuth) and must be re-run with a valid model and a refreshed login before claiming universal host support.
4. Documentation (`README.md`, `README.zh-CN.md`, `CHANGELOG.md`, `MIGRATION.md`) matches the release state.

## Tag policy

- Version tags follow `vMAJOR.MINOR.PATCH` (for example `v1.0.0`).
- Pre-acceptance branches may use an `-rc` suffix in the **branch name only**; no release tag, GitHub Release, or version publication is created before acceptance.
- The upstream repository `Jorgut/iterative-retrieval-skill` is archived only after the release is published and the migration guide has been updated. Archival is not part of this branch.
