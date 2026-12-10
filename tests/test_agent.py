from __future__ import annotations

import unittest
import io
import json
from pathlib import Path
from unittest.mock import patch

from laborlaw_agent.core import CitationGuard, ResearchAgent, SourceRetriever, load_sources
from laborlaw_agent.skills import load_skills, select_skill


ROOT = Path(__file__).resolve().parents[1]


class SkillTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.skills = load_skills(ROOT)

    def test_loads_all_workflows(self) -> None:
        self.assertEqual(len(self.skills), 23)
        self.assertIn("authority-check", self.skills)
        self.assertIn("termination-review", self.skills)

    def test_routes_common_questions(self) -> None:
        self.assertEqual(select_skill("公司以严重违反员工手册解除我", self.skills).skill_id,
                         "termination-review")
        self.assertEqual(select_skill("请核验劳动合同法第三十九条效力", self.skills).skill_id,
                         "authority-check")
        self.assertEqual(select_skill("比较这个地区的劳动争议判决", self.skills).skill_id,
                         "case-comparison")

    def test_allows_explicit_skill_and_rejects_unknown(self) -> None:
        self.assertEqual(select_skill("任意问题", self.skills, "wage-hour-qa").skill_id,
                         "wage-hour-qa")
        with self.assertRaises(ValueError):
            select_skill("问题", self.skills, "not-a-skill")


class ResearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.sources = load_sources(ROOT / "data" / "labor_law_sources.jsonl")

    def test_retrieves_termination_source(self) -> None:
        results = SourceRetriever(self.sources).search("严重违反员工手册解除劳动合同")
        self.assertTrue(results)
        self.assertEqual(results[0][0].source_id, "labor_contract_law_art_39")

    def test_no_model_returns_scoped_evidence_pack(self) -> None:
        skill = load_skills(ROOT)["termination-review"]
        agent = ResearchAgent(self.sources, skill=skill, jurisdiction="上海市", as_of="2026-12-10")
        agent.model.complete = lambda *args, **kwargs: None  # type: ignore[method-assign]
        answer = agent.run("公司以严重违反员工手册解除劳动合同")
        self.assertIn("【S1】", answer)
        self.assertIn("上海市", answer)
        self.assertIn("非完整法库", answer)

    def test_no_matching_sources_does_not_make_a_legal_conclusion(self) -> None:
        agent = ResearchAgent(self.sources)
        answer = agent.run("公司未支付加班费，应支付多少")
        self.assertIn("未检索到可支持分析的材料", answer)
        self.assertNotIn("【S1】", answer)

    def test_citation_guard_flags_unknown_ids(self) -> None:
        invalid = CitationGuard().validate("依据【S1】和【S9】", {"S1", "S2"})
        self.assertEqual(invalid, ["S9"])

    def test_model_request_receives_workflow_context_and_checks_citations(self) -> None:
        skill = load_skills(ROOT)["termination-review"]
        payload = {"choices": [{"message": {"content": "建议研究员工手册和解除事实【S9】。"}}]}
        response = io.BytesIO(json.dumps(payload).encode("utf-8"))
        with patch.dict("os.environ", {"LRA_API_KEY": "test", "LRA_MODEL": "test-model"}), \
             patch("laborlaw_agent.core.urllib.request.urlopen", return_value=response) as urlopen:
            answer = ResearchAgent(self.sources, skill=skill, jurisdiction="上海市").run(
                "公司以严重违反员工手册解除劳动合同")
        sent = json.loads(urlopen.call_args.args[0].data.decode("utf-8"))
        self.assertIn("工作流指引", sent["messages"][1]["content"])
        self.assertIn("termination-review", sent["messages"][1]["content"])
        self.assertIn("引用核验提示", answer)
        self.assertIn("S9", answer)


if __name__ == "__main__":
    unittest.main()
