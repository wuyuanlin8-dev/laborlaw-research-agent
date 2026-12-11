# WorkBuddy Connector：劳动法研究 + 元典 MCP

此目录是按 WorkBuddy Connector 规范准备的 **MCP + Skill** 连接包。它让 WorkBuddy 调用华宇元典法律数据 MCP，并为劳动法检索提供来源核验指引。

## 包含内容

- `connector-meta.json`：中英文市场元数据、示例和 API Key 认证模式。
- `mcp.json`：元典 Streamable HTTP 地址与 Bearer 请求头。
- `token-schema.json`：由 WorkBuddy 显示的 API Key 密码输入表单。
- `skills/labor-law-research/SKILL.md`：检索、来源记录和法律核验流程。
- `icon.svg`：Connector 图标。

真实 API Key 不在此包中。用户在 WorkBuddy 连接流程中填写密钥；包内配置用 `${YUANDIAN_API_KEY}` 引用。

## 在 WorkBuddy 中使用

1. 在 WorkBuddy Connector 开发/管理入口导入本目录，按平台提示运行自检。
2. 对照 WorkBuddy Connector 官方文档检查元数据、认证表单和 `mcp.json`；提交审核并发布后，用户才可在 WorkBuddy Connector 市场安装。
3. 安装后填写自己的元典 MCP API Key，连接服务。
4. 在 WorkBuddy 中先发起公开、低敏感度法条检索，确认工具实际返回来源、定位和时效信息，再进行劳动法研究。

本仓库只提供连接包文件，**没有向 WorkBuddy 市场提交或发布**。WorkBuddy 的市场 Connector 与本仓库 `.workbuddy/skills/` 中的宿主路由技能是两种不同交付形式；当前 MCP 连接包也不会自动安装项目里全部 23 个劳动法 Skill。完整本地工作流指令仍在 `../employment-legal/skills/`。

## 连接与发布前核验

- 确认元典账号拥有可用的 MCP API Key，并核对该 Key 的权限、费用和有效期。
- 不将真实密钥写入 Git、聊天、截图或公开示例。
- 检查 WorkBuddy 版本不低于 `4.23.0`（用户凭证表单模式要求）。
- 验证 Connector 工具列表并做只读查询；记录失败情况，不把配置存在当作调用成功。
- 对外出具法律意见前，追溯官方法规或裁判文书原文、效力、地域和时点。

## 官方规范

WorkBuddy Connector 文档：<https://open.workbuddy.cn/docs/connector>

元典 MCP 接入说明：<https://open.chineselaw.com/mcp-config/>
