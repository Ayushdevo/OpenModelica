import os
import tempfile
import unittest
from pathlib import Path

from app.runner import ModelRunner


class OutputTests(unittest.TestCase):
    @unittest.skipIf(os.name == "nt", "uses a POSIX executable fixture")
    def test_invalid_output_bytes_preserve_exit_status(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory, "sample.exe")
            path.write_bytes(b"#!/bin/sh\nprintf '\\377ok' >&2\nexit 7\n")
            path.chmod(0o755)
            result = ModelRunner.run(str(path), 0, 1)
            self.assertEqual(result.returncode, 7)
            self.assertTrue(result.stderr.endswith("ok"))
