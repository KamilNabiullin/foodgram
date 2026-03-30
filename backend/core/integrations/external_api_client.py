import logging
from typing import Any

import requests
from django.conf import settings

logger = logging.getLogger(__name__)


class ExternalAPIClient:
    def fetch_weather(self, params: dict[str, Any]) -> dict[str, Any]:
        query = {
            "latitude": params.get("latitude", 55.75),
            "longitude": params.get("longitude", 37.61),
            "current_weather": "true",
        }
        response = requests.get(
            f"{settings.WEATHER_API_BASE_URL}/forecast",
            params=query,
            timeout=15,
        )
        response.raise_for_status()
        return response.json()

    def fetch_currency_rates(self, params: dict[str, Any]) -> dict[str, Any]:
        base = params.get("base", "EUR")
        symbols = params.get("symbols", "USD,RUB")
        response = requests.get(
            f"{settings.CURRENCY_API_BASE_URL}/latest",
            params={"from": base, "to": symbols},
            timeout=15,
        )
        response.raise_for_status()
        return response.json()


external_api_client = ExternalAPIClient()
