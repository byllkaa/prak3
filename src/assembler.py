"""Assembler for the educational VM variant 26."""
import argparse
import json
from pathlib import Path

OPCODES = {"const": 128, "read_mem": 199, "store_mem": 83, "sub": 165}
MIN_OPERAND = 0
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
        if operand < MIN_OPERAND or operand > limit:
            raise ValueError("Operand outside instruction field")
        result.append({"op": op, "A": OPCODES[op], "B": operand})
    return result


def encode(ir):
    """Encode IR records as four-byte little-endian instructions."""
    output = bytearray()
    for item in ir:
        word = item["A"] | (item["B"] << 8)
        output.extend(word.to_bytes(4, "little"))
    return bytes(output)


def main():
    """Run the assembler command line interface."""
    parser = argparse.ArgumentParser(description="Assemble variant 26 JSON")
    parser.add_argument("source")
    parser.add_argument("output")
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    ir = translate(args.source)
    binary = encode(ir)
    Path(args.output).write_bytes(binary)
    print("Binary size: {} bytes".format(len(binary)))
    if args.test:
        for item in ir:
            print("A={}, B={}".format(item["A"], item["B"]))
        print(", ".join("0x{:02X}".format(byte) for byte in binary))


if __name__ == "__main__":
    main()
