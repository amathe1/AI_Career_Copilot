# graph/workflow.py

from langgraph.graph import (
    StateGraph,
    END
)

from graph.state import CareerState

from graph.nodes.resume_node import (
    resume_node
)

from graph.nodes.jd_match_node import (
    jd_match_node
)

from graph.nodes.skill_gap_node import (
    skill_gap_node
)

from graph.nodes.career_node import (
    career_node
)

from graph.nodes.interview_node import (
    interview_node
)

workflow = StateGraph(
    CareerState
)

# --------------------------------------------------
# Nodes
# --------------------------------------------------

workflow.add_node(
    "resume",
    resume_node
)

workflow.add_node(
    "jd_match",
    jd_match_node
)

workflow.add_node(
    "skill_gap",
    skill_gap_node
)

workflow.add_node(
    "career",
    career_node
)

workflow.add_node(
    "interview",
    interview_node
)


# --------------------------------------------------
# Entry Point
# --------------------------------------------------

workflow.set_entry_point(
    "resume"
)

# --------------------------------------------------
# Workflow Edges
# --------------------------------------------------

workflow.add_edge(
    "resume",
    "jd_match"
)

workflow.add_edge(
    "jd_match",
    "skill_gap"
)

workflow.add_edge(
    "skill_gap",
    "career"
)

workflow.add_edge(
    "career",
    "interview"
)

workflow.add_edge(
    "interview",
    END
)

# --------------------------------------------------
# Compile Graph
# --------------------------------------------------

career_graph = workflow.compile()