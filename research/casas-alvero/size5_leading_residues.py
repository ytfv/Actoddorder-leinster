from itertools import product
from math import comb

P = 19
# Low-to-high coefficients of
# x^8 - 6*x^7 - 4*x^6 - 3*x^5 + 8*x^4 - 3*x^3 - 4*x^2 - 6*x + 1.
MOD = [1, 13, 15, 16, 8, 16, 15, 13, 1]


def trim(a):
    a = [x % P for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def sub_poly(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else 0) -
                 (b[i] if i < len(b) else 0) for i in range(n)])


def mul_poly(a, b):
    if not a or not b:
        return []
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] = (c[i+j] + x*y) % P
    return trim(c)


def divrem_poly(a, b):
    a, b = trim(a), trim(b)
    if not b:
        raise ZeroDivisionError
    inv = pow(b[-1], -1, P)
    while a and len(a) >= len(b):
        shift = len(a) - len(b)
        q = a[-1] * inv % P
        for i, x in enumerate(b):
            a[i+shift] = (a[i+shift] - q*x) % P
        a = trim(a)
    return a


def gcd_poly(a, b):
    a, b = trim(a), trim(b)
    while b:
        a, b = b, divrem_poly(a, b)
    if not a:
        return []
    inv = pow(a[-1], -1, P)
    return trim([x*inv for x in a])


def powmod_poly(a, n, modulus):
    r = [1]
    a = divrem_poly(a, modulus)
    while n:
        if n & 1:
            r = divrem_poly(mul_poly(r, a), modulus)
        a = divrem_poly(mul_poly(a, a), modulus)
        n >>= 1
    return r


X = [0, 1]
# Rabin test for degree 8: x^(19^8)=x and
# gcd(x^(19^4)-x, MOD)=1.
assert powmod_poly(X, P**8, MOD) == X
assert gcd_poly(sub_poly(powmod_poly(X, P**4, MOD), X), MOD) == [1]


ZERO = (0,)*8
ONE = (1,) + (0,)*7
ZETA = (0, 1) + (0,)*6


def add_field(a, b):
    return tuple((x+y) % P for x, y in zip(a, b))


def scale_field(c, a):
    return tuple((c*x) % P for x in a)


def mul_field(a, b):
    c = [0]*15
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] = (c[i+j] + x*y) % P
    for k in range(14, 7, -1):
        q = c[k]
        if q:
            for j in range(8):
                c[k-8+j] = (c[k-8+j] - q*MOD[j]) % P
    return tuple(c[:8])


def pow_field(a, n):
    r = ONE
    while n:
        if n & 1:
            r = mul_field(r, a)
        a = mul_field(a, a)
        n >>= 1
    return r


MU17 = [pow_field(ZETA, e) for e in range(17)]
assert len(set(MU17)) == 17
assert pow_field(ZETA, 17) == ONE and ZETA != ONE


def first_order_data(U):
    # c[m] stores the constant and four linear coefficients of b_m,
    # with y_m = 1 + X_slot.
    c = {0: (1, 0, 0, 0, 0)}
    for slot, m in enumerate(U):
        acc = [0]*5
        for j, v in c.items():
            factor = comb(m, j)
            power = m-j
            acc[0] += factor*v[0]
            for k in range(4):
                acc[k+1] += factor*(v[k+1] +
                                    (power*v[0] if k == slot else 0))
        c[m] = tuple(-x for x in acc)

    W = lambda m: (comb(20, m) - 20*comb(19, m)) // 19
    gradient = tuple(sum(W(m)*c[m][k+1] for m in U) % P
                      for k in range(4))
    h0 = (comb(20, 2)//19 +
          sum((comb(20, m)*comb(20-m, 2)//19)*c[m][0]
              for m in U)) % P
    return gradient, h0


CANDIDATES = [
    (3, 4, 10, 18),   # exceptional H0=0 case, not covered below
    (3, 10, 16, 17),
    (4, 5, 10, 17),
    (4, 10, 12, 17),
    (8, 10, 16, 17),
]


def canonical_partition(assignment):
    labels = {}
    next_label = 1
    out = []
    for a in assignment:
        if a == 0:
            out.append(0)
        else:
            if a not in labels:
                labels[a] = next_label
                next_label += 1
            out.append(labels[a])
    return tuple(out)


def enumerate_leading_residues(gradient):
    # 0 means y_m=1 exactly. 1..17 mean lambda*zeta^e.
    # Normalize the common nonzero lambda to 1.
    solutions = []
    for assignment in product(range(18), repeat=4):
        values = [ZERO if a == 0 else MU17[a-1] for a in assignment]
        nonzero = [v for v in values if v != ZERO]
        if len(set(nonzero)) < 2:
            continue
        total = ZERO
        for coeff, value in zip(gradient, values):
            total = add_field(total, scale_field(coeff, value))
        if total == ZERO:
            solutions.append(assignment)
    return solutions


def main():
    expected = {
        CANDIDATES[1]: ((15, 9, 4, 0), 14, (1, 0, 1, 2)),
        CANDIDATES[2]: ((8, 0, 13, 11), 16, (1, 2, 0, 1)),
        CANDIDATES[3]: ((5, 11, 2, 16), 17, None),
        CANDIDATES[4]: ((2, 13, 2, 0), 18, None),
    }
    for U in CANDIDATES[1:]:
        gradient, h0 = first_order_data(U)
        assert (gradient, h0) == expected[U][:2]
        solutions = enumerate_leading_residues(gradient)
        patterns = {canonical_partition(s) for s in solutions}
        pattern = expected[U][2]
        if pattern is None:
            assert not solutions
        else:
            assert patterns == {pattern}
            assert len(solutions) == 17*16
        print(U, "gradient=", gradient, "H0=", h0,
              "solutions=", len(solutions), "patterns=", sorted(patterns))


if __name__ == "__main__":
    main()
