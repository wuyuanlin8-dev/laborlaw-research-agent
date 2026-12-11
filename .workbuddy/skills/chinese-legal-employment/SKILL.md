---
name: chinese-legal-employment
description: "劳动用工领域法律工作：劳动合同解除、劳动关系认定、假期管理、员工调查、规章制度、工资工时、跨省用工、劳动法。wuyuanlin8-dev/laborlaw-research-agent/employment-legal 的 WorkBuddy 路由技能，把自然语言请求路由到原领域 CLAUDE.md 与 skills/*/SKILL.md 工作流。"
---
> **来源与修改：** 本适配文件抽取自上游劳动领域适配器，已改为指向本独立仓库；详见根目录 `UPSTREAM.md`。


# 劳动用工 — claude-for-legal-ZH（WorkBuddy 适配）

本技能让 WorkBuddy 复用 `wuyuanlin8-dev/laborlaw-research-agent/employment-legal` 的原始内容，无需 Claude Code slash command。

## 源文件

- 领域根目录：`employment-legal`
- 领域画像与共享规则：`employment-legal/CLAUDE.md`
- 原始技能目录：`employment-legal/skills`
- 原插件说明：中国劳动法插件：用工审查与解除风险评估、劳动关系认定（劳社部发〔2005〕12号三要素）、假期管理与法定期限跟踪、内部调查、劳动规章制度起草（含民主程序+公示要求）及各省/直辖市口径差异适配。

## 路径解析

本独立项目将领域文件放在仓库根目录的 `employment-legal/` 下。当前工作区包含本仓库时，从仓库根目录解析该路径；如以其他方式部署，请在宿主中为此技能配置仓库根目录，不要依赖上游项目的安装脚本或路径记录。

## 使用方式

1. 处理实质法律工作前，先读取 `employment-legal/CLAUDE.md`。
2. 从下方技能清单选择最接近的原始技能，读取其 `SKILL.md`。
3. 按该技能的工作流执行，把 Claude Code slash command 表述转写为 WorkBuddy 的文件、Shell、文档与自动化动作。
4. 多个原始技能同时适用时，按工作流隐含顺序依次执行并合并结果。
5. 不执行 Claude 专属插件命令，忽略 Claude hooks。本地文件、检索核验、文档渲染与用户可见输出均使用 WorkBuddy 工具完成。

## 配置兼容

原项目把实践画像存放在 `~/.claude/plugins/config/...`。WorkBuddy 中按以下顺序：

1. 已存在 Claude 画像时，直接读取作为现有执业画像。
2. 否则使用或创建 `~/.workbuddy/legal-zh/employment-legal/CLAUDE.md` 保存 WorkBuddy 专用画像。
3. 所选技能要求初始化且画像仍含 `[PLACEHOLDER]` 时，先以对话方式完成该领域的 `cold-start-interview` 冷启动面试，再产出定制化法律工作。

原指令中的 `/employment-legal:some-command` 应解释为：读取 `employment-legal/skills/some-command/SKILL.md` 并在 WorkBuddy 中执行该工作流。

## 法律检索连接器

WorkBuddy 中已经安装并授权元典 Connector 时，先检查当前会话的实际工具清单，再使用其发现法条与案例线索。Connector 包和密钥配置说明见仓库 `workbuddy-connector/README.md`。关键依据仍须回查原始来源、版本和时点；无法实际调用或核验时记录缺口，不把配置声明等同已验证。

## 可用原始技能

`cold-start-interview`、`customize`、`expansion-kickoff`、`expansion-update`、`handbook-updates`、`hiring-review`、`internal-investigation`、`international-expansion`、`investigation-add`、`investigation-memo`、`investigation-open`、`investigation-query`、`investigation-summary`、`leave-tracker`、`log-leave`、`matter-workspace`、`policy-drafting`、`termination-review`、`wage-hour-qa`、`worker-classification`

## 法律输出规则

- 所有输出均为律师审查草稿，不替代律师专业判断。
- 不确定的法条引用或案例参考须标注"需验证"，除非本次会话已从可靠来源核验。
- 法条、案例、监管动态、期限等时效性内容，依赖前必须用可靠来源核验。
- 保留原工作流的升级、审批、保密与来源标注要求。
