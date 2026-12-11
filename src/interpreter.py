"""Stack-machine interpreter with separate code and data memories."""
import argparse
import csv
from pathlib import Path

OP_CONST = 128
OP_READ = 199
OP_STORE = 83
OP_SUB = 165
MEMORY_SIZE = 1 << 17
INSTRUCTION_WIDTH = 4
BYTE_MASK = 0xFF
MIN_ADDRESS = 0


def decode(binary):
    """Decode fixed-width machine instructions."""
    if len(binary) % INSTRUCTION_WIDTH:
        raise ValueError("Binary length must be divisible by four")
    return [int.from_bytes(binary[i:i + 4], "little")
            for i in range(0, len(binary), INSTRUCTION_WIDTH)]


def validate_address(address):
    """Reject data-memory addresses outside the supported memory range."""
    if address < MIN_ADDRESS or address >= MEMORY_SIZE:
        raise IndexError("Data-memory address outside memory")


def execute(binary):
    """Execute constant and memory operations, returning memory and stack."""
    code_memory = decode(binary)
    data_memory = [0] * MEMORY_SIZE
    stack = []
    for word in code_memory:
        opcode = word & BYTE_MASK
        operand = word >> 8
        if opcode == OP_CONST:
            stack.append(operand)
        elif opcode == OP_READ:
            validate_address(operand)
            stack.append(data_memory[operand])
        elif opcode == OP_STORE:
            base = stack.pop()
            value = stack.pop()
            address = base + operand
            validate_address(address)
            data_memory[address] = value
        elif opcode == OP_SUB:
            address = stack.pop()
            right = stack.pop()
            validate_address(address)
            stack.append(data_memory[address] - right)
        else:
            raise ValueError("Unknown opcode {}".format(opcode))
    return data_memory, stack


def write_dump(memory, path, start, end):
    """Write inclusive address range as a CSV address/value table."""
    if (start < MIN_ADDRESS or end < start or
            end >= len(memory)):
        raise ValueError("Invalid inclusive dump range")
    with Path(path).open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["address", "value"])
        for address in range(start, end + 1):
            writer.writerow([address, memory[address]])


def main():
    """Run the interpreter command line interface."""
    parser = argparse.ArgumentParser(description="Interpret variant 26 code")
    parser.add_argument("binary")
    parser.add_argument("dump")
    parser.add_argument("start", type=int)
    parser.add_argument("end", type=int)
    args = parser.parse_args()
    memory, stack = execute(Path(args.binary).read_bytes())
    write_dump(memory, args.dump, args.start, args.end)
    print("Wrote {} addresses; final stack depth {}".format(
        args.end - args.start + 1, len(stack)))


if __name__ == "__main__":
    main()
