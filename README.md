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
- \`.github/workflows/skillhub-publish.yml\`：仅手动触发的 SkillHub 发布工作流。
- \`LICENSE\`：MIT 许可证。
- \`CHANGELOG.md\`：版本变更记录。

## SkillHub 正式发布（无需本地安装 CLI）

本仓库提供 GitHub Actions 手动发布流程。普通 push、pull request 和 tag 不会触发正式发布。

### 一次性准备

1. 登录 [SkillHub](https://skillhub.cn/) 并完成个人实名认证。
2. 在 SkillHub 个人中心 → API keys 创建 API Token。
3. 打开 GitHub 仓库 Settings → Secrets and variables → Actions。
4. 新建 Repository secret，名称必须是 \`SKILLHUB_API_TOKEN\`，值填 SkillHub API Token。

不要把 Token 提交到仓库、写入文件或粘贴到聊天中。

### 提交正式发布

1. 打开 GitHub 仓库的 Actions。
2. 选择 **Publish Prompt Optimizer to SkillHub**。
3. 点击 **Run workflow**。
4. 首次可先选择 \`NO\`，只运行 SkillHub dry-run 预检。
5. 预检通过后，再次运行并将 \`confirm_publish\` 设为 \`YES\`，填写 changelog。
6. 工作流会登录 SkillHub、核对当前账号并提交审核。

发布提交成功通常显示 \`pending_review\`。这代表已提交审核，不代表已审核通过或已公开上架。最终状态请在 SkillHub 个人中心的「我的 Skill」查看。

### 后续版本更新

修改 Skill 后，保持 slug \`prompt-optimizer-limax0524\` 不变，递增 SKILL.md 和 Codex plugin.json 中的版本号，更新 CHANGELOG，再手动运行同一个工作流。无需在本地安装或运行 SkillHub CLI。

## Codex 安装

本仓库提供 Codex Git-backed marketplace。先添加市场：

\`\`\`bash
codex plugin marketplace add limax0524/prompt-optimizer-skill --ref main --sparse .agents/plugins --sparse plugins
\`\`\`

随后在支持插件目录的 Codex/ChatGPT 桌面客户端中打开 Plugins Directory，选择 Prompt Optimizer marketplace 并安装 prompt-optimizer。若使用纯 Codex Skill 目录，也可将 \`skill/prompt-optimizer/\` 复制到 \`~/.codex/skills/prompt-optimizer/\`。

官方说明：https://developers.openai.com/plugins/build/plugins

## WorkBuddy 安装

SkillHub 审核通过并公开后，在 WorkBuddy 中打开「专家·技能·连接器 → 技能 → SkillHub」，搜索「通用提示词优化器」或 slug \`prompt-optimizer-limax0524\`，然后安装。

如需通过本地目录导入，可从仓库下载并解压，将 \`skill/prompt-optimizer/\` 作为 Skill 文件夹导入 WorkBuddy。

## 更新原则

- GitHub 是源码维护位置。
- Codex Git marketplace 指向 main 分支；更新后可刷新 marketplace 获取新版本。
- SkillHub 版本必须通过上述手动工作流再次提交审核；GitHub 更新不会自动改变 SkillHub 上架版本。
- 发布新版本时保持 slug 不变并递增版本号。

## 当前发布状态

- GitHub：公开仓库，源码与平台清单已提交。
- SkillHub：尚未正式提交审核；需要先配置 GitHub Actions secret \`SKILLHUB_API_TOKEN\`，再手动运行发布工作流。
- Codex：仓库清单已提供，仍需在目标客户端完成安装验证。
- WorkBuddy：待 SkillHub 审核通过后验证市场搜索与安装。
