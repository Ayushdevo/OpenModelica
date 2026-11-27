from __future__ import annotations

from pathlib import Path
from typing import Tuple


class InputValidator:
    """Validate the simulation inputs before execution."""

    @staticmethod
    def validate(executable: str, start: int, stop: int) -> Tuple[bool, str]:
        if not executable or not executable.strip():
            return False, "Please select an executable."

        executable_path = Path(executable).expanduser()
        if not executable_path.exists() or not executable_path.is_file():
            return False, "Executable file does not exist."

        if executable_path.suffix.lower() not in {".exe", ".bat"}:
            return False, "Only .exe and .bat files are supported."

        try:
            start_value = int(start)
            stop_value = int(stop)
        except (TypeError, ValueError, OverflowError):
            return False, "Start and Stop time must be integers."

        for raw, value in ((start, start_value), (stop, stop_value)):
            if isinstance(raw, bool) or (not isinstance(raw, str) and raw != value):
                return False, "Start and Stop time must be integers."

        if not 0 <= start_value < stop_value < 5:
            return False, "Validation failed: 0 <= start < stop < 5 is required."

        return True, ""