from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .core import ResearchAgent, load_sources


def main() -> int:
    parser = argparse.ArgumentParser(description="劳动法研究 Agent：检索带来源的法条材料并生成研究草稿")
    parser.add_argument("question", nargs="?", help="研究问题")
    default_corpus = Path(__file__).resolve().parent.parent / "data" / "labor_law_sources.jsonl"
    parser.add_argument("--corpus", default=str(default_corpus), help="JSONL 法源语料路径")
    parser.add_argument("--top-k", type=int, default=5, help="返回的证据材料数量")
    args = parser.parse_args()
    question = args.question or sys.stdin.read().strip()
    if not question:
        parser.error("请提供问题文本，或通过标准输入传入问题")
    sources = load_sources(args.corpus)
    agent = ResearchAgent(sources=sources, top_k=max(1, args.top_k))
    print(agent.run(question))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
