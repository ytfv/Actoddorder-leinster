#!/usr/bin/env python3
"""Cross-check the p=17 companion sieve in both possible b_18 branches.

The b_18=1 branch is computed in sieve_m6.py over F_17. The b_18=0
branch is exhaustively enumerated over F_(17^2) by p17_m6_b18zero.c.
This script checks which degree-20 m=6 centroid sets are compatible
with either branch.
"""

import sys
from pathlib import Path

from sieve_m6 import p5_p19_sieve, p17_companion_filter_m6


def main(mask_file):
    lines = Path(mask_file).read_text(encoding="utf-8").splitlines()
    if len(lines) < 2:
        raise ValueError("missing p=17 mask output")
    if lines[0] != "passing_assignments=14776":
        raise AssertionError(f"unexpected F_17^2 assignment count: {lines[0]}")
    if lines[1] != "distinct_masks=1041":
        raise AssertionError(f"unexpected F_17^2 mask count: {lines[1]}")
    masks_b0 = {int(line) for line in lines[2:] if line.strip()}

    stage = p5_p19_sieve(6)
    candidates = [tuple(J) for J in stage["compatible_sets_after_low_restriction"]]
    stage_b1 = p17_companion_filter_m6([list(J) for J in candidates])
    masks_b1 = set(stage_b1["p17_allowed_masks"])

    branch0_only = branch1_only = both = eliminated = 0
    survivors = []
    for J in candidates:
        if 17 not in J:
            survivors.append(J)
            continue

        maskJ = sum(1 << (k - 6) for k in J)
        ok1 = any((mask & maskJ) == maskJ for mask in masks_b1)

        # In the b_18=0 branch, y_18=0 and y_17=1.
        # C masks use bits 0..10 for indices 6..16; add bit 11 for 17.
        ok0 = False
        if 18 not in J:
            maskJ_6_17 = maskJ
            ok0 = any((((mask | (1 << 11)) & maskJ_6_17) == maskJ_6_17)
                      for mask in masks_b0)

        if ok0 or ok1:
            survivors.append(J)
            if ok0 and ok1:
                both += 1
            elif ok0:
                branch0_only += 1
            else:
                branch1_only += 1
        else:
            eliminated += 1

    counts = {
        "candidate_sets": len(candidates),
        "candidate_sets_containing_17": sum(17 in J for J in candidates),
        "b18_zero_masks": len(masks_b0),
        "b18_one_masks": len(masks_b1),
        "survive_both_branches": both,
        "survive_only_b18_zero": branch0_only,
        "survive_only_b18_one": branch1_only,
        "eliminated_by_p17": eliminated,
        "total_survivors": len(survivors),
    }
    expected = {
        "candidate_sets": 340,
        "candidate_sets_containing_17": 168,
        "b18_zero_masks": 1041,
        "b18_one_masks": 129,
        "survive_both_branches": 71,
        "survive_only_b18_zero": 15,
        "survive_only_b18_one": 71,
        "eliminated_by_p17": 11,
        "total_survivors": 329,
    }
    if counts != expected:
        raise AssertionError(f"p=17 branch cross-check failed: {counts}")
    print("PASS: p=17 F_17 and F_(17^2) companion branches")
    for key, value in counts.items():
        print(f"{key}={value}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python check_p17_m6_extension.py p17_m6_b18zero_masks.txt")
    main(sys.argv[1])
