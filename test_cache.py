from cache.redis_client import (
    set_cache,
    get_cache
)

sample = {

    "name":
        "AI Career Mentor",

    "version":
        "1.0"
}

set_cache(
    "project",
    sample
)

result = get_cache(
    "project"
)

print(result)