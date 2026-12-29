"""Exact group-restricted Taylor exclusion for the nine H_2-unit size-six supports.

The group-diagonal Hensel lemma in size6_group_diagonal_hensel_lemma.md
shows that equal nonzero leading residues have identical full lifts and
zero leading residues are exact zero. Hence all corrections stay inside
the residue-group subspace. The first nonzero homogeneous component of G
restricted to that subspace is therefore a valid obstruction; the script
checks it exhaustively over F_19^8.
"""
from itertools import product
from math import comb

P = 19
SUPPORTS = [
    (2, 3, 4, 10, 12, 19), (2, 4, 10, 12, 18, 19),
    (2, 4, 10, 17, 18, 19), (3, 4, 5, 10, 13, 19),
    (3, 4, 9, 10, 12, 19), (3, 4, 10, 12, 15, 19),
    (3, 4, 10, 13, 18, 19), (3, 6, 10, 16, 17, 19),
    (3, 7, 9, 10, 16, 19), (4, 10, 16, 17, 18, 19),
    (6, 10, 15, 16, 17, 19), (7, 8, 10, 16, 17, 19),
    (9, 10, 15, 16, 17, 19), (10, 12, 13, 16, 17, 19),
]
EXPECTED = {
    (2, 3, 4, 10, 12, 19): (4, (9, 0, 0, 8, 10)),
    (2, 4, 10, 12, 18, 19): (0, (9, 11, 17, 17, 3)),
    (2, 4, 10, 17, 18, 19): (0, (4, 17, 18, 18, 0)),
    (3, 4, 5, 10, 13, 19): (4, (9, 0, 0, 15, 3)),
    (3, 4, 9, 10, 12, 19): (0, (16, 0, 15, 0, 7)),
    (3, 4, 10, 12, 15, 19): (1, (14, 0, 12, 12, 2)),
    (3, 4, 10, 13, 18, 19): (0, (9, 0, 3, 9, 17)),
    (3, 6, 10, 16, 17, 19): (14, (18, 16, 9, 4, 0)),
    (3, 7, 9, 10, 16, 19): (18, (16, 0, 1, 0, 0)),
    (4, 10, 16, 17, 18, 19): (0, (18, 2, 18, 0, 0)),
    (6, 10, 15, 16, 17, 19): (18, (11, 6, 0, 0, 0)),
    (7, 8, 10, 16, 17, 19): (11, (0, 0, 2, 1, 0)),
    (9, 10, 15, 16, 17, 19): (16, (7, 0, 6, 0, 0)),
    (10, 12, 13, 16, 17, 19): (1, (2, 18, 0, 1, 0)),
}


