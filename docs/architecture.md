# Python Agent 架构

```text
CLI → Skill Loader / Router → JSONL Source Retriever → Evidence Pack
                                            └→ Model Adapter → Citation Guard → Markdown draft
```

- `skills.py` 从 `employment-legal/skills/*/SKILL.md` 读取 23 个工作流，轻量解析 frontmatter，不需要 YAML 依赖。路由表是透明的关键词规则；用户可通过 `--skill` 指定任一 Skill。
- `core.py` 载入本地法源 JSONL，以中文字符 n-gram 和关键词重叠进行可复现的小语料检索。最低分阈值避免把微小字符重叠误当相关法源。该检索不是语义搜索，也不等同法规数据库。
- `ModelAdapter` 是可选 OpenAI Chat Completions 兼容接口。Skill 内容作为流程指引注入用户提示，检索材料作为唯一证据上下文；模型不可声称访问未连接的检索工具。
- `CitationGuard` 只检查回答中的 `【S数字】` 是否属于本次检索编号。它不能判断引文内容是否准确、法条是否现行、结论是否正确。
- 缺少模型密钥时输出证据包；未检索到材料时停止生成实体结论。

## 范围边界

CLI 不实现文件系统台账、案件隔离存储、联网法规/案例检索或 MCP 客户端。某些 Skills 依赖这些宿主能力，CLI 仅将其指引交给模型，不会执行文件读写或外部工具调用。需要持久化流程时，应由已配置宿主的插件承载。

## JSONL 法源格式

每行一个 JSON 对象，必须含 `source_id`、`title`、`article`、`excerpt`、`url`、`version`、`checked_on` 字段；`keywords` 可选。每次新增来源应人工核实原始出处、版本/效力、适用地域和摘录完整性，并保留对应说明。不要把未核验内容标记为已核验。
