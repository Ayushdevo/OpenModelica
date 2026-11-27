from __future__ import annotations

import logging
from datetime import datetime
from pathlib import Path
from typing import Optional

from app.constants import LOGS_DIR


class SimulationLogger:
    """Centralized logger for simulation runs."""

    def __init__(self, log_file: Optional[Path] = None) -> None:
        self.log_file = log_file or LOGS_DIR / "simulation.log"
        self.log_file.parent.mkdir(parents=True, exist_ok=True)

        self._logger = logging.getLogger(f"openmodelica_desktop_runner.{self.log_file.resolve()}")
        self._logger.setLevel(logging.INFO)
        self._logger.propagate = False

        if not self._logger.handlers:
            formatter = logging.Formatter(
                "%(asctime)s | %(levelname)s | %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S",
            )
            file_handler = logging.FileHandler(self.log_file, encoding="utf-8")
            file_handler.setFormatter(formatter)
            self._logger.addHandler(file_handler)

    def log_simulation(
        self,
        *,
        executable: str,
        start: int,
        stop: int,
        return_code: int,
        stdout: str,
        stderr: str,
        elapsed_seconds: float,
    ) -> None:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._logger.info(
            "timestamp=%s | executable=%s | start=%s | stop=%s | exit_code=%s | elapsed_seconds=%.3f | stdout=%s | stderr=%s",
            timestamp,
            executable,
            start,
            stop,
            return_code,
            elapsed_seconds,
            stdout.strip(),
            stderr.strip(),
        )

    def exception(self, message: str) -> None:
        self._logger.exception(message)
