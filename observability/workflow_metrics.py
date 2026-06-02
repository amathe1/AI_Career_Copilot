import uuid

WORKFLOW_RUN_ID = str(
    uuid.uuid4()
)

workflow_metrics = {
    "run_id": WORKFLOW_RUN_ID,
    "agents": []
}