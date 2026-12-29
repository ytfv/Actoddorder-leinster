"""Independent third-order Hensel audit of four residual seven-support tuples."""
from math import comb

P = 19
SUPPORTS = [
    (2, 5, 8, 10, 16, 18),
    (2, 8, 10, 12, 16, 18),
    (2, 5, 10, 14, 16, 18),
]
PATTERNS = {
    (2, 5, 8, 10, 16, 18): [(0, 0, 1, 9, 1, 0)],
    (2, 8, 10, 12, 16, 18): [(1, 0, 9, 1, 1, 0), (1, 9, 9, 9, 9, 0)],
    (2, 5, 10, 14, 16, 18): [(1, 1, 9, 9, 0, 0)],
}
EXPECTED = {
    ((2, 5, 8, 10, 16, 18), (0, 0, 1, 9, 1, 0)): 4,
    ((2, 8, 10, 12, 16, 18), (1, 0, 9, 1, 1, 0)): 8,
    ((2, 8, 10, 12, 16, 18), (1, 9, 9, 9, 9, 0)): 10,
    ((2, 5, 10, 14, 16, 18), (1, 1, 9, 9, 0, 0)): 3,
}


def build_taylor(S, degree=3):
    d = len(S)
    zero = (0,) * d

    def add(a, b, scale=1):
        out = a.copy()
        for exponent, value in b.items():
            out[exponent] = out.get(exponent, 0) + scale * value
        return {e: v % P for e, v in out.items() if v % P}

    def mul(a, b):
        out = {}
        for e, x in a.items():
            for f, y in b.items():
                exponent = tuple(i + j for i, j in zip(e, f))
                if sum(exponent) <= degree:
                    out[exponent] = (out.get(exponent, 0) + x * y) % P
        return {e: v for e, v in out.items() if v}

    def power(a, n):
        out = {zero: 1}
        for _ in range(n):
            out = mul(out, a)
        return out

    coeff = {0: {zero: 1}}
    for i, m in enumerate(S):
        witness = {zero: 1}
        witness[tuple(int(j == i) for j in range(d))] = 1
        current = {}
        for j, value in coeff.items():
            current = add(current, mul(value, power(witness, m - j)), -comb(m, j))
        coeff[m] = current

    G = {zero: -1}
    for m, cm in coeff.items():
        if m:
            weight = (comb(20, m) - 20 * comb(19, m)) // 19
            G = add(G, cm, weight)

    def A_k(k):
        out = {}
        factor = comb(20, k) // 19
        for m, cm in coeff.items():
            out = add(out, cm, factor * comb(20 - k, m))
        return out

    return G, A_k(3), A_k(4), A_k(5)


def homogeneous(poly, degree):
    return {e: v % P for e, v in poly.items() if sum(e) == degree and v % P}


def constant(poly, zero):
    return poly.get(zero, 0) % P


def linear_coefficients(poly, dimension):
    return tuple(
        poly.get(tuple(int(i == j) for i in range(dimension)), 0) % P
        for j in range(dimension)
    )


def evaluate(poly, values):
    out = 0
    for exponent, coefficient in poly.items():
        term = coefficient
        for value, n in zip(values, exponent):
            term = term * pow(value, n, P) % P
        out = (out + term) % P
    return out


def gradient(poly, values):
    result = []
    for i in range(len(values)):
        component = 0
        for exponent, coefficient in poly.items():
            if exponent[i]:
                term = coefficient * exponent[i]
                for j, n in enumerate(exponent):
                    term = term * pow(values[j], n - (1 if j == i else 0), P) % P
                component = (component + term) % P
        result.append(component)
    return tuple(result)


def derivative(poly):
    return [i * poly[i] % P for i in range(1, len(poly))]


def evaluate_univariate(poly, x):
    out = 0
    for coefficient in reversed(poly):
        out = (out * x + coefficient) % P
    return out


def corrections(g, B, h, C1, h5, x):
    # P0 = g(1-X^16)
    P0 = [g] + [0] * 15 + [(-g) % P]
    # P1 = B(1-X^16)+h(X-X^16)-gX^16(X-1)
    P1 = [0] * 18
    P1[0] = B % P
    P1[1] = h % P
    P1[16] = (-B - h + g) % P
    P1[17] = (-g) % P
    # P2 = C1(X-1)+h5(X^2-1)+(g-B-h)(X-1)
    coefficient = (C1 + g - B - h) % P
    P2 = [(-coefficient - h5) % P, coefficient, h5 % P]

    P0_prime = derivative(P0)
    P0_second = derivative(P0_prime)
    P1_prime = derivative(P1)
    denominator = evaluate_univariate(P0_prime, x)
    assert denominator != 0
    half_second = evaluate_univariate(P0_second, x) * pow(2, -1, P) % P
    v = -evaluate_univariate(P1, x) * pow(denominator, -1, P) % P
    numerator = (
        half_second * v * v
        + evaluate_univariate(P1_prime, x) * v
        + evaluate_univariate(P2, x)
    ) % P
    w = -numerator * pow(denominator, -1, P) % P
    return v, w


residuals = {}
for support in SUPPORTS:
    G, H3, H4, H5 = build_taylor(support, 3)
    dimension = len(support)
    zero = (0,) * dimension
    G2, G3 = homogeneous(G, 2), homogeneous(G, 3)
    E = linear_coefficients(homogeneous(G, 1), dimension)
    g, h, h5 = constant(H3, zero), constant(H4, zero), constant(H5, zero)
    grad_H3 = linear_coefficients(homogeneous(H3, 1), dimension)
    grad_H4 = linear_coefficients(homogeneous(H4, 1), dimension)
    assert g != 0

    for pattern in PATTERNS[support]:
        # The encoded labels are j+1 for mu_16^j; label 9 is mu_16^8=-1.
        residues = tuple(0 if label == 0 else (1 if label == 1 else 18)
                         for label in pattern)
        B = sum(x * y for x, y in zip(grad_H3, residues)) % P
        C1 = sum(x * y for x, y in zip(grad_H4, residues)) % P

        v, w = [], []
        for x in residues:
            if x == 0:
                # P0(0)=g is a unit, so a zero leading residue is an exact zero.
                v.append(0)
                w.append(0)
            else:
                vi, wi = corrections(g, B, h, C1, h5, x)
                v.append(vi)
                w.append(wi)

        grad_G2 = gradient(G2, residues)
        G3_value = evaluate(G3, residues)
        residual = (
            sum(x * y for x, y in zip(E, w))
            + sum(x * y for x, y in zip(grad_G2, v))
            + G3_value
        ) % P
        residuals[(support, pattern)] = residual

assert residuals == EXPECTED, residuals
print("Independently reproduced all four third-order Hensel residuals:")
for (support, pattern), value in residuals.items():
    print(support, pattern, "->", value)
print("Every residual is nonzero in F_19; the four listed tuples are excluded.")
