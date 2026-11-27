import tempfile
import unittest
from pathlib import Path

from app.logger import SimulationLogger


class LoggerTests(unittest.TestCase):
    def test_custom_destinations_are_created_and_isolated(self):
        with tempfile.TemporaryDirectory() as directory:
            paths = [Path(directory, name, "run.log") for name in ("first", "second")]
            loggers = [SimulationLogger(path) for path in paths]
            try:
                for path in paths:
                    SimulationLogger(path).log_simulation(
                        executable=path.parent.name, start=0, stop=1, return_code=0,
                        stdout="", stderr="", elapsed_seconds=0.1,
                    )
                for path in paths:
                    text = path.read_text(encoding="utf-8")
                    self.assertEqual(text.count("exit_code=0"), 1)
                    self.assertIn(f"executable={path.parent.name} |", text)
            finally:
                for logger in loggers:
                    for handler in logger._logger.handlers[:]:
                        logger._logger.removeHandler(handler)
                        handler.close()
