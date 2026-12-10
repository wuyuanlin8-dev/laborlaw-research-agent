# 来源、抽取范围与许可证

本项目在已有的 LaborLaw Research Agent Python 原型基础上，加入从 [`wuyuanlin8-dev/claude-for-legal-ZH`](https://github.com/wuyuanlin8-dev/claude-for-legal-ZH) 抽取的完整 `employment-legal/` 劳动用工领域插件、共享公司画像模板，以及 Codex、DeepSeek Harness 和 WorkBuddy 适配器。另从 `legal-research-cn` 抽取法源核验、类案比较和争点备忘录三个通用研究 Skill，并适配到劳动用工命令空间。

## 文件范围

- `employment-legal/`：源仓库劳动用工领域目录中的全部 29 个已跟踪文件，包括 CLAUDE.md、README、插件元数据、MCP 声明、Hook、Agent、参考资料、占位数据目录及 20 个技能文件；另有独立的上手与连接器说明。
- `employment-legal/skills/authority-check`、`case-comparison`、`issue-memo`：来自上游 `legal-research-cn` 的三个通用研究 Skill，改为处理劳动法相关法源、类案和争点研究。
- 根目录 `.agents/`、`.dsh/` 和 `.workbuddy/`：源仓库中劳动领域的 Codex、DSH 和 WorkBuddy 路由适配文件。
- `employment-legal/references/company-profile-template.md`：源仓库共享画像模板。该模板定义了劳动领域工作流引用的公司/律所画像与本地知识库路由。
- `LICENSE-APACHE-2.0`：源仓库 Apache License 2.0 原文。
- 保留既有 `laborlaw_agent/`、示例语料和评估样例；它们属于原有 Python 原型。

没有复制整个上游仓库、其他法律领域文件或用户案件数据。原技能中的配置路径已适配为本项目独立配置目录，技能内容仍保留上游的实质工作流。

## 许可证范围

- 根目录既有 Python 原型及原有示例资料：MIT，见根目录 `LICENSE`。
- `employment-legal/` 和根目录三个宿主适配器中抽取或改编的上游提示词、技能和说明：Apache-2.0，见 `LICENSE-APACHE-2.0`。
- 新增项目整合说明分别遵循所在部分的许可证范围。再分发上游部分时须附带 Apache-2.0 许可文本，并保留上游版权、专利、商标和归属声明；修改过的文件应清楚说明变更。详见许可证第 4 节。

原始领域插件元数据署名为陈石律师。上游作者和贡献者不因此为本独立项目背书。
