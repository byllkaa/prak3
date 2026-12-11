"""Assembler for the educational VM variant 26."""
import argparse
import json
from pathlib import Path

OPCODES = {"const": 128, "read_mem": 199, "store_mem": 83, "sub": 165}
LIMITS = {
    "const": (1 << 24) - 1,
    "read_mem": (1 << 17) - 1,
    "store_mem": (1 << 14) - 1,
    "sub": 0,
}


def translate(source):
    """Translate JSON instruction objects into field dictionaries."""
    program = json.loads(Path(source).read_text(encoding="utf-8"))
    if not isinstance(program, list):
        raise ValueError("JSON program must be a list")
    result = []
    for item in program:
        if not isinstance(item, dict) or item.get("op") not in OPCODES:
            raise ValueError("Each instruction must have a supported op")
        op = item["op"]
        operand = item.get("value", 0)
        if not isinstance(operand, int) or isinstance(operand, bool):
            raise ValueError("Operand must be an integer")
        limit = LIMITS[op]
        if operand < 0 or operand > limit:
            raise ValueError("Operand outside instruction field")
        result.append({"op": op, "A": OPCODES[op], "B": operand})
    return result


def main():
    """Translate source JSON to an intermediate-representation JSON file."""
    parser = argparse.ArgumentParser(description="Translate variant 26 JSON to IR")
    parser.add_argument("source")
    parser.add_argument("output")
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    ir = translate(args.source)
    Path(args.output).write_text(json.dumps(ir, indent=2) + "\n", encoding="utf-8")
    if args.test:
        for item in ir:
            print("op={}, A={}, B={}".format(item["op"], item["A"], item["B"]))


if __name__ == "__main__":
    main()
