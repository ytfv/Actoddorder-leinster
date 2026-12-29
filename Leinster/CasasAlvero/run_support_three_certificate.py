#!/usr/bin/env python3
"""Assemble and verify the 16 independently generated support-three blocks."""
from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
VERIFIER = HERE / "verify_support_three_certificate.py"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", type=Path, default=Path("."))
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("degree20_support_three_certificates.csv"),
    )
    args = parser.parse_args()

    rows: list[dict[str, str]] = []
    fields: list[str] | None = None
    for r in range(1, 17):
        part = args.input_dir / f"support_three_r{r}.csv"
        if not part.is_file():
            raise FileNotFoundError(f"missing support block r={r}: {part}")
        with part.open(newline="", encoding="utf-8") as stream:
            reader = csv.DictReader(stream)
            if fields is None:
                fields = reader.fieldnames
            elif fields != reader.fieldnames:
                raise AssertionError("certificate schema changed between blocks")
            block = list(reader)
        expected_block = math.comb(18 - r, 2)
        if len(block) != expected_block:
            raise AssertionError(
                f"r={r}: expected {expected_block} rows, found {len(block)}"
            )
        if any(int(row["r"]) != r for row in block):
            raise AssertionError(f"r={r}: block contains a different support index")
        rows.extend(block)

    if len(rows) != 816 or fields is None:
        raise AssertionError(f"expected 816 rows, assembled {len(rows)}")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {args.output}")

    subprocess.run(
        [sys.executable, str(VERIFIER), str(args.output)],
        cwd=HERE,
        check=True,
    )


if __name__ == "__main__":
    main()
