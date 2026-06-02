from agents.career_agent import (
    generate_career_recommendations
)


def career_node(state):

    summary = (
        state["resume_analysis"]
        ["summary"]
    )

    missing_skills = (
        state["skill_gap_analysis"]
        ["missing_skills"]
    )

    result = generate_career_recommendations(
        summary,
        missing_skills
    )

    state["career_analysis"] = (
        result.model_dump()
    )

    return state


