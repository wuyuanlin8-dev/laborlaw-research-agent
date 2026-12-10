# 劳研助手 | LaborLaw Research Agent

一个面向中国劳动法研究的可运行 Agent 原型：围绕“用人单位以严重违反规章制度为由解除劳动合同”这一场景，检索带来源信息的法条材料，生成可追溯的研究提纲，并检查回答中的引文编号是否来自本次检索结果。

> 项目定位：法律研究辅助原型，不提供个案法律意见。当前语料是少量法条摘录，不覆盖完整法律体系、地方规则或案例；回答质量受语料范围和模型能力限制。

## 90 秒看懂

- 输入一个劳动用工研究问题。
- Agent 从本地 JSONL 法源语料中检索相关材料，为命中材料分配本次运行的引用编号。
- 配置 OpenAI 兼容接口后，由模型按结构化研究备忘录格式分析；未配置模型时，程序输出检索证据包和待核实问题，不伪装成法律结论。
- 引用守卫检查模型是否引用了不存在的编号，并在输出末尾列出来源链接。

## 快速开始

需要 Python 3.10 或更高版本，无第三方依赖。

    python3 -m laborlaw_agent "公司称我严重违反员工手册并解除劳动合同，应研究哪些问题？"

运行结果是一个 Markdown 研究草稿，含争点提示、检索片段、来源和核验提醒。

如需启用 OpenAI 兼容模型接口，复制 .env.example 的变量到当前 shell 环境后再运行。不要把真实密钥提交到 GitHub。示例：

    export LRA_API_BASE_URL="https://api.openai.com/v1"
    export LRA_API_KEY="your-key"
    export LRA_MODEL="your-model-name"
    python3 -m laborlaw_agent "公司称我严重违反员工手册并解除劳动合同，应研究哪些问题？"

也可通过参数指定语料和返回材料数量：

    python3 -m laborlaw_agent --corpus data/labor_law_sources.jsonl --top-k 5 "问题文本"

## 项目展示重点

1. **可解释检索**：轻量字符 n-gram 检索，打印命中依据和分数；无需向量数据库即可复现。
2. **Agent 工作流**：问题 → 争点分类 → 法源检索 → 证据包 → 可选模型分析 → 引用编号校验。
3. **来源可追溯**：每份材料保留标题、条款、官方来源 URL、文本版本说明及核验日期。
4. **证据优先输出**：无模型或没有检索到材料时，明确输出证据不足，不编造法规结论。
5. **模型可替换**：通过 OpenAI 兼容 Chat Completions 接口连接云端或本地服务；没有绑定特定模型厂商。

## 架构

    CLI
      └── ResearchAgent
          ├── IssueRouter       研究议题提示
          ├── SourceRetriever   本地法源语料检索
          ├── EvidencePacket    编号、原文和来源信息
          ├── ModelAdapter      可选 OpenAI 兼容接口
          └── CitationGuard     检查引用编号是否有效

更多说明见 docs/architecture.md。

## 目录

    laborlaw_agent/              Agent 与检索实现
    data/labor_law_sources.jsonl 带来源元数据的示例法条摘录
    docs/architecture.md         工作流、边界和扩展方向
    docs/evaluation.md           人工评测方法与记录建议
    data/evaluation_cases.jsonl  人工设计的初始评测样例
    .env.example                 模型配置示例，不含密钥

## 评测样例

`data/evaluation_cases.jsonl` 提供五条人工设计的劳动法研究样例，覆盖预期法源、证据缺口和不可作出的结论。`docs/evaluation.md` 说明人工评测方法。当前没有自动评测器，也没有宣称准确率；这些样例需要法律专业人员复核。

## 当前范围与下一步

- 当前：单一劳动合同解除场景；本地小型语料；命令行；关键词检索；可选模型生成；引用编号校验。
- 下一步：增加官方来源采集和版本比对；扩充地区性规则与案例并记录效力状态；建立人工标注的检索和引用评测集；补充交互界面与文档上传。
- 不将自动抓取的网页内容默认为有效法源；资料更新应保留来源、采集时间、适用范围和人工核验状态。

## 法源样例

示例摘录来自国家市场监督管理总局公开的《中华人民共和国劳动合同法》页面。该语料只用于演示来源记录和引用流程，使用前仍需核验现行有效文本及具体适用情形。

来源页面：[中华人民共和国劳动合同法（国家市场监督管理总局）](https://www.samr.gov.cn/zw/zfxxgk/fdzdgknr/bgt/art/2023/art_0abfdd261c03417b949df19d869add8d.html)

## License

代码按 MIT License 发布。语料摘录保留其法源来源信息；详见 LICENSE 与数据文件元数据。
