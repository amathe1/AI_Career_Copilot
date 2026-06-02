# graph/nodes/jd_match_node.py

from agents.jd_match_agent import (
    analyze_jd_match
)


def jd_match_node(state):

    result = analyze_jd_match(
        state["resume_text"],
        state["jd_text"]
    )

    state["jd_match_analysis"] = (
        result.model_dump()
    )

    return state