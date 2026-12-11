"""Stage 3 tests for separate memory and array copy."""
import json
import tempfile
import unittest
from pathlib import Path

from src.assembler import encode, translate
from src.interpreter import execute, write_dump


class InterpreterTests(unittest.TestCase):
    """Verify the copy program and CSV memory output."""

    def test_exact_instruction_bytes(self):
        """Match the four byte patterns specified for the instruction set."""
        root = Path(__file__).resolve().parents[1]
        path = root / "examples" / "ir.json"
        expected = bytes.fromhex(
            "80 2E 00 00 C7 5F 00 00 53 71 03 00 A5 00 00 00"
        )
        self.assertEqual(encode(translate(path)), expected)

    def test_copy_array(self):
        """Copy each value to its corresponding destination address."""
        root = Path(__file__).resolve().parents[1]
        path = root / "examples" / "copy_array.json"
        memory, stack = execute(encode(translate(path)))
        self.assertEqual(memory[100:103], [11, 22, 33])
        self.assertEqual(memory[200:203], [11, 22, 33])
        self.assertEqual(stack, [])

    def test_negative_store_address_is_rejected(self):
        """Do not allow Python negative indexing to wrap memory writes."""
        instructions = [
            {"op": "const", "value": 5},
            {"op": "const", "value": 1},
            {"op": "const", "value": 0},
            {"op": "sub"},
            {"op": "store_mem", "value": 0},
        ]
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "program.json"
            source.write_text(json.dumps(instructions), encoding="utf-8")
            binary = encode(translate(source))
        with self.assertRaises(IndexError):
            execute(binary)

    def test_subtraction_and_store(self):
        """Calculate a difference and store it to data memory."""
        instructions = [
            {"op": "const", "value": 17}, {"op": "const", "value": 40},
            {"op": "store_mem", "value": 0}, {"op": "const", "value": 5},
            {"op": "const", "value": 40}, {"op": "sub"},
            {"op": "const", "value": 50}, {"op": "store_mem", "value": 0},
        ]
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "program.json"
            source.write_text(json.dumps(instructions), encoding="utf-8")
            memory, stack = execute(encode(translate(source)))
        self.assertEqual(memory[50], 12)
        self.assertEqual(stack, [])

    def test_vector_nine_result(self):
        """Verify all nine results are written back to the first vector."""
        root = Path(__file__).resolve().parents[1]
        path = root / "examples" / "vector9.json"
        memory, stack = execute(encode(translate(path)))
        self.assertEqual(memory[100:109], [39, 33, 27, 21, 15, 9, 3, -3, -9])
        self.assertEqual(stack, [])

    def test_csv_dump(self):
        """Write the selected inclusive data-memory range as CSV."""
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "dump.csv"
            write_dump([0, 17, 18], path, 1, 2)
            self.assertEqual(
                path.read_text(encoding="utf-8").splitlines(),
                ["address,value", "1,17", "2,18"],
            )


if __name__ == "__main__":
    unittest.main()
