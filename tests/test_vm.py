"""Stage 2 tests for exact binary encodings."""
import json
import tempfile
import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from assembler import encode, translate

class AssemblerTests(unittest.TestCase):
    """Check the four byte sequences required by the specification."""
    def test_exact_bytes(self):
        """Check all four exact byte sequences from the specification."""
        samples = [("const", 46, bytes([128, 46, 0, 0])),
                   ("read_mem", 95, bytes([199, 95, 0, 0])),
                   ("store_mem", 881, bytes([83, 113, 3, 0])),
                   ("sub", 0, bytes([165, 0, 0, 0]))]
        for op, value, expected in samples:
            with self.subTest(op=op), tempfile.TemporaryDirectory() as folder:
                item = {"op": op, "value": value}
                path = Path(folder) / "program.json"
                path.write_text(json.dumps([item]), encoding="utf-8")
                self.assertEqual(encode(translate(path)), expected)

if __name__ == "__main__":
    unittest.main()
