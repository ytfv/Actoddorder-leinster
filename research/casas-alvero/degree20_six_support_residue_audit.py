#!/usr/bin/env python3
"""Independent exact GF(19^10) audit of two degree-20 six-support cases.

Uses only the Python standard library. It factors the squarefree initial
polynomial by deterministic-seed Cantor-Zassenhaus, enumerates every
E-compatible residue tuple, and checks the first Hensel correction equation.
This verifies finite arithmetic only, not the Newton-polygon reductions
which produce the initial polynomials and Taylor equations.
"""
from itertools import product
from random import Random

P = 19
DEG = 10
Q = P ** DEG
# Ascending coefficients of an irreducible degree-10 polynomial over F_19.
MOD = (10, 3, 14, 11, 17, 2, 8, 12, 8, 4, 1)
ZERO = (0,) * DEG
ONE = (1,) + (0,) * (DEG - 1)
RNG = Random(20261229)


def s(x):
    return (x % P,) + (0,) * (DEG - 1)


def add(a, b):
    return tuple((x + y) % P for x, y in zip(a, b))


def sub(a, b):
    return tuple((x - y) % P for x, y in zip(a, b))


def neg(a):
    return tuple((-x) % P for x in a)


def mul(a, b):
    c = [0] * (2 * DEG - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    c[i + j] = (c[i + j] + x * y) % P
    for k in range(2 * DEG - 2, DEG - 1, -1):
        v = c[k]
        if v:
            for i in range(DEG):
                c[k - DEG + i] = (c[k - DEG + i] - v * MOD[i]) % P
    return tuple(c[:DEG])


def power(a, n):
    out = ONE
    while n:
        if n & 1:
            out = mul(out, a)
        a = mul(a, a)
        n >>= 1
    return out


def inv(a):
    assert a != ZERO
    return power(a, Q - 2)


def trim(f):
    while f and f[-1] == ZERO:
        f.pop()
    return f


def fadd(a, b):
    out = [ZERO] * max(len(a), len(b))
    for i in range(len(out)):
        out[i] = add(a[i] if i < len(a) else ZERO,
                     b[i] if i < len(b) else ZERO)
    return trim(out)


def fneg(a):
    return [neg(x) for x in a]


def fsub(a, b):
    return fadd(a, fneg(b))


def fmul(a, b):
    if not a or not b:
        return []
    out = [ZERO] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x != ZERO:
            for j, y in enumerate(b):
                if y != ZERO:
                    out[i + j] = add(out[i + j], mul(x, y))
    return trim(out)


def fdivmod(a, b):
    a = trim(a[:])
    b = trim(b[:])
    assert b
    quotient = [ZERO] * max(0, len(a) - len(b) + 1)
    lead_inv = inv(b[-1])
    while len(a) >= len(b):
        shift = len(a) - len(b)
        coeff = mul(a[-1], lead_inv)
        quotient[shift] = coeff
        for j, value in enumerate(b):
            a[j + shift] = sub(a[j + shift], mul(coeff, value))
        trim(a)
    return trim(quotient), a


def fmod(a, b):
    return fdivmod(a, b)[1]


def fgcd(a, b):
    a, b = trim(a[:]), trim(b[:])
    while b:
        a, b = b, fmod(a, b)
    if not a:
        return []
    lead_inv = inv(a[-1])
    return [mul(x, lead_inv) for x in a]


def fpowmod(a, exponent, modulus):
    out = [ONE]
    a = fmod(a, modulus)
    while exponent:
        if exponent & 1:
            out = fmod(fmul(out, a), modulus)
        a = fmod(fmul(a, a), modulus)
        exponent >>= 1
    return out


def fderivative(f):
    return trim([mul(s(i), f[i]) for i in range(1, len(f))])


def base_poly(coeffs):
    return [s(c) for c in coeffs]


def random_poly(max_degree):
    return trim([tuple(RNG.randrange(P) for _ in range(DEG))
                 for _ in range(max_degree + 1)])


def split_linear(f):
    f = trim(f[:])
    if len(f) <= 2:
        return [f]
    for _ in range(200):
        h = random_poly(len(f) - 2)
        test = fsub(fpowmod(h, (Q - 1) // 2, f), [ONE])
        factor = fgcd(f, test)
        if 1 < len(factor) < len(f):
            quotient, remainder = fdivmod(f, factor)
            assert not remainder
            return split_linear(factor) + split_linear(quotient)
    raise AssertionError("Cantor-Zassenhaus failed to split a factor")


def eval_poly(f, x):
    out = ZERO
    for coeff in reversed(f):
        out = add(mul(out, x), coeff)
    return out


def sum_field(values):
    out = ZERO
    for value in values:
        out = add(out, value)
    return out


def check_irreducible_modulus():
    # Rabin criterion for degree 10: x^(19^10)=x and gcd with
    # x^(19^5)-x and x^(19^2)-x is 1.
    mod = base_poly(MOD)
    x = [ZERO, ONE]
    assert fpowmod(x, Q, mod) == fmod(x, mod)
    for exponent in (P ** 5, P ** 2):
        assert len(fgcd(mod, fsub(fpowmod(x, exponent, mod), x))) == 1


def roots_of_initial_polynomial(k, g, ell):
    # P_0(z)=k+g*z+ell*z^17. Its squarefree part splits in F_(19^10).
    f = base_poly([k, g] + [0] * 15 + [ell])
    common = fgcd(f, fderivative(f))
    squarefree, remainder = fdivmod(f, common)
    assert not remainder
    factors = split_linear(squarefree)
    assert all(len(factor) == 2 for factor in factors)
    roots = [mul(neg(factor[0]), inv(factor[1])) for factor in factors]
    assert len(set(roots)) == 16
    assert all(eval_poly(f, root) == ZERO for root in roots)
    assert s(1) in roots and s(2) in roots
    return roots


def dot_zero(values, weights):
    return sum_field([mul(s(weight), value)
                      for value, weight in zip(values, weights)]) == ZERO


def enumerate_residues(roots, weights):
    choices = [ZERO] + roots
    tuples = []
    for values in product(choices, repeat=4):
        if dot_zero(values + (ONE,), weights):
            distinct_nonzero = {value for value in values + (ONE,)
                                if value != ZERO}
            tuples.append((values, len(distinct_nonzero)))
    return tuples


def quadratic_A(r):
    a, b, c, d, e = r
    return sum_field([
        mul(s(15), mul(e, e)), mul(s(17), mul(a, e)),
        mul(s(12), mul(b, e)), mul(s(7), mul(c, e)),
        mul(s(16), mul(d, e)),
    ])


def grad_A3_A(r):
    a, b, c, d, _ = r
    return sum_field([mul(s(7), a), mul(s(15), b),
                      mul(s(4), c), d])


def quadratic_G_A(r):
    a, b, c, d, e = r
    terms = [
        (14, mul(a, a)), (14, mul(a, b)), (14, mul(a, c)),
        (6, mul(b, c)), (18, mul(a, d)), (11, mul(b, d)),
        (6, mul(c, d)), (4, mul(e, e)), (2, mul(a, e)),
        (7, mul(b, e)), (12, mul(c, e)), (3, mul(d, e)),
    ]
    return sum_field([mul(s(k), value) for k, value in terms])


def quadratic_B(r):
    a, _, c, d, e = r
    return sum_field([mul(e, e), mul(s(15), mul(a, e)),
                      mul(s(4), mul(c, e)), mul(s(13), mul(d, e))])


def grad_A3_B(r):
    a, _, c, d, _ = r
    return sum_field([mul(s(14), a), mul(s(5), c), mul(s(2), d)])


def quadratic_G_B(r):
    a, b, c, d, e = r
    terms = [
        (9, mul(a, a)), (14, mul(b, b)), (10, mul(a, b)),
        (5, mul(c, c)), (17, mul(a, c)), (14, mul(d, d)),
        (8, mul(a, d)), (15, mul(c, d)), (18, mul(e, e)),
        (4, mul(a, e)), (15, mul(c, e)), (6, mul(d, e)),
    ]
    return sum_field([mul(s(k), value) for k, value in terms])


def p1_evaluator(r, case):
    if case == "A":
        A, B, h4, ell, g = quadratic_A(r), grad_A3_A(r), 7, 2, 1
    else:
        A, B, h4, ell, g = quadratic_B(r), grad_A3_B(r), 3, 5, 12
    ell1 = neg(sum_field([A, B, s(h4), s(ell)]))

    def p1(z):
        return sum_field([
            A, mul(B, z), mul(s(h4), power(z, 2)),
            mul(ell1, power(z, 17)), mul(s(ell), power(z, 18))
        ])

    def p0_derivative(z):
        return add(s(g), mul(s(17 * ell), power(z, 16)))

    return p1, p0_derivative


def audit_double_root_splitting(tuples, roots, case):
    """Verify the double residue is exactly double and P1(2) is always nonzero."""
    root_two = s(2)
    if case == "A":
        k, g, ell = 16, 1, 2
    else:
        k, g, ell = 2, 12, 5
    p0 = base_poly([k, g] + [0] * 15 + [ell])
    p0_prime = fderivative(p0)
    p0_second = fderivative(p0_prime)
    assert eval_poly(p0, root_two) == ZERO
    assert eval_poly(p0_prime, root_two) == ZERO
    assert eval_poly(p0_second, root_two) != ZERO
    for root in roots:
        if root != root_two:
            assert eval_poly(p0_prime, root) != ZERO

    checked = 0
    for values, _distinct_count in tuples:
        r = values + (ONE,)
        p1, _ = p1_evaluator(r, case)
        assert p1(root_two) != ZERO
        checked += 1
    return checked


def second_order_simple(tuples, weights, case):
    checked = 0
    surviving = 0
    for values, _distinct_count in tuples:
        # Deliberately include the all-{0,1} residue patterns too. They are
        # already excluded by the separate two-value lemma, but testing them
        # makes this second-order screen strictly more conservative.
        if any(x == s(2) for x in values):
            continue
        checked += 1
        r = values + (ONE,)
        p1, p0d = p1_evaluator(r, case)
        corrections = []
        for value in values:
            if value == ZERO:
                corrections.append(ZERO)
            else:
                corrections.append(neg(mul(p1(value), inv(p0d(value)))))
        g2 = quadratic_G_A(r) if case == "A" else quadratic_G_B(r)
        condition = sum_field(
            [mul(s(weights[i]), corrections[i]) for i in range(4)] + [g2]
        )
        if condition == ZERO:
            surviving += 1
    return checked, surviving


def double_root_sign_audit(tuples, weights, case):
    double_tuples = []
    sign_survivors = []
    for values, distinct_count in tuples:
        positions = [i for i, x in enumerate(values) if x == s(2)]
        if not positions:
            continue
        double_tuples.append((values, distinct_count, positions))
        for signs in product((1, -1), repeat=len(positions)):
            if sum(weights[i] * sign
                   for i, sign in zip(positions, signs)) % P == 0:
                sign_survivors.append((values, distinct_count, positions))
                break
    if case == "A":
        assert len(double_tuples) == 6
        assert len(sign_survivors) == 0
        return len(double_tuples), 0, 0
    assert len(double_tuples) == 49
    assert len(sign_survivors) == 15
    # In all 15, the double root occurs only at the second coordinate,
    # whose linear G coefficient is zero.
    assert all(positions == [1] for _, _, positions in sign_survivors)
    checked = 0
    surviving = 0
    for values, distinct_count, positions in sign_survivors:
        assert distinct_count >= 2
        r = values + (ONE,)
        p1, p0d = p1_evaluator(r, case)
        corrections = []
        for i, value in enumerate(values):
            if i in positions or value == ZERO:
                corrections.append(ZERO)
            else:
                corrections.append(neg(mul(p1(value), inv(p0d(value)))))
        condition = sum_field(
            [mul(s(weights[i]), corrections[i]) for i in range(4)]
            + [quadratic_G_B(r)]
        )
        checked += 1
        if condition == ZERO:
            surviving += 1
    return len(double_tuples), len(sign_survivors), surviving


def main():
    check_irreducible_modulus()
    roots = roots_of_initial_polynomial(2, 12, 5)
    roots_a = roots_of_initial_polynomial(16, 1, 2)
    assert set(roots) == set(roots_a)

    weights_a = (9, 11, 17, 17, 3)
    weights_b = (9, 0, 3, 9, 17)
    tuples_a = enumerate_residues(roots, weights_a)
    tuples_b = enumerate_residues(roots, weights_b)
    assert len(tuples_a) == 49
    assert len(tuples_b) == 289
    assert sum(count >= 2 for _, count in tuples_a) == 48
    assert sum(count >= 2 for _, count in tuples_b) == 287

    split_a = audit_double_root_splitting(tuples_a, roots, "A")
    split_b = audit_double_root_splitting(tuples_b, roots, "B")
    assert split_a == 49
    assert split_b == 289

    simple_a = second_order_simple(tuples_a, weights_a, "A")
    simple_b = second_order_simple(tuples_b, weights_b, "B")
    assert simple_a == (43, 0)
    assert simple_b == (240, 0)

    double_a = double_root_sign_audit(tuples_a, weights_a, "A")
    double_b = double_root_sign_audit(tuples_b, weights_b, "B")
    assert double_a == (6, 0, 0)
    assert double_b == (49, 15, 0)

    print("GF(19^10) initial polynomial factorization: 16 distinct roots,")
    print("including a double root at 2 (multiplicity in P_0).")
    print("P1(2) is nonzero for every E-compatible tuple in both cases.")
    print("Case A: 49 E-compatible tuples; 43 simple cases, 6 double-root")
    print("cases; no simple case or signed double-root branch survives.")
    print("Case B: 289 E-compatible tuples; 240 simple cases, 49 double-root")
    print("cases; 15 signed branches survive first order, all at the")
    print("zero-weight second coordinate; none survives second order.")
    print("Independent exact residue/Hensel arithmetic audit passed.")


if __name__ == "__main__":
    main()
