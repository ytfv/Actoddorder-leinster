"""Exact F_19^8 first- and second-order residue checks for size-six supports.

For the nine supports with H_2(1)/19 nonzero, the Newton polygon gives
17 shifted roots of valuation 1/17. Their leading residues are a common
scalar times mu_17. The exact linear Taylor equation for G=f(1)/19 is
checked in F_19^8; the quadratic Taylor equation eliminates the remaining
six cases. Together with the two-value exclusion, this removes all nine
H_2-unit supports. Five H_2-constant-zero supports remain.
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
        if len(distinct) + free >= 3:
            count += 1
    return count, free


eliminated_linear = []
summary = {}
for support in SUPPORTS:
    H20, gradient = taylor_data(support[:-1])
    assert (H20, gradient) == EXPECTED[support]
    G = taylor_G_quadratic(support[:-1])
    unit_exponents = [tuple(1 if j == i else 0 for j in range(5))
                      for i in range(5)]
    assert tuple(G.get(e, 0) for e in unit_exponents) == gradient
    if H20:
        count, free = linear_assignments(gradient)
        summary[support] = (count, free)
        if count == 0:
            eliminated_linear.append(support)

assert eliminated_linear == [
    (3, 4, 5, 10, 13, 19),
    (3, 4, 10, 12, 15, 19),
    (3, 6, 10, 16, 17, 19),
]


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


# The two q=2 cases have exactly 17 nonzero active solutions, each forcing
# the indicated opposite-coefficient pair to the same root and the third
# active witness to 1 (zero shift).
active, solutions = active_solutions(EXPECTED[(2, 3, 4, 10, 12, 19)][1])
solutions = [choice for choice in solutions if any(choice)]
assert len(solutions) == 17
assert all(choice[0] == choice[2] != 0 and choice[1] == 0
           for choice in solutions)
active, solutions = active_solutions(EXPECTED[(10, 12, 13, 16, 17, 19)][1])
solutions = [choice for choice in solutions if any(choice)]
assert len(solutions) == 17
assert all(choice[1] == choice[2] != 0 and choice[0] == 0
           for choice in solutions)

# In the four q=3 cases the two active coefficients do not sum to zero.
# Since mu_17 intersects F_19^* only in 1, their only zero-sum assignment
# is that both active shifts vanish.
assert [r for r in roots if r[1:] == (0,) * 7] == [ONE]
for support, coeffs in [
    ((3, 7, 9, 10, 16, 19), (16, 1)),
    ((6, 10, 15, 16, 17, 19), (11, 6)),
    ((7, 8, 10, 16, 17, 19), (2, 1)),
    ((9, 10, 15, 16, 17, 19), (7, 6)),
]:
    assert sum(coeffs) % P != 0
    _, active_solutions_here = active_solutions(EXPECTED[support][1])
    assert active_solutions_here == [(0,) * len(coeffs)]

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


# S1: x_0=x_4=u, x_3=0; x_1,x_2 are distinct roots different from u.
G1 = taylor_G_quadratic((2, 3, 4, 10, 12))
for i in range(1, 17):
    for j in range(1, 17):
        if i == j:
            continue
        assert evaluate_quadratic(
            G1, [ONE, roots[i], roots[j], ZERO, ONE]
        ) != ZERO

# S14: x_1=x_3=u, x_0=0; x_2,x_4 are distinct roots different from u.
G14 = taylor_G_quadratic((10, 12, 13, 16, 17))
for i in range(1, 17):
    for j in range(1, 17):
        if i == j:
            continue
        assert evaluate_quadratic(
            G14, [ZERO, ONE, roots[i], ONE, roots[j]]
        ) != ZERO

# The remaining four cases have three zero-gradient coordinates. Their
# active coordinates are zero, and the three free coordinates must be
# pairwise distinct nonzero 17th roots.
free_cases = [
    ((3, 7, 9, 10, 16), (ZERO, None, ZERO, None, None)),
    ((6, 10, 15, 16, 17), (ZERO, ZERO, None, None, None)),
    ((7, 8, 10, 16, 17), (None, None, ZERO, ZERO, None)),
    ((9, 10, 15, 16, 17), (ZERO, None, ZERO, None, None)),
]
for U, pattern in free_cases:
    G = taylor_G_quadratic(U)
    free_indices = [i for i, value in enumerate(pattern) if value is None]
    for exponents in product(range(17), repeat=3):
        if len(set(exponents)) != 3:
            continue
        values = list(pattern)
        for index, exponent in zip(free_indices, exponents):
            values[index] = roots[exponent]
        assert evaluate_quadratic(G, values) != ZERO

print("Eliminated all nine H_2-unit size-six supports by exact F_19^8 linear/quadratic residue checks.")
print("Five H_2-constant-zero supports remain for higher-order Newton analysis:",
      [s for s in SUPPORTS if EXPECTED[s][0] == 0])
