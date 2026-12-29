#!/usr/bin/env python3
"""Exact local Taylor audit of the 14 degree-20 six-support candidates.

Uses SymPy only for exact Groebner-basis checks over GF(19). All coefficient
recurrences and univariate gcd certificates are integer arithmetic.
This is a research certificate, not a formal proof of the full conjecture.
"""
from itertools import combinations
from math import comb
import sympy as sp

P = 19
GCD_PRIME = 1013
SUPPORTS = [
    (2, 3, 4, 10, 12, 19),
    (2, 4, 10, 12, 18, 19),
    (2, 4, 10, 17, 18, 19),
    (3, 4, 5, 10, 13, 19),
    (3, 4, 9, 10, 12, 19),
    (3, 4, 10, 12, 15, 19),
    (3, 4, 10, 13, 18, 19),
    (3, 6, 10, 16, 17, 19),
    (3, 7, 9, 10, 16, 19),
    (4, 10, 16, 17, 18, 19),
    (6, 10, 15, 16, 17, 19),
    (7, 8, 10, 16, 17, 19),
    (9, 10, 15, 16, 17, 19),
    (10, 12, 13, 16, 17, 19),
]


def padd(a, b, scale=1):
    out = dict(a)
    for e, v in b.items():
        out[e] = out.get(e, 0) + scale * v
        if out[e] == 0:
            del out[e]
    return out


def pmul(a, b, max_degree):
    out = {}
    for e, x in a.items():
        for f, y in b.items():
            g = tuple(i + j for i, j in zip(e, f))
            if sum(g) <= max_degree:
                out[g] = out.get(g, 0) + x * y
                if out[g] == 0:
                    del out[g]
    return out


def ppow(a, n, dimension, max_degree):
    zero = (0,) * dimension
    out = {zero: 1}
    for _ in range(n):
        out = pmul(out, a, max_degree)
    return out


def witness_system(support, max_degree):
    """Build c_m and w_m with independent w_m=1+U_m, and w_19=1."""
    inds = [m for m in support if m < 19]
    dimension = len(inds)
    zero = (0,) * dimension
    c = {0: {zero: 1}}
    witnesses = {}
    for i, m in enumerate(inds):
        e = tuple(int(j == i) for j in range(dimension))
        w = {zero: 1, e: 1}
        witnesses[m] = w
        value = {}
        for j, cj in c.items():
            value = padd(
                value,
                pmul(cj, ppow(w, m - j, dimension, max_degree), max_degree),
                -comb(m, j),
            )
        c[m] = value

    witnesses[19] = {zero: 1}
    value = {}
    for j, cj in c.items():
        value = padd(value, cj, -comb(19, j))
    c[19] = value
    return c, witnesses


def parent_equation(c, witness, max_degree):
    dimension = len(next(iter(witness.values())).keys().__iter__().__next__()) if False else len(next(iter(c.values())).keys().__iter__().__next__())
    zero = (0,) * dimension
    value = {}
    for j, cj in c.items():
        value = padd(
            value,
            pmul(cj, ppow(witness, 20 - j, dimension, max_degree), max_degree),
            comb(20, j),
        )
    return value


