from typing import Any

from django.conf import settings

from core.cache.cache_keys import currency_key, weather_key
from core.cache.cache_manager import cache_manager
from core.integrations.external_api_client import external_api_client


class CachedExternalAPIService:
    def fetch_weather(self, params: dict[str, Any]) -> tuple[dict[str, Any], bool]:
        latitude = params.get("latitude", 55.75)
        longitude = params.get("longitude", 37.61)
        key = weather_key(latitude, longitude)
        cached = cache_manager.get(key)
        if cached is not None:
            return cached, True
        payload = external_api_client.fetch_weather(params)
        cache_manager.set(key, payload, ttl=settings.REDIS_WEATHER_TTL)
        return payload, False

    def fetch_currency_rates(self, params: dict[str, Any]) -> tuple[dict[str, Any], bool]:
        base = params.get("base", "EUR")
        symbols = params.get("symbols", "USD,RUB")
        key = currency_key(base, symbols)
        cached = cache_manager.get(key)
        if cached is not None:
            return cached, True
        payload = external_api_client.fetch_currency_rates(params)
        cache_manager.set(key, payload, ttl=settings.REDIS_CURRENCY_TTL)
        return payload, False


cached_external_api_service = CachedExternalAPIService()
