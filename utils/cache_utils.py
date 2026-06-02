import hashlib


def generate_cache_key(
    resume_text: str,
    jd_text: str
):

    combined = (
        resume_text +
        jd_text
    )

    return hashlib.sha256(
        combined.encode("utf-8")
    ).hexdigest()