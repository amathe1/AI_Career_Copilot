# test_redis.py

from cache.redis_client import set_cache, get_cache

set_cache("project", "AI Career Mentor")

print(get_cache("project"))