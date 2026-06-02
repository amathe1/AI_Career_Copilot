from datetime import datetime

from observability.workflow_metrics import (
    workflow_metrics,
    WORKFLOW_RUN_ID
)


def record_metrics(
    agent_name,
    token_usage,
    cost,
    latency
):

    workflow_metrics["agents"].append({

        "run_id":
            WORKFLOW_RUN_ID,

        "timestamp":
            datetime.now().isoformat(),

        "agent":
            agent_name,

        "input_tokens":
            token_usage["input_tokens"],

        "output_tokens":
            token_usage["output_tokens"],

        "total_tokens":
            token_usage["total_tokens"],

        "cost":
            cost,

        "latency":
            latency
    })