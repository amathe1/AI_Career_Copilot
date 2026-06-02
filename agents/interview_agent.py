from openai import OpenAI

from config.settings import settings

from models.interview_models import (
    MockInterview
)

from prompts.interview_prompts import (
    INTERVIEW_PROMPT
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


def generate_mock_interview(
    resume_summary: str,
    jd_text: str,
    missing_skills: list[str]
):

    prompt = INTERVIEW_PROMPT.format(
        resume_summary=resume_summary,
        jd=jd_text,
        missing_skills=", ".join(
            missing_skills
        )
    )

    start = start_timer()

    response = client.responses.parse(
        model=settings.OPENAI_MODEL,
        input=prompt,
        text_format=MockInterview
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
        "interview_agent",
        token_usage,
        cost,
        latency
    )

    return response.output_parsed