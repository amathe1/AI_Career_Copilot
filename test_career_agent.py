# test_career_agent.py

from agents.career_agent import (
    generate_career_recommendations
)

result = generate_career_recommendations(
    resume_summary="""
    Senior AI Platform Engineer with
    expertise in Agentic AI,
    LangGraph and RAG.
    """,
    missing_skills=[
        "Terraform",
        "Azure OpenAI"
    ]
)

print(
    result.model_dump()
)