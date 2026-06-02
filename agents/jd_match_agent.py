from openai import OpenAI

from config.settings import settings

from models.jd_match_models import (
    JDMatchAnalysis
)

from prompts.jd_match_prompts import (
    JD_MATCH_PROMPT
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


def analyze_jd_match(
    resume: str,
    jd: str
):

    prompt = JD_MATCH_PROMPT.format(
        resume=resume,
        jd=jd
    )

    start = start_timer()

    response = client.responses.parse(
        model=settings.OPENAI_MODEL,
        input=prompt,
        text_format=JDMatchAnalysis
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
        "jd_match_agent",
        token_usage,
        cost,
        latency
    )

    return response.output_parsed