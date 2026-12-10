# 快速开始

这个仓库提供可运行的 Python 研究原型和完整的 Claude Code 劳动用工 Skills 插件；两者并列维护，尚未互相调用。

## Python 原型

需要 Python 3.10+，无第三方依赖：

```bash
python3 -m laborlaw_agent "公司称我严重违反员工手册并解除劳动合同，应研究哪些问题？"
```

配置可选模型服务的方式、语料参数与输出结构见仓库根目录 [README.md](README.md)。

## Claude Code 插件

从本仓库根目录运行 Claude Code 并加载插件目录：

```bash
claude --plugin-dir ./employment-legal
```

首次先运行 `employment-legal:cold-start-interview` 完成角色、地域和工作方式配置，再按任务调用相应 Skill。目录与工作流见 [`employment-legal/README.md`](employment-legal/README.md)。

## 使用前检查

- 用虚构事实演练，不要将员工个人信息、调查资料或客户文件提交到 Git。
- MCP 配置声明不等于连接成功；先在宿主完成授权并实际调用检索工具。
- 对现行法条、地方口径、金额、期限、案例状态都需核对可靠来源。
- 所有结果均为研究草稿，须由负责任的专业人员复核。
