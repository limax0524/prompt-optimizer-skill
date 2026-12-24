# Prompt Optimizer｜通用提示词优化器

**当前稳定版本：** `1.0.0`  
**作者：** [@limax0524](https://github.com/limax0524)  
**许可证：** MIT  
**支持平台：** OpenAI Codex、WorkBuddy（通过 SkillHub 分发）

把自然语言想法、项目需求和草稿提示词，转化为准确、完整、可执行、可验收、可复用的专业提示词。核心 Skill 不依赖外部 API，也不会自动执行用户原本的项目任务。

## 功能

- 六要素框架：Role、Goal、Context、Input、Constraints、Output。
- 自动识别研究、学习、编程、产品、商业、内容、数据和自动化任务。
- 复杂任务拆解：主提示词、工作包、依赖、检查点和验收标准。
- 质量检查：歧义、逻辑冲突、可行性、权限、安全和可复用性。
- 可选本地提示词库：保存、搜索、查看、更新、归档和导出。

## 平台分发

### Codex

本仓库包含 Codex 插件和 Git-backed marketplace。无需下载 ZIP：

```bash
codex plugin marketplace add limax0524/prompt-optimizer-skill \
  --ref main \
  --sparse .agents/plugins \
  --sparse plugins

codex plugin list --marketplace prompt-optimizer --available --json
codex plugin add prompt-optimizer@prompt-optimizer
```

安装后开始一个新会话。调用示例：

```text
$prompt-optimizer 帮我把这个项目想法优化成可直接交给 AI Agent 的提示词；只优化，不执行。
```

更新：

```bash
codex plugin marketplace upgrade prompt-optimizer
codex plugin list --marketplace prompt-optimizer --json
```

刷新后请检查已安装版本，并在新会话中测试。如果客户端未刷新已安装插件，可先执行 `codex plugin remove prompt-optimizer@prompt-optimizer`，再重新执行安装命令。

### WorkBuddy

WorkBuddy 通过 SkillHub 获取公开技能。SkillHub 审核通过并公开后，在 WorkBuddy 的 SkillHub/技能市场中搜索 **通用提示词优化器** 或 `prompt-optimizer-limax0524`，安装并启用即可。

本仓库的 GitHub Actions 可以构建 SkillHub 包。正式发布到 SkillHub 需要 SkillHub 账号实名认证和 API Token；仓库不会在普通提交或打 Tag 时自动发布。正式发布工作流必须人工触发并明确确认。

## 仓库结构

```text
.agents/plugins/marketplace.json       # Codex Git 插件市场
plugins/prompt-optimizer/plugin.json   # Codex 插件清单
plugins/prompt-optimizer/skills/
  prompt-optimizer/SKILL.md             # 唯一维护的核心 Skill
  prompt-optimizer/references/         # 专业模板和工作流资料
  prompt-optimizer/scripts/            # 可选本地提示词库工具
packaging/                              # SkillHub 包构建与仓库预检
.github/workflows/                      # CI、GitHub Release、手动 SkillHub 发布
```

`plugins/prompt-optimizer/skills/prompt-optimizer/SKILL.md` 是唯一核心源文件。SkillHub 包由 `packaging/build_packages.py` 自动生成，生成时转换为 WorkBuddy/SkillHub 所需的元数据和引用格式，避免两套内容长期漂移。

## 本地提示词库（可选）

核心优化能力不需要 Python。只有使用本地提示词库时才需要 Python 3.9+。

```bash
python plugins/prompt-optimizer/skills/prompt-optimizer/scripts/prompt_library.py init
python plugins/prompt-optimizer/skills/prompt-optimizer/scripts/prompt_library.py search "知识管理"
```

默认数据目录为 `~/AI-Prompt-Library`；可用 `PROMPT_OPTIMIZER_LIBRARY` 指定。提示词库与 Skill 安装目录分离，升级 Skill 不会覆盖个人提示词数据。

## 开发与验证

```bash
python -m unittest discover -s tests -v
python packaging/validate_repo.py
python packaging/build_packages.py --output dist
```

构建结果：

- `dist/prompt-optimizer-codex-plugin-v1.0.0.zip`
- `dist/prompt-optimizer-skillhub-v1.0.0.zip`
- `dist/skillhub/prompt-optimizer/`（SkillHub CLI 发布目录）

## SkillHub 发布边界

预检命令（只校验，不发布）：

```bash
skillhub publish dist/skillhub/prompt-optimizer --dry-run
```

正式发布命令会向 SkillHub 提交审核，必须获得仓库所有者明确授权后才能执行：

```bash
skillhub publish dist/skillhub/prompt-optimizer --changelog "首次发布"
```

仓库中的 `skillhub-publish.yml` 仅提供手动触发入口，要求显式确认，并从 GitHub Secret `SKILLHUB_API_TOKEN` 读取凭证；不会由 push、pull request 或 tag 自动触发。

## 安全与隐私

- 核心 Skill 不联网、不调用模型 API、不上传提示词。
- 本地提示词库脚本只在明确调用时读写用户指定目录。
- 不要将 API Token、密码、私人提示词库、用户数据或 `.env` 文件提交到仓库。
- Skill 的执行始终受宿主 Agent 的系统规则、权限和安全策略约束。

## 版本

遵循语义化版本（SemVer）。版本号需在插件清单、Skill 元数据、SkillHub 包和 Git Tag 中保持一致。详见 [CHANGELOG.md](CHANGELOG.md)。

## 免责声明

本项目为独立个人项目，与 OpenAI、腾讯、WorkBuddy 或 SkillHub 官方无隶属或背书关系。
