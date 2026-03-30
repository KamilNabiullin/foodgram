from argparse import ArgumentParser

from django.core.management.base import BaseCommand

from core.integrations.rabbitmq_consumer import RabbitMQConsumer


class Command(BaseCommand):
    help = "Consume RabbitMQ queue for selected alias."

    def add_arguments(self, parser: ArgumentParser) -> None:
        parser.add_argument("alias", choices=("weather", "currency"))
        parser.add_argument("--queue", default=None)

    def handle(self, *args, **options) -> None:  # noqa: ANN002, ANN003
        alias = options["alias"]
        queue = options["queue"] or alias
        RabbitMQConsumer(queue_name=queue, alias=alias).consume()
