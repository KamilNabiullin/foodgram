import json
from argparse import ArgumentParser

from django.core.management.base import BaseCommand, CommandError

from core.integrations.rabbitmq_producer import rabbitmq_producer


class Command(BaseCommand):
    help = "Publish task to RabbitMQ exchange."

    def add_arguments(self, parser: ArgumentParser) -> None:
        parser.add_argument("alias", choices=("weather", "currency"))
        parser.add_argument("--params", default="{}")

    def handle(self, *args, **options) -> None:  # noqa: ANN002, ANN003
        try:
            params = json.loads(options["params"])
        except json.JSONDecodeError as error:
            raise CommandError("--params must be valid JSON") from error

        payload = rabbitmq_producer.publish(options["alias"], params)
        self.stdout.write(self.style.SUCCESS(json.dumps(payload)))
