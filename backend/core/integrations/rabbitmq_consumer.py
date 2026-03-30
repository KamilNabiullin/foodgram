import json
import logging
from typing import Any

import pika
from django.conf import settings

from core.integrations.external_api_client import external_api_client
from core.integrations.task_result_storage import task_result_storage

logger = logging.getLogger(__name__)


class RabbitMQConsumer:
    def __init__(self, queue_name: str, alias: str) -> None:
        self.queue_name = queue_name
        self.alias = alias
        credentials = pika.PlainCredentials(
            settings.RABBITMQ_USER,
            settings.RABBITMQ_PASSWORD,
        )
        self.connection_parameters = pika.ConnectionParameters(
            host=settings.RABBITMQ_HOST,
            port=settings.RABBITMQ_PORT,
            virtual_host=settings.RABBITMQ_VHOST,
            credentials=credentials,
        )
        self.handlers: dict[str, Any] = {
            "weather": external_api_client.fetch_weather,
            "currency": external_api_client.fetch_currency_rates,
        }

    def _handle_message(self, ch, method, properties, body) -> None:  # noqa: ANN001
        payload = json.loads(body.decode("utf-8"))
        alias = payload.get("alias", self.alias)
        params = payload.get("params", {})
        request_id = payload.get("request_id", "manual")

        if alias not in self.handlers:
            logger.error("Unknown alias: %s", alias)
            ch.basic_ack(delivery_tag=method.delivery_tag)
            return

        try:
            result = self.handlers[alias](params)
            file_path = task_result_storage.save(alias, result, request_id)
            logger.info("Task %s saved to %s", alias, file_path)
            ch.basic_ack(delivery_tag=method.delivery_tag)
        except Exception as error:  # noqa: BLE001
            logger.exception("Failed to process RabbitMQ task: %s", error)
            ch.basic_nack(delivery_tag=method.delivery_tag, requeue=False)

    def consume(self) -> None:
        connection = pika.BlockingConnection(self.connection_parameters)
        channel = connection.channel()
        channel.exchange_declare(
            exchange=settings.RABBITMQ_EXCHANGE,
            exchange_type="direct",
            durable=True,
        )
        channel.queue_declare(queue=self.queue_name, durable=True)
        channel.queue_bind(
            exchange=settings.RABBITMQ_EXCHANGE,
            queue=self.queue_name,
            routing_key=self.alias,
        )
        channel.basic_qos(prefetch_count=1)
        channel.basic_consume(queue=self.queue_name, on_message_callback=self._handle_message)
        logger.info("Consuming queue %s for alias %s", self.queue_name, self.alias)
        channel.start_consuming()
