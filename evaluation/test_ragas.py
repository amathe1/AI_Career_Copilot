import sys
from pathlib import Path

PROJECT_ROOT = Path(
    __file__
).resolve().parent.parent

sys.path.append(
    str(PROJECT_ROOT)
)

from rag.retrieval import (
    retrieve_docs
)

from evaluation.ragas_evaluator import (
    evaluate_rag
)


question = (
    "What is Arun's experience "
    "with Generative AI?"
)

contexts = retrieve_docs(
    [question]
)

answer = """
Arun has over 2 years of
experience in Generative AI,
Agentic AI,
Hybrid RAG,
LangGraph,
and MCP architecture.
"""

ground_truth = """
Arun has specialized in
Generative AI,
Agentic AI,
Hybrid RAG,
LangGraph,
MCP architecture,
vector databases,
and enterprise guardrails.
"""

result = evaluate_rag(

    question,

    answer,

    contexts,

    ground_truth
)

print(result)