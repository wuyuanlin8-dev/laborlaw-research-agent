from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .core import ResearchAgent, load_sources
from .skills import load_skills, select_skill


def main() -> int:
    parser = argparse.ArgumentParser(description="劳动法研究 Agent：检索带来源的法条材料并生成研究草稿")
    parser.add_argument("question", nargs="?", help="研究问题")
    default_corpus = Path(__file__).resolve().parent.parent / "data" / "labor_law_sources.jsonl"
    parser.add_argument("--corpus", default=str(default_corpus), help="JSONL 法源语料路径")
    parser.add_argument("--top-k", type=int, default=5, help="返回的证据材料数量")
    parser.add_argument("--skill", help="显式选择工作流 Skill ID；默认按问题路由")
    parser.add_argument("--list-skills", action="store_true", help="列出发现的 23 个工作流 Skill")
    parser.add_argument("--skills-dir", help="Skills 根目录；默认使用仓库 employment-legal/skills")
    parser.add_argument("--jurisdiction", help="适用地域，例如上海市")
    parser.add_argument("--as-of", dest="as_of", help="分析基准日，例如 2026-12-10")
    args = parser.parse_args()
    project_root = Path(__file__).resolve().parent.parent
    skills = load_skills(args.skills_dir or project_root)
    if args.list_skills:
        for skill in skills.values():
            print(f"{skill.skill_id}\t{skill.description}")
        return 0
    question = args.question or sys.stdin.read().strip()
    if not question:
        parser.error("请提供问题文本，或通过标准输入传入问题")
    sources = load_sources(args.corpus)
    try:
        skill = select_skill(question, skills, args.skill)
    except ValueError as exc:
        parser.error(str(exc))
    agent = ResearchAgent(sources=sources, top_k=max(1, args.top_k), skill=skill,
                          jurisdiction=args.jurisdiction, as_of=args.as_of)
    if skill:
        print(f"[工作流：{skill.skill_id}]\n")
    print(agent.run(question))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
