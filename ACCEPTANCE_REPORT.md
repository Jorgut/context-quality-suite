# Migration acceptance report — V1.0

Date: 2026-12-06
Scope: `Jorgut/iterative-retrieval-skill` → `Jorgut/context-quality-suite`
Branch: `consolidation/iterative-retrieval-v1`
Status: **ready for human acceptance; not merged**

## 1. Comparison evidence

| Check | Target (suite) | Source (standalone) | Result |
|---|---|---|---|
| `SKILL.md` SHA-256 | `e290830bf6f82b51bf79eff744c4a10e723d15fe042e9d566bb212ea2b3fb941` | identical | byte-identical |
| `LICENSE` SHA-256 | `7a751ccc979e5bc1475051f1ff342ebaee41e319113bfdd77d0f4ee751352dcc` | identical | byte-identical |
| `SKILL.md` lines | 202 | 202 | no version difference |
| README lines | 22 | 71 | source has unique tutorial, install paths, boundaries |
| Git commits | 1 (`ec1bf01`, 2026-07-22) | 3 (`f2c0331`, `c1b5f65`, `2e01a31`, 2026-07-24 → 2026-08-15) | all source commits preserved by subtree merge |
| Tests/CI | none | none | no pre-existing test suite |
| CHANGELOG/versioning | none | none | added in this branch |

## 2. Base implementation decision

Neither implementation is more advanced in skill behavior: the `SKILL.md` files are byte-identical. The suite was selected as the base because it is the designated target and already hosts three skills. The source contributes documentation, history, and license attribution.

## 3. Merge actions performed

- Subtree merge of upstream `main` into `skills/iterative-retrieval/`, preserving commit hashes and author `jorgut <archintera@outlook.com>`.
- Imported upstream `README.md`, `LICENSE`, and `.gitignore` under the skill directory.
- Updated the imported README install command to the canonical suite command while noting the old command still works until upstream is archived.
- Added `README.md`, `CHANGELOG.md`, `VERSIONING.md`, `MIGRATION.md`, and this report.
- No edit was made to any `SKILL.md` file.

## 4. Real tests executed

1. `git log --graph`: upstream commits `f2c0331`, `c1b5f65`, `2e01a31` appear as ancestors of the merge commit `b0b1277`.
2. `shasum -a 256`: source and suite `SKILL.md` identical; installed copies identical.
3. `npx skills add Jorgut/context-quality-suite --list`: discovered 3 skills, including `iterative-retrieval`.
4. `npx skills add Jorgut/iterative-retrieval-skill --list`: discovered 1 skill with identical description.
5. `npx skills add ./target --skill iterative-retrieval --agent claude-code` (intended dry-run): actually wrote files — a real install. Recorded as such. The CLI's `--dry-run` flag was **not** honored by this version for `add`.
6. Isolated global installs with a temporary HOME:
   - Codex → `~/.agents/skills/iterative-retrieval`
   - Claude Code → `~/.claude/skills/iterative-retrieval`
   - OpenCode → `~/.agents/skills/iterative-retrieval`
   All installed `SKILL.md` hashes matched the repository copy.
7. Frontmatter check: `name: iterative-retrieval` present and identical in repository and installed copies.
8. `bash -n` on `skills/strategic-compact/suggest-compact.sh`: passed.
9. Skill name uniqueness across the suite: 3 unique names.

## 5. Not verified / limitations

- No runtime trigger test was run inside a live Codex, Claude Code, or OpenCode session.
- No pre-existing unit test suite exists in either repository; none was invented.
- GitHub code search for external references requires authentication and was unavailable. Web search found:
  - `marketplace.agentscli.com` already lists the suite path `Jorgut/context-quality-suite/skills/iterative-retrieval`.
  - `skillsdirectory.com` and `opencue/cuecards` still list the standalone repository.
- `skills.sh/Jorgut/...` pages returned 404 via WebFetch; the `skills` CLI itself resolves both repositories.
- Human acceptance is pending.

## 6. Safety status

- Original repository: **not deleted, not archived, untouched**.
- Main branch: **not merged**.
- PR: draft only, opened for review, not merged.
- Test results: only actually executed commands are reported above.

## 7. Acceptance decision (to be completed by human)

- [ ] Evidence in sections 1–4 reviewed
- [ ] Runtime trigger test completed in at least one host
- [ ] Documentation and versioning approved
- [ ] External directory updates approved
- [ ] PR approved and merged
- [ ] Only then: decide whether to archive upstream
