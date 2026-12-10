# 快速开始

## 1. 了解文件

- [CLAUDE.md](CLAUDE.md)：领域路由、通用安全护栏与输出要求。
- [skills/](skills/)：19 个劳动用工任务技能。
- [references/labor-core-rules.md](references/labor-core-rules.md)：静态规则摘要，仅作研究起点。
- [references/company-profile-template.md](references/company-profile-template.md)：跨业务通用公司/律所画像与知识库检索路由模板。
- [CONNECTORS.md](CONNECTORS.md)：外部法律来源和连接器配置说明。

## 2. 先做配置，不直接办案

在支持 Claude Code 插件的环境中，把本目录作为插件加载，然后调用 `employment-legal:cold-start-interview`。首次设置会了解用户角色、用工地域、审查偏好、流程和可用连接器。正式使用前，检查生成的实践画像是否正确、是否仍有 `[PLACEHOLDER]`。

如果不使用 Claude Code，先把领域指令和对应 Skill 明确接入你的 Agent 宿主；仅克隆仓库不会启动 Agent。不同宿主的插件安装方法和命令形式可能不同，请查阅相应宿主的当前官方文档。

## 3. 一个建议的首次演练

使用虚构事实，不要上传真实员工资料：

> 某公司拟以员工连续两次绩效未达标为由解除劳动合同。请先列出你需要确认的事实和材料，再进行解除风险初筛；涉及现行法条和本地口径时列出一手来源核验要求，不要假设已有检索结果。

调用 `employment-legal:termination-review`。输出应区分已知事实、待补事实、法律规则及其来源、风险点、律师审查事项和后续选择。

## 4. 来源连接与核验

查看 [CONNECTORS.md](CONNECTORS.md) 配置适合你的法规/案例检索工具，并确认实际调用成功。若无法查询，要求 Agent 明确标注来源不足，不要将模型记忆包装为现行法条原文。

## 5. 重要限制

- 仓库提供流程指令和静态参考，不包含法律搜索服务、模型、数据库或个人数据。
- 最低工资、休假、竞业限制补偿、经济补偿基数、地方裁审口径等要素具有时效性和地域性。
- 所有法律结论、计算、对外文书及高影响人事决定应由有责任的专业人员复核。
- 不要把真实案件材料或员工个人信息写入公开仓库。
