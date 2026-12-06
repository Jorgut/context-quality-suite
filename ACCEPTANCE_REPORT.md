# Context Quality Suite V1.0.0 — Final Acceptance Report

Date: 2026-12-06
Scope: `Jorgut/iterative-retrieval-skill` → `Jorgut/context-quality-suite`
Branch: `consolidation/iterative-retrieval-v1`
PR: https://github.com/Jorgut/context-quality-suite/pull/1 (draft, open)
Status: **evidence complete; awaiting human acceptance. Not merged, not released, upstream not archived.**

---

## 1. Remote branch, PR, commit SHAs, and Git ancestry

All values below were read back from GitHub/local Git on 2026-12-06.

| Item | Verified value |
|---|---|
| Branch HEAD at verification time (2026-12-06, before this report was committed) | `d37e2e0abdb81d66f8627d35ffb0f17d1d572e8d`, local and remote identical |
| PR #1 state | `OPEN`, `isDraft: true`, `mergeable: MERGEABLE`, base `main`, head `consolidation/iterative-retrieval-v1` |
| Documentation commit | `af7d3648dcb46a0678bffcdfeb5bb397be6c0edf` landed this report and the bilingual docs via the GitHub Git Data API (the sandbox blocked local git lock cleanup); this report-update commit is the current branch HEAD |
| `origin/main` | `ec1bf014b3478135237de839c5a70b64e33944e3` (unchanged) |
| Merge commit | `b0b127728cee95e9887b84f942cd8d8b2d847bf9` |
| Source commit 1 | `f2c0331fe4e6fd77ded55336334d4cf4192297fa` — jorgut <archintera@outlook.com>, 2026-07-24 |
| Source commit 2 | `c1b5f654db97a167d92ffd9903ce67033d440809` — jorgut <archintera@outlook.com>, 2026-07-24 |
| Source commit 3 | `2e01a319fc9198741bbf85763e74f25ef666a27d` — jorgut <archintera@outlook.com>, 2026-08-15 |

Commands and results:

```text
$ gh pr view 1 --json number,state,isDraft,title,url,baseRefName,headRefName,headRefOid,mergeable
{"baseRefName":"main","headRefName":"consolidation/iterative-retrieval-v1",
 "headRefOid":"d37e2e0abdb81d66f8627d35ffb0f17d1d572e8d","isDraft":true,
 "mergeable":"MERGEABLE","number":1,"state":"OPEN", ...}

$ git rev-parse HEAD origin/consolidation/iterative-retrieval-v1
d37e2e0abdb81d66f8627d35ffb0f17d1d572e8d
d37e2e0abdb81d66f8627d35ffb0f17d1d572e8d

$ git merge-base --is-ancestor <commit> consolidation/iterative-retrieval-v1
f2c0331: ANCESTOR ✓
c1b5f65: ANCESTOR ✓
2e01a31: ANCESTOR ✓

$ git log --format='%h | %an <%ae> | %ad | %s' --date=short upstream-ir/main
2e01a31 | jorgut <archintera@outlook.com> | 2026-08-15 | Improve README tutorial
c1b5f65 | jorgut <archintera@outlook.com> | 2026-07-24 | Add README
f2c0331 | jorgut <archintera@outlook.com> | 2026-07-24 | Initial commit: Iterative Retrieval Pattern skill for Claude Code
```

Result: **PASS** — all three upstream commits are real ancestors of the PR branch, with original author, email, date, and messages preserved.

---

## 2. Byte-level comparison and base implementation decision

```text
$ shasum -a 256 target/skills/iterative-retrieval/SKILL.md source/SKILL.md
e290830bf6f82b51bf79eff744c4a10e723d15fe042e9d566bb212ea2b3fb941  (both)

$ shasum -a 256 target/LICENSE source/LICENSE
7a751ccc979e5bc1475051f1ff342ebaee41e319113bfdd77d0f4ee751352dcc  (both)
```

Neither implementation is more advanced in skill behavior: `SKILL.md` is byte-identical. The suite is the designated target and already hosts three skills, so it is the base. The standalone source contributes its richer README, three commits of history, and its original license copy. No `SKILL.md` was edited in this work.

---

## 3. Real host runtime tests

Real CLIs were invoked non-interactively on 2026-12-06 in an isolated fixture at
`consolidation/host-runtime-test/` containing four small TypeScript files (`auth.ts`, `tokens.ts`, `session-manager.ts`, `notes.ts`).

