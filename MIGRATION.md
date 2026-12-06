# Migration: `Jorgut/iterative-retrieval-skill` → `Jorgut/context-quality-suite`

Status: **draft on a local branch**. Not merged, not pushed, not accepted. The upstream repository remains published and untouched.

## Evidence for the base implementation

The two `SKILL.md` files are byte-identical:

```text
e290830bf6f82b51bf79eff744c4a10e723d15fe042e9d566bb212ea2b3fb941  skills/iterative-retrieval/SKILL.md (suite)
e290830bf6f82b51bf79eff744c4a10e723d15fe042e9d566bb212ea2b3fb941  SKILL.md (standalone source)
```

Therefore, neither implementation is more advanced in skill behavior. The suite was selected as the destination because the task designates it as the target repository and it already carries the identical skill plus two sibling skills. The standalone source contributes unique documentation, three commits of history, and its original license file.

## Duplicates, unique content, and differences

| Area | Suite before merge | Standalone source | Resolution |
|---|---|---|---|
| `SKILL.md` | 202 lines, identical hash | 202 lines, identical hash | No content change; suite copy retained |
| README | 22 lines, suite overview | 71 lines, tutorial + install paths + boundaries | Imported under `skills/iterative-retrieval/README.md`; install command updated |
| LICENSE | MIT, identical hash | MIT, identical hash | Both retained; upstream copy under skill directory |
| `.gitignore` | Suite-level | Skill-level | Imported under skill directory |
| Git history | 1 commit (2026-07-22) | 3 commits (2026-07-24 → 2026-08-15) | Subtree merge preserves all upstream commits and authors |
| Tests | None | None | No test suite existed in either repository |
| Version spec | None | None | `VERSIONING.md` added |

## What users must change

If you installed from the standalone repository:

```bash
# Old command (still works while upstream remains published)
npx -y skills add Jorgut/iterative-retrieval-skill

# New canonical command
npx -y skills add Jorgut/context-quality-suite --skill iterative-retrieval
```

No changes are needed to prompts or triggers. The `name: iterative-retrieval` frontmatter and `SKILL.md` body are unchanged.

Manual paths remain valid. In CLI-based installs observed on 2026-12-06, Codex and OpenCode both use `~/.agents/skills/iterative-retrieval`, while Claude Code uses `~/.claude/skills/iterative-retrieval`.

## Maintainer checklist after acceptance

1. Run real skill triggering tests inside Codex, Claude Code, and OpenCode sessions.
2. Obtain explicit human acceptance of the migration report.
3. Push branch `consolidation/iterative-retrieval-v1` and open the independent PR.
4. Merge the PR only after review.
5. Then decide whether to archive the upstream repository and update external directories.
6. External references found: `marketplace.agentscli.com` already lists the suite path; `skillsdirectory.com` and `opencue/cuecards` still list the standalone repository. These are not modified by this branch.
