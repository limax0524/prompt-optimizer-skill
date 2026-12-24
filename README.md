# Prompt Optimizer｜通用提示词优化器

**版本：** 1.0.0  
**作者：** [@limax0524](https://github.com/limax0524)  
**许可证：** MIT  
**仓库：** https://github.com/limax0524/prompt-optimizer-skill

将自然语言想法、项目需求或现有提示词，优化为准确、完整、可执行、可验收、可复用的专业提示词。默认只优化提示词，不执行提示词中描述的项目任务。

## 功能

- 六要素框架：Role、Goal、Context、Input、Constraints、Output。
- 根据任务复杂度决定提示词结构，不对简单任务过度设计。
- 复杂项目拆解：工作包、依赖、阶段检查点和验收标准。
- 识别歧义、逻辑冲突、未确认假设、权限与安全风险。
- 生成可独立复制到不同 Agent 使用的提示词。

## 仓库结构

- \`skill/prompt-optimizer/\`：SkillHub 发布源目录，根目录包含 SKILL.md。
- \`plugins/prompt-optimizer/\`：Codex 插件包。
- \`.agents/plugins/marketplace.json\`：Git-backed Codex 插件市场。
- \`LICENSE\`：MIT 许可证。
- \`CHANGELOG.md\`：版本变更记录。

## SkillHub 发布

SkillHub 官方发布流程要求发布者完成账号实名认证并创建 API Token。Windows 用户按 SkillHub 官方指南使用 WSL。

官方指南：https://skillhub.cn/tutorials

SkillHub 源目录：\`skill/prompt-optimizer/\`

发布前先执行预检：

\`\`\`bash
skillhub publish skill/prompt-optimizer --dry-run
\`\`\`

预检通过后，发布者在已登录的本地终端执行：

\`\`\`bash
skillhub publish skill/prompt-optimizer --changelog "首次发布"
\`\`\`

正式提交后通常先进入审核状态；提交成功不等于审核通过或已公开上架。请在 SkillHub 个人中心的「我的 Skill」查看审核结果。

**重要：** 不要把 SkillHub API Token 提交到 GitHub、写入仓库文件或粘贴到聊天中。

## Codex 安装

本仓库提供 Codex Git-backed marketplace。按 Codex 官方文档，先添加市场：

\`\`\`bash
codex plugin marketplace add limax0524/prompt-optimizer-skill --ref main --sparse .agents/plugins --sparse plugins
\`\`\`

随后在支持插件目录的 Codex/ChatGPT 桌面客户端中打开 Plugins Directory，选择 Prompt Optimizer marketplace 并安装 prompt-optimizer。若使用纯 Codex Skill 目录，也可将 \`skill/prompt-optimizer/\` 复制到 \`~/.codex/skills/prompt-optimizer/\`。

官方说明：https://developers.openai.com/plugins/build/plugins

## WorkBuddy 安装

SkillHub 审核通过并公开后，在 WorkBuddy 中打开「专家·技能·连接器 → 技能 → SkillHub」，搜索「通用提示词优化器」或 slug \`prompt-optimizer-limax0524\)，然后安装。

如需通过本地目录导入，可从仓库下载并解压，将 \`skill/prompt-optimizer/\` 作为 Skill 文件夹导入 WorkBuddy。

## 更新原则

- GitHub 是源码维护位置。
- SkillHub 版本需要在源码更新后，使用已认证的 SkillHub 发布身份再次提交审核。
- GitHub 更新不会自动把新版本发布到 SkillHub；除非另行配置并验证发布自动化，否则每次发布都需要执行 SkillHub 发布流程。
- 发布新版本时保持 slug 不变并递增 version，同时更新 CHANGELOG。

## 当前发布状态

- GitHub：公开仓库。
- SkillHub：尚未提交正式审核；需完成发布者实名与本地 CLI 登录，并通过 dry-run 后提交。
- Codex：仓库清单已提供，仍需在目标客户端完成安装验证。
- WorkBuddy：待 SkillHub 审核通过后验证市场搜索与安装。

