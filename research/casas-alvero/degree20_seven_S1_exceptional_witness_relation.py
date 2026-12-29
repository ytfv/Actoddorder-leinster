#!/usr/bin/env python3
"""Enumerate the first-order S1 witness-label constraint in the exceptional branch.

In the C^16=15 branch the residual polynomial is
    Fbar(Z)=Z^17+Z+C,
with a unique double root t satisfying t^16=10 and C=8t. Scaling Z=tW
puts all residual roots in the splitting field of
    Q(W)=10W^17+W+8.

The exact first-order H_2 recurrence gives
    C = 10 z_3 + 17 z_10 + 9 z_12 + 18 z_14,
where z_m is the scaled displacement u_m/pi. Consequently the four witness
residues w_m=z_m/t must satisfy
    10 w_3 + 17 w_10 + 9 w_12 + 18 w_14 = 8.

This program constructs the full 16-element root set of Q in F_(19^10),
checks the two irreducible quintic factors by Frobenius, and exhausts all
16^4 choices. It is a necessary-condition filter, not an exclusion.
"""
from __future__ import annotations

from math import comb

P = 19
ZERO5 = (0, 0, 0, 0, 0)
ONE5 = (1, 0, 0, 0, 0)


def add5(a, b):
    return tuple((x + y) % P for x, y in zip(a, b))


def sub5(a, b):
    return tuple((x - y) % P for x, y in zip(a, b))


def scale5(a, c):
    return tuple((c * x) % P for x in a)


def mul5(a, b):
    """Multiply in F_19[a]/(a^5+a^4+7a^3+13a^2+12)."""
    t = [0] * 9
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            t[i + j] = (t[i + j] + x * y) % P
    # a^5 = -a^4-7a^3-13a^2-12.
    for k in range(8, 4, -1):
        c = t[k]
        t[k] = 0
        t[k - 5] = (t[k - 5] - 12 * c) % P
        t[k - 3] = (t[k - 3] - 13 * c) % P
        t[k - 2] = (t[k - 2] - 7 * c) % P
        t[k - 1] = (t[k - 1] - c) % P
    return tuple(t[:5])


def pow5(a, exponent):
    result = ONE5
    while exponent:
        if exponent & 1:
            result = mul5(result, a)
        exponent //= 2
        if exponent:
            a = mul5(a, a)
    return result


def add10(x, y):
    return (add5(x[0], y[0]), add5(x[1], y[1]))


def sub10(x, y):
    return (sub5(x[0], y[0]), sub5(x[1], y[1]))


def scale10(x, c):
    return (scale5(x[0], c), scale5(x[1], c))


def mul10(x, y):
    """Multiply in F_(19^5)[b]/(b^2+3b+13)."""
    ac = mul5(x[0], y[0])
    bd = mul5(x[1], y[1])
    adbc = add5(mul5(x[0], y[1]), mul5(x[1], y[0]))
    # b^2 = -3b-13.
    return (sub5(ac, scale5(bd, 13)), sub5(adbc, scale5(bd, 3)))


def pow10(x, exponent):
    result = (ONE5, ZERO5)
    while exponent:
        if exponent & 1:
            result = mul10(result, x)
        exponent //= 2
        if exponent:
            x = mul10(x, x)
    return result


def poly_trim(poly):
    out = [x % P for x in poly] or [0]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_add(a, b):
    out = [0] * max(len(a), len(b))
    for i, x in enumerate(a):
        out[i] = (out[i] + x) % P
    for i, x in enumerate(b):
        out[i] = (out[i] + x) % P
    return poly_trim(out)


def poly_sub(a, b):
    return poly_add(a, [(-x) % P for x in b])


def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % P
    return poly_trim(out)


def poly_divmod(a, b):
    rem = poly_trim(a)
    den = poly_trim(b)
    if den == [0]:
        raise ZeroDivisionError
    inv = pow(den[-1], -1, P)
    q = [0] * max(1, len(rem) - len(den) + 1)
    while rem != [0] and len(rem) >= len(den):
        shift = len(rem) - len(den)
        coefficient = rem[-1] * inv % P
        q[shift] = coefficient
        for j, v in enumerate(den):
            rem[j + shift] = (rem[j + shift] - coefficient * v) % P
        rem = poly_trim(rem)
    return poly_trim(q), rem


def poly_mod(a, modulus):
    return poly_divmod(a, modulus)[1]


def poly_powmod(a, exponent, modulus):
    result = [1]
    base = poly_mod(a, modulus)
    while exponent:
        if exponent & 1:
            result = poly_mod(poly_mul(result, base), modulus)
        exponent //= 2
        if exponent:
            base = poly_mod(poly_mul(base, base), modulus)
    return result


def poly_gcd(a, b):
    left, right = poly_trim(a), poly_trim(b)
    while right != [0]:
        left, right = right, poly_divmod(left, right)[1]
    if left == [0]:
        return [0]
    inv = pow(left[-1], -1, P)
    return poly_trim([(inv * x) % P for x in left])


def is_irreducible_quintic(poly):
    """For degree 5, gcd(f,X^(19)-X)=1 and X^(19^5)=X suffice."""
    x = [0, 1]
    return (
        poly_gcd(poly, poly_sub(poly_powmod(x, P, poly), x)) == [1]
        and poly_powmod(x, P**5, poly) == poly_mod(x, poly)
    )


