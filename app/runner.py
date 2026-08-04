from __future__ import annotations

import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import List


@dataclass
class SimulationResult:
    """Structured data returned by the simulation runner."""

    returncode: int
    stdout: str
    stderr: str


class ModelRunner:
    """Executes an OpenModelica-generated executable or batch file."""

    @staticmethod
    def build_command(executable: Path, start: int, stop: int) -> List[str]:
        # Use the explicit start/stop CLI arguments so OpenModelica recognizes them
        return [str(executable), f"-startTime={start}", f"-stopTime={stop}"]

    @staticmethod
    def run(executable: str, start: int, stop: int) -> SimulationResult:
        executable_path = Path(executable).expanduser().resolve()

        if not executable_path.exists() or not executable_path.is_file():
            raise FileNotFoundError(f"Executable not found: {executable_path}")

        command = ModelRunner.build_command(executable_path, start, stop)

        if executable_path.suffix.lower() == ".bat":
            process = subprocess.Popen(
                command,
                cwd=str(executable_path.parent),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                shell=True,
            )
        else:
            process = subprocess.Popen(
                command,
                cwd=str(executable_path.parent),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                shell=False,
            )

        stdout, stderr = process.communicate()
        return SimulationResult(
            returncode=process.returncode,
            stdout=stdout or "",
            stderr=stderr or "",
        )