> **来源与修改：** 本文件抽取自 `claude-for-legal-ZH/employment-legal`，已将配置路径改为本项目独立路径；实质工作流保留。归属说明仅用于源码，不应作为任务输出内容。详见仓库根目录 `UPSTREAM.md`。

# 劳研助手 | Labor Law Research Agent

一个面向中国劳动法研究与用工实务的开源项目，包含两条互补路径：

1. **可运行的 Python 研究原型**：小型本地法源语料检索、证据包生成、可选模型分析和引用编号校验。
2. **完整劳动用工 Skills 工作流**：从上游 `claude-for-legal-ZH` 抽取的劳动用工插件，含 22 个工作流技能、实践画像、法源核验护栏和跨宿主适配器。

> 研究辅助项目，不提供个案法律意见。静态语料和规则摘要不等于完整或现行的法律数据库。引用、时效、地方口径和具体结论均须由使用者对照可靠来源复核。

## 90 秒看懂：Python 原型

- 输入劳动用工研究问题。
- Agent 从本地 JSONL 法源语料检索材料，为命中内容分配本次运行的引用编号。
- 配置 OpenAI 兼容接口后，由模型生成结构化研究草稿；未配置模型时仍输出证据包和待核验问题。
- 引用守卫检查模型是否引用了不存在的编号，并列出来源链接。

需要 Python 3.10 或更高版本，无第三方依赖：

```bash
python3 -m laborlaw_agent "公司称我严重违反员工手册并解除劳动合同，应研究哪些问题？"
```

配置模型接口（不要提交真实密钥）：

```bash
export LRA_API_BASE_URL="https://api.openai.com/v1"
export LRA_API_KEY="your-key"
export LRA_MODEL="your-model-name"
python3 -m laborlaw_agent "公司称我严重违反员工手册并解除劳动合同，应研究哪些问题？"
```

也可指定语料和返回数量：

```bash
python3 -m laborlaw_agent --corpus data/labor_law_sources.jsonl --top-k 5 "问题文本"
```

## 完整劳动用工工作流插件

工作流目录是 [`employment-legal/`](employment-legal/)，其中保留了源仓库劳动领域全部 29 个已跟踪文件。它按任务指导模型收集事实、区分管辖、要求现行来源、整理风险与人工复核事项。

| 工作流 | Skills |
|---|---|
| 初始配置与管辖范围画像 | `cold-start-interview`、`customize` |
| 招聘、解除和劳动关系 | `hiring-review`、`termination-review`、`worker-classification` |
| 工资工时与规章制度 | `wage-hour-qa`、`policy-drafting`、`handbook-updates` |
| 假期管理 | `log-leave`、`leave-tracker` |
| 内部调查 | `investigation-open`、`investigation-add`、`investigation-query`、`investigation-memo`、`investigation-summary` |
| 跨地域用工 | `expansion-kickoff`、`expansion-update`、`international-expansion` |
| 法律研究与来源核验 | `authority-check`、`case-comparison`、`issue-memo` |
| 事项隔离 | `matter-workspace` |

源项目将它实现为 Claude Code 插件，目录结构包括 `CLAUDE.md` 路由规则、19 个 `skills/*/SKILL.md` 工作流、假期跟踪 Agent、劳动规则参考、MCP 声明和插件元数据。**这些 Skills 是可读、可执行的流程指令；Agent 的模型和文件/检索能力仍由宿主提供。**

在安装 Claude Code 的环境中，可按官方插件文档从项目目录加载插件：

```bash
claude --plugin-dir ./employment-legal
```

插件命令以 `employment-legal:` 开头，例如 `employment-legal:cold-start-interview`、`employment-legal:termination-review`。首次使用先完成冷启动配置。Claude Code 的插件格式可能更新，请以[官方插件文档](https://code.claude.com/docs/en/plugins)为准。

项目另含源仓库劳动领域的 Codex、DeepSeek Harness 和 WorkBuddy 路由适配器，位于 仓库根目录的 `.agents/`、`.dsh/` 和 `.workbuddy/` 下。Codex 等宿主不会因为有适配文件就自动安装或连接；需按其当前文档加载适配并配置工具。

## 工作流架构

```text
用户问题
  ├─ Python 路径：议题提示 → 本地法源检索 → 带来源证据包 → 可选模型草稿 → 引用编号检查
  └─ Skills 路径：领域路由 → 任务 Skill → 事实/管辖访谈 → 时效与来源核验 → 人工复核门禁
```

这两条路径目前是同一仓库内并列的实现，不是 Python 原型已直接调用 `employment-legal` Skills。前者展示可运行的检索-生成流程；后者提供更广的劳动用工工作流覆盖。

## Skills 中的来源核验原则

- 区分法条原文、裁判文书、数据库检索、联网搜索、模型知识和用户提供信息。
- 引用具体法条、地方规则、期限、金额或案例前，检查检索连接器是否真的返回结果，并核对版本、地域和生效时间。
- 连接器未响应或来源不足时，明确标注限制、请用户补充来源，或停止下结论。
- 风险建议和对外文件保留人工判断和审批门禁；模型输出是审阅草稿。

静态劳动规则摘要位于 [`employment-legal/references/labor-core-rules.md`](employment-legal/references/labor-core-rules.md)，文件自身包含更新时间及核实提醒。它不是数据库，也不能取代动态法规检索。

## 数据安全与连接器

项目不含真实劳动者记录。实践画像、调查资料、假期台账和本地知识库应存放在权限受控的本机或组织环境，排除在 Git 版本控制之外。不要将真实员工个人信息、健康信息、薪酬、调查记录或客户材料提交到公开仓库。

`.mcp.json` 仅描述建议的法律检索和文件连接器，不等于已认证或可用。使用前请在宿主配置连接器并实际验证；明确数据将发送到哪里、采用什么权限和保留政策。连接器原则见 [`employment-legal/CONNECTORS.md`](employment-legal/CONNECTORS.md)。

## 评估与扩展

- [`data/evaluation_cases.jsonl`](data/evaluation_cases.jsonl)：现有 Python 原型的人工设计样例，不代表自动评测结果。
- [`docs/evaluation.md`](docs/evaluation.md)：人工评估建议。
- [`docs/architecture.md`](docs/architecture.md)：Python 原型的架构和边界。

当前 Python 演示聚焦劳动合同解除研究，语料规模有限。后续可以把 Skills 中的高频工作流转成独立模块，并扩充官方法源采集、法规版本记录、地方规则与案例库、检索/引用评估集及人工审核界面。

## 许可证与来源

- 原有 Python 原型及其根目录示例材料：MIT，见根目录 [`LICENSE`](LICENSE)。
- 抽取自 `claude-for-legal-ZH` 的 `employment-legal/` 与三种劳动法适配器：Apache-2.0，见 [`LICENSE-APACHE-2.0`](LICENSE-APACHE-2.0)。
- 抽取范围、文件类别和再分发要求见 [`UPSTREAM.md`](UPSTREAM.md)。

感谢上游作者陈石律师及贡献者。派生项目独立维护，不代表上游认可。
