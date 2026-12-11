"""Stage 1 tests for JSON parsing and intermediate representation."""
import json
import tempfile
import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from assembler import translate

class AssemblerTests(unittest.TestCase):
    """Check all opcodes and field values in IR."""
    def test_ir_for_all_opcodes(self):
        """Translate every operation into its specified fields."""
        items = [{"op": "const", "value": 46}, {"op": "read_mem", "value": 95},
                 {"op": "store_mem", "value": 881}, {"op": "sub"}]
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "program.json"
            path.write_text(json.dumps(items), encoding="utf-8")
            self.assertEqual(translate(path), [
                {"op": "const", "A": 128, "B": 46},
                {"op": "read_mem", "A": 199, "B": 95},
                {"op": "store_mem", "A": 83, "B": 881},
                {"op": "sub", "A": 165, "B": 0},
            ])

if __name__ == "__main__":
    unittest.main()
