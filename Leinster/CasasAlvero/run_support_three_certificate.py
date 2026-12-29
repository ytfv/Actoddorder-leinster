#!/usr/bin/env python3
"""Rebuild all 816 support-three certificates in memory-isolated blocks."""
from __future__ import annotations

import argparse
import csv
import io
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
GENERATOR = HERE / "support_three_univariate.py"
VERIFIER = HERE / "verify_support_three_certificate.py"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=HERE / "degree20_support_three_certificates.csv",
    )
    args = parser.parse_args()

    rows: list[dict[str, str]] = []
    fields: list[str] | None = None
    with tempfile.TemporaryDirectory(prefix="casas-alvero-support3-") as tmp:
        tmpdir = Path(tmp)
        for r in range(1, 17):
            part = tmpdir / f"r{r}.csv"
            subprocess.run(
                [
                    sys.executable,
                    str(GENERATOR),
                    "--r-min", str(r),
                    "--r-max", str(r),
                    "--output", str(part),
                ],
                cwd=HERE,
                check=True,
            )
            with part.open(newline="", encoding="utf-8") as stream:
                reader = csv.DictReader(stream)
                if fields is None:
                    fields = reader.fieldnames
                elif fields != reader.fieldnames:
                    raise AssertionError("certificate schema changed between blocks")
                rows.extend(reader)

    if len(rows) != 816 or fields is None:
        raise AssertionError(f"expected 816 rows, generated {len(rows)}")

    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    payload = buffer.getvalue()

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(payload, encoding="utf-8")
    print(f"Wrote {len(rows)} rows to {args.output}")

    subprocess.run(
        [sys.executable, str(VERIFIER), str(args.output)],
        cwd=HERE,
        check=True,
    )


if __name__ == "__main__":
    main()
