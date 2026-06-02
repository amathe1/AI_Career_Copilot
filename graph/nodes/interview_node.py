from agents.interview_agent import (
    generate_mock_interview
)


def interview_node(state):

    result = generate_mock_interview(

        state["resume_analysis"]["summary"],

        state["jd_text"],

        state["skill_gap_analysis"]
        ["missing_skills"]
    )

    state["interview_analysis"] = (
        result.model_dump()
    )

    return state