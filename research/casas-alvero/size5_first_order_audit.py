"""Diagnostic only: deliberately relaxes the residue-zero Hensel obstruction.

The 32 supports / 53 active-subset pairs printed here are NOT actual CA
candidate cases. For an actual degree-20 CA polynomial with support U∪{19},
the reduced polynomial is x(x-1)^19. Since zero is simple and f(0)=0
exactly, Hensel uniqueness forces every support-index witness to reduce to
1. Thus the actual active subset must be all of U; see
size5-first-order-audit.md.
"""
from itertools import combinations
from math import comb

P = 19
N = 20


def all_one_recurrence(active):
    c = {0: 1}
    for m in active:
        c[m] = -sum(comb(m, j) * value for j, value in c.items())
    return c


def obstruction(active):
    c = all_one_recurrence(active)
    total = -1
    for m in active:
        numerator = comb(N, m) - N * comb(N - 1, m)
        assert numerator % P == 0
        total += (numerator // P) * c[m]
    return total % P


def elementary_support_filter(U):
    S = set(U) | {19}
    return (bool(S & {4, 16})
            and (10 in S or {5, 15} <= S)
            and (bool(S & {3, 17}) or {2, 18} <= S))


def relaxed_active_subsets(U):
    return [
        A for size in range(1, len(U) + 1)
        for A in combinations(U, size)
        if obstruction(A) == 0
    ]


def main():
    supports = [U for U in combinations(range(2, 19), 4)
                if elementary_support_filter(U)]
    assert len(supports) == 58
    scenarios = [(U, A) for U in supports
                 for A in relaxed_active_subsets(U)]
    relaxed_supports = sorted({U for U, _ in scenarios})
    assert len(relaxed_supports) == 32
    assert len(scenarios) == 53
    assert sum(len(A) == 2 for _, A in scenarios) == 27
    assert sum(len(A) == 3 for _, A in scenarios) == 21
    assert sum(len(A) == 4 for _, A in scenarios) == 5

    actual = [U for U in supports if obstruction(U) == 0]
    assert len(actual) == 5
    print(f"elementary-filter supports: {len(supports)}")
    print(f"relaxed diagnostic supports (not actual cases): {len(relaxed_supports)}")
    print(f"relaxed diagnostic pairs (not actual cases): {len(scenarios)}")
    print(f"actual all-active first-order survivors: {len(actual)}")
    for U in actual:
        print(U)


if __name__ == "__main__":
    main()
