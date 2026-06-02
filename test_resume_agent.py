# test_resume_agent.py

from parser.parser_factory import parse_document

from agents.resume_agent import (
    analyze_resume
)

doc = parse_document(
    "data/resumes/ArunMathe_AI_Platform_Engineer.pdf"
)

result = analyze_resume(
    doc["content"]
)

print(result.model_dump())