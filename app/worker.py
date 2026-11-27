from __future__ import annotations

import time
from typing import Optional

from PyQt6.QtCore import QObject, pyqtSignal

from app.logger import SimulationLogger
from app.runner import ModelRunner, SimulationResult


class SimulationWorker(QObject):
    """Background worker that executes simulations without blocking the UI."""

    started = pyqtSignal()
    finished = pyqtSignal(object)
    success = pyqtSignal(object)
    error = pyqtSignal(str)
    output = pyqtSignal(str)
    progress = pyqtSignal(int)

    def __init__(
        self,
        executable: str,
        start: int,
        stop: int,
        logger: Optional[SimulationLogger] = None,
    ) -> None:
        super().__init__()
        self.executable = executable
        self.start = start
        self.stop = stop
        self.logger = logger or SimulationLogger()

    def run(self) -> None:
        self.started.emit()
        self.progress.emit(-1)
        self.output.emit("=" * 60)
        self.output.emit("Simulation started")
        self.output.emit("=" * 60)
        self.output.emit(f"Executable : {self.executable}")
        self.output.emit(f"Start Time : {self.start}")
        self.output.emit(f"Stop Time  : {self.stop}")
        self.output.emit("")

        try:
            start_time = time.perf_counter()
            result = ModelRunner.run(self.executable, self.start, self.stop)
            elapsed = time.perf_counter() - start_time

            self.logger.log_simulation(
                executable=self.executable,
                start=self.start,
                stop=self.stop,
                return_code=result.returncode,
                stdout=result.stdout,
                stderr=result.stderr,
                elapsed_seconds=elapsed,
            )

            self.output.emit(f"Exit Code : {result.returncode}")
            self.output.emit(f"Elapsed Time : {elapsed:.2f} seconds")
            self.output.emit("")

            if result.stdout:
                self.output.emit("----------- STDOUT -----------")
                self.output.emit(result.stdout)

            if result.stderr:
                self.output.emit("----------- STDERR -----------")
                self.output.emit(result.stderr)

            self.progress.emit(100)

            if result.returncode == 0:
                self.success.emit(result)
            else:
                self.error.emit(
                    f"Simulation exited with code {result.returncode}."
                )

            self.finished.emit(result)

        except Exception as exc:  # pragma: no cover - defensive branch
            self.logger.exception("Simulation execution failed")
            self.error.emit(str(exc))
            self.finished.emit(None)
