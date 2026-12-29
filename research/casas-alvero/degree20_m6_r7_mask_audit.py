#!/usr/bin/env python3
"""Independent reconstruction of the degree-20 multiplicity-six r=7 mask census.

This script reproduces the p=5 label generator, the p=19 first-order mask
filter, the first-unit-index histogram, the 80 r=7 masks, and the 76/4 split
according to whether 6 lies outside/inside J.  It also independently factors
the residual polynomial H(z)=6 z^13+z-7 over F_19 and certifies that its
degree-10 factor is irreducible by the Frobenius/Rabin criterion.

This is the finite-field front end for the r=7 quadratic-lift investigation;
it does not yet reproduce the subsequent q^2 correction or the reported
31/43/76 mask exclusions.
"""
from itertools import product
from math import comb

P5, P19 = 5, 19
INDICES = tuple(range(6, 19))
FREE_INDICES = tuple(i for i in INDICES if i not in (10, 15))


def enumerate_p5_labels():
    labels = []
    for c in (0, 1):
        for s10 in (1, 4):  # +/-1 in F_5
            for values in product((0, 1, 4), repeat=len(FREE_INDICES)):
                s = dict(zip(FREE_INDICES, values))
                s[10], s[15] = s10, 0
                b = {20: 1, 19: (-c) % P5}
                for i in range(18, 5, -1):
                    yi = s[i]
                    b[i] = (
                        -sum(
                            comb(20 - i, j - i) * b.get(j, 0)
                            * pow(yi, j - i, P5)
                            for j in range(i + 1, 21)
                        )
                    ) % P5
                if b[10] != 4 or b[15] != 0:
                    continue
                if not any(s[i] for i in range(6, 10)):
                    continue
                condition = (
                    1 + 3 * b[16] + s10 * b[17] + b[18] - 3 * c * s10
                    - sum(
                        (comb(20, i) // 5) * b[i] * pow(s10, 10 - i, P5)
                        for i in range(6, 10)
                    )
                ) % P5
                if condition == 0:
                    labels.append((c, s))
    return labels


def p19_mask_census(labels):
    position = {i: k for k, i in enumerate(INDICES)}
    # T is the set of indices at which a p=5 label has s_i=c.
    realized_T = set()
    for c, s in labels:
        mask = 0
        for i in INDICES:
            if s[i] == c:
                mask |= 1 << position[i]
        realized_T.add(mask)

    # Superset zeta transform: compatible[J] counts realized T containing J.
    size = 1 << len(INDICES)
    compatible = [0] * size
    for mask in realized_T:
        compatible[mask] = 1
    for bit in range(len(INDICES)):
        step = 1 << bit
        for mask in range(size):
            if not mask & step:
                compatible[mask] += compatible[mask | step]

    survivors = []
    for mask in range(size):
        J = {i for i in INDICES if mask >> position[i] & 1}
        B = {20: 1, 19: 18}
        for i in range(18, 5, -1):
            if i in J:
                B[i] = (
                    -sum(
                        comb(20 - i, j - i) * B.get(j, 0)
                        for j in range(i + 1, 21)
                    )
                ) % P19
            else:
                B[i] = 0
        E0 = (
            -1 + sum((comb(20, i) // 19) * B[i] for i in INDICES)
        ) % P19
        if E0 == 0 and compatible[mask] > 0:
            first_unit = next((i for i in INDICES if B[i] != 0), None)
            survivors.append((mask, J, first_unit))
    return survivors


def trim19(a):
    a = [x % P19 for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def add19(a, b):
    return trim19([
        (a[i] if i < len(a) else 0) +
        (b[i] if i < len(b) else 0)
        for i in range(max(len(a), len(b)))
    ])


def mul19(a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % P19
    return trim19(out)


def rem19(a, b):
    a, b = trim19(a), trim19(b)
    inv = pow(b[-1], -1, P19)
    while len(a) >= len(b):
        shift = len(a) - len(b)
        factor = a[-1] * inv % P19
        for j, value in enumerate(b):
            a[shift + j] = (a[shift + j] - factor * value) % P19
        a = trim19(a)
    return a


def gcd19(a, b):
    a, b = trim19(a), trim19(b)
    while b:
        a, b = b, rem19(a, b)
    if a:
        inv = pow(a[-1], -1, P19)
        a = [value * inv % P19 for value in a]
    return a


def powmod19(a, exponent, modulus):
    out = [1]
    while exponent:
        if exponent & 1:
            out = rem19(mul19(out, a), modulus)
        a = rem19(mul19(a, a), modulus)
        exponent >>= 1
    return out


def irreducible_degree_ten(f):
    # Rabin criterion for degree 10: X^(19^10)=X and
    # gcd(f, X^(19^5)-X)=gcd(f, X^(19^2)-X)=1.
    x = [0, 1]
    if powmod19(x, 19**10, f) != rem19(x, f):
        return False
    for exponent in (5, 2):
        frobenius_difference = add19(powmod19(x, 19**exponent, f), [0, -1])
        if gcd19(f, frobenius_difference) != [1]:
            return False
    return True


def verify_residual_polynomial():
    H = trim19([ -7, 1 ] + [0] * 11 + [6])
    h10 = [3, 9, 6, 14, 9, 13, 10, 15, 9, 5, 1]
    factorization = mul19(
        mul19(
            mul19([18, 1], [10, 1]),  # z-1, z-9
            [5, 1],                   # z-14
        ),
        h10,
    )
    factorization = [(6 * value) % P19 for value in factorization]
    assert H == factorization
    assert irreducible_degree_ten(h10)


def main():
    labels = enumerate_p5_labels()
    assert len(labels) == 135254

    survivors = p19_mask_census(labels)
    assert len(survivors) == 340
    histogram = {}
    for _, _, first_unit in survivors:
        histogram[first_unit] = histogram.get(first_unit, 0) + 1
    assert histogram == {
        6: 175, 7: 80, 8: 49, 9: 16, 10: 11,
        11: 4, 12: 3, 13: 1, 14: 1,
    }

    r7 = [item for item in survivors if item[2] == 7]
    with_six = sum(6 in J for _, J, _ in r7)
    without_six = sum(6 not in J for _, J, _ in r7)
    assert len(r7) == 80
    assert (with_six, without_six) == (4, 76)

    verify_residual_polynomial()
    print("p=5 labels:", len(labels))
    print("p=19 and p=5-compatible masks:", len(survivors))
    print("first-unit-index histogram:", histogram)
    print("r=7 masks:", len(r7), "(6 in J:", with_six,
          "; 6 outside J:", without_six, ")")
    print("H(z)=6z^13+z-7 factors as 6(z-1)(z-9)(z-14)h_10(z)")
    print("h_10 is irreducible over F_19 by the degree-10 Rabin test.")
    print("Independent r=7 mask-frontier audit passed.")


if __name__ == "__main__":
    main()
