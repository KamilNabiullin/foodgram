import json
from datetime import datetime, UTC
from pathlib import Path
from typing import Any

from django.conf import settings


class TaskResultStorage:
    def __init__(self, base_dir: Path | None = None) -> None:
        self.base_dir = base_dir or Path(settings.TASK_RESULTS_DIR)

    def save(self, alias: str, payload: dict[str, Any], request_id: str) -> str:
        self.base_dir.mkdir(parents=True, exist_ok=True)
        filename = f"{alias}_{request_id}.json"
        file_path = self.base_dir / filename
        content = {
            "alias": alias,
            "saved_at": datetime.now(UTC).isoformat(),
            "payload": payload,
        }
        file_path.write_text(
            json.dumps(content, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        return str(file_path)


task_result_storage = TaskResultStorage()
