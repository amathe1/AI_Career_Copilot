from agents.interview_agent import (
    generate_mock_interview
)

result = generate_mock_interview(
    resume_summary="""
    Senior AI Platform Engineer
    with Agentic AI,
    LangGraph,
    Hybrid RAG expertise.
    """,

    jd_text="""
    Looking for GenAI Platform Engineer
    with Terraform,
    Azure OpenAI,
    Kubernetes.
    """,

    missing_skills=[
        "Terraform",
        "Azure OpenAI"
    ]
)

print(
    result.model_dump()
)