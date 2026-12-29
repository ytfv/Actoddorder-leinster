#!/usr/bin/env python3
"""Exact first- and second-order residue elimination for nonzero-a S1.

The calculation is over F_19 and one irreducible degree-17 extension.  It
proves that, in the nonzero first-residue chart, the four H_2/G_1 witness
labels reduce to a=c=d and e=a^17-a.  The remaining q=2 branch is the
previously audited exceptional discriminant case; the other q branch is
excluded by an exact polynomial gcd over F_19^17.

The zero first-residue chart is deliberately not claimed here: a witness
equal to 1 must be distinguished from a nonzero shift with zero residue.
"""
from __future__ import annotations

P = 19

# ---------- Polynomial arithmetic over F_19 (ascending coefficients) ----------

def ptrim(a):
    a = [x % P for x in a]
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a or [0]


def padd(a, b):
    n = max(len(a), len(b))
    return ptrim([(a[i] if i < len(a) else 0) +
                  (b[i] if i < len(b) else 0) for i in range(n)])


def pneg(a):
    return ptrim([-x for x in a])


def psub(a, b):
    return padd(a, pneg(b))


def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] += x * y
    return ptrim(out)


def ppow(a, n):
    out = [1]
    while n:
        if n & 1:
            out = pmul(out, a)
        a = pmul(a, a)
        n >>= 1
    return out


def pdivrem(a, b):
    a, b = ptrim(a[:]), ptrim(b[:])
    if b == [0]:
        raise ZeroDivisionError
    quotient = [0] * max(1, len(a) - len(b) + 1)
    inv = pow(b[-1], -1, P)
    while a != [0] and len(a) >= len(b):
        shift = len(a) - len(b)
        coeff = a[-1] * inv % P
        quotient[shift] = coeff
        for j, value in enumerate(b):
            a[shift + j] = (a[shift + j] - coeff * value) % P
        a = ptrim(a)
    return ptrim(quotient), ptrim(a)


def pmod(a, m):
    return pdivrem(a, m)[1]


def pmodpow(a, n, m):
    out = [1]
    a = pmod(a, m)
    while n:
        if n & 1:
            out = pmod(pmul(out, a), m)
        a = pmod(pmul(a, a), m)
        n >>= 1
    return ptrim(out)


def pgcd(a, b):
    a, b = ptrim(a[:]), ptrim(b[:])
    while b != [0]:
        a, b = b, pdivrem(a, b)[1]
    if a == [0]:
        return [0]
    inv = pow(a[-1], -1, P)
    return ptrim([inv * x for x in a])


# ---------- The universal c=a reduction ----------

def check_centroid_gcd():
    r = [0, 1]
    r17 = ppow(r, 17)
    u = psub(ppow(padd([1], r), 17), r17)
    v = psub(ppow(psub(r, [1]), 17), r17)
    # If x=c-a != 0 and r=a/x, the two equal-root equations for
    # c=a+x and d=a-x imply u*x^16+1=0 and v*x^16-1=0.
    # Hence u+v=0 and x^16=1/v.
    S = padd(u, v)
    N = padd(r17, pmul(psub([8], r), v))
    v17 = ppow(v, 17)
    v18 = pmul(v17, v)
    # The e-root equation, after C=10a+17c+9d+18e, gives
    # e=a^17-a+8x.  Clearing v^18 from h(e)=h(a) gives Pnum.
    Pnum = padd(
        psub(ppow(N, 17), pmul(r17, v17)),
        psub(pmul(N, v17), pmul(r, v18)),
    )
    assert len(S) - 1 == 15
    assert len(Pnum) - 1 == 289
    assert S == [0, 15, 0, 11, 0, 7, 0, 3, 0, 18, 0, 14, 0, 10, 0, 6]
    assert Pnum[-1] == 16
    assert pgcd(S, Pnum) == [1]
    return len(S) - 1, len(Pnum) - 1


# ---------- The degree-17 parameter field ----------

