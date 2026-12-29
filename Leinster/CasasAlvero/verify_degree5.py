#!/usr/bin/env python3
"""Independent exact verification of the degree-5 resultant calculation.

Requires SymPy. All arithmetic is over QQ. This is a finite-degree check,
not a proof of the unrestricted Casas–Alvero conjecture.
"""
import sympy as sp


def main() -> None:
    x = sp.Symbol("x")
    a1, a2, a3 = sp.symbols("a1 a2 a3")
    f = x**5 + a3*x**3 + a2*x**2 + a1*x

    resultants = [
        sp.factor(sp.resultant(f, sp.diff(f, x, i) / sp.factorial(i), x))
        for i in range(1, 4)
    ]

    expected = [
        a1**2 * (
            256*a1**3 - 128*a1**2*a3**2 + 144*a1*a2**2*a3
            + 16*a1*a3**4 - 27*a2**4 - 4*a2**2*a3**3
        ),
        a2 * (
            10000*a1**3 - 4200*a1**2*a3**2 + 4320*a1*a2**2*a3
            + 441*a1*a3**4 - 729*a2**4 - 98*a2**2*a3**3
        ),
        a3 * (
            10000*a1**2 - 1800*a1*a3**2 + 1000*a2**2*a3 + 81*a3**4
        ),
    ]
    assert [sp.expand(r-e) for r, e in zip(resultants, expected)] == [0, 0, 0]

    # wt(a_j)=5-j. Each resultant is weighted homogeneous.
    weights = (4, 3, 2)
    weighted_degrees = []
    for r in resultants:
        degrees = {
            sum(e[k] * weights[k] for k in range(3))
            for e, _ in sp.Poly(r, a1, a2, a3).terms()
        }
        assert len(degrees) == 1
        weighted_degrees.append(next(iter(degrees)))

    basis = sp.groebner(
        resultants, a1, a2, a3, order="grevlex", domain=sp.QQ
    )
    assert basis.is_zero_dimensional
    leading_exponents = {
        p.LM(order=basis.order).exponents for p in basis.polys
    }
    required_powers = {(10, 0, 0), (0, 7, 0), (0, 0, 5)}
    assert required_powers <= leading_exponents

    print("PASS: all three degree-5 resultants match the exact formulas")
    print(f"PASS: weighted degrees are {weighted_degrees}")
    print(f"PASS: rational grevlex Groebner basis has {len(basis.polys)} elements")
    print("PASS: leading ideal contains a1^10, a2^7, a3^5")
    print("PASS: resultant ideal is zero-dimensional over QQ")


if __name__ == "__main__":
    main()
