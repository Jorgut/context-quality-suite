# Migration: `Jorgut/iterative-retrieval-skill` → `Jorgut/context-quality-suite`

Status: **draft PR open; not merged, not released, upstream not archived.**

## Evidence for the base implementation

The two `SKILL.md` files are byte-identical:

```text
e290830bf6f82b51bf79eff744c4a10e723d15fe042e9d566bb212ea2b3fb941  skills/iterative-retrieval/SKILL.md (suite)
e290830bf6f82b51bf79eff744c4a10e723d15fe042e9d566bb212ea2b3fb941  SKILL.md (standalone source)
```

Therefore, neither implementation is more advanced in skill behavior. The suite is the designated destination and already carries the identical skill plus two sibling skills. The standalone source contributes unique documentation, three commits of history, and its original license file.

## Duplicates, unique content, and differences

| Area | Suite before merge | Standalone source | Resolution |
|---|---|---|---|
| `SKILL.md` | 202 lines, identical hash | 202 lines, identical hash | No content change; suite copy retained |
| README | 22 lines, suite overview | 71 lines, tutorial + install paths + boundaries | Imported under `skills/iterative-retrieval/README.md`; install command updated |
| LICENSE | MIT, identical hash | MIT, identical hash | Both retained; upstream copy under skill directory |
| `.gitignore` | Suite-level | Skill-level | Imported under skill directory |
| Git history | 1 commit (2026-07-22) | 3 commits (2026-07-24 → 2026-08-15) | Subtree merge preserves all upstream commits and authors |
| Tests | None | None | No pre-existing test suite existed; regression tests added to the acceptance report only |

## What users must change

If you installed from the standalone repository:

```bash
# Old command (still works while upstream remains published)
npx -y skills add Jorgut/iterative-retrieval-skill

# New canonical command
npx -y skills add Jorgut/context-quality-suite --skill iterative-retrieval
```

No changes are needed to prompts or triggers. The `name: iterative-retrieval` frontmatter and `SKILL.md` body are unchanged.

Manual paths remain valid. In CLI installs observed on 2026-12-06, Codex and OpenCode both use `~/.agents/skills/iterative-retrieval`, while Claude Code uses `~/.claude/skills/iterative-retrieval`.

## Verification state (2026-12-06)

See [ACCEPTANCE_REPORT.md](ACCEPTANCE_REPORT.md) for commands, outputs, SHAs, and evidence files.

- PASS: Git ancestry, authorship, byte equality, standalone install on three hosts, full install on Codex/Claude Code, OpenCode runtime recognition/loading/triggering/full execution, positive/negative/loop/boundary regression tests, and integrity of the other two skills.
- **NOT VERIFIED**: Codex runtime trigger (no model in the account's accessible catalog; `gpt-6.2-sol`, `gpt-5-codex`, `gpt-5` all rejected; Codex also warned that 33 extra skill descriptions exceeded the skills context budget), Claude Code runtime trigger (OAuth session expired), and post-archival availability of the old address (archival has not happened).

## External skill directories

Third-party directories are not editable by this branch. Status checked on 2026-12-06:

| Directory | URL | Status | Action |
|---|---|---|---|
| AgentsCLI Marketplace | https://marketplace.agentscli.com/items/jorgut-context-quality-suite-iterative-retrieval | Already correct: shows the suite path and `npx -y skills add Jorgut/context-quality-suite --skill iterative-retrieval` | None |
| opencue/cuecards | https://github.com/opencue/cuecards/blob/main/docs/discovered/skills/jorgut-iterative-retrieval-skill.md | Stale, auto-generated: still lists the old repo and `cue skills add Jorgut/iterative-retrieval-skill --profile core` | After acceptance, add the generator's opt-out marker to the source README. The page states: "if you'd rather we don't list this skill, add to your README and we'll skip it permanently." |
| Skills Directory | https://www.skillsdirectory.com/skills/opencue-jorgut-iterative-retrieval-skill | Stale: mirrors the cuecards entry | Should resolve after the cuecards entry is updated or delisted |
| Skills Directory (direct) | https://www.skillsdirectory.com/skills/iterative-retrieval-skill | 404, route not found | None |
| skills.sh | https://skills.sh/Jorgut/... | 404 via page fetch; the `skills` CLI still resolves both repositories | None |

No external directory was modified by this branch.

## Maintainer checklist after acceptance

1. Re-run Codex runtime triggering with a model valid for the account and, ideally, a reduced skill set so descriptions are not dropped by the skills context budget.
2. Re-authenticate Claude Code, then re-run runtime triggering.
3. Obtain explicit human acceptance of the final acceptance report.
4. Merge PR #1 only after review.
5. Publish version `v1.0.0` per [VERSIONING.md](VERSIONING.md).
6. Apply the cuecards opt-out marker and re-check the external directory entries.
7. Only then decide whether to archive upstream; after archival, re-check `git ls-remote`, the GitHub URL, and `npx skills add Jorgut/iterative-retrieval-skill --list` to confirm the old address behavior.
