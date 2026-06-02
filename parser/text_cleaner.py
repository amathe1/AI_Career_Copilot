import re

def clean_text(text: str) -> str:

    text = text.replace("\uf0b7", "•")

    text = re.sub(r"\s+", " ", text)

    text = re.sub(
        r"([a-zA-Z])(\d)",
        r"\1 \2",
        text
    )

    text = re.sub(
        r"(\d)([a-zA-Z])",
        r"\1 \2",
        text
    )

    return text.strip()