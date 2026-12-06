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

## Example Prompt

```text
Use iterative-retrieval to find the files related to PDF export before assigning implementation work.
Start broad, refine the query after each pass, and report which files are actually relevant.
```

Expected agent behavior:

1. Search broadly for likely names, paths, and symbols.
2. Read only the strongest matches.
3. Refine with newly discovered terms.
4. Stop after enough evidence, usually within three loops.
5. Pass a compact, sourced context packet to the next worker or implementation step.

## Install

Place or symlink this directory into a supported skill directory, such as:

```text
~/.agents/skills/iterative-retrieval
~/.claude/skills/iterative-retrieval
~/.codex/skills/iterative-retrieval
~/.config/opencode/skills/iterative-retrieval
```

Or install this skill independently from the consolidated repository:

```bash
npx -y skills add Jorgut/context-quality-suite --skill iterative-retrieval
```

The former standalone command (`npx skills add Jorgut/iterative-retrieval-skill`) remains available only while the historical upstream repository is still published. It has not been deleted or archived as part of this migration.

## Boundaries

- Do not use this to read an entire repository by default.
- Do not send a subagent vague context like "look around"; send the refined file list and why each file matters.
- If the first search already finds exact evidence, stop instead of looping mechanically.

## License

MIT. See [LICENSE](LICENSE).
