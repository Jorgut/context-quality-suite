# Context Quality Suite

Tools for maintaining high-quality AI context in coding sessions — compaction, retrieval, verification, and evaluation.

Version: **1.0.0** (see [CHANGELOG.md](CHANGELOG.md) and [VERSIONING.md](VERSIONING.md)).

## Skills

| Skill | Description |
|---|---|
| **strategic-compact** | Manual context compaction at logical intervals to preserve context through task phases |
| **iterative-retrieval** | Progressive context refinement pattern for solving the subagent context problem |
| **eval-harness** | Formal eval-driven development (EDD) framework for AI coding sessions |

## Install

Install one skill without loading the others:

```bash
# iterative-retrieval only — works with Codex, Claude Code, and OpenCode
npx -y skills add Jorgut/context-quality-suite --skill iterative-retrieval
```

Install all three skills:

```bash
npx -y skills add Jorgut/context-quality-suite --skill '*'
```

Manual symlink option used by the original suite README (example: OpenCode, `eval-harness`):

```bash
ln -s "$PWD/skills/eval-harness" ~/.config/opencode/skills/
```

For manual installation, each directory under `skills/` is self-contained and can be symlinked or copied into any supported host skill directory. `iterative-retrieval` has its own [README](skills/iterative-retrieval/README.md), [LICENSE](skills/iterative-retrieval/LICENSE), and unchanged `SKILL.md`; it remains independently installable and independently triggerable by its `name` frontmatter.

## Compatibility

Verified with `skills` CLI on 2026-12-06 using a temporary HOME:

- Codex: `~/.agents/skills/iterative-retrieval`
- Claude Code: `~/.claude/skills/iterative-retrieval`
- OpenCode: `~/.agents/skills/iterative-retrieval`

All installed copies retain the same `SKILL.md` SHA-256 (`e290830b...`) and valid frontmatter (`name: iterative-retrieval`).

## Migration

`Jorgut/iterative-retrieval-skill` is the historical upstream. Its full Git history, authorship, license, and README are preserved in this repository via a subtree merge. See [MIGRATION.md](MIGRATION.md) for users and maintainers. The original repository is **not deleted or archived** and this branch is **not merged** until real tests and human acceptance are complete.

## License

MIT. The imported skill also retains its original MIT license at [skills/iterative-retrieval/LICENSE](skills/iterative-retrieval/LICENSE).
