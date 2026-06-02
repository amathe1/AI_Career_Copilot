from openai import OpenAI

from config.settings import settings

from models.resume_models import ResumeAnalysis

from prompts.resume_prompts import (
    RESUME_ANALYSIS_PROMPT
)

from observability.metrics import (
    record_metrics
)

from observability.token_tracker import (
    get_token_usage
)

from observability.cost_tracker import (
    estimate_cost
)

from observability.latency_tracker import (
    start_timer,
    stop_timer
)


client = OpenAI(
    api_key=settings.OPENAI_API_KEY
)


def analyze_resume(
    resume_text: str
):

    prompt = RESUME_ANALYSIS_PROMPT.format(
        resume_text=resume_text
    )

    start = start_timer()

    response = client.responses.parse(
        model=settings.OPENAI_MODEL,
        input=prompt,
        text_format=ResumeAnalysis
    )

    latency = stop_timer(start)

    token_usage = get_token_usage(
        response
    )

    cost = estimate_cost(
        token_usage["input_tokens"],
        token_usage["output_tokens"]
    )

    record_metrics(
        "resume_agent",
        token_usage,
        cost,
        latency
    )

    return response.output_parsed