def taylor_data(U):
    """Return H_2(1)/19 and the linear gradient of G=f(1)/19."""
    k = len(U)
    c = {0: (1, [0] * k)}
    for i, m in enumerate(U):
        const = 0
        grad = [0] * k
        for j, (cj, gj) in c.items():
            if j < m:
                q = comb(m, j)
                const += q * cj
                for h in range(k):
                    grad[h] += q * gj[h]
                grad[i] += q * (m - j) * cj
        c[m] = (-const % P, [(-x) % P for x in grad])
    Ggrad = [0] * k
    H20 = comb(20, 2) // 19
    for m in U:
        W = (comb(20, m) - 20 * comb(19, m)) // 19
        cj, gj = c[m]
        for h in range(k):
            Ggrad[h] = (Ggrad[h] + W * gj[h]) % P
        H20 += (comb(20, m) * comb(20 - m, 2) // 19) * cj
    return H20 % P, tuple(Ggrad)


def taylor_G_quadratic(U):
    """Compute G modulo 19 through total degree two in independent shifts."""
    d = len(U)
    zero_exp = (0,) * d

    def const(v):
        return {zero_exp: v} if v else {}

    def addp(a, b, scale=1):
        out = a.copy()
        for e, v in b.items():
            out[e] = out.get(e, 0) + scale * v
        return {e: v % P for e, v in out.items() if v % P}

    def mulp(a, b):
        out = {}
        for e, v in a.items():
            for f, w in b.items():
                exp = tuple(x + y for x, y in zip(e, f))
                if sum(exp) <= 2:
                    out[exp] = (out.get(exp, 0) + v * w) % P
        return {e: v for e, v in out.items() if v}

    def powp(a, n):
        out = const(1)
        for _ in range(n):
            out = mulp(out, a)
        return out

    c = {0: const(1)}
    G = const(-1)
    for i, m in enumerate(U):
        r = const(1)
        r[tuple(1 if j == i else 0 for j in range(d))] = 1
        cm = {}
        for j, v in c.items():
            cm = addp(cm, mulp(v, powp(r, m - j)), -comb(m, j))
        c[m] = cm
        W = (comb(20, m) - 20 * comb(19, m)) // 19
        G = addp(G, cm, W)
    return G


# F_19^8 = F_19[zeta]/(zeta^8+7zeta^7+9zeta^6-9zeta^5-4zeta^4-9zeta^3+9zeta^2+7zeta+1).
MOD = tuple(x % P for x in (1, 7, 9, -9, -4, -9, 9, 7, 1))
ZERO = (0,) * 8
ONE = (1,) + (0,) * 7


def add(a, b):
    return tuple((x + y) % P for x, y in zip(a, b))


def neg(a):
    return tuple((-x) % P for x in a)


def scale_field(a, c):
    return tuple((c * x) % P for x in a)


def mul(a, b):
    c = [0] * 15
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] = (c[i + j] + x * y) % P
    for k in range(14, 7, -1):
        t = c[k]
        if t:
            for i in range(8):
                c[k - 8 + i] = (c[k - 8 + i] - t * MOD[i]) % P
    return tuple(c[:8])


def pow_field(a, n):
    out = ONE
    while n:
        if n & 1:
            out = mul(out, a)
        a = mul(a, a)
        n >>= 1
    return out


zeta = (0, 1, 0, 0, 0, 0, 0, 0)
roots = [pow_field(zeta, i) for i in range(17)]
assert len(set(roots)) == 17 and pow_field(zeta, 17) == ONE


# Rabin irreducibility test for the degree-eight modulus.
def poly_trim(a):
    while a and a[-1] % P == 0:
        a.pop()
    return [x % P for x in a]


def poly_rem(a, b):
    a, b = poly_trim(a[:]), poly_trim(b[:])
    inv = pow(b[-1], -1, P)
    while len(a) >= len(b):
        shift = len(a) - len(b)
        lead = a[-1] * inv % P
        for i, value in enumerate(b):
            a[i + shift] = (a[i + shift] - lead * value) % P
        a = poly_trim(a)
    return a


def poly_gcd(a, b):
    a, b = poly_trim(a[:]), poly_trim(b[:])
    while b:
        a, b = b, poly_rem(a, b)
    return a


def poly_sub(a, b):
    out = [0] * max(len(a), len(b))
    for i in range(len(out)):
        out[i] = ((a[i] if i < len(a) else 0)
                  - (b[i] if i < len(b) else 0)) % P
    return poly_trim(out)


def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % P
    return poly_trim(out)


def poly_pow_mod(a, n, modulus):
    out = [1]
    while n:
        if n & 1:
            out = poly_rem(poly_mul(out, a), modulus)
        a = poly_rem(poly_mul(a, a), modulus)
        n >>= 1
    return out


xpoly = [0, 1]
assert poly_pow_mod(xpoly, P ** 8, list(MOD)) == xpoly
assert len(poly_gcd(
    poly_sub(poly_pow_mod(xpoly, P ** 4, list(MOD)), xpoly),
    list(MOD)
)) == 1