### 3.1 Host availability

```text
$ command -v codex claude opencode; each --version
codex     /opt/homebrew/bin/codex        codex-cli 0.164.0
claude    /Users/aj/.local/bin/claude    2.1.268 (Claude Code)
opencode  /opt/homebrew/bin/opencode     1.19.5
```

### 3.2 OpenCode — PASS (full recognition → load → trigger → execution)

```text
$ opencode run -m opencode/deepseek-v4.1-flash-free --format json \
  "Use the iterative-retrieval skill to figure out which of the files in src/ are relevant to fixing a token expiry bug. Follow the skill's phases and tell me the final file list."
```

Observed in the JSON event stream:

- `tool="read"` with `filePath=".../consolidation/.claude/skills/iterative-retrieval/SKILL.md"`, state `completed` — the skill file was actually loaded by the host.
- `Phase 1 — DISPATCH: broad keyword sweep over src/**.`
- `Phase 2 — EVALUATE: all 4 files read in full. notes.ts is "shopping list" — irrelevant.`
- `Refined grep hit a zsh glob issue — rerunning with quoted patterns.` (REFINE)
- `Iterative-retrieval complete — 2 cycles, stopped because cycle 2 found nothing new.`

Final model output (verbatim):

```text
[✓] Phase 1 DISPATCH: enumerate src/ candidates and grep token/auth/expiry/refresh/jwt keywords
[✓] Phase 2 EVALUATE: read candidates and score relevance 0-1 for token-expiry bug, noting gaps
[✓] Phase 3 REFINE: update patterns/keywords from discovered terminology and exclusions
[✓] Phase 4 LOOP: run refined searches until >=3 high-relevance files or 3 cycles; report final file set

Rank 1 src/auth.ts 0.85; Rank 2 src/tokens.ts 0.80; Rank 3 src/session-manager.ts 0.70
Excluded: src/notes.ts (score 0.0)
DISPATCH: 4 files; keyword grep hit 3
EVALUATE: read all 4; gap: no time/expiry metadata anywhere
REFINE: re-searched repo for time/expiry terminology and callers; zero expiry logic
LOOP: stop condition met on cycle 2 — 3 high-relevance files, no critical gaps; no third cycle needed
```

Evidence: `host-runtime-test/evidence/opencode-positive-trigger.txt` (raw JSON event stream also captured under `host-runtime-test/evidence/`).

### 3.3 Codex — NOT VERIFIED (runtime trigger)

The CLI is installed and reaches the API, but no model in the account's accessible catalog could be used:

```text
$ codex exec -s read-only --skip-git-repo-check "Reply with exactly: CODEX_OK"
model: gpt-6.2-sol   (from ~/.codex/config.toml)
ERROR 400: "The 'gpt-6.2-sol' model is not supported when using Codex with a ChatGPT account."
$ codex exec ... -m gpt-5-codex "...";  $ codex exec ... -m gpt-5 "..."
ERROR 400: model_not_found / model_not_in_accessible_catalog (both overrides)
```

A relevant observation, not a pass: during the `gpt-5` attempt Codex printed
`warning: Exceeded skills context budget. All skill descriptions were removed and 33 additional skills were not included in the model-visible skills list.`
This shows skills are scanned in this environment, but with 33+ installed skills the descriptions can be dropped before the model sees them. That is a genuine host-level risk to trigger reliability, reported here rather than hidden.

Runtime recognition/loading/triggering/execution in Codex: **UNVERIFIED**. Requires a model valid for this account, and ideally a reduced skill set.

### 3.4 Claude Code — NOT VERIFIED (runtime trigger)

```text
$ claude -p "Reply with exactly: CLAUDE_OK"
Failed to authenticate: OAuth session expired and could not be refreshed
$ claude auth status
Brokered program policy check unavailable   (exit 13)
```

Runtime recognition/loading/triggering/execution in Claude Code: **UNVERIFIED**. Requires re-authentication by the user.

---

## 4. Regression tests (positive, negative, loop, boundary)

All four were executed in OpenCode with real inference on 2026-12-06.

