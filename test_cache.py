from cache import get_cache, set_cache

set_cache(
    "student",
    {
        "name": "Shubham",
        "cgpa": 9.2
    },
    60
)

print(get_cache("student"))