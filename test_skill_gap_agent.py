from agents.skill_gap_agent import (
    generate_skill_gap_report
)

missing_skills = [
    "Terraform",
    "Azure OpenAI",
    "Kubernetes"
]

result = generate_skill_gap_report(
    missing_skills
)

print(
    result.model_dump()
)