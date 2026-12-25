# Prompt Optimizer｜通用提示词优化器

**版本：** 1.1.0  
**作者：** [@limax0524](https://github.com/limax0524)  
**许可证：** MIT  
**仓库：** https://github.com/limax0524/prompt-optimizer-skill

将自然语言想法、项目需求或现有提示词，优化为准确、完整、可执行、可验收、可复用的专业提示词。默认只优化提示词，不执行提示词中描述的项目任务。

## 1. 统一维护结构

本仓库保留 SkillHub 发布渠道，并增加 ChatGPT 与 Codex 共用的 OpenAI portable plugin 包。

- **skill/prompt-optimizer/**：唯一核心源码，包含 SkillHub 元数据、SKILL.md 和参考资料。
- **plugins/prompt-optimizer/skills/prompt-optimizer/**：由同步脚本生成的插件副本，不要手工单独修改。
- **plugins/prompt-optimizer/plugin.json**：ChatGPT/Codex 共用的 portable plugin manifest。
- **.agents/plugins/marketplace.json**：Git-backed marketplace，用于本地发现和测试插件。
- **scripts/sync-skill.py**：将唯一核心源码同步到插件包，并同步插件版本号。
- **scripts/validate-package.py**：检查 SkillHub 与 OpenAI 包的内容、版本和市场配置。
- **scripts/build-plugin.py**：构建可提交到 OpenAI Plugins Directory 的 ZIP。
- **.github/workflows/validate-and-package.yml**：提交代码后自动校验并生成 ZIP artifact。
- **.github/workflows/skillhub-publish.yml**：保留原有的 SkillHub 手动发布工作流。

## 2. 本地校验与构建

修改核心 Skill 后，只编辑 skill/prompt-optimizer/ 中的源码。更新版本时，先修改该目录 SKILL.md YAML frontmatter 中的 version，再执行：

~~~bash
python3 scripts/sync-skill.py
python3 scripts/validate-package.py
python3 scripts/build-plugin.py
~~~

构建结果示例：

~~~text
dist/prompt-optimizer-openai-plugin-1.1.0.zip
~~~

同步脚本会将核心 Skill 和 references 复制到插件包，并把 plugin.json 的版本号同步为核心 Skill 的版本。CI 会检查副本是否一致；不同步时构建失败。

GitHub Actions 每次相关文件推送到 main 后都会自动生成插件 ZIP artifact。在仓库 Actions → 对应的 **Validate and package OpenAI plugin** 运行记录 → Artifacts 中下载。

## 3. 在 Codex 和 ChatGPT 桌面端安装

仓库已提供 Git-backed marketplace。添加市场：

~~~bash
codex plugin marketplace add limax0524/prompt-optimizer-skill --ref main --sparse .agents/plugins --sparse plugins
~~~

刷新市场：

~~~bash
codex plugin marketplace upgrade prompt-optimizer-marketplace
~~~

随后：

1. 在 Codex CLI 中运行 codex，输入 /plugins，找到 Prompt Optimizer 并安装。
2. 在 ChatGPT 桌面端打开 Plugins → Plugins Directory，选择 **Prompt Optimizer** 市场并安装插件；如果刚添加市场，按提示重启桌面端。
3. 安装后开启新对话，测试“请使用通用提示词优化器优化这份提示词”。

本地 Git-backed marketplace 是开发、测试和个人分发渠道。它与 OpenAI 公共插件目录不同。

## 4. 发布到 OpenAI 公共插件目录（ChatGPT 与 Codex 共用）

本仓库生成的 prompt-optimizer-openai-plugin-<version>.zip 是 portable plugin 包，ZIP 根目录包含 plugin.json 和 skills/。

发布步骤：

1. 从 GitHub Actions 下载最新 ZIP。
2. 打开 [OpenAI Platform → Plugins](https://platform.openai.com/plugins)。
3. 选择 Upload new or existing plugin，上传 ZIP。
4. 检查 Metadata & Skills 自动检查结果，等待 Skill 扫描完成。
5. 按检查结果修正包并重新上传；检查通过后提交审核。
6. 审核通过后再执行 Publish。

这是一个仅包含 Skill 的插件，不需要配置 MCP server，也不需要提供 API Token。OpenAI 开发者身份验证和组织权限仍按平台要求办理。公共插件一经发布，会进入 ChatGPT 与 Codex 共用的插件目录；源码更新后，Skill/元数据变化仍需重新上传新 ZIP 并按要求审核。

注意：ChatGPT 网页端的独立 Skills 上传入口与 Git-backed marketplace 是不同的安装方式，且 Skills 功能受账户资格和工作空间设置限制。若希望 ChatGPT 与 Codex 使用同一份公开插件，优先完成上述公共插件目录发布。

## 5. SkillHub / WorkBuddy 发布

SkillHub 的发布源仍是 skill/prompt-optimizer/，slug 保持不变：

prompt-optimizer-limax0524

一次性准备（已配置过则无需重复）：

1. SkillHub 账号创建 API Token。
2. GitHub 仓库 Settings → Secrets and variables → Actions 中配置 Repository secret：SKILLHUB_API_TOKEN。
3. 不要把 Token 写入仓库、提交到文件或粘贴到聊天中。

发布新版本：

1. 确认版本号已递增，且 GitHub Actions 的校验与打包通过。
2. 打开 Actions → **Publish Prompt Optimizer to SkillHub** → Run workflow。
3. 首次预检选择 NO；正式提交时选择 YES 并填写 changelog。
4. 检查运行日志，确认提交审核成功。
5. 到 SkillHub 个人中心查看审核状态；提交成功不等于审核通过或正式上架。
6. SkillHub 审核通过后，WorkBuddy 才能通过 SkillHub 搜索并更新该 Skill。

GitHub 更新不会自动更新 SkillHub 上架版本。每次发布新版本都需要再次手动提交审核。

## 6. 后续版本更新流程

1. 只修改 skill/prompt-optimizer/ 中的核心 SKILL.md 和 references。
2. 将 SKILL.md 的 version 递增。
3. 执行 python3 scripts/sync-skill.py，同步插件副本与插件 manifest。
4. 更新 CHANGELOG.md。
5. 执行 python3 scripts/validate-package.py 和 python3 scripts/build-plugin.py。
6. 提交并推送 GitHub；CI 会再次校验并生成 ZIP。
7. Codex/ChatGPT 桌面端刷新 marketplace，获取新版本。
8. 若更新 SkillHub，手动运行 SkillHub 发布工作流并提交审核。
9. 若更新 OpenAI 公共插件目录，下载新的 ZIP，上传更新并按平台要求重新审核。

## 7. 当前发布状态

- **SkillHub：** 1.0.0 已在 SkillHub 仪表盘显示“已发布”。本次仓库 1.1.0 更新尚未提交 SkillHub 审核。
- **GitHub：** 公开源码仓库；1.1.0 统一包提交后由 CI 构建。
- **OpenAI 公共插件目录：** 尚未提交；需要开发者身份/组织权限，并由用户在 OpenAI Platform 上传 ZIP 和提交审核。
- **Codex / ChatGPT 桌面端：** Git-backed marketplace 已配置；仍需在各自客户端完成安装和实际验收。
- **WorkBuddy：** 继续使用 SkillHub 发布渠道，待 1.1.0 审核通过后更新。

## 8. 手动验收

参照 tests/skill-evals.md，在 ChatGPT 与 Codex 中分别测试正向触发、间接触发、负向请求、信息缺失和高影响操作边界。