| Test | Command (abbreviated) | Result | Evidence |
|---|---|---|---|
| Positive trigger | `opencode run ... "Use the iterative-retrieval skill to ... token expiry bug"` | **PASS** — skill loaded, 4 phases, 2 cycles, correct 3-file shortlist | `opencode-positive-trigger.txt` |
| Negative trigger | `opencode run ... "write a two-line haiku about rain. Do not use any skills."` | **PASS** — `grep -c iterative-retrieval` → `0`; skill-read events → `0` | `opencode-negative-trigger.txt` / `.json` |
| Retrieval loop | included in positive test | **PASS** — DISPATCH→EVALUATE→REFINE→LOOP, stopped at cycle 2 on early condition | `opencode-positive-trigger.txt` |
| Boundary: no relevant candidates | `opencode run ... "Use the iterative-retrieval skill ... database connection pooling bug"` over a fixture with no DB code | **PASS** — exhausted all 3 cycles and returned an empty set, matching the SKILL.md loop; model quoted the loop verbatim | `opencode-boundary.txt` / `.json` |

Boundary verbatim:

```text
"Outcome: this workspace has no database/connection-pooling code at all, so the skill never reached its stop condition — it exhausted all 3 cycles and returned an empty set."
"With zero candidates above the threshold, highRelevance is [] on every pass, so the early-return can never fire."
```

Note: sandbox-level cleanup file-deletes attempted by unrelated OpenCode plugins were blocked; exit code was `0` and the test outputs were unaffected.

---

## 5. Other two skills unaffected

```text
$ shasum -a 256 (repository vs installed copies, isolated HOME)
strategic-compact  313da4289a757c1c560705a4a7f49c36c838c337124d0c55f3022491227d86cd (identical)
eval-harness       a899922449ecf8bd99ce51869f7efc89aad07772ab978219a54409d28a69dfff (identical)
iterative-retrieval e290830bf6f82b51bf79eff744c4a10e723d15fe042e9d566bb212ea2b3fb941 (identical)
```

```text
$ opencode run -m opencode/deepseek-v4.1-flash-free --format json \
  "In one short paragraph each: (1) What does the strategic-compact skill recommend? (2) What does the eval-harness skill recommend? Read both skill files from the available skills to answer."
```

Observed: both skill files were read by the host (`name: strategic-compact`, `name: eval-harness` frontmatter visible in the event stream) and both were summarized correctly. Evidence: `opencode-other-skills.txt` / `.json`.
Also: `bash -n skills/strategic-compact/suggest-compact.sh` → passed; skill names across the suite are unique (3).

Result: **PASS** for recognition/loading/content integrity. Full behavioral runtime tests for these two skills were not part of this migration scope and were not performed.

---

## 6. Full install vs standalone install compatibility

`skills` CLI version: `1.10.1`. Installs used a temporary `HOME` and the local checkout `./target`.

### Standalone (`--skill iterative-retrieval`), all three hosts — PASS

```text
$ HOME=$TESTHOME npx --yes skills@latest add ./target --skill iterative-retrieval -g --agent <codex|claude-code|opencode> -y
● Selected 1 skill: iterative-retrieval
✓ iterative-retrieval (copied) → ~/.agents/skills/iterative-retrieval   (codex, opencode)
✓ iterative-retrieval (copied) → ~/.claude/skills/iterative-retrieval  (claude-code)
Done!
```

### Full (`--skill '*'`), all three skills, two hosts — PASS

```text
$ HOME=$TESTHOME2 npx --yes skills@latest add ./target --skill '*' -g --agent codex -y
✓ eval-harness / ✓ iterative-retrieval / ✓ strategic-compact   Done!

$ HOME=$TESTHOME2 npx --yes skills@latest add ./target --skill '*' -g --agent claude-code -y
✓ eval-harness / ✓ iterative-retrieval / ✓ strategic-compact   Done!
```

Installed hashes matched repository hashes for all three skills in both `.agents/skills` and `.claude/skills`.

### NOT VERIFIED

- The OpenCode full-install (`--skill '*'`) CLI invocation was terminated by the sandbox before it printed its own result. However, its target directory `~/.agents/skills/` was populated with all three skills at matching hashes by the Codex full-install in the same isolated HOME, so file-level compatibility for OpenCode is PASS while the host-specific CLI output is **UNVERIFIED**.
- No reinstall over an existing conflicting install was tested.

Evidence: `evidence/final-install-verification.txt`, `evidence/full-install-home.txt`.

