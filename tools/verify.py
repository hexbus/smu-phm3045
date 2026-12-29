"""Tokenize each saved listing and compare it with the original SMU records."""
import argparse
import csv
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, os.environ.get("XDT99", str(ROOT.parent / "xdt99")))
from xbas99 import BasicProgram


def encode(basic, line):
    number, words = basic.line(line)
    tokens = bytearray(b"".join(words))
    if tokens[0] == 0x9a:  # xbas99 trims the spaces at the end of a REM.
        tokens.extend(b" " * (len(line) - len(line.rstrip(" "))))
    if tokens.startswith(b"\x9d\xc8") and tokens[3] == ord("@"):
        tokens[3] = 0x80
    if tokens.startswith(b"\x94\xc9"):
        tokens[2] |= 0x80
    stored = 0x7fff if number == 1 else number
    if tokens[0] == 0x93:
        stored |= 0x8000
    return number, stored, bytes([len(tokens) + 1]) + tokens + b"\0"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, nargs="?", default=ROOT / "smu/listings")
    args = parser.parse_args()
    with (ROOT / "research/records.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    index = {(r["file"], int(r["listing_line"])): r for r in rows}
    if len(index) != 5279 or len(index) != len(rows):
        raise ValueError("Missing or duplicate records")
    files = sorted(args.folder.glob("*.bas"))
    if len(files) != 12:
        raise ValueError(f"Expected 12 listings in {args.folder}")
    for file in files:
        basic = BasicProgram()
        last = 0
        for line in file.read_bytes().decode("ascii").splitlines():
            number, stored, record = encode(basic, line)
            row = index.pop((file.stem, number), None)
            if not row or number <= last:
                raise ValueError(f"{file.name} line {number} is unexpected or out of order")
            if (int(row["stored_number"][1:], 16) != stored or
                    bytes.fromhex(row["record_length_tokens_zero"]) != record):
                raise ValueError(f"{file.name} line {number} differs from the saved record")
            last = number
    if index:
        raise ValueError(f"Missing {len(index)} statements")
    print(f"All {len(rows):,} statements in {len(files)} listings match the saved records.")


if __name__ == "__main__":
    main()
