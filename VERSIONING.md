# Versioning

This repository follows Semantic Versioning 2.0.0 (`MAJOR.MINOR.PATCH`).

- **MAJOR**: incompatible change to skill names, trigger fronts, install paths, or documented behavior.
- **MINOR**: backward-compatible new skill or documented capability.
- **PATCH**: documentation, test, or internal changes that do not change skill behavior.

Current proposed release: **1.0.0**.

Rationale: the consolidated repository keeps all three existing skill names and the `iterative-retrieval` `SKILL.md` byte-for-byte, so existing installs and triggers remain compatible. The addition of the complete upstream history and documentation is an additive, public-facing change, so the initial consolidated release is 1.0.0 rather than a patch.

Pre-acceptance branches use the suffix `-rc` in their local branch name only; no release tag is created until human acceptance is complete.
