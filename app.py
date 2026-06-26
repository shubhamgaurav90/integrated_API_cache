from fastapi import FastAPI
import requests
import time

from cache import get_cache, set_cache
from config import TTL

app = FastAPI(
    title="Integrated API Caching Service",
    description="FastAPI service with Redis caching",
    version="1.0.0"
)

API_URL = "https://jsonplaceholder.typicode.com/todos/1"


@app.get("/")
def home():
    return {
        "message": "Welcome to Integrated API Caching Service!"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "redis": "connected"
    }


@app.get("/todo")
def get_todo():

    start_time = time.perf_counter()

    cached_data = get_cache("todo")

    if cached_data:

        response_time = round(
            time.perf_counter() - start_time,
            5
        )

        return {
            "cache_hit": True,
            "data": cached_data,
            "response_time": f"{response_time}s"
        }

    try:

        response = requests.get(
            API_URL,
            timeout=5
        )

        response.raise_for_status()

        data = response.json()

    except requests.RequestException:

        return {
            "error": "Unable to fetch external API."
        }

    set_cache(
        "todo",
        data,
        TTL
    )

    response_time = round(
        time.perf_counter() - start_time,
        5
    )

    return {
        "cache_hit": False,
        "data": data,
        "response_time": f"{response_time}s"
    }