from itertools import combinations
from math import comb

P = 19
N = 20


def all_one_recurrence(active):
    """Return c_m modulo 19 for the normalized witness recurrence y_m=1."""
    c = {0: 1}
    for m in active:
        c[m] = -sum(comb(m, j) * value for j, value in c.items())
    return c


def obstruction(active):
    """The residue of -1 + sum W(m)c_m, computed as an integer."""
    c = all_one_recurrence(active)
    total = -1
    for m in active:
        numerator = comb(N, m) - N * comb(N - 1, m)
        assert numerator % P == 0
        total += (numerator // P) * c[m]
    return total % P


def elementary_support_filter(U):
    # The support is U union {19}; these are the existing necessary
    # conditions from reductions modulo 2, 5, and 17.
    S = set(U) | {19}
    p2 = bool(S & {4, 16})
    p5 = 10 in S or {5, 15} <= S
    p17 = bool(S & {3, 17}) or {2, 18} <= S
    return p2 and p5 and p17


def compatible_active_subsets(U):
    return [
        A
        for size in range(1, len(U) + 1)
        for A in combinations(U, size)
        if obstruction(A) == 0
    ]


def main():
    supports = [
        U for U in combinations(range(2, 19), 4)
        if elementary_support_filter(U)
    ]
    assert len(supports) == 58

    scenarios = [(U, A) for U in supports
                 for A in compatible_active_subsets(U)]
    survivors = sorted({U for U, _ in scenarios})
    assert len(survivors) == 32
    assert len(scenarios) == 53
    assert sum(len(A) == 2 for _, A in scenarios) == 27
    assert sum(len(A) == 3 for _, A in scenarios) == 21
    assert sum(len(A) == 4 for _, A in scenarios) == 5
    assert sum(obstruction(U) == 0 for U in supports) == 5

    print(f"elementary-filter supports: {len(supports)}")
    print(f"corrected support survivors: {len(survivors)}")
    print(f"active-subset scenarios: {len(scenarios)}")
    for U in survivors:
        active = compatible_active_subsets(U)
        print(f"{U}: {active}")


if __name__ == "__main__":
    main()
