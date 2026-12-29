"""Recreate the twelve SMU listings from the saved TI BASIC records."""
import argparse
import csv
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, os.environ.get("XDT99", str(ROOT.parent / "xdt99")))
from xbas99 import BasicProgram


def statement(row):
    record = bytes.fromhex(row["record_length_tokens_zero"])
    if len(record) < 3 or record[0] != len(record) - 1 or record[-1]:
        raise ValueError("Bad record on line " + row["listing_line"])
    n = int(row["stored_number"][1:], 16)
    n = 1 if n == 0x7fff else n & 0x7fff
    if n != int(row["listing_line"]):
        raise ValueError("Line number mismatch")
    tokens = bytearray(record[1:-1])
    if tokens.startswith(b"\x9d\xc8") and tokens[3] == 0x80:
        tokens[3] = ord("@")
    if tokens.startswith(b"\x94\xc9"):
        tokens[2] &= 0x7f
    return n, bytes(tokens)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="a new folder for the listings")
    args = parser.parse_args()
    programs = {name: BasicProgram() for name in
                ["MAIN1", "MAIN2"] + [f"CA_{i}" for i in range(1, 11)]}
    with (ROOT / "research/records.csv").open(newline="") as records:
        for row in csv.DictReader(records):
            program = programs[row["file"]]
            n, tokens = statement(row)
            if n in program.lines:
                raise ValueError(f"Duplicate line {n} in {row['file']}")
            program.lines[n] = tokens
    if any(not p.lines for p in programs.values()) or sum(len(p.lines) for p in programs.values()) != 5279:
        raise ValueError("Incomplete set of records")
    args.output.mkdir(parents=True, exist_ok=False)
    for name, program in programs.items():
        (args.output / (name + ".bas")).write_bytes(program.get_source().encode("ascii"))
    print(f"Wrote {len(programs)} listings in {args.output}")


if __name__ == "__main__":
    main()
