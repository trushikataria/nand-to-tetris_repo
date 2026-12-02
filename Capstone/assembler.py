#!/usr/bin/env python3
"""Two-pass Hack assembler for the Nand to Tetris capstone.

For K = 55, the required extra feature is line-numbered error reporting.
Usage: python assembler.py Box.asm
Output: Box.hack (or <input-name>.hack)
"""
import sys
from pathlib import Path

PREDEFINED = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    **{f"R{i}": i for i in range(16)},
    "SCREEN": 16384, "KBD": 24576,
}

DEST = {
    "": "000", "M": "001", "D": "010", "MD": "011",
    "A": "100", "AM": "101", "AD": "110", "AMD": "111",
}
JUMP = {
    "": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111",
}
COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "M": "1110000",
    "!D": "0001101", "!A": "0110001", "!M": "1110001",
    "-D": "0001111", "-A": "0110011", "-M": "1110011",
    "D+1": "0011111", "A+1": "0110111", "M+1": "1110111",
    "D-1": "0001110", "A-1": "0110010", "M-1": "1110010",
    "D+A": "0000010", "D+M": "1000010",
    "D-A": "0010011", "D-M": "1010011",
    "A-D": "0000111", "M-D": "1000111",
    "D&A": "0000000", "D&M": "1000000",
    "D|A": "0010101", "D|M": "1010101",
}

def clean_source(path):
    """Return (original_line_number, cleaned_instruction) pairs."""
    result = []
    for line_number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.split("//", 1)[0].strip()
        if line:
            result.append((line_number, "".join(line.split())))
    return result

def invalid(line_number):
    print(f"Line {line_number}: invalid instruction", file=sys.stderr)
    raise SystemExit(1)

def assemble(source_lines):
    symbols = dict(PREDEFINED)

    # Pass 1: record labels and their ROM addresses.
    rom_address = 0
    instructions = []
    for line_number, instruction in source_lines:
        if instruction.startswith("(") and instruction.endswith(")"):
            label = instruction[1:-1]
            if not label or any(ch in label for ch in "()@=;"):
                invalid(line_number)
            if label in symbols:
                invalid(line_number)
            symbols[label] = rom_address
        else:
            instructions.append((line_number, instruction))
            rom_address += 1

    # Pass 2: translate instructions and allocate variables from RAM[16].
    next_variable = 16
    machine_code = []
    for line_number, instruction in instructions:
        if instruction.startswith("@"):
            value = instruction[1:]
            if not value:
                invalid(line_number)
            if value.isdigit():
                address = int(value)
            else:
                if not value.replace("_", "a").isalnum() or value[0].isdigit():
                    invalid(line_number)
                if value not in symbols:
                    symbols[value] = next_variable
                    next_variable += 1
                address = symbols[value]
            if not 0 <= address <= 32767:
                invalid(line_number)
            machine_code.append(f"{address:016b}")
            continue

        # C-instruction: dest=comp;jump (either dest or jump may be absent).
        if instruction.count("=") > 1 or instruction.count(";") > 1:
            invalid(line_number)
        if ";" in instruction:
            left, jump = instruction.split(";", 1)
        else:
            left, jump = instruction, ""
        if "=" in left:
            dest, comp = left.split("=", 1)
        else:
            dest, comp = "", left
        if dest not in DEST or comp not in COMP or jump not in JUMP:
            invalid(line_number)
        machine_code.append("111" + COMP[comp] + DEST[dest] + JUMP[jump])

    return machine_code

def main():
    if len(sys.argv) != 2:
        print("Usage: python assembler.py <input.asm>")
        raise SystemExit(2)

    input_path = Path(sys.argv[1])
    if not input_path.is_file():
        print(f"Input file not found: {input_path}", file=sys.stderr)
        raise SystemExit(2)

    try:
        code = assemble(clean_source(input_path))
    except SystemExit:
        raise
    except Exception:
        # Keep the required clear error style rather than showing a traceback.
        print("Assembly failed: check the source file.", file=sys.stderr)
        raise SystemExit(1)

    output_path = input_path.with_suffix(".hack")
    output_path.write_text("\n".join(code) + "\n", encoding="utf-8")
    print(f"Successfully assembled {input_path} -> {output_path}")
    print(f"Generated {len(code)} machine instructions.")

if __name__ == "__main__":
    main()
