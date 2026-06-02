import json
import redis

from config.settings import (
    settings
)


redis_client = redis.Redis(
    host=settings.REDIS_HOST,
    port=settings.REDIS_PORT,
    decode_responses=True
)


def set_cache(
    key,
    value,
    ttl=3600
):

    redis_client.set(
        key,
        json.dumps(value),
        ex=ttl
    )


def get_cache(
    key
):

    data = redis_client.get(
        key
    )

    if not data:

        return None

    return json.loads(
        data
    )


def delete_cache(
    key
):

    redis_client.delete(
        key
    )


def cache_exists(
    key
):

    return redis_client.exists(
        key
    )