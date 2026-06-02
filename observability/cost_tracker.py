# observability/cost_tracker.py

def estimate_cost(
    input_tokens,
    output_tokens
):
    """
    Approximate GPT cost.
    Update later based on model.
    """

    input_cost = (
        input_tokens / 1_000_000
    ) * 1.25

    output_cost = (
        output_tokens / 1_000_000
    ) * 10.00

    return round(
        input_cost + output_cost,
        6
    )