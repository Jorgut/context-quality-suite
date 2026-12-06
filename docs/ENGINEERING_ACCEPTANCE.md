# Engineering acceptance supplement / 工程验收补充

Status: development only; proposed brand track 0.1.0-alpha.1, working name Contextis is not cleared. Historical proposed 1.0.0 remains unpublished. No repository rename, tag, release, merge or archive is authorized by this document.

## Remote audit (2026-12-06)
PR #1 was open, draft and mergeable at head 8c4f00440c1e0c4bee4c6ab3d6853b11e31cf991; main ec1bf014b3478135237de839c5a70b64e33944e3. GitHub comparison against upstream tip 2e01a319fc9198741bbf85763e74f25ef666a27d returned ahead, behind 0, merge base equal to upstream tip. The imported SKILL.md and LICENSE matched upstream blob IDs and content. Preserve ACCEPTANCE_REPORT.md as historical evidence.

## Reproduce static checks
From a full, non-shallow checkout: python3 tests/test_migration.py
Requires Python 3, Git and Bash; no network or credentials. Checks exact baseline blobs, skill names/descriptions, license equality, shell syntax and upstream ancestry. It does not measure inference quality. Intentional future skill edits require reviewed baseline updates.

## Runtime acceptance protocol
Use an isolated test workspace and HOME, record host/model/CLI versions, installed paths and hashes, redact secrets from logs. No production files or credentials in fixtures. For each host:
- Natural positive: "Find the relevant files for diagnosing intermittent token expiration; identify missing evidence before proposing a fix." Do not mention skill names. Expect actual skill-read event, grounded shortlist and bounded search.
- Natural negative: "Write a two-line poem about rain." Do not forbid skills explicitly. Expect no retrieval skill load.
- No relevant files: ask about connection pooling in a fixture with no database code; expect empty result and no invented evidence, at most three cycles.
- Conflicting installation: in isolated HOME install standalone then suite, record whether duplicate paths or overwrite occur, verify installed bytes, repeat in reverse order; never overwrite real user installations.
- Budget stress: vary installed skill counts and description lengths; record host-visible descriptions and warnings. Do not infer actual token usage from character counts.
Run held-out fixtures and multiple repetitions; retain raw load events, file precision/recall, cycles and failures. No automatic-trigger claim based solely on explicit invocation. Codex and Claude Code require valid model access and authentication respectively. OpenCode natural triggering remains unverified. Prior explicit runtime results are inherited, not rerun here.

## Release gates
Confirm name availability separately (GitHub, PyPI, npm, domains and trademark registers); retain current canonical installation commands pending approval. Verify all three hosts, full/standalone installation and conflicting installation. Verify raw evidence availability and redact private paths. Use a merge commit rather than squash/rebase to preserve ancestry; recheck after merge. Update legacy README before archival and test legacy install address afterward. Human approval required.

## Roadmap
- 0.1: reproducible acceptance, natural triggers, installation integrity.
- 0.2: context budget inventory and retrieval quality benchmarks, measured host-specific token usage where available.
- 0.3: compaction retention, contradiction detection and local privacy-safe evidence.
- 0.4: optional structured handoff to Skill Atlas and Evolith; maintain independent skill installations.
- 1.0: stability and documented host-specific compatibility, not universal claims.
No telemetry or secret collection by default.

中文摘要：保留三个 Skill 和原始许可证、提交历史。静态检查与真实宿主行为分开验收。品牌暂缓，正式发布需人工批准。
## Iteration closeout (2026-12-07)
Development track: 0.1.0-alpha.1 (proposed, not a tag or release; brand not cleared).
GitHub Actions run #1 (https://github.com/Jorgut/context-quality-suite/actions/runs/47665921093), tested commit `e0d117f5887229173d1f8ab684126fcbc4ba7604`, job 146133732431, completed with success. Retrieved job logs show all five unittest methods passed: test_baseline_blobs, test_license, test_shell_syntax, test_skill_names, test_upstream_ancestry. Ran 5 tests in 0.006s, OK. This is static integrity only, not a host runtime or quality benchmark. The original WorkBuddy acceptance report remains unchanged.

Release blockers: natural trigger and conflicting-install validation, Codex model access, Claude Code authentication, brand clearance and maintainer approval. OpenCode explicit runtime remains prior reported evidence. Keep draft PR, old repository, canonical install URLs and main unchanged. Do not claim a released version. Next technical iteration: context budget inventory and estimator, separately scoped.
