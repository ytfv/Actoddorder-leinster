#!/usr/bin/env python3
"""Independent exact Hensel audit of the nine degree-20 H2-unit supports.

The audit reconstructs the normalized coefficient recurrence through degree
three, builds F_19^8, enumerates projective mu_17 residue assignments, and
uses the corrected second-order equation after simple-root Hensel lifting.
Two exceptional supports survive that quadratic test in 16 patterns each;
their cubic terms are then shown to be nonzero, with correction terms
vanishing on those forced coordinate subspaces.
"""
from itertools import product
from math import comb

P, D = 19, 8
MOD = tuple(x % P for x in (1, 7, 9, -9, -4, -9, 9, 7, 1))
ZERO = (0,) * D
ONE = (1,) + (0,) * (D - 1)

SUPPORTS = (
    (2, 3, 4, 10, 12, 19),
    (3, 4, 5, 10, 13, 19),
    (3, 4, 10, 12, 15, 19),
    (3, 6, 10, 16, 17, 19),
    (3, 7, 9, 10, 16, 19),
    (6, 10, 15, 16, 17, 19),
    (7, 8, 10, 16, 17, 19),
    (9, 10, 15, 16, 17, 19),
    (10, 12, 13, 16, 17, 19),
)
EXPECTED = {
    (2, 3, 4, 10, 12, 19): (4, 13, (12, 0, 0, 4, 17), (9, 0, 0, 8, 10), 336, 16),
    (3, 4, 5, 10, 13, 19): (4, 1, (1, 0, 0, 12, 18), (9, 0, 0, 15, 3), 16, 0),
    (3, 4, 10, 12, 15, 19): (1, 4, (16, 0, 14, 0, 14), (14, 0, 12, 12, 2), 16, 0),
    (3, 6, 10, 16, 17, 19): (14, 0, (6, 6, 13, 18, 0), (18, 16, 9, 4, 0), 16, 0),
    (3, 7, 9, 10, 16, 19): (18, 6, (0, 0, 2, 0, 0), (16, 0, 1, 0, 0), 336, 0),
    (6, 10, 15, 16, 17, 19): (18, 0, (10, 10, 0, 0, 0), (11, 6, 0, 0, 0), 336, 16),
    (7, 8, 10, 16, 17, 19): (11, 0, (8, 0, 5, 14, 0), (0, 0, 2, 1, 0), 336, 0),
    (9, 10, 15, 16, 17, 19): (16, 0, (16, 0, 6, 0, 0), (7, 0, 6, 0, 0), 336, 0),
    (10, 12, 13, 16, 17, 19): (1, 0, (6, 17, 0, 14, 0), (2, 18, 0, 1, 0), 336, 0),
}

# Arithmetic in K = F_19[zeta]/(zeta^8+7zeta^7+9zeta^6-9zeta^5
#                                  -4zeta^4-9zeta^3+9zeta^2+7zeta+1).
def fadd(a, b):
    return tuple((x + y) % P for x, y in zip(a, b))

def fneg(a):
    return tuple((-x) % P for x in a)

def fscale(a, c):
    return tuple((c * x) % P for x in a)

