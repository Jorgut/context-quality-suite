# Changelog

All notable changes follow [Semantic Versioning](VERSIONING.md).

## 1.0.0 — 2026-12-06 (proposed, pending human acceptance)

### Added

- Merged the complete `Jorgut/iterative-retrieval-skill` Git history into `skills/iterative-retrieval/` via a subtree merge, preserving all three upstream commits (`f2c0331`, `c1b5f65`, `2e01a31`) and their author metadata (`jorgut <archintera@outlook.com>`).
- Preserved the upstream `README.md`, `LICENSE`, and `.gitignore` under `skills/iterative-retrieval/`.
- Added explicit standalone installation instructions for `iterative-retrieval` from the suite repository.
- Added `MIGRATION.md`, `VERSIONING.md`, `README.zh-CN.md`, and the [Final Acceptance Report](ACCEPTANCE_REPORT.md).
- Added a regression suite executed in a real OpenCode session: positive trigger, negative trigger, retrieval loop, and no-relevant-candidates boundary.

### Changed

- Expanded the root `README.md` (English) with per-skill install commands, compatibility evidence, verification status, and migration notes; added Chinese `README.zh-CN.md`.
- Expanded `MIGRATION.md` with exact external directory URLs, current status, and the cuecards author opt-out instruction.

### Verified (2026-12-06)

- `SKILL.md` bytes unchanged: target and source SHA-256 both `e290830bf6f82b51bf79eff744c4a10e723d15fe042e9d566bb212ea2b3fb941`.
- `LICENSE` bytes unchanged: both SHA-256 `7a751ccc979e5bc1475051f1ff342ebaee41e319113bfdd77d0f4ee751352dcc`.
- Remote branch HEAD and PR #1 `headRefOid` both `d37e2e0abdb81d66f8627d35ffb0f17d1d572e8d`; PR open, draft, mergeable.
- All three upstream commits verified as ancestors of the PR branch with original authorship intact.
- Standalone install of `iterative-retrieval` passed for Codex, Claude Code, and OpenCode; full install of all three skills passed for Codex and Claude Code; all installed hashes match repository hashes.
- Real OpenCode runtime: skill loaded, all four phases executed over 2 cycles; positive/negative/loop/boundary regression tests passed.
- Real OpenCode loaded both `strategic-compact` and `eval-harness` correctly after migration.
- `bash -n` passed for `skills/strategic-compact/suggest-compact.sh`; three unique skill names.

### Not verified

- Codex runtime trigger: the configured model `gpt-6.2-sol` and overrides `gpt-5-codex` / `gpt-5` are not in the account's accessible model catalog. Codex also warned that 33 additional skill descriptions exceeded the skills context budget.
- Claude Code runtime trigger: OAuth session expired and could not be refreshed.
- OpenCode full-install host-specific CLI output: sandbox terminated that single invocation; file-level result in the shared `.agents/skills` path passed.
- Post-archival availability of the old install address: archival is deferred until after human approval.
- External directory delisting/redirect: third-party pages are not editable by this branch.
- Human acceptance; version tag and release publication.

### Safety

- No original repository deleted or archived; upstream verified live (`archived=False`, HTTP 200).
- No main branch merged; `origin/main` still `ec1bf01`.
- PR opened as draft only, not merged.
