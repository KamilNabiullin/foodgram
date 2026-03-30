import json
import logging
import uuid
from datetime import datetime, UTC
from typing import Any

import pika
from django.conf import settings

logger = logging.getLogger(__name__)


class RabbitMQProducer:
    def __init__(self) -> None:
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

    def publish(self, alias: str, params: dict[str, Any]) -> dict[str, Any]:
        request_id = str(uuid.uuid4())
        payload = {
            "request_id": request_id,
            "alias": alias,
            "params": params,
            "created_at": datetime.now(UTC).isoformat(),
        }
        connection = pika.BlockingConnection(self.connection_parameters)
        try:
            channel = connection.channel()
            channel.exchange_declare(
                exchange=settings.RABBITMQ_EXCHANGE,
                exchange_type="direct",
                durable=True,
            )
            channel.basic_publish(
                exchange=settings.RABBITMQ_EXCHANGE,
                routing_key=alias,
                body=json.dumps(payload).encode("utf-8"),
                properties=pika.BasicProperties(delivery_mode=2),
            )
            logger.info("Published RabbitMQ task %s (%s)", alias, request_id)
            return payload
        finally:
            connection.close()


rabbitmq_producer = RabbitMQProducer()
