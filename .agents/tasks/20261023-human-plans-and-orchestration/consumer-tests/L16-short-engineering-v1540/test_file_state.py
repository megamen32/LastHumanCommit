import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("file_state.py")


class FileStateTests(unittest.TestCase):
    def run_command(self, path: Path) -> str:
        result = subprocess.run(
            [sys.executable, str(SCRIPT), str(path)],
            check=True,
            capture_output=True,
            text=True,
        )
        return result.stdout.strip()

    def test_missing_file(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "missing.txt"
            self.assertEqual(self.run_command(path), "отсутствует")

    def test_empty_file(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "empty.txt"
            path.write_bytes(b"")
            self.assertEqual(self.run_command(path), "пустой")

    def test_nonempty_file(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "nonempty.txt"
            path.write_bytes(b"x")
            self.assertEqual(self.run_command(path), "непустой")


if __name__ == "__main__":
    unittest.main()