def construct_roots():
    q_a = [12, 0, 13, 7, 1, 1]
    q_b = [4, 18, 7, 2, 13, 1]
    assert is_irreducible_quintic(q_a)
    assert is_irreducible_quintic(q_b)

    # b^2+3b+13 has discriminant 14, a nonsquare in F_19. It
    # remains nonsquare over the odd-degree extension F_(19^5).
    assert pow(14, 9, P) == P - 1

    roots = []
    roots.append(((10, 0, 0, 0, 0), ZERO5))  # W=10
    roots.append((ONE5, ZERO5))              # W=1 (double)

    beta = (ZERO5, ONE5)
    roots.extend([
        beta,
        ((16, 0, 0, 0, 0), (18, 0, 0, 0, 0)),
        ((4, 0, 0, 0, 0), ONE5),
        (ONE5, (18, 0, 0, 0, 0)),
    ])

    alpha = (0, 1, 0, 0, 0)
    for j in range(5):
        roots.append((pow5(alpha, P**j), ZERO5))

    beta_root = (1, P - 1, 0, 0, 0)
    for j in range(5):
        roots.append((pow5(beta_root, P**j), ZERO5))

    assert len(roots) == 16 and len(set(roots)) == 16

    for root in roots:
        value = add10(
            add10(scale10(pow10(root, 17), 10), root),
            ((8, 0, 0, 0, 0), ZERO5),
        )
        assert value == (ZERO5, ZERO5), (root, value)
    return roots


def enumerate_relation_solutions(roots):
    """Exhaust relation for (w3,w10,w12,w14), returning index tuples."""
    target = ((8, 0, 0, 0, 0), ZERO5)
    solutions = []
    for i, x in enumerate(roots):
        for j, y in enumerate(roots):
            partial_xy = add10(scale10(x, 10), scale10(y, 17))
            for k, z in enumerate(roots):
                partial = add10(partial_xy, scale10(z, 9))
                w = scale10(sub10(target, partial), pow(18, -1, P))
                if w in roots:
                    solutions.append((i, j, k, roots.index(w)))
    assert len(solutions) == len(set(solutions))
    return solutions


def verify_s1_recurrence_relation():
    """Tie relation coefficients to the independently audited S1 recurrence."""
    from degree20_seven_S1_root_cluster_bridge import (
        hasse_value_divided_by_19,
        reconstruct_coefficients,
    )

    b = reconstruct_coefficients()
    h2 = hasse_value_divided_by_19(b, 2)
    assert h2 == (0, 10, 0, 17, 9, 18, 0), h2
    return h2




def verify_f1_relation():
    """Return the linear part of f(1)/19 forced by the order-one witness.

    Since H_1 f(1)=0, the recurrence for b_19 gives
        f(1) = sum_{m<19} (m-19) binom(20,m) b_m.
    The m=0 term is -19; all active m in S1 have 19 | binom(20,m).
    Dividing by 19 and reducing the first-order polynomial modulo 19 gives
        14*u_3 + 12*u_10 + 12*u_12 + O(u^2),
    with zero constant term. The CA root condition f(1)=0 and u=pi*z
    therefore imply 14*z_3 + 12*z_10 + 12*z_12 = 0.
    """
    from degree20_seven_S1_root_cluster_bridge import (
        reconstruct_coefficients,
    )

    coefficients = reconstruct_coefficients()
    result = (0,) * 7
    for m, coefficient in coefficients.items():
        numerator = (m - 19) * comb(20, m)
        assert numerator % 19 == 0
        result = tuple(
            (result[i] + (numerator // 19) * coefficient[i]) % P
            for i in range(7)
        )
    assert result == (0, 14, 0, 12, 12, 0, 0), result
    return result


def enumerate_combined_relation_solutions(roots):
    """Intersect the H_2 and f(1) first-order relations."""
    candidates = enumerate_relation_solutions(roots)
    survivors = []
    for i, j, k, ell in candidates:
        # f(1)=0 gives 14*w3 + 12*w10 + 12*w12 = 0.
        value = add10(
            add10(scale10(roots[i], 14), scale10(roots[j], 12)),
            scale10(roots[k], 12),
        )
        if value == (ZERO5, ZERO5):
            survivors.append((i, j, k, ell))

    # The unique surviving tuple consists of the simple root W=10.
    assert survivors == [(0, 0, 0, 0)], survivors
    assert roots[0] == ((10, 0, 0, 0, 0), ZERO5)
    # Q'(10) = 170*10^16+1 = 16 in F_19.
    assert (170 * pow(10, 16, P) + 1) % P == 16
    return survivors


def main():
    verify_s1_recurrence_relation()
    f1 = verify_f1_relation()
    roots = construct_roots()
    solutions = enumerate_relation_solutions(roots)
    combined = enumerate_combined_relation_solutions(roots)
    print("S1 exceptional witness compatibility audit: PASS")
    print("distinct roots of scaled residual Q:", len(roots))
    print("H_2-only four-label tuples:", len(solutions), "of", len(roots) ** 4)
    print("f(1)/19 first-order vector:", f1)
    print("four-label tuples satisfying both necessary relations:", len(combined))
    print("six-label tuples after leaving w4 and w15 unrestricted:", len(combined) * len(roots) ** 2)
    print("all six-label tuples:", len(roots) ** 6)
    print("the four constrained witnesses all reduce to the simple root W=10")
    print("This is a necessary-condition filter, not an S1 exclusion.")


if __name__ == "__main__":
    main()
