#!/usr/bin/env python3
"""Independent finite-field audit of the degree-17 C-branch residue case.

The script works in K=F_19[r]/(h), where h is the degree-17 polynomial
recorded in degree20_six_support_checkpoint.md. It verifies h and the
degree-13 residual factor by Rabin tests, checks the four explicit K-roots,
enumerates the 125 possible low-degree residue triples, and checks the
final quadratic obstruction. It is conditional on the preceding p-adic
initial-form reduction; it does not prove the whole Casas-Alvero conjecture.
"""
P = 19

# Ascending coefficients from the research checkpoint; normalize to monic.
H_RAW = [11, 8] + [4] * 15 + [17]
H_SCALE = pow(H_RAW[-1], -1, P)
H = [(x * H_SCALE) % P for x in H_RAW]
assert len(H) == 18 and H[-1] == 1


def ftrim(a):
    a = [x % P for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def fadd(a, b):
    return ftrim([
        (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
        for i in range(max(len(a), len(b)))
    ])


def fneg(a):
    return ftrim([-x for x in a])


def fsub(a, b):
    return fadd(a, fneg(b))


def fmul(a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % P
    return ftrim(out)


def fdivrem(a, b):
    a, b = ftrim(a[:]), ftrim(b[:])
    if not b:
        raise ZeroDivisionError
    q = [0] * max(0, len(a) - len(b) + 1)
    inverse = pow(b[-1], -1, P)
    while len(a) >= len(b):
        shift = len(a) - len(b)
        factor = a[-1] * inverse % P
        q[shift] = factor
        for j, value in enumerate(b):
            a[shift + j] = (a[shift + j] - factor * value) % P
        a = ftrim(a)
    return ftrim(q), a


def fgcd(a, b):
    a, b = ftrim(a), ftrim(b)
    while b:
        a, b = b, fdivrem(a, b)[1]
    if not a:
        return []
    inverse = pow(a[-1], -1, P)
    return ftrim([x * inverse for x in a])


def fpowmod(a, exponent, modulus):
    result = [1]
    while exponent:
        if exponent & 1:
            result = fdivrem(fmul(result, a), modulus)[1]
        a = fdivrem(fmul(a, a), modulus)[1]
        exponent //= 2
    return result


# Rabin irreducibility test for H of prime degree 17 over F_19.
X_F = [0, 1]
frob = X_F
for _ in range(17):
    frob = fpowmod(frob, P, H)
assert frob == X_F
assert fgcd(H, fsub(fpowmod(X_F, P, H), X_F)) == [1]


# Arithmetic in K=F_19[r]/(H), with canonical zero represented by [].
def ktrim(a):
    a = [x % P for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def kadd(a, b):
    return ktrim([
        (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
        for i in range(max(len(a), len(b)))
    ])


def kneg(a):
    return ktrim([-x for x in a])


def ksub(a, b):
    return kadd(a, kneg(b))


def kscale(a, scalar):
    return ktrim([scalar * x for x in a])


def kmul(a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % P
    for degree in range(len(out) - 1, 16, -1):
        coefficient = out[degree] % P
        if coefficient:
            shift = degree - 17
            for j, h_j in enumerate(H):
                out[shift + j] = (out[shift + j] - coefficient * h_j) % P
    return ktrim(out[:17])


def kpow(a, exponent):
    result = [1]
    while exponent:
        if exponent & 1:
            result = kmul(result, a)
        a = kmul(a, a)
        exponent //= 2
    return result


QSIZE = P ** 17


def kinv(a):
    if not a:
        raise ZeroDivisionError
    return kpow(a, QSIZE - 2)


def ztrim(a):
    a = [ktrim(x) for x in a]
    while a and not a[-1]:
        a.pop()
    return a


def zadd(a, b):
    return ztrim([
        kadd(a[i] if i < len(a) else [], b[i] if i < len(b) else [])
        for i in range(max(len(a), len(b)))
    ])


def zneg(a):
    return ztrim([kneg(x) for x in a])


def zsub(a, b):
    return zadd(a, zneg(b))


def zmul(a, b):
    if not a or not b:
        return []
    out = [[] for _ in range(len(a) + len(b) - 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = kadd(out[i + j], kmul(x, y))
    return ztrim(out)


def zdivrem(a, b):
    a, b = ztrim(a[:]), ztrim(b[:])
    if not b:
        raise ZeroDivisionError
    inverse = kinv(b[-1])
    quotient = [[] for _ in range(max(0, len(a) - len(b) + 1))]
    while len(a) >= len(b):
        shift = len(a) - len(b)
        factor = kmul(a[-1], inverse)
        quotient[shift] = factor
        for j, value in enumerate(b):
            a[shift + j] = ksub(a[shift + j], kmul(factor, value))
        a = ztrim(a)
    return ztrim(quotient), a


def zgcd(a, b):
    a, b = ztrim(a), ztrim(b)
    while b:
        a, b = b, zdivrem(a, b)[1]
    if not a:
        return []
    inverse = kinv(a[-1])
    return ztrim([kmul(value, inverse) for value in a])


def zpowmod(a, exponent, modulus):
    result = [[1]]
    while exponent:
        if exponent & 1:
            result = zdivrem(zmul(result, a), modulus)[1]
        a = zdivrem(zmul(a, a), modulus)[1]
        exponent //= 2
    return result


def zeval(polynomial, value):
    result = []
    for coefficient in reversed(polynomial):
        result = kadd(kmul(result, value), coefficient)
    return result


def zsynthetic_divide(polynomial, root):
    polynomial = ztrim(polynomial)
    degree = len(polynomial) - 1
    quotient = [[] for _ in range(degree)]
    quotient[degree - 1] = polynomial[degree]
    for i in range(degree - 1, 0, -1):
        quotient[i - 1] = kadd(polynomial[i], kmul(root, quotient[i]))
    remainder = kadd(polynomial[0], kmul(root, quotient[0]))
    return ztrim(quotient), remainder


r = [0, 1]
one = [1]
zero = []
u = [10, 10, 13, 18, 12, 14, 3, 17, 7, 11, 5, 1, 8, 2, 9, 14, 4]
v = [7, 13, 13, 0, 12, 5, 5, 0, 4, 14, 5, 13, 13, 9, 10, 7, 16]

# P_norm(Z)=(6-2r)Z^17+5Z^2-rZ+8+3r.
leading = ksub([6], kscale(r, 2))
P_norm = [kadd([8], kscale(r, 3)), kneg(r), [5]] + [zero] * 14 + [leading]
assert len(P_norm) == 18 and leading

roots = [one, r, u, v]
assert len({tuple(x) for x in roots}) == 4
assert all(not zeval(P_norm, root) for root in roots)

derivative = [kscale(P_norm[i], i) for i in range(1, len(P_norm))]
assert zgcd(P_norm, derivative) == [[1]]

residual = P_norm[:]
for root in roots:
    residual, remainder = zsynthetic_divide(residual, root)
    assert not remainder
assert len(residual) == 14  # degree 13 residual factor

# Rabin test: the degree-13 residual factor is irreducible over K.
X = [zero, one]
X_q = zpowmod(X, QSIZE, residual)
assert zgcd(residual, zsub(X_q, X)) == [[1]]
X_q13 = zpowmod(X, QSIZE ** 13, residual)
assert not zsub(X_q13, X)

# The K-Frobenius has order 13 on the degree-13 extension, and Phi_13 is
# irreducible over K because ord_13(19^17)=12.
q_mod_13 = pow(P, 17, 13)
frobenius_order = next(k for k in range(1, 13) if pow(q_mod_13, k, 13) == 1)
assert q_mod_13 == 2 and frobenius_order == 12
coefficients = [4, -2, -1]
for mask in range(1, 8):
    assert sum(coefficients[i] for i in range(3) if mask & (1 << i)) % P != 0

# No degree-13-factor root can occur in 4a-2b-c=r: applying sigma-1 gives
# a nonzero polynomial of degree <=11 in sigma annihilating a nonzero
# trace-zero element, impossible because its minimal polynomial is Phi_13.
# Thus it remains to enumerate 0 and the four explicit K-roots.
candidates = [zero, one, r, u, v]
solutions = []
for a in candidates:
    for b in candidates:
        for c in candidates:
            value = ksub(ksub(kscale(a, 4), kscale(b, 2)), kadd(c, r))
            if not value:
                solutions.append((a, b, c))
assert solutions == [(r, r, r)]

# The final quadratic obstruction cannot vanish at r of degree 17.
quadratic_at_r = kadd(
    kadd(kscale(kmul(r, r), 11), kscale(r, 16)),
    [11],
)
assert quadratic_at_r

print("degree-17 C-branch audit: PASS")
print("h is irreducible of degree 17; P_norm is squarefree.")
print("P_norm has four explicit K-roots and an irreducible degree-13 residual.")
print("ord_13(19^17)=12; the sparse Frobenius relation is impossible.")
print("Only (a,b,c)=(r,r,r) satisfies 4a-2b-c=r.")
print("The final quadratic 11r^2+16r+11 is nonzero.")
print("This verifies the degree-17 residue branch, conditional on its p-adic reduction.")
