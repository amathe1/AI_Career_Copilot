# graph/nodes/resume_node.py

from agents.resume_agent import (
    analyze_resume
)


def resume_node(state):

    result = analyze_resume(
        state["resume_text"]
    )

    state["resume_analysis"] = (
        result.model_dump()
    )

    return state