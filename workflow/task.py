from __future__ import annotations

from dataclasses import dataclass, field
from time import perf_counter
from typing import Callable, Any

from workflow.logger import Logger


@dataclass
class TaskResult:
    name: str
    status: str
    duration_seconds: float
    output: Any = None
    error: str | None = None


@dataclass
class Task:
    """Represents a single workflow step."""

    name: str
    action: Callable[[], Any]
    description: str = ""
    logger: Logger = field(default_factory=Logger)

    def execute(self) -> TaskResult:
        self.logger.info(f"Starting task: {self.name}")
        if self.description:
            self.logger.info(self.description)

        started_at = perf_counter()
        try:
            output = self.action()
            duration = perf_counter() - started_at
            self.logger.success(f"Finished task: {self.name} ({duration:.2f}s)")
            return TaskResult(
                name=self.name,
                status="success",
                duration_seconds=duration,
                output=output,
            )
        except Exception as exc:
            duration = perf_counter() - started_at
            self.logger.error(f"Task failed: {self.name} ({duration:.2f}s) - {exc}")
            return TaskResult(
                name=self.name,
                status="failed",
                duration_seconds=duration,
                error=str(exc),
            )