def exact_taylor_data(support, max_degree=5):
    c, witnesses = witness_system(support, max_degree)
    inds = [m for m in support if m < 19]
    dimension = len(inds)
    E = {m: parent_equation(c, witnesses[m], max_degree) for m in support}
    base = E[19]
    differences = {}
    for m in inds:
        raw = padd(E[m], base, -1)
        divided = {}
        for exponent, coefficient in raw.items():
            assert coefficient % P == 0, (support, m, exponent, coefficient)
            divided[exponent] = coefficient // P
        differences[m] = divided

    degrees = {}
    for m, polynomial in differences.items():
        nonzero = [
            sum(e) for e, v in polynomial.items()
            if sum(e) <= max_degree and v % P != 0
        ]
        assert nonzero, (support, m, "no nonzero initial form")
        degrees[m] = min(nonzero)
    assert len(set(degrees.values())) == 1, (support, degrees)
    k = next(iter(degrees.values()))

    # The common linear form comes from E_19/19.
    linear = {}
    for i in range(dimension):
        exponent = tuple(int(j == i) for j in range(dimension))
        coefficient = base.get(exponent, 0)
        assert coefficient % P == 0
        value = (coefficient // P) % P
        if value:
            linear[exponent] = value

    residual_forms = {}
    for i, m in enumerate(inds):
        form = {
            e: v % P for e, v in differences[m].items()
            if sum(e) == k and v % P
        }
        assert form
        residual = {}
        for exponent, coefficient in form.items():
            assert exponent[i] >= 2, (support, m, exponent)
            reduced = list(exponent)
            reduced[i] -= 2
            residual[tuple(reduced)] = coefficient
        residual_forms[m] = residual

    # All terms of degree < k in each difference have coefficients divisible
    # by 19. This is the valuation comparison needed for the local bound.
    for m, polynomial in differences.items():
        for exponent, coefficient in polynomial.items():
            if sum(exponent) < k:
                assert coefficient % P == 0, (support, m, exponent, coefficient)

    return k, linear, residual_forms, E, differences


def expr_from_dict(poly, variables):
    result = 0
    for exponent, coefficient in poly.items():
        term = coefficient
        for variable, power in zip(variables, exponent):
            term *= variable ** power
        result += term
    return sp.expand(result)


def no_projective_initial_solution(support, linear, residual_forms):
    """Check L=R_m=0 has no nonzero projective point over Fbar_19.

    For each possible active-coordinate set M, normalize its first coordinate
    to 1, set inactive coordinates to 0, impose R_m=0 for m in M, and saturate
    by the product of the other active coordinates.
    """
    inds = [m for m in support if m < 19]
    d = len(inds)
    x = sp.symbols(f"x0:{d}")
    linear_expr = expr_from_dict(linear, x)

    for size in range(1, d + 1):
        for active in combinations(range(d), size):
            pivot = active[0]
            substitutions = {x[i]: 0 for i in range(d) if i not in active}
            substitutions[x[pivot]] = 1
            equations = [sp.expand(linear_expr.subs(substitutions))]
            for i in active:
                equations.append(
                    sp.expand(expr_from_dict(residual_forms[inds[i]], x).subs(substitutions))
                )
            free = [x[i] for i in active if i != pivot]
            if free:
                z = sp.Symbol("sat")
                equations.append(z * sp.prod(free) - 1)
                generators = tuple(free) + (z,)
                basis = sp.groebner(
                    equations, *generators, modulus=P, order="grevlex"
                )
                if not (
                    len(basis.polys) == 1
                    and basis.polys[0].as_expr() == 1
                ):
                    return False, (active, [g.as_expr() for g in basis.polys])
            elif all(int(eq) % P == 0 for eq in equations):
                return False, (active, equations)
    return True, None


def trim_mod(poly, p):
    while poly and poly[-1] % p == 0:
        poly.pop()
    return [x % p for x in poly]


def poly_add_1d(a, b, scale=1, shift=0):
    out = a + [0] * max(0, len(b) + shift - len(a))
    for i, value in enumerate(b):
        out[i + shift] += scale * value
    while out and out[-1] == 0:
        out.pop()
    return out


def poly_mul_1d(a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    while out and out[-1] == 0:
        out.pop()
    return out


def poly_pow_1d(a, n):
    out = [1]
    for _ in range(n):
        out = poly_mul_1d(out, a)
    return out


def poly_rem_mod(a, b, p):
    a, b = trim_mod(a[:], p), trim_mod(b[:], p)
    if not b:
        raise ZeroDivisionError
    inverse = pow(b[-1], -1, p)
    while len(a) >= len(b):
        shift = len(a) - len(b)
        lead = a[-1] * inverse % p
        for i, value in enumerate(b):
            a[i + shift] = (a[i + shift] - lead * value) % p
        a = trim_mod(a, p)
    return a


def poly_gcd_mod(a, b, p):
    a, b = trim_mod(a[:], p), trim_mod(b[:], p)
    while b:
        a, b = b, poly_rem_mod(a, b, p)
    if not a:
        return []
    inverse = pow(a[-1], -1, p)
    return [value * inverse % p for value in a]


def two_value_exclusion(support):
    """Exclude all assignments of the five witnesses to {1,t}, mod 1013."""
    inds = [m for m in support if m < 19]
    for mask in range(1 << len(inds)):
        c = {0: [1]}
        for i, m in enumerate(inds):
            w = [1, 1] if (mask >> i) & 1 else [1]
            value = []
            for j, cj in c.items():
                value = poly_add_1d(
                    value, poly_mul_1d(cj, poly_pow_1d(w, m - j)),
                    -comb(m, j)
                )
            c[m] = value
        c[19] = []
        for j, cj in list(c.items()):
            c[19] = poly_add_1d(c[19], cj, -comb(19, j))

        f_at_one, f_at_t = [], []
        for j, cj in c.items():
            f_at_one = poly_add_1d(f_at_one, cj, comb(20, j))
            f_at_t = poly_add_1d(
                f_at_t,
                poly_mul_1d(cj, poly_pow_1d([0, 1], 20 - j)),
                comb(20, j),
            )
        assert f_at_one and f_at_t
        # Preserve both degrees, so gcd 1 mod p certifies a nonzero
        # resultant rather than a degree-drop artefact.
        assert f_at_one[-1] % GCD_PRIME != 0
        assert f_at_t[-1] % GCD_PRIME != 0
        assert len(poly_gcd_mod(f_at_one, f_at_t, GCD_PRIME)) == 1
    return 1 << len(inds)


def all_one_data(support):
    c = {0: 1}
    for m in support:
        if m == 19:
            continue
        c[m] = -sum(comb(m, j) * value for j, value in c.items() if j < m)
    c[19] = -sum(comb(19, j) * value for j, value in c.items() if j < 19)

    g0 = -1 + sum(
        ((comb(20, m) - 20 * comb(19, m)) // 19) * c[m]
        for m in support if m < 19
    )
    h = {}
    for order in range(2, 19):
        value = comb(20, order)
        for m, coefficient in c.items():
            if m >= order:
                value += comb(20, m) * comb(20 - m, order) * coefficient
        assert value % P == 0
        h[order] = value
    first = next(order for order, value in h.items() if (value // P) % P)
    return g0, h, first


def valuation(n, p=P):
    if n == 0:
        return float("inf")
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def main():
    assert len(SUPPORTS) == 14
    summaries = []
    for support in SUPPORTS:
        k, linear, residual, equations, differences = exact_taylor_data(support)
        empty, witness = no_projective_initial_solution(support, linear, residual)
        assert empty, (support, witness)
        two_value_masks = two_value_exclusion(support)
        g0, h, r = all_one_data(support)
        assert g0 != 0
        summaries.append((support, k, r, valuation(g0), two_value_masks))
        print({
            "support": support,
            "first_difference_degree": k,
            "threshold_for_min_witness_valuation": f"1/{k - 1}",
            "first_unit_Taylor_coefficient": r,
            "v19_G0": valuation(g0),
            "projective_initial_form_system": "unit ideal on every active chart",
            "two_value_assignments_excluded": two_value_masks,
        })

    counts = {}
    for _, k, _, _, _ in summaries:
        counts[k] = counts.get(k, 0) + 1
    assert counts == {2: 9, 3: 3, 4: 1, 5: 1}

    eliminated = [
        support for support, k, r, _, _ in summaries if r in (2, 3)
    ]
    unresolved = [
        support for support, k, r, _, _ in summaries if r == 5
    ]
    assert len(eliminated) == 13
    assert unresolved == [(4, 10, 16, 17, 18, 19)]
    print("SUMMARY")
    print(f"local Newton/two-value eliminations: {len(eliminated)}/14")
    print(f"remaining support: {unresolved[0]}")


if __name__ == "__main__":
    main()
