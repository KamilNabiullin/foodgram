import hashlib
import json
from typing import Any


def _hash_payload(payload: dict[str, Any]) -> str:
    raw = json.dumps(payload, sort_keys=True, ensure_ascii=True)
    return hashlib.md5(raw.encode("utf-8")).hexdigest()


def weather_key(latitude: Any, longitude: Any) -> str:
    return f"weather:{latitude}:{longitude}"


def currency_key(base: str, symbols: str) -> str:
    return f"currency:{base}:{symbols}"


def recipe_list_key(page: Any, filters: dict[str, Any]) -> str:
    return f"recipes:list:{page}:{_hash_payload(filters)}"


def recipe_detail_key(recipe_id: Any) -> str:
    return f"recipe:{recipe_id}"
