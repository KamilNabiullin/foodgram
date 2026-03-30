import json
import logging
from typing import Any

from django.conf import settings

try:
    import redis
except ImportError:  # pragma: no cover
    redis = None

logger = logging.getLogger(__name__)


class CacheManager:
    def __init__(self) -> None:
        self._client = None
        if redis is None:
            return
        try:
            self._client = redis.Redis(
                host=settings.REDIS_HOST,
                port=settings.REDIS_PORT,
                password=settings.REDIS_PASSWORD or None,
                db=settings.REDIS_DB,
                decode_responses=True,
                socket_timeout=2,
                socket_connect_timeout=2,
            )
        except Exception as error:  # noqa: BLE001
            logger.warning("Redis client init failed: %s", error)
            self._client = None

    def _available(self) -> bool:
        return self._client is not None

    def get(self, key: str) -> Any:
        if not self._available():
            return None
        try:
            value = self._client.get(key)
            return None if value is None else json.loads(value)
        except Exception as error:  # noqa: BLE001
            logger.warning("Redis get failed for %s: %s", key, error)
            return None

    def set(self, key: str, value: Any, ttl: int | None = None) -> bool:
        if not self._available():
            return False
        try:
            payload = json.dumps(value, ensure_ascii=False)
            self._client.set(key, payload, ex=ttl)
            return True
        except Exception as error:  # noqa: BLE001
            logger.warning("Redis set failed for %s: %s", key, error)
            return False

    def exists(self, key: str) -> bool:
        if not self._available():
            return False
        try:
            return bool(self._client.exists(key))
        except Exception as error:  # noqa: BLE001
            logger.warning("Redis exists failed for %s: %s", key, error)
            return False

    def delete(self, key: str) -> bool:
        if not self._available():
            return False
        try:
            return bool(self._client.delete(key))
        except Exception as error:  # noqa: BLE001
            logger.warning("Redis delete failed for %s: %s", key, error)
            return False


cache_manager = CacheManager()