# q(q-1)^17 - 2 = (q-2) * M(q).
M = [
    1, 1, 11, 7, 15, 10, 8, 17, 3,
    6, 8, 0, 6, 0, 7, 11, 4, 1,
]
DEG = 17
SIZE = P ** DEG
KZERO = (0,) * DEG
KONE = (1,) + (0,) * (DEG - 1)
KQ = (0, 1) + (0,) * (DEG - 2)


def check_parameter_factor():
    q = [0, 1]
    qeq = psub(pmul(q, ppow(psub(q, [1]), 17)), [2])
    quotient, remainder = pdivrem(qeq, [P - 2, 1])
    assert remainder == [0] and quotient == M
    assert len(M) - 1 == 17
    # Rabin irreducibility: degree 17 is prime.
    assert pmodpow([0, 1], P ** DEG, M) == pmod([0, 1], M)
    assert pgcd(M, psub(pmodpow([0, 1], P, M), [0, 1])) == [1]
    # q=2 gives C=-3a and C^16=3^16*q=15, the prior
    # non-squarefree branch treated in the companion audit.
    assert (pow(3, 16, P) * 2) % P == 15
    return len(M) - 1


# ---------- Arithmetic in K=F_19[q]/(M(q)) ----------

def kadd(a, b):
    return tuple((x + y) % P for x, y in zip(a, b))


def kneg(a):
    return tuple((-x) % P for x in a)


def ksub(a, b):
    return kadd(a, kneg(b))


def kscale(a, c):
    return tuple((c * x) % P for x in a)


