# Context Quality Suite

Tools for maintaining high-quality AI context in coding sessions — compaction, retrieval, verification, and evaluation.

Version: **1.0.0 (proposed, pending human acceptance)** — see [CHANGELOG.md](CHANGELOG.md), [VERSIONING.md](VERSIONING.md), and the [Final Acceptance Report](ACCEPTANCE_REPORT.md).

中文说明见 [README.zh-CN.md](README.zh-CN.md)。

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

## Compatibility evidence (2026-12-06)

With `skills` CLI 1.10.1 in an isolated HOME:

- Standalone install of `iterative-retrieval`: PASS for Codex (`~/.agents/skills/`), Claude Code (`~/.claude/skills/`), and OpenCode (`~/.agents/skills/`).
- Full install of all three skills: PASS for Codex and Claude Code; OpenCode file-level result PASS in the shared `.agents/skills` path (host-specific CLI output not verified).
- Installed `SKILL.md` hashes matched repository hashes for all three skills.

Runtime skill execution (real non-interactive host sessions):

- **OpenCode 1.19.5 — PASS**: skill file loaded, then DISPATCH → EVALUATE → REFINE → LOOP executed over 2 cycles; positive trigger, negative trigger, retrieval loop, and no-relevant-candidates boundary tests all passed.
- **Codex 0.164.0 — NOT VERIFIED**: the configured model `gpt-6.2-sol` and tested overrides `gpt-5-codex` / `gpt-5` are not in the account's accessible model catalog. Codex also warned that 33 additional skill descriptions exceeded the skills context budget.
- **Claude Code 2.1.268 — NOT VERIFIED**: OAuth session expired and could not be refreshed.

Full commands, outputs, SHAs, and evidence files are in [ACCEPTANCE_REPORT.md](ACCEPTANCE_REPORT.md).

## Engineering acceptance

See [engineering acceptance](docs/ENGINEERING_ACCEPTANCE.md) for the independent migration regression checks, verified CI evidence and remaining runtime/brand release gates. Run `python3 tests/test_migration.py` in a full Git checkout. No new version or brand has been released.

## Migration

`Jorgut/iterative-retrieval-skill` is the historical upstream. Its full Git history, authorship, license, and README are preserved in this repository via a subtree merge. See [MIGRATION.md](MIGRATION.md) for users and maintainers. The original repository is **not deleted or archived** and this branch is **not merged** until human acceptance is complete.

## License

MIT. The imported skill also retains its original MIT license at [skills/iterative-retrieval/LICENSE](skills/iterative-retrieval/LICENSE).
