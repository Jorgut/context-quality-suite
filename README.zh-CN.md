# Context Quality Suite（上下文质量套件）

用于编码会话中维护高质量 AI 上下文的工具集——压缩、检索、验证与评估。

版本：**1.0.0（提案，待人工验收）**——见 [CHANGELOG.md](CHANGELOG.md)、[VERSIONING.md](VERSIONING.md) 以及[最终验收报告](ACCEPTANCE_REPORT.md)。

English README: [README.md](README.md)。

## 技能

| 技能 | 说明 |
|---|---|
| **strategic-compact** | 在任务阶段的合理节点手动压缩上下文，避免随意自动压缩 |
| **iterative-retrieval** | 渐进式优化上下文检索，解决子代理上下文问题 |
| **eval-harness** | 面向 AI 编码会话的正式评估驱动开发（EDD）框架 |

## 安装

只安装一个技能，不加载其他技能：

```bash
# 仅 iterative-retrieval——适用于 Codex、Claude Code 和 OpenCode
npx -y skills add Jorgut/context-quality-suite --skill iterative-retrieval
```

安装全部三个技能：

```bash
npx -y skills add Jorgut/context-quality-suite --skill '*'
```

原套件 README 使用的手动软链接方式（示例：OpenCode 安装 `eval-harness`）：

```bash
ln -s "$PWD/skills/eval-harness" ~/.config/opencode/skills/
```

手动安装时，`skills/` 下每个目录都是自包含的，可软链接或复制到任意支持的宿主技能目录。`iterative-retrieval` 拥有独立的 [README](skills/iterative-retrieval/README.md)、[LICENSE](skills/iterative-retrieval/LICENSE) 和未改动的 `SKILL.md`；它仍可独立安装，并通过其 `name` frontmatter 独立触发。

## 兼容性证据（2026-12-06）

使用隔离 HOME 中的 `skills` CLI 1.10.1：

- 单独安装 `iterative-retrieval`：Codex（`~/.agents/skills/`）、Claude Code（`~/.claude/skills/`）、OpenCode（`~/.agents/skills/`）均通过。
- 全量安装三个技能：Codex 与 Claude Code 通过；OpenCode 在共享的 `.agents/skills` 路径下文件级结果通过（宿主专属 CLI 输出未验证）。
- 三个技能安装后的 `SKILL.md` 哈希均与仓库一致。

运行时技能执行（真实宿主非交互会话）：

- **OpenCode 1.19.5 — 通过**：技能文件被加载，随后执行 DISPATCH → EVALUATE → REFINE → LOOP，共 2 个循环；正向触发、反向触发、检索循环、无相关候选的边界测试全部通过。
- **Codex 0.164.0 — 未验证**：配置的模型 `gpt-6.2-sol` 以及测试的覆盖模型 `gpt-5-codex` / `gpt-5` 均不在该账户可访问的模型目录中。Codex 还提示 33 个额外技能描述超出了技能上下文预算。
- **Claude Code 2.1.268 — 未验证**：OAuth 会话过期且无法刷新。

完整命令、输出、SHA 与证据文件见[最终验收报告](ACCEPTANCE_REPORT.md)。

## 工程验收

[工程验收补充文档](docs/ENGINEERING_ACCEPTANCE.md)记录独立迁移回归检查、已验证 CI 证据和剩余宿主测试及品牌发布门槛。完整 Git 克隆中运行 `python3 tests/test_migration.py`。尚未发布新版本或正式更名。

## 迁移

`Jorgut/iterative-retrieval-skill` 是历史上游。其完整 Git 历史、作者信息、许可证和 README 已通过 subtree merge 保留在本仓库中。用户与维护者说明见 [MIGRATION.md](MIGRATION.md)。在人工验收完成前，原仓库**未删除、未归档**，本分支**未合并**。

## 许可证

MIT。导入的技能同时保留其原始 MIT 许可证：[skills/iterative-retrieval/LICENSE](skills/iterative-retrieval/LICENSE)。
