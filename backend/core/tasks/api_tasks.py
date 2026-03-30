from celery import shared_task

from core.cached_external_api_service import cached_external_api_service
from core.integrations.task_result_storage import task_result_storage


@shared_task(bind=True, autoretry_for=(Exception,), retry_backoff=5, retry_kwargs={"max_retries": 3})
def fetch_weather(self, params: dict) -> dict:  # noqa: ANN001
    result, cache_hit = cached_external_api_service.fetch_weather(params)
    file_path = task_result_storage.save("weather", result, self.request.id)
    return {"task_id": self.request.id, "file_path": file_path, "cache_hit": cache_hit}


@shared_task(bind=True, autoretry_for=(Exception,), retry_backoff=5, retry_kwargs={"max_retries": 3})
def fetch_currency_rates(self, params: dict) -> dict:  # noqa: ANN001
    result, cache_hit = cached_external_api_service.fetch_currency_rates(params)
    file_path = task_result_storage.save("currency", result, self.request.id)
    return {"task_id": self.request.id, "file_path": file_path, "cache_hit": cache_hit}
