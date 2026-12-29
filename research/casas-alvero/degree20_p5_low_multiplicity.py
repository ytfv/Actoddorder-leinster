"""Exact F_5 classification of degree-four Hasse-CA reductions at p=5.
Requires SymPy. This is a modular necessary-condition calculation, not a
characteristic-zero Casas-Alvero proof.
"""
import sympy as sp

A, B, T = sp.symbols("A B T")
C = -1 - A - B  # U(1)=0
U = T**4 + A*T**3 + B*T**2 + C*T
hasses = [sp.diff(U, T, j) / sp.factorial(j) for j in (1, 2, 3)]
resultants = [
    sp.Poly(sp.resultant(U, H, T), A, B, modulus=5).as_expr()
    for H in hasses
]
basis = sp.groebner(resultants, A, B, modulus=5, order="lex")
expected = [
    A**3 + A*B**2 - 2*A*B + 2*A - 2*B**3 - 2*B**2 + 2*B + 2,
    A**2*B**2 - 2*B**4 + B**3 - 2*B**2,
    A*B**3 + A*B**2 - B**4 - 2*B**3 - B**2,
    B**5 - 2*B**4 - 2*B**3 + B**2,
]
assert [g.as_expr() for g in basis.polys] == expected
assert all(basis.reduce(R)[1] == 0 for R in resultants)
assert sp.Poly(expected[-1] - B**2*(B + 1)**3, B, modulus=5).is_zero
assert sp.Poly(
    A**3 + 2*A + 2 - (A - 1)**2*(A - 3), A, modulus=5
).is_zero

candidates = [
    T*(T - 1)**2*(T - 2),
    T*(T - 1)*(T - 3)**2,
    T**2*(T - 1)*(T + 1),
]
expected_gcds = [
    [T - 1, T * (T - 2), T - 1],
    [T + 2, T * (T - 1), T + 2],
    [T, T**2 - 1, T],
]
for candidate, expected_row in zip(candidates, expected_gcds, strict=True):
    polynomial = sp.Poly(candidate, T, modulus=5)
    for j, expected_gcd in zip((1, 2, 3), expected_row, strict=True):
        hasse = sp.Poly(
            sp.diff(candidate, T, j) / sp.factorial(j), T, modulus=5
        )
        actual_gcd = sp.gcd(polynomial, hasse).monic()
        expected = sp.Poly(expected_gcd, T, modulus=5).monic()
        assert actual_gcd == expected, (
            f"wrong gcd for {polynomial.as_expr()} and H_{j}: "
            f"{actual_gcd.as_expr()} != {expected.as_expr()}"
        )

print("F_5 degree-four Hasse-CA reductions and exact witness gcds:")
for candidate, row in zip(candidates, expected_gcds, strict=True):
    print(sp.Poly(candidate, T, modulus=5).as_expr(), "->",
          [sp.Poly(g, T, modulus=5).as_expr() for g in row])
print("Groebner basis and all exact Hasse-CA witness gcds verified.")
