import tempfile
import unittest
from pathlib import Path

from app.validator import InputValidator


class TimeValidationTests(unittest.TestCase):
    def test_integer_bounds(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory, "model.exe")
            path.touch()
            for start, stop in [(0.9, 2), (0, 1.9), (False, 2), (0, float("inf")), (2, 2)]:
                with self.subTest(start=start, stop=stop):
                    self.assertFalse(InputValidator.validate(str(path), start, stop)[0])
            self.assertTrue(InputValidator.validate(str(path), "0", "4")[0])
