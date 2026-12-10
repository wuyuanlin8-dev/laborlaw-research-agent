"""Load and select the repository's portable labor-law workflow Skills."""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Skill:
    skill_id: str
    name: str
    description: str
    instructions: str
    path: Path


def load_skills(root: str | Path) -> dict[str, Skill]:
    """Read SKILL.md files below employment-legal/skills without YAML dependencies."""
    skill_root = Path(root)
    if skill_root.name != "skills":
        skill_root = skill_root / "employment-legal" / "skills"
    skills: dict[str, Skill] = {}
    if not skill_root.is_dir():
        return skills
    for path in sorted(skill_root.glob("*/SKILL.md")):
        text = path.read_text(encoding="utf-8")
        match = re.match(r"\A---\s*\n(.*?)\n---\s*\n?(.*)\Z", text, re.S)
        if not match:
            continue
        frontmatter, instructions = match.groups()
        name_match = re.search(r"(?m)^name:\s*['\"]?([^\n'\"]+)['\"]?\s*$", frontmatter)
        desc_match = re.search(r"(?ms)^description:\s*>?\s*\n((?:[ \t]+.*\n?)+)|^description:\s*(.+)$", frontmatter)
        description = ""
        if desc_match:
            description = " ".join((desc_match.group(1) or desc_match.group(2) or "").split())
        skill_id = path.parent.name
        skills[skill_id] = Skill(skill_id, name_match.group(1).strip() if name_match else skill_id,
                                  description, instructions.strip(), path)
    return skills


# A small transparent router. Users can always select any of the 23 Skills explicitly.
ROUTE_CUES: dict[str, tuple[str, ...]] = {
    "cold-start-interview": ("初始化", "研究画像", "实践画像", "首次配置", "管辖范围"),
    "customize": ("定制", "自定义", "偏好设置", "更新画像"),
    "hiring-review": ("招聘", "录用", "背调", "入职", "面试"),
    "termination-review": ("解除", "辞退", "开除", "裁员", "协商解除", "违法解除"),
    "worker-classification": ("劳动关系", "劳务关系", "外包", "承揽", "平台用工", "灵活用工"),
    "wage-hour-qa": ("工资", "薪酬", "加班", "工时", "最低工资", "欠薪", "加班费"),
    "policy-drafting": ("规章制度起草", "规章制度审查", "员工手册起草", "制度起草", "政策起草"),
    "handbook-updates": ("员工手册更新", "手册修订", "规章制度更新"),
    "log-leave": ("请假", "休假申请", "年假申请", "病假申请"),
    "leave-tracker": ("假期台账", "休假余额", "假期跟踪"),
    "internal-investigation": ("内部调查", "员工调查", "职场调查", "性骚扰调查"),
    "investigation-open": ("启动调查", "新调查", "调查立项"),
    "investigation-add": ("调查新增", "补充调查记录", "添加调查"),
    "investigation-query": ("查询调查", "调查进度", "调查记录"),
    "investigation-memo": ("调查备忘录", "调查法律分析"),
    "investigation-summary": ("调查总结", "调查结案", "调查结论"),
    "expansion-kickoff": ("跨省扩张", "异地用工启动", "新省份用工"),
    "expansion-update": ("扩张更新", "新地区更新", "跨省更新"),
    "international-expansion": ("境外用工", "国际扩张", "海外雇佣"),
    "authority-check": ("核验法条", "法源核验", "法规版本", "效力核验", "核验", "法条原文", "法规检索"),
    "case-comparison": ("类案", "案例比较", "判决对比", "判决", "裁判文书"),
    "issue-memo": ("研究备忘录", "争点研究", "法律研究", "法律检索"),
    "matter-workspace": ("案件空间", "事项隔离", "案件工作区", "matter"),
}


def select_skill(question: str, skills: dict[str, Skill], requested: str | None = None) -> Skill | None:
    if requested:
        if requested not in skills:
            raise ValueError(f"未找到 Skill：{requested}。可用 Skill：{', '.join(sorted(skills))}")
        return skills[requested]
    matches = [skill_id for skill_id, cues in ROUTE_CUES.items()
               if skill_id in skills and any(cue in question.lower() for cue in cues)]
    if not matches:
        fallback = "issue-memo" if "issue-memo" in skills else "authority-check"
        return skills.get(fallback)
    # A described termination action outranks references to the handbook or policy it concerns.
    if "termination-review" in matches and any(cue in question.lower() for cue in ("解除", "辞退", "开除", "裁员")):
        return skills["termination-review"]
    # More specific cue wins; stable order breaks ties.
    skill_id = max(matches, key=lambda item: max(len(cue) for cue in ROUTE_CUES[item] if cue in question.lower()))
    return skills[skill_id]