def fmul(a, b):
    c = [0] * (2 * D - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    c[i + j] = (c[i + j] + x * y) % P
    for k in range(2 * D - 2, D - 1, -1):
        q = c[k]
        if q:
            for j in range(D):
                c[k - D + j] = (c[k - D + j] - q * MOD[j]) % P
    return tuple(c[:D])

def fpow(a, n):
    out = ONE
    while n:
        if n & 1:
            out = fmul(out, a)
        a = fmul(a, a)
        n >>= 1
    return out

# Verify that the defining polynomial is irreducible by Rabin's criterion.
def trim(a):
    while a and a[-1] % P == 0:
        a.pop()
    return [x % P for x in a]

def prem(a, b):
    a, b = trim(a[:]), trim(b[:])
    inv = pow(b[-1], -1, P)
    while len(a) >= len(b):
        shift = len(a) - len(b)
        q = a[-1] * inv % P
        for j, v in enumerate(b):
            a[shift + j] = (a[shift + j] - q * v) % P
        a = trim(a)
    return a

def pgcd(a, b):
    a, b = trim(a[:]), trim(b[:])
    while b:
        a, b = b, prem(a, b)
    if not a:
        return []
    return [x * pow(a[-1], -1, P) % P for x in a]

def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % P
    return trim(out)

def ppowmod(a, n, modulus):
    out = [1]
    while n:
        if n & 1:
            out = prem(pmul(out, a), modulus)
        a = prem(pmul(a, a), modulus)
        n >>= 1
    return out

def psub(a, b):
    return trim([((a[i] if i < len(a) else 0) -
                  (b[i] if i < len(b) else 0)) % P
                 for i in range(max(len(a), len(b)))])

xpoly = [0, 1]
assert ppowmod(xpoly, P**D, list(MOD)) == xpoly
assert pgcd(psub(ppowmod(xpoly, P**(D // 2), list(MOD)), xpoly),
             list(MOD)) == [1]

zeta = (0, 1, 0, 0, 0, 0, 0, 0)
MU17 = tuple(fpow(zeta, i) for i in range(17))
assert len(set(MU17)) == 17 and fpow(zeta, 17) == ONE
CHOICES = (ZERO,) + MU17

# Sparse multivariate polynomial arithmetic, truncated by total degree.
def padd(a, b, multiplier=1):
    out = a.copy()
    for e, v in b.items():
        out[e] = out.get(e, 0) + multiplier * v
    return {e: v for e, v in out.items() if v}

def pmult(a, b, cutoff):
    out = {}
    for e, v in a.items():
        for q, w in b.items():
            r = tuple(x + y for x, y in zip(e, q))
            if sum(r) <= cutoff:
                out[r] = out.get(r, 0) + v * w
    return {e: v for e, v in out.items() if v}

def ppow(a, n, cutoff, zero_exp):
    out = {zero_exp: 1}
    for _ in range(n):
        out = pmult(out, a, cutoff)
    return out

def build_expansions(U, cutoff=3):
    """Reconstruct c_m, G=f(1)/19, and A_k=f^[k](1)/19."""
    d = len(U)
    zero_exp = (0,) * d
    c = {0: {zero_exp: 1}}
    for i, m in enumerate(U):
        witness = {zero_exp: 1}
        unit_exp = tuple(int(j == i) for j in range(d))
        witness[unit_exp] = 1
        cm = {}
        for j, cj in c.items():
            cm = padd(cm, pmult(cj, ppow(witness, m - j, cutoff,
                                        zero_exp), cutoff), -comb(m, j))
        c[m] = cm

    G = {zero_exp: -1}
    for m, cm in c.items():
        if m:
            weight = (comb(20, m) - 20 * comb(19, m)) // 19
            G = padd(G, cm, weight)

    def A(k):
        out = {}
        factor = comb(20, k) // 19
        for m, cm in c.items():
            if m <= 20 - k:
                out = padd(out, cm, factor * comb(20 - k, m))
        return {e: v % P for e, v in out.items() if v % P}

    G = {e: v % P for e, v in G.items() if v % P}
    return G, A(2), A(3)

def dot_residue(weights, values):
    out = ZERO
    for w, v in zip(weights, values):
        out = fadd(out, fscale(v, w))
    return out

def eval_homogeneous(poly, values, degree):
    out = ZERO
    powers = [[ONE, v, fmul(v, v), fmul(fmul(v, v), v)]
              for v in values]
    for exponent, coefficient in poly.items():
        if sum(exponent) != degree:
            continue
        term = ONE
        for i, power in enumerate(exponent):
            if power:
                term = fmul(term, powers[i][power])
        out = fadd(out, fscale(term, coefficient))
    return out

def projective_assignments(weights):
    """Represent each common mu_17-scaling orbit by first nonzero entry 1."""
    for pivot in range(5):
        prefix = [ZERO] * pivot + [ONE]
        for tail in product(CHOICES, repeat=4 - pivot):
            values = tuple(prefix + list(tail))
            if len({v for v in values if v != ZERO}) < 2:
                continue
            if dot_residue(weights, values) == ZERO:
                yield values

def audit_support(S):
    G, A2, A3 = build_expansions(S[:-1], 3)
    zero_exp = (0,) * 5
    h = A2.get(zero_exp, 0) % P
    a3 = A3.get(zero_exp, 0) % P
    grad_a2 = tuple(A2.get(tuple(int(i == j) for i in range(5)), 0) % P
                    for j in range(5))
    assert h != 0
    E = tuple(G.get(tuple(int(i == j) for j in range(5)), 0) % P
              for i in range(5))
    # kappa_0 = -A2(0)/H19(1) = -h/20; gamma=(A3(0)+kappa_0)/(17h).
    kappa_0 = (-h * pow(20, -1, P)) % P
    gamma = ((a3 + kappa_0) * pow(17 * h, -1, P)) % P
    QG = {e: v for e, v in G.items() if sum(e) == 2}
    CG = {e: v for e, v in G.items() if sum(e) == 3}

    first_order = 0
    second_survivors = []
    for r in projective_assignments(E):
        first_order += 1
        residual = eval_homogeneous(QG, r, 2)
        for weight, value in zip(E, r):
            residual = fadd(residual,
                            fscale(fmul(value, value), gamma * weight))
        if residual == ZERO:
            second_survivors.append(r)

    assert (h, a3, grad_a2, E, first_order, len(second_survivors)) == EXPECTED[S]
    return h, a3, grad_a2, E, gamma, first_order, second_survivors, QG, CG


def main():
    # These are precisely the nine nonzero H2/19 entries among the 14
    # support-size-six survivors documented in size6_frontier.md.
    all_results = {S: audit_support(S) for S in SUPPORTS}
    for S in SUPPORTS:
        h, a3, grad_a2, E, gamma, count, survivors, QG, CG = all_results[S]
        print(f"{S}: H2/19={h}, H3/19={a3}, gradA2={grad_a2}, gamma={gamma}, "
              f"first-order={count}, corrected-quadratic survivors={len(survivors)}")

    # Seven supports are excluded by the corrected second-order equation.
    for S in SUPPORTS:
        if S not in ((2, 3, 4, 10, 12, 19),
                     (6, 10, 15, 16, 17, 19)):
            assert all_results[S][6] == []

    # The only remaining patterns in S1 are (0,1,z,0,0), z in mu_17\\{1}.
    S1 = (2, 3, 4, 10, 12, 19)
    survivors1 = all_results[S1][6]
    assert len(survivors1) == 16
    assert all(r[0] == ZERO and r[1] == ONE and r[3] == ZERO and r[4] == ZERO
               and r[2] in MU17[1:] for r in survivors1)
    # On this coordinate subspace Q_G and its first variation vanish, and
    # E is supported only on coordinates which are exactly zero roots.
    Q1 = all_results[S1][7]
    E1 = all_results[S1][3]
    assert all(E1[i] == 0 or r[i] == ZERO
               for r in survivors1 for i in range(5))
    assert all(not (e[1] or e[2]) for e in Q1)
    assert E1[1] == E1[2] == 0
    C1 = all_results[S1][8]
    restricted1 = {e: c for e, c in C1.items()
                   if e[0] == e[3] == e[4] == 0}
    assert restricted1 == {(0, 0, 3, 0, 0): 1,
                           (0, 2, 1, 0, 0): 16}
    for r in survivors1:
        cubic = eval_homogeneous(C1, r, 3)
        assert cubic == fmul(r[2], fadd(fmul(r[2], r[2]),
                                       fscale(ONE, -3)))
        assert cubic != ZERO
        # z in mu_17 and mu_17 cap F_19^*={1}, so z^2 cannot equal 3.
        assert fadd(fpow(r[2], 2), fscale(ONE, -3)) != ZERO

    # The only remaining patterns in S11 are (0,0,0,1,z), z != 1.
    S11 = (6, 10, 15, 16, 17, 19)
    survivors11 = all_results[S11][6]
    assert len(survivors11) == 16
    assert all(r[0] == r[1] == r[2] == ZERO and r[3] == ONE
               and r[4] in MU17[1:] for r in survivors11)
    Q11 = all_results[S11][7]
    E11 = all_results[S11][3]
    assert all(E11[i] == 0 or r[i] == ZERO
               for r in survivors11 for i in range(5))
    assert all(not (e[3] or e[4]) for e in Q11)
    assert E11[3] == E11[4] == 0
    C11 = all_results[S11][8]
    restricted11 = {e: c for e, c in C11.items()
                    if e[0] == e[1] == e[2] == 0}
    assert restricted11 == {(0, 0, 0, 3, 0): 14}
    for r in survivors11:
        assert eval_homogeneous(C11, r, 3) == fscale(ONE, 14)
        assert eval_homogeneous(C11, r, 3) != ZERO

    print("S1 and S11: 16 corrected-quadratic patterns each; every cubic")
    print("residual is nonzero, and all omitted Hensel-correction terms vanish.")
    print("All nine H2-unit support cases are excluded by exact local arithmetic.")

if __name__ == "__main__":
    main()
