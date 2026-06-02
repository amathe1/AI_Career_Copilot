
# test_workflow.py

from parser.parser_factory import (
    parse_document
)

from graph.workflow import (
    career_graph
)

from observability.workflow_metrics import (
    workflow_metrics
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


state = {

    "resume_text":
        resume_doc["content"],

    "jd_text":
        jd_text,

    "resume_analysis": {},

    "jd_match_analysis": {},

    "skill_gap_analysis": {},

    "career_analysis": {},

    "interview_analysis": {}
}


result = career_graph.invoke(
    state
)

print("\nResume Analysis\n")
print(
    result["resume_analysis"]
)

print("\nJD Match Analysis\n")
print(
    result["jd_match_analysis"]
)

print("\nSkill Gap Analysis\n")
print(
    result["skill_gap_analysis"]
)

print("\nCareer Analysis\n")
print(result["career_analysis"])

print("\nInterview Analysis\n")

print(
    result["interview_analysis"]
)

print("\nWorkflow Metrics\n")

for metric in workflow_metrics["agents"]:

    print(metric)


total_cost = sum(
    metric["cost"]
    for metric in workflow_metrics["agents"]
)

total_tokens = sum(
    metric["total_tokens"]
    for metric in workflow_metrics["agents"]
)

total_latency = sum(
    metric["latency"]
    for metric in workflow_metrics["agents"]
)

print("\nWorkflow Summary\n")

print(
    f"Total Cost: ${total_cost:.6f}"
)

print(
    f"Total Tokens: {total_tokens}"
)

print(
    f"Total Latency: {total_latency:.2f} seconds"
)