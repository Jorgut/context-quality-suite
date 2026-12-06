# Changelog

All notable changes follow [Semantic Versioning](VERSIONING.md).

## 1.0.0 — 2026-12-06 (proposed, pending human acceptance)

### Added

- Merged the complete `Jorgut/iterative-retrieval-skill` Git history into `skills/iterative-retrieval/` via a subtree merge, preserving all three upstream commits (`f2c0331`, `c1b5f65`, `2e01a31`) and their author metadata.
- Preserved the upstream `README.md`, `LICENSE`, and `.gitignore` under `skills/iterative-retrieval/`.
- Added explicit standalone installation instructions for `iterative-retrieval` from the suite repository.
- Added `MIGRATION.md`, `VERSIONING.md`, and this changelog.
- Added host compatibility evidence for Codex, Claude Code, and OpenCode.

### Changed

- Expanded the root `README.md` with per-skill install commands, compatibility notes, and migration status.

### Verified

- `SKILL.md` bytes are unchanged: target and source SHA-256 are both `e290830bf6f82b51bf79eff744c4a10e723d15fe042e9d566bb212ea2b3fb941`.
- `LICENSE` bytes are unchanged: both files share SHA-256 `7a751ccc979e5bc1475051f1ff342ebaee41e319113bfdd77d0f4ee751352dcc`.
- `skills add Jorgut/context-quality-suite --list` discovers three skills including `iterative-retrieval`.
- Isolated global installs succeeded for Codex, Claude Code, and OpenCode; installed `SKILL.md` hashes match the source.
- `bash -n` passed for `skills/strategic-compact/suggest-compact.sh`.

### Not yet verified

- Actual runtime triggering inside Codex, Claude Code, or OpenCode sessions.
- Human acceptance of the migration and PR.
- External directory delisting/redirect after acceptance.

### Safety

- No original repository was deleted or archived.
- No main branch was merged.
- No PR was pushed or opened.
