import json
import redis

from config import REDIS_HOST, REDIS_PORT

redis_client = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    decode_responses=True
)


def get_cache(key):
    value = redis_client.get(key)

    if value:
        return json.loads(value)

    return None


def set_cache(key, data, ttl):
    redis_client.setex(
        key,
        ttl,
        json.dumps(data)
    )