def linear_assignments(g):
    active = [i for i, coeff in enumerate(g) if coeff % P]
    free = len(g) - len(active)
    if free >= 3:
        return None, free
    coeffs = [g[i] % P for i in active]
    terms = [[ZERO] + [scale_field(z, c) for z in roots]
             for c in coeffs]
    last = {value: exponent for exponent, value in enumerate(terms[-1])}
    count = 0
    for choice in product(range(18), repeat=len(active) - 1):
        total = ZERO
        distinct = set()
        for i, exponent in enumerate(choice):
            total = add(total, terms[i][exponent])
            if exponent:
                distinct.add(exponent - 1)
        target = neg(total)
        if target not in last:
            continue
        exponent = last[target]
        if exponent:
            distinct.add(exponent - 1)
        if len(distinct) + free >= 2:
            count += 1
    return count, free


summary = {}
for support in SUPPORTS:
    H20, gradient = taylor_data(support[:-1])
    assert (H20, gradient) == EXPECTED[support]
    G = taylor_G_quadratic(support[:-1])
    unit_exponents = [tuple(1 if j == i else 0 for j in range(5))
                      for i in range(5)]
    assert tuple(G.get(e, 0) for e in unit_exponents) == gradient
    if H20:
        summary[support] = linear_assignments(gradient)

expected_summary = {
    (2, 3, 4, 10, 12, 19): (18, 2),
    (3, 4, 5, 10, 13, 19): (1, 2),
    (3, 4, 10, 12, 15, 19): (17, 1),
    (3, 6, 10, 16, 17, 19): (17, 1),
    (3, 7, 9, 10, 16, 19): (None, 3),
    (6, 10, 15, 16, 17, 19): (None, 3),
    (7, 8, 10, 16, 17, 19): (None, 3),
    (9, 10, 15, 16, 17, 19): (None, 3),
    (10, 12, 13, 16, 17, 19): (18, 2),
}
assert summary == expected_summary
assert len(SUPPORTS) == 14 and len(summary) == 9


def active_solutions(g):
    active = [i for i, coeff in enumerate(g) if coeff % P]
    coeffs = [g[i] % P for i in active]
    terms = [[ZERO] + [scale_field(z, c) for z in roots]
             for c in coeffs]
    found = []
    for choice in product(range(18), repeat=len(coeffs)):
        total = ZERO
        for i, exponent in enumerate(choice):
            total = add(total, terms[i][exponent])
        if total == ZERO:
            found.append(choice)
    return active, found


def evaluate_quadratic(G, values):
    out = ZERO
    for exponent, coeff in G.items():
        if sum(exponent) != 2:
            continue
        term = ONE
        for value, power in zip(values, exponent):
            term = mul(term, pow_field(value, power))
        out = add(out, scale_field(term, coeff))
    return out


def taylor_G_degree(U, degree):
    """Compute G=f(1)/19 modulo 19 through the requested total degree."""
    d = len(U)
    zero_exp = (0,) * d

    def const(v):
        return {zero_exp: v % P} if v % P else {}

    def addp(a, b, scale=1):
        out = a.copy()
        for e, v in b.items():
            out[e] = out.get(e, 0) + scale * v
        return {e: v % P for e, v in out.items() if v % P}

    def mulp(a, b):
        out = {}
        for e, v in a.items():
            for f, w in b.items():
                exp = tuple(x + y for x, y in zip(e, f))
                if sum(exp) <= degree:
                    out[exp] = (out.get(exp, 0) + v * w) % P
        return {e: v for e, v in out.items() if v}

    def powp(a, n):
        out = const(1)
        for _ in range(n):
            out = mulp(out, a)
        return out

    c = {0: const(1)}
    G = const(-1)
    for i, m in enumerate(U):
        r = const(1)
        r[tuple(1 if j == i else 0 for j in range(d))] = 1
        cm = {}
        for j, v in c.items():
            cm = addp(cm, mulp(v, powp(r, m - j)), -comb(m, j))
        c[m] = cm
        W = (comb(20, m) - 20 * comb(19, m)) // 19
        G = addp(G, cm, W)
    return G


