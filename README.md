# Iterative Retrieval Skill

Progressively retrieve and refine context for multi-agent coding workflows.

## What It Does

`iterative-retrieval` solves a common subagent problem: an agent often does not know which files, terms, or patterns matter until after it has already started looking.

Instead of guessing once, this skill uses a short retrieval loop:

1. **Dispatch** a broad search.
2. **Evaluate** relevance and missing context.
3. **Refine** keywords, paths, and exclusions.
4. **Loop** up to three cycles, then proceed with the best evidence.

## Use It For

- Finding the right files before assigning work to a subagent.
- Debugging unfamiliar codebases.
- Planning feature work where naming conventions are unknown.
- Avoiding overloading a subagent with irrelevant context.

## Core Pattern

```text
DISPATCH -> EVALUATE -> REFINE -> LOOP
```

The loop stops when the retrieved context is good enough, not when every possible file has been read.

## Install

Place or symlink this directory into a supported skill directory, such as:

```text
~/.agents/skills/iterative-retrieval
~/.claude/skills/iterative-retrieval
~/.codex/skills/iterative-retrieval
~/.config/opencode/skills/iterative-retrieval
```

## License

MIT. See [LICENSE](LICENSE).