def kmul(a, b):
    coeffs = [0] * (2 * DEG - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    coeffs[i + j] = (coeffs[i + j] + x * y) % P
    # q^17 = -sum_{j=0}^{16} M[j] q^j.
    for k in range(2 * DEG - 2, DEG - 1, -1):
        top = coeffs[k]
        if top:
            for j in range(DEG):
                coeffs[k - DEG + j] = (
                    coeffs[k - DEG + j] - top * M[j]
                ) % P
    return tuple(coeffs[:DEG])


def kpow(a, n):
    out = KONE
    while n:
        if n & 1:
            out = kmul(out, a)
        a = kmul(a, a)
        n >>= 1
    return out


def kinv(a):
    if a == KZERO:
        raise ZeroDivisionError
    return kpow(a, SIZE - 2)


# ---------- Polynomial arithmetic K[X] ----------

def kptrim(a):
    a = a[:]
    while len(a) > 1 and a[-1] == KZERO:
        a.pop()
    return a or [KZERO]


def kpadd(a, b):
    n = max(len(a), len(b))
    return kptrim([
        kadd(a[i] if i < len(a) else KZERO,
             b[i] if i < len(b) else KZERO)
        for i in range(n)
    ])


def kpsub(a, b):
    n = max(len(a), len(b))
    return kptrim([
        ksub(a[i] if i < len(a) else KZERO,
             b[i] if i < len(b) else KZERO)
        for i in range(n)
    ])


def kpscale(a, c):
    return kptrim([kmul(x, c) for x in a])


def kpmul(a, b):
    out = [KZERO] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x != KZERO:
            for j, y in enumerate(b):
                if y != KZERO:
                    out[i + j] = kadd(out[i + j], kmul(x, y))
    return kptrim(out)


def kpdivrem(a, b):
    a, b = kptrim(a), kptrim(b)
    if b == [KZERO]:
        raise ZeroDivisionError
    quotient = [KZERO] * max(1, len(a) - len(b) + 1)
    inv = kinv(b[-1])
    while a != [KZERO] and len(a) >= len(b):
        shift = len(a) - len(b)
        coeff = kmul(a[-1], inv)
        quotient[shift] = coeff
        for j, value in enumerate(b):
            a[shift + j] = ksub(a[shift + j], kmul(coeff, value))
        a = kptrim(a)
    return kptrim(quotient), kptrim(a)


def kpgcd(a, b):
    a, b = kptrim(a), kptrim(b)
    while b != [KZERO]:
        a, b = b, kpdivrem(a, b)[1]
    if a == [KZERO]:
        return [KZERO]
    return kpscale(a, kinv(a[-1]))


def kc(value):
    return (value % P,) + (0,) * (DEG - 1)


def check_quadratic_gcd():
    inv8 = pow(8, -1, P)
    # If B,F are normalized roots, P_q(X)=q X^17+X-q-1=0.
    # The normalized G_2 equation is 8B^2+3B+W(F)=0, where
    # W(F)=F^2+17(q-1)F+6.
    W = [kc(6), kscale(ksub(KQ, KONE), 17), KONE]

    # B^n = A_n(F) B + D_n(F) modulo 8B^2+3B+W(F).
    A, D = [KZERO], [KONE]
    for _ in range(17):
        A_next = kpadd(D, kpscale(A, kc(-3 * inv8)))
        D_next = kpscale(kpmul(A, W), kc(-inv8))
        A, D = A_next, D_next

    # P_q(B) reduces to alpha(F) B + beta(F).
    alpha = kpadd(kpscale(A, KQ), [KONE])
    beta = kpsub(kpscale(D, KQ), [kadd(KQ, KONE)])

    # Resultant in B of 8B^2+3B+W and alpha*B+beta,
    # multiplied by 8, is R(F)=8 beta^2-3 alpha beta+W alpha^2.
    R = kpadd(
        kpsub(kpscale(kpmul(beta, beta), kc(8)),
              kpscale(kpmul(alpha, beta), kc(3))),
        kpmul(kpmul(alpha, alpha), W),
    )
    Pq = [kneg(kadd(KQ, KONE)), KONE] + [KZERO] * 15 + [KQ]
    assert len(Pq) - 1 == 17 and len(R) - 1 == 34
    assert kpgcd(Pq, R) == [KONE]

    # A witness may be the exact centre 1, giving scaled shift zero,
    # rather than a root of the common factor.  Cover those two cases too:
    # f=0 gives 8B^2+3B+6=0; b=0 gives W(F)=0.
    Q_when_f_zero = [kc(6), kc(3), kc(8)]
    assert kpgcd(Pq, Q_when_f_zero) == [KONE]
    assert kpgcd(Pq, W) == [KONE]
    return len(Pq) - 1, len(R) - 1


def check_q2_centre_choices():
    # For q=2, P_2(X)=2X^17+X-3.  The prior exceptional-root
    # verifier handles B,F both nonzero.  These two gcds cover the
    # exact-centre cases B=0 or F=0; B=F=0 leaves the nonzero constant 6.
    P2 = [P - 3, 1] + [0] * 15 + [2]
    assert pgcd(P2, [6, 3, 8]) == [1]
    assert pgcd(P2, [6, 17, 1]) == [1]
    return 2


def verify():
    first = check_centroid_gcd()
    parameter_degree = check_parameter_factor()
    q2_centre_cases = check_q2_centre_choices()
    second = check_quadratic_gcd()
    return {
        "centroid_gcd_degrees": first,
        "parameter_factor_degree": parameter_degree,
        "q2_centre_gcds": q2_centre_cases,
        "quadratic_gcd_degrees": second,
        "all_gcds_are_one": True,
    }


def main():
    result = verify()
    print("S1 nonzero-residue elimination: PASS")
    print("The two first-order equations force c=a and d=a.")
    print("The H_2 relation then forces e=a^17-a.")
    print("q=a^16 satisfies q(q-1)^17=2=(q-2)M_17(q).")
    print("q=2 is the C^16=15 branch: nonzero pairs are handled by the")
    print("companion exceptional audit, and exact-centre cases by two F_19 gcds.")
    print("For the irreducible degree-17 factor, the exact K[X] gcd is 1;")
    print("two further gcds cover exact-centre choices for b or f.")
    print("Thus the nonzero-a branch has no solution.")
    print("Exact certificate degrees:", result)


if __name__ == "__main__":
    main()
