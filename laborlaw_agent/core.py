from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class Source:
    source_id: str
    title: str
    article: str
    excerpt: str
    url: str
    version: str
    checked_on: str
    keywords: tuple[str, ...]


def load_sources(path: str | Path) -> list[Source]:
    records: list[Source] = []
    with Path(path).open(encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, start=1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
                records.append(Source(
                    source_id=str(row["source_id"]),
                    title=str(row["title"]),
                    article=str(row["article"]),
                    excerpt=str(row["excerpt"]),
                    url=str(row["url"]),
                    version=str(row["version"]),
                    checked_on=str(row["checked_on"]),
                    keywords=tuple(str(word) for word in row.get("keywords", [])),
                ))
            except (KeyError, TypeError, json.JSONDecodeError) as exc:
                raise ValueError(f"语料第 {line_number} 行格式有误：{exc}") from exc
    return records


def _terms(text: str) -> set[str]:
    normalized = text.lower()
    terms = set(re.findall(r"[a-z0-9]+", normalized))
    for run in re.findall(r"[\u3400-\u9fff]+", normalized):
        if len(run) == 1:
            terms.add(run)
        else:
            terms.update(run[index:index + 2] for index in range(len(run) - 1))
            terms.add(run)
    return terms


class SourceRetriever:
    """透明的字符 n-gram 检索基线，适合小语料和可复现演示。"""

    def __init__(self, sources: list[Source]):
        self.sources = sources

    def search(self, question: str, top_k: int = 5) -> list[tuple[Source, float]]:
        query_terms = _terms(question)
        ranked: list[tuple[Source, float]] = []
        for source in self.sources:
            searchable = " ".join((source.title, source.article, source.excerpt, *source.keywords))
            source_terms = _terms(searchable)
            overlap = query_terms & source_terms
            if not overlap:
                continue
            # IDF-like weighting reduces the dominance of common character pairs.
            score = sum(1.0 / (1 + sum(term in _terms(" ".join((item.title, item.article, item.excerpt, *item.keywords))) for item in self.sources)) for term in overlap)
            if source.article in question:
                score += 1.5
            ranked.append((source, score))
        ranked.sort(key=lambda item: (-item[1], item[0].source_id))
        return ranked[:top_k]


class IssueRouter:
    ROUTES = {
        "解除条件与程序": ("解除", "辞退", "开除", "严重违反", "员工手册", "规章制度"),
        "经济补偿与赔偿": ("经济补偿", "赔偿金", "补偿", "n+1", "违法解除"),
        "事实与证据": ("证据", "调查", "告知", "申辩", "送达", "工会"),
    }

    def route(self, question: str) -> list[str]:
        matched = [label for label, cues in self.ROUTES.items() if any(cue in question for cue in cues)]
        return matched or ["劳动合同解除相关问题（需进一步澄清）"]


class ModelAdapter:
    """调用 OpenAI 兼容 Chat Completions API；没有密钥时返回 None。"""

    def complete(self, question: str, evidence: list[tuple[str, Source, float]], issues: list[str]) -> str | None:
        api_key = os.getenv("LRA_API_KEY")
        model = os.getenv("LRA_MODEL")
        if not api_key or not model:
            return None
        base_url = os.getenv("LRA_API_BASE_URL", "https://api.openai.com/v1").rstrip("/")
        evidence_text = "\n\n".join(
            f"[{citation}] {source.title} {source.article}\n原文摘录：{source.excerpt}\n来源：{source.url}\n文本版本：{source.version}"
            for citation, source, _score in evidence
        )
        system_prompt = (
            "你是劳动法研究辅助工具。只根据给定证据撰写研究草稿，不把推测写成法律结论。"
            "引用只能使用材料中给定的编号，格式为【S1】。区分已知事实、待核实事实和法律规则。"
            "指出语料范围限制及需要人工核验的内容；不要声称已查阅未提供的法律、案例或地方规定。"
        )
        user_prompt = (
            f"研究问题：{question}\n\n初步议题：{', '.join(issues)}\n\n检索证据：\n{evidence_text}\n\n"
            "请输出：研究问题、初步争点、证据与规则、待补事实、下一步检索建议、限制。"
        )
        payload: dict[str, Any] = {
            "model": model,
            "messages": [{"role": "system", "content": system_prompt}, {"role": "user", "content": user_prompt}],
            "temperature": 0.1,
        }
        request = urllib.request.Request(
            f"{base_url}/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                result = json.loads(response.read().decode("utf-8"))
            return str(result["choices"][0]["message"]["content"])
        except (urllib.error.URLError, KeyError, IndexError, json.JSONDecodeError) as exc:
            raise RuntimeError(f"模型接口调用失败：{exc}") from exc


class CitationGuard:
    PATTERN = re.compile(r"【(S\d+)】")

    def validate(self, answer: str, valid_ids: set[str]) -> list[str]:
        cited = set(self.PATTERN.findall(answer))
        return sorted(cited - valid_ids)


class ResearchAgent:
    def __init__(self, sources: list[Source], top_k: int = 5):
        self.retriever = SourceRetriever(sources)
        self.router = IssueRouter()
        self.model = ModelAdapter()
        self.guard = CitationGuard()
        self.top_k = top_k

    def run(self, question: str) -> str:
        issues = self.router.route(question)
        matches = self.retriever.search(question, self.top_k)
        evidence = [(f"S{index}", source, score) for index, (source, score) in enumerate(matches, start=1)]
        if not evidence:
            return self._no_evidence(question, issues)
        generated = self.model.complete(question, evidence, issues)
        if generated is None:
            return self._evidence_brief(question, issues, evidence)
        invalid = self.guard.validate(generated, {citation for citation, _source, _score in evidence})
        guard_note = ""
        if invalid:
            guard_note = "\n\n> 引用核验提示：回答包含未检索到的编号 " + ", ".join(invalid) + "；请人工检查并修正。"
        return generated + guard_note + "\n\n" + self._source_list(evidence)

    def _evidence_brief(self, question: str, issues: list[str], evidence: list[tuple[str, Source, float]]) -> str:
        lines = ["# 劳动法研究草稿", "", f"**研究问题：**{question}", "", "## 初步争点", ""]
        lines.extend(f"- {item}" for item in issues)
        lines.extend(["", "## 检索到的材料", "", "当前未配置模型接口，因此这里只展示证据包，不生成实体法律结论。", ""])
        for citation, source, score in evidence:
            lines.extend([
                f"### 【{citation}】{source.title} {source.article}",
                "",
                f"> {source.excerpt}",
                "",
                f"检索分数：{score:.3f}；文本说明：{source.version}；记录核验日期：{source.checked_on}",
                f"来源：{source.url}",
                "",
            ])
        lines.extend(["## 待核实", "", "- 具体解除事实、规章制度制定与公示情况、证据材料和程序经过。", "- 适用的地方性规定、司法解释及相关案例；当前演示语料不包含这些材料。", "- 法条的现行有效状态及其对具体事实的适用。", ""])
        return "\n".join(lines)

    def _no_evidence(self, question: str, issues: list[str]) -> str:
        return (
            "# 劳动法研究草稿\n\n"
            f"**研究问题：**{question}\n\n"
            "## 初步争点\n\n" + "\n".join(f"- {item}" for item in issues) +
            "\n\n当前语料未检索到可支持分析的材料，因此不生成法律结论。请补充或核验适用法源、地区和事实。"
        )

    @staticmethod
    def _source_list(evidence: list[tuple[str, Source, float]]) -> str:
        lines = ["## 来源", ""]
        lines.extend(f"- 【{citation}】{source.title} {source.article} — {source.url}（{source.version}；记录核验日期 {source.checked_on}）" for citation, source, _score in evidence)
        return "\n".join(lines)