---

## 7. Old install address after archival — NOT VERIFIED (archival has not happened)

Archival is explicitly deferred until after human approval, so post-archival availability cannot be tested yet. Current state was verified:

```text
$ git ls-remote https://github.com/Jorgut/iterative-retrieval-skill.git HEAD
2e01a319fc9198741bbf85763e74f25ef666a27d HEAD

$ curl -s -o /dev/null -w "HTTP %{http_code}" https://github.com/Jorgut/iterative-retrieval-skill
HTTP 200
GitHub API: archived=False, pushed_at=2026-08-15T04:28:06Z

$ npx --yes skills@latest add Jorgut/iterative-retrieval-skill --list
◇ Found 1 skill — iterative-retrieval (same description)
```

External directories checked on 2026-12-06:

| Directory | URL | Status | Action available |
|---|---|---|---|
| AgentsCLI Marketplace | `https://marketplace.agentscli.com/items/jorgut-context-quality-suite-iterative-retrieval` | **Already correct** — shows suite path and `npx -y skills add Jorgut/context-quality-suite --skill iterative-retrieval` | None needed |
| opencue/cuecards | `https://github.com/opencue/cuecards/blob/main/docs/discovered/skills/jorgut-iterative-retrieval-skill.md` | **Stale** — auto-generated, still shows old repo and `cue skills add Jorgut/iterative-retrieval-skill --profile core` | Author opt-out: add a marker to the source README; the generator says "if you'd rather we don't list this skill, add to your README and we'll skip it permanently" |
| Skills Directory | `https://www.skillsdirectory.com/skills/opencue-jorgut-iterative-retrieval-skill` | **Stale** — mirrors the cuecards entry (old repo) | Resolves after upstream cuecards entry is updated/delisted |
| `skillsdirectory.com/skills/iterative-retrieval-skill` | — | 404 (route not found) | None |
| `skills.sh/Jorgut/...` | — | 404 via WebFetch; `skills` CLI resolves both repositories | None |

These third-party pages cannot be edited by this branch. The exact URLs, current status, and the cuecards opt-out instruction are recorded in `MIGRATION.md` as post-acceptance maintainer actions. **No external directory was modified.**

---

## 8. Documentation and versioning updated in this branch

- `README.md` (English) and `README.zh-CN.md` (Chinese)
- `CHANGELOG.md` — 1.0.0 entry with verified/unverified split
- `VERSIONING.md` — release criteria and tag policy
- `MIGRATION.md` — commands, host paths, external directory status, opt-out note
- `skills/iterative-retrieval/README.md` — canonical install command
- `ACCEPTANCE_REPORT.md` — this report

---

## 9. Summary of verification status

| Area | Status |
|---|---|
| Remote branch / PR / SHAs / ancestry / attribution | PASS |
| Byte-identical `SKILL.md` and `LICENSE` | PASS |
| OpenCode recognition, load, trigger, full execution | PASS |
| Positive / negative / loop / boundary regression | PASS (OpenCode) |
| Other two skills load and hash integrity | PASS |
| Standalone install (3 hosts) | PASS |
| Full install (Codex, Claude Code; file level for OpenCode) | PASS |
| Codex runtime trigger | **NOT VERIFIED** — no accessible model |
| Claude Code runtime trigger | **NOT VERIFIED** — OAuth expired |
| Post-archival old-address behavior | **NOT VERIFIED** — archival deferred |
| External directory delisting/redirect | **NOT PERFORMED** — third-party, post-acceptance |
| Human acceptance | PENDING |

---

## 10. Safety status

- Original repository: **not deleted, not archived, untouched** (verified `archived=False`, HTTP 200).
- `main`: **not merged** (`origin/main` still `ec1bf01`).
- PR #1: **draft, open** — no merge performed.
- Version: **proposed 1.0.0 only** — no tag or release published.
- All results above are from commands actually executed; unverified items are labelled as such.

## 11. Human acceptance decision

- [ ] Evidence in sections 1–8 reviewed
- [ ] Codex runtime trigger re-run with an account-valid model
- [ ] Claude Code runtime trigger re-run after re-authentication
- [ ] OpenCode evidence accepted
- [ ] Documentation and versioning approved
- [ ] External directory actions approved
- [ ] PR approved and merged
- [ ] Only then: decide whether to archive upstream and re-check the old address
