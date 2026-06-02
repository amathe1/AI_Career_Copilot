# graph/nodes/skill_gap_node.py

from agents.skill_gap_agent import (
    generate_skill_gap_report
)


def skill_gap_node(state):

    missing_skills = (
        state["jd_match_analysis"]
        ["missing_skills"]
    )

    result = generate_skill_gap_report(
        missing_skills
    )

    state["skill_gap_analysis"] = (
        result.model_dump()
    )

    return state