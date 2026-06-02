from parser.parser_factory import parse_document

from agents.jd_match_agent import (
    analyze_jd_match
)


resume_doc = parse_document(
    "data/resumes/ArunMathe_AI_Platform_Engineer.pdf"
)

with open(
    "data/jds/genai_platform_engineer_jd.txt",
    "r",
    encoding="utf-8"
) as f:

    jd_text = f.read()


result = analyze_jd_match(
    resume_doc["content"],
    jd_text
)

print(
    result.model_dump()
)