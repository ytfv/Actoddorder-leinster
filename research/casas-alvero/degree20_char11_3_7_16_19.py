#!/usr/bin/env python3
"""Exact characteristic-11 test of the remaining four-term support (3,7,16,19).

The support index m denotes the coefficient of X^(20-m).  The four active
Hasse orders are 17,13,4,1.  Normalize the order-17 witness to 1, and call
the other three witnesses x,y,z.  The higher-order Hasse equations determine
the four supported coefficients recursively.  Requiring all four witnesses
to be roots gives four equations in F_11[x,y,z].

Singular computes a standard basis of that exact ideal.  If it is the unit
ideal, weak Nullstellensatz excludes every solution over the algebraic
closure, including coincident witness assignments and extension-field
coordinates.  A non-unit ideal is reported as a failure, never silently
interpreted as an exclusion.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from math import comb
from typing import Sequence

import sympy as sp

P = 11
X = sp.Symbol("X")
x, y, z = sp.symbols("x y z")
VARIABLES = (x, y, z)
SUPPORT = (3, 7, 16, 19)
WITNESS_ROOTS = (sp.Integer(1), x, y, z)
EXPECTED_COEFFICIENTS = (
    sp.Integer(4),
    -3*x**7 - 5*x**4,
    -5*y**16 - 5*y**13,
    -5*x**7*z**12 - x**4*z**12
    - 2*y**16*z**3 - 2*y**13*z**3 + 2*z**19 - 2*z**16,
)


def mod_poly(expr: sp.Expr) -> sp.Expr:
    """Canonical expression representative over F_11."""
    return sp.Poly(sp.expand(expr), *VARIABLES, modulus=P).as_expr()


def coefficient_recurrence() -> tuple[sp.Expr, ...]:
    """Determine support coefficients from their assigned Hasse witnesses."""
    m_values = (0,) + SUPPORT
    coefficients: list[sp.Expr] = [sp.Integer(1)]
    for k, m_k in enumerate(SUPPORT, start=1):
        root = WITNESS_ROOTS[k - 1]
        value = -sum(
            comb(20 - m_values[i], m_k - m_values[i])
            * coefficients[i]
            * root ** (m_k - m_values[i])
            for i in range(k)
        )
        coefficients.append(mod_poly(value))
    return tuple(coefficients[1:])


def hasse_derivative(poly: sp.Expr, order: int) -> sp.Expr:
    """Return the Hasse derivative [T^order] f(X+T) over F_11."""
    p = sp.Poly(poly, X, modulus=P)
    return sp.Poly(
        sum(
            (comb(degree, order) % P) * coefficient * X ** (degree - order)
            for (degree,), coefficient in p.terms()
            if degree >= order
        ),
        X,
        modulus=P,
    ).as_expr()


def build_polynomial(coefficients: Sequence[sp.Expr]) -> sp.Expr:
    """Build f(X)=X^20 + sum a_m X^(20-m)."""
    return sp.expand(
        X**20
        + sum(a * X ** (20 - m) for a, m in zip(coefficients, SUPPORT))
    )


def witness_equations() -> tuple[sp.Expr, ...]:
    """Return F(1),F(x),F(y),F(z), where f(X)=X*F(X)."""
    a3, a7, a16, a19 = coefficient_recurrence()
    quotient = X**19 + a3*X**16 + a7*X**12 + a16*X**3 + a19
    return tuple(
        mod_poly(quotient.subs(X, root))
        for root in WITNESS_ROOTS
    )


def singular_integer(expression: sp.Expr) -> str:
    """Format a polynomial with coefficients in 0,...,10 for Singular."""
    polynomial = sp.Poly(expression, *VARIABLES, modulus=P)
    return str(polynomial.as_expr()).replace("**", "^")


def singular_input() -> str:
    """Build a self-contained Singular standard-basis computation."""
    equations = witness_equations()
    rendered = ",\n    ".join(singular_integer(eq) for eq in equations)
    return f"""option(redSB);
ring ca = {P}, (x,y,z), dp;
ideal I =
    {rendered};
ideal G = std(I);
poly oneRem = reduce(1,G);
print("STANDARD_BASIS_SIZE=" + string(size(G)));
if (oneRem == 0)
{{
  print("RESULT_UNIT");
}}
else
{{
  print("RESULT_NONUNIT");
  print(G);
}}
quit;
"""


def verify_recurrence() -> None:
    """Audit the recurrence directly against all four Hasse conditions."""
    actual = coefficient_recurrence()
    if tuple(mod_poly(v) for v in actual) != tuple(
        mod_poly(v) for v in EXPECTED_COEFFICIENTS
    ):
        raise AssertionError(f"coefficient recurrence changed: {actual}")

    polynomial = build_polynomial(actual)
    for order, root in zip((17, 13, 4, 1), WITNESS_ROOTS):
        value = mod_poly(hasse_derivative(polynomial, order).subs(X, root))
        if value != 0:
            raise AssertionError(
                f"Hasse incidence failed at order {order}, root {root}: {value}"
            )

    # For every other proper order, the coefficient of X^order is zero,
    # so the origin is a Hasse witness.  H^[10] is identically zero.
    active = {1, 4, 13, 17}
    for order in range(1, 20):
        if order not in active:
            value_at_zero = mod_poly(
                hasse_derivative(polynomial, order).subs(X, 0)
            )
            if value_at_zero != 0:
                raise AssertionError(
                    f"origin does not witness inactive order {order}"
                )
    if sp.Poly(hasse_derivative(polynomial, 10), X, modulus=P) != 0:
        raise AssertionError("Hasse derivative of order 10 should vanish identically")


def run_singular() -> str:
    executable = shutil.which("Singular") or shutil.which("singular")
    if executable is None:
        raise RuntimeError(
            "Singular is required for the algebraic-closure ideal test; "
            "install the Ubuntu package 'singular'."
        )
    completed = subprocess.run(
        [executable, "-q"],
        input=singular_input(),
        text=True,
        capture_output=True,
        check=False,
        timeout=900,
    )
    output = completed.stdout + "\n" + completed.stderr
    if completed.returncode != 0:
        raise RuntimeError(
            f"Singular exited with status {completed.returncode}:\n{output}"
        )
    if "RESULT_UNIT" in output:
        print(output)
        print(
            "PASS: the four-witness ideal is the unit ideal over F_11; "
            "there is no solution over the algebraic closure."
        )
        return "unit"
    if "RESULT_NONUNIT" in output:
        print(output)
        print(
            "NON-UNIT: this residue support has an algebraic-closure "
            "candidate; inspect the standard basis before proceeding."
        )
        return "nonunit"
    raise RuntimeError(f"could not parse Singular output:\n{output}")


def main() -> int:
    verify_recurrence()
    equations = witness_equations()
    print("Support indices:", SUPPORT)
    print("Active Hasse orders: 17, 13, 4, 1")
    for i, equation in enumerate(equations):
        print(f"Equation {i+1}: {equation}")
    result = run_singular()
    return 0 if result == "unit" else 1


if __name__ == "__main__":
    sys.exit(main())
