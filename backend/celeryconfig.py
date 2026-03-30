import os

broker_url = os.getenv("CELERY_BROKER_URL", "amqp://guest:guest@localhost:5672//")
result_backend = os.getenv("CELERY_RESULT_BACKEND", "rpc://")
accept_content = ["json"]
task_serializer = "json"
result_serializer = "json"
timezone = "UTC"
task_default_queue = os.getenv("CELERY_DEFAULT_QUEUE", "default")
task_default_exchange = os.getenv("RABBITMQ_EXCHANGE", "foodgram.tasks")
task_default_exchange_type = "direct"
task_default_routing_key = task_default_queue
task_track_started = True
worker_prefetch_multiplier = 1
task_routes = {
    "core.tasks.api_tasks.fetch_weather": {"queue": "weather"},
    "core.tasks.api_tasks.fetch_currency_rates": {"queue": "currency"},
}