# The local modular-gcd certificate proves that the five non-19 witnesses
# include at least two distinct non-1 roots. We now use that exact minimum.
# S1 and S14 each have an all-zero active pattern and a 17-element pair
# pattern; S4 has only the all-zero active pattern.
_, sols1 = active_solutions(EXPECTED[(2, 3, 4, 10, 12, 19)][1])
assert len(sols1) == 18 and sols1.count((0, 0, 0)) == 1
assert all(x[0] == x[2] != 0 and x[1] == 0
           for x in sols1 if any(x))
_, sols14 = active_solutions(EXPECTED[(10, 12, 13, 16, 17, 19)][1])
assert len(sols14) == 18 and sols14.count((0, 0, 0)) == 1
assert all(x[1] == x[2] != 0 and x[0] == 0
           for x in sols14 if any(x))
_, sols4 = active_solutions(EXPECTED[(3, 4, 5, 10, 13, 19)][1])
assert sols4 == [(0, 0, 0)]

# S6 and S8 each have an all-zero active pattern and a 17-element
# three-equal pattern. The all-zero pattern cannot supply two distinct roots
# with only one zero-gradient witness.
_, sols6 = active_solutions(EXPECTED[(3, 4, 10, 12, 15, 19)][1])
assert len(sols6) == 18 and sols6.count((0, 0, 0, 0)) == 1
assert all(x[0] == x[1] == x[2] != 0 and x[3] == 0
           for x in sols6 if any(x))
_, sols8 = active_solutions(EXPECTED[(3, 6, 10, 16, 17, 19)][1])
assert len(sols8) == 18 and sols8.count((0, 0, 0, 0)) == 1
assert all(x[0] == x[1] == x[3] != 0 and x[2] == 0
           for x in sols8 if any(x))

# In S9, S11, S12 and S13 the two active coefficients have nonzero sum.
# Since mu_17 intersects F_19^* only in 1, both active shifts must vanish.
assert [r for r in roots if r[1:] == (0,) * 7] == [ONE]
for support in [
    (3, 7, 9, 10, 16, 19),
    (6, 10, 15, 16, 17, 19),
    (7, 8, 10, 16, 17, 19),
    (9, 10, 15, 16, 17, 19),
]:
    _, active = active_solutions(EXPECTED[support][1])
    assert active == [(0, 0)]


# S1: the nonzero active pair gives quadratic term 17*u^2. If all active
# shifts vanish, the first nonzero restricted term is
# x_2^3 + 16*x_1^2*x_2. Two distinct nonzero roots would force z^2=3 for
# z=x_2/x_1 in mu_17, impossible because mu_17 cap F_19^*={1}.
G1 = taylor_G_quadratic((2, 3, 4, 10, 12))
assert evaluate_quadratic(G1, [ONE, ZERO, ZERO, ZERO, ONE]) != ZERO
G1_3 = taylor_G_degree((2, 3, 4, 10, 12), 3)
restricted1 = {
    e: v for e, v in G1_3.items()
    if e[0] == e[3] == e[4] == 0 and sum(e) == 3
}
assert restricted1 == {(0, 0, 3, 0, 0): 1, (0, 2, 1, 0, 0): 16}
assert not any(
    sum(exponent) == 2 and exponent[0] == exponent[3] == exponent[4] == 0
    for exponent in G1
), "S1 all-zero-active quadratic restriction must vanish identically"
assert (-16) % P == 3 and 3 != 1
# In the all-zero active case, if x_2=0 there is at most one non-1 root;
# otherwise x_2 is nonzero and the displayed cubic is nonzero.


# S4: active shifts vanish; the two free nonzero roots are distinct and the
# quadratic restriction is x_1^2.
G4 = taylor_G_quadratic((3, 4, 5, 10, 13))
for i in range(17):
    for j in range(17):
        if i != j:
            assert evaluate_quadratic(
                G4, [ZERO, roots[i], roots[j], ZERO, ZERO]
            ) != ZERO


