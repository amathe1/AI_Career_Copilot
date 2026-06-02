from openai import OpenAI

from config.settings import settings


client = OpenAI(
    api_key=settings.OPENAI_API_KEY
)


def get_llm_response(prompt: str):

    response = client.responses.create(
        model=settings.OPENAI_MODEL,
        input=prompt
    )

    return response.output_text