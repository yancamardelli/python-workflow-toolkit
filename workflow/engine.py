from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from time import perf_counter
import json

from workflow.logger import Logger
from workflow.task import Task, TaskResult


@dataclass
class Workflow:
    """A small workflow engine for running tasks in sequence."""

    name: str
    tasks: list[Task] = field(default_factory=list)
    logger: Logger = field(default_factory=Logger)

    def add_task(self, task: Task) -> None:
        self.tasks.append(task)

    def run(self) -> list[TaskResult]:
        self.logger.info(f"Workflow started: {self.name}")
        started_at = perf_counter()
        results: list[TaskResult] = []

        for index, task in enumerate(self.tasks, start=1):
            self.logger.info(f"Step {index}/{len(self.tasks)}")
            result = task.execute()
            results.append(result)
            if result.status == "failed":
                self.logger.error("Workflow stopped because a task failed.")
                break

        duration = perf_counter() - started_at
        successful = sum(1 for result in results if result.status == "success")
        self.logger.success(
            f"Workflow finished: {successful}/{len(self.tasks)} tasks completed in {duration:.2f}s"
        )
        return results

    def export_summary(self, results: list[TaskResult], output_path: str | Path) -> None:
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "workflow": self.name,
            "tasks": [
                {
                    "name": result.name,
                    "status": result.status,
                    "duration_seconds": round(result.duration_seconds, 4),
                    "error": result.error,
                }
                for result in results
            ],
        }
        path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        self.logger.success(f"Execution summary exported to {path}")