# S6: x_0=x_2=x_3=u, x_4=0; the free x_1=v must be a different nonzero root.
# The quadratic restriction is 6*u^2+3*u*v+8*v^2, with no root v/u in
# mu_17 other than the forbidden value 1.
G6 = taylor_G_quadratic((3, 4, 10, 12, 15))
for i in range(1, 17):
    assert evaluate_quadratic(
        G6, [ONE, roots[i], ONE, ONE, ZERO]
    ) != ZERO


# S8: x_0=x_1=x_3=u, x_2=0; the free x_4=v must differ from u.
# The quadratic restriction is 12*(u-v)^2.
G8 = taylor_G_quadratic((3, 6, 10, 16, 17))
for i in range(1, 17):
    assert evaluate_quadratic(
        G8, [ONE, ONE, ZERO, ONE, roots[i]]
    ) != ZERO


# S9, S12 and S13: the three zero-gradient witnesses must include at least
# two distinct nonzero roots. The quadratic restrictions have no zeros.
free_cases = [
    ((3, 7, 9, 10, 16), (ZERO, None, ZERO, None, None)),
    ((7, 8, 10, 16, 17), (None, None, ZERO, ZERO, None)),
    ((9, 10, 15, 16, 17), (ZERO, None, ZERO, None, None)),
]
for U, pattern in free_cases:
    G = taylor_G_quadratic(U)
    free_indices = [i for i, value in enumerate(pattern) if value is None]
    for exponents in product(range(18), repeat=3):
        values = [ZERO if e == 0 else roots[e - 1] for e in exponents]
        if len(set(v for v in values if v != ZERO)) < 2:
            continue
        full = list(pattern)
        for index, value in zip(free_indices, values):
            full[index] = value
        assert evaluate_quadratic(G, full) != ZERO


# S11: if x_2 != 0 the quadratic restriction 13*x_2^2 is nonzero. If
# x_2=0, at least two distinct nonzero roots among x_3,x_4 force x_3 !=0,
# and the cubic term 14*x_3^3 is then nonzero.
G11 = taylor_G_quadratic((6, 10, 15, 16, 17))
assert {
    e: v for e, v in G11.items()
    if e[0] == e[1] == 0 and sum(e) == 2
} == {(0, 0, 2, 0, 0): 13}
G11_3 = taylor_G_degree((6, 10, 15, 16, 17), 3)
restricted11 = {
    e: v for e, v in G11_3.items()
    if e[0] == e[1] == e[2] == 0 and sum(e) == 3
}
assert restricted11 == {(0, 0, 0, 3, 0): 14}


# S14: the all-zero active pattern has Q=4*x_2^2+3*x_4^2, which has no
# zero for distinct nonzero roots. In the pair pattern, Q is
# 3+11*z+4*z^2+13*w+3*w^2. It has no zero if at least one free witness
# is a root distinct from the active root 1.
G14 = taylor_G_quadratic((10, 12, 13, 16, 17))
for i in range(17):
    for j in range(17):
        if i != j:
            assert evaluate_quadratic(
                G14, [ZERO, ZERO, roots[i], ZERO, roots[j]]
            ) != ZERO
vals = [ZERO] + roots
for i, z in enumerate(vals):
    for j, w in enumerate(vals):
        # vals[0]=0, vals[1]=1; exponents 2..17 are other roots.
        if i not in range(2, 18) and j not in range(2, 18):
            continue
        assert evaluate_quadratic(
            G14, [ZERO, ONE, z, ONE, w]
        ) != ZERO


print("PASS: all nine H_2-unit supports are excluded by their first nonzero group-restricted Taylor term.")
print("The five H_2-degenerate supports remain:",
      [s for s in SUPPORTS if EXPECTED[s][0] == 0])
