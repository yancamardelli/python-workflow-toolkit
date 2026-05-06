from __future__ import annotations

from datetime import datetime


class Logger:
    """Small terminal logger used by the demo workflow."""

    GREEN = "\033[92m"
    BLUE = "\033[94m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    RESET = "\033[0m"

    def _timestamp(self) -> str:
        return datetime.now().strftime("%H:%M:%S")

    def info(self, message: str) -> None:
        print(f"{self.BLUE}[{self._timestamp()}] INFO{self.RESET}  {message}")

    def success(self, message: str) -> None:
        print(f"{self.GREEN}[{self._timestamp()}] OK{self.RESET}    {message}")

    def warning(self, message: str) -> None:
        print(f"{self.YELLOW}[{self._timestamp()}] WARN{self.RESET}  {message}")

    def error(self, message: str) -> None:
        print(f"{self.RED}[{self._timestamp()}] ERROR{self.RESET} {message}")
