#!/usr/bin/env python3
"""Standard-library Buchberger/Bezout audit of the (10,2,2,2,2,2) CA stratum.

No SymPy, python-flint, Sage, or Singular is used. This implements sparse
arithmetic in F_19[x,y,z], constructs the four Hasse equations from root
differences, and runs Buchberger's algorithm in graded reverse lexicographic
order.

For every witness-orbit representative, it tracks a representation of each
basis element in terms of the four original equations. When it finds 1, it
checks the resulting Bezout identity by multiplying the coefficient
polynomials back out in the sparse ring.
"""
from __future__ import annotations

from heapq import heappop, heappush
from itertools import permutations, product
from math import comb
from time import perf_counter
from typing import Sequence

PRIME = 19
Monomial = tuple[int, int, int]
Polynomial = dict[Monomial, int]
BezoutVector = tuple[Polynomial, Polynomial, Polynomial, Polynomial]
ZERO: Polynomial = {}
ONE: Polynomial = {(0, 0, 0): 1}
X: Polynomial = {(1, 0, 0): 1}
Y: Polynomial = {(0, 1, 0): 1}
Z: Polynomial = {(0, 0, 1): 1}

CONFIGURATIONS = (
    ((2, 2, 2, 2, 2, 10), (2, 3, 4)),
    ((2, 10, 2, 2, 2, 2), (2, 3, 4, 5)),
    ((10, 2, 2, 2, 2, 2), (2, 3, 4, 5)),
)
EXPECTED_ORBIT_COUNTS = (371, 151, 151)


def _clean(p: Polynomial) -> Polynomial:
    return {m: c % PRIME for m, c in p.items() if c % PRIME}


def p_add(a: Polynomial, b: Polynomial) -> Polynomial:
    out = dict(a)
    for m, c in b.items():
        out[m] = (out.get(m, 0) + c) % PRIME
    return _clean(out)


def p_neg(a: Polynomial) -> Polynomial:
    return {m: -c % PRIME for m, c in a.items() if c % PRIME}


def p_sub(a: Polynomial, b: Polynomial) -> Polynomial:
    return p_add(a, p_neg(b))


def p_scale(a: Polynomial, c: int) -> Polynomial:
    c %= PRIME
    return _clean({m: v * c for m, v in a.items()}) if c else {}


def p_mul(a: Polynomial, b: Polynomial) -> Polynomial:
    out: Polynomial = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            m = tuple(ma[i] + mb[i] for i in range(3))
            out[m] = (out.get(m, 0) + ca * cb) % PRIME
    return _clean(out)


def p_power(a: Polynomial, n: int) -> Polynomial:
    out, base = dict(ONE), dict(a)
    while n:
        if n & 1:
            out = p_mul(out, base)
        n >>= 1
        if n:
            base = p_mul(base, base)
    return out


def _degree(m: Monomial) -> int:
    return sum(m)


def _order_key(m: Monomial):
    # Graded reverse lexicographic order, with x > y > z.
    return (_degree(m), -m[2], -m[1], -m[0])


def _lt(p: Polynomial):
    m = max(p, key=_order_key)
    return m, p[m]


def _divides(a: Monomial, b: Monomial) -> bool:
    return all(a[i] <= b[i] for i in range(3))


def _quotient(a: Monomial, b: Monomial) -> Monomial:
    return tuple(a[i] - b[i] for i in range(3))


def _lcm(a: Monomial, b: Monomial) -> Monomial:
    return tuple(max(a[i], b[i]) for i in range(3))


def _monomial_mul(p: Polynomial, m: Monomial, c: int = 1) -> Polynomial:
    out: Polynomial = {}
    for old, a in p.items():
        new = tuple(old[i] + m[i] for i in range(3))
        out[new] = (out.get(new, 0) + a * c) % PRIME
    return _clean(out)


def _vadd(a: BezoutVector, b: BezoutVector) -> BezoutVector:
    return tuple(p_add(a[i], b[i]) for i in range(4))


def _vsub(a: BezoutVector, b: BezoutVector) -> BezoutVector:
    return tuple(p_sub(a[i], b[i]) for i in range(4))


def _vscale(a: BezoutVector, c: int) -> BezoutVector:
    return tuple(p_scale(q, c) for q in a)


def _vmonomial_mul(a: BezoutVector, m: Monomial, c: int = 1) -> BezoutVector:
    return tuple(_monomial_mul(q, m, c) for q in a)


def _normalise(p: Polynomial, rep: BezoutVector):
    _, c = _lt(p)
    inv = pow(c, -1, PRIME)
    return p_scale(p, inv), _vscale(rep, inv)


def _check_identity(rep: BezoutVector, generators: Sequence[Polynomial]) -> bool:
    total: Polynomial = {}
    for coefficient, generator in zip(rep, generators):
        total = p_add(total, p_mul(coefficient, generator))
    return total == ONE


def _normal_form(p: Polynomial, rep: BezoutVector,
                 basis: Sequence[Polynomial], basis_reps: Sequence[BezoutVector]):
    """Return remainder r and a representation r = sum(rep[i] * input[i])."""
    work, remainder, current_rep = dict(p), {}, rep
    while work:
        lm, lc = _lt(work)
        reducer = None
        for g, grepr in zip(basis, basis_reps):
            gm, gc = _lt(g)
            if _divides(gm, lm):
                reducer = (g, grepr, gm, gc)
                break
        if reducer is None:
            remainder[lm] = lc
            del work[lm]
            continue
        g, grepr, gm, gc = reducer
        factor = lc * pow(gc, -1, PRIME)
        q = _quotient(lm, gm)
        work = p_sub(work, _monomial_mul(g, q, factor))
        current_rep = _vsub(current_rep, _vmonomial_mul(grepr, q, factor))
    return _clean(remainder), current_rep


def _s_polynomial(a: Polynomial, arep: BezoutVector,
                  b: Polynomial, brep: BezoutVector):
    am, ac = _lt(a)
    bm, bc = _lt(b)
    common = _lcm(am, bm)
    aq, bq = _quotient(common, am), _quotient(common, bm)
    ai, bi = pow(ac, -1, PRIME), pow(bc, -1, PRIME)
    p = p_sub(_monomial_mul(a, aq, ai), _monomial_mul(b, bq, bi))
    rep = _vsub(_vmonomial_mul(arep, aq, ai), _vmonomial_mul(brep, bq, bi))
    return p, rep


def _unit_certificate(generators: Sequence[Polynomial]):
    """Buchberger with representation tracking; return h_i with sum h_i*g_i=1."""
    basis: list[Polynomial] = []
    basis_reps: list[BezoutVector] = []

    for i, generator in enumerate(generators):
        initial = tuple(ONE if j == i else {} for j in range(4))
        r, rrep = _normal_form(generator, initial, basis, basis_reps)
        if not r:
            continue
        r, rrep = _normalise(r, rrep)
        if set(r) == {(0, 0, 0)}:
            certificate = _vscale(rrep, pow(r[(0, 0, 0)], -1, PRIME))
            assert _check_identity(certificate, generators)
            return certificate, 0
        basis.append(r)
        basis_reps.append(rrep)

    pairs = []
    serial = 0

    def add_pair(i: int, j: int):
        nonlocal serial
        mi, _ = _lt(basis[i])
        mj, _ = _lt(basis[j])
        # Buchberger product criterion.
        if all(mi[k] * mj[k] == 0 for k in range(3)):
            return
        heappush(pairs, (_degree(_lcm(mi, mj)), serial, i, j))
        serial += 1

    for j in range(len(basis)):
        for i in range(j):
            add_pair(i, j)

    processed = 0
    while pairs:
        _, _, i, j = heappop(pairs)
        processed += 1
        s, srep = _s_polynomial(basis[i], basis_reps[i], basis[j], basis_reps[j])
        r, rrep = _normal_form(s, srep, basis, basis_reps)
        if not r:
            continue
        r, rrep = _normalise(r, rrep)
        if set(r) == {(0, 0, 0)}:
            certificate = _vscale(rrep, pow(r[(0, 0, 0)], -1, PRIME))
            assert _check_identity(certificate, generators)
            return certificate, processed
        new_index = len(basis)
        basis.append(r)
        basis_reps.append(rrep)
        for old_index in range(new_index):
            add_pair(old_index, new_index)
    return None, processed


def _canonical_assignments(stabilizer: Sequence[int]):
    actions = []
    for permuted in permutations(stabilizer):
        mapping = {i: i for i in range(6)}
        mapping.update(dict(zip(stabilizer, permuted)))
        actions.append(mapping)
    return sorted({
        min(tuple(action[w] for w in raw) for action in actions)
        for raw in product(range(6), repeat=4)
    })


def _root_coordinates(multiplicities: Sequence[int]):
    inv = pow(multiplicities[5], -1, PRIME)
    last = p_scale(
        p_add(
            p_add({(0, 0, 0): multiplicities[1]}, p_scale(X, multiplicities[2])),
            p_add(p_scale(Y, multiplicities[3]), p_scale(Z, multiplicities[4])),
        ),
        -inv,
    )
    return [ZERO, ONE, X, Y, Z, last]


def _construct_equations(multiplicities: Sequence[int]):
    """Compute E[j,s]=e_s(Delta_j) after eliminating the last root."""
    roots = _root_coordinates(multiplicities)
    equations = {}
    for j in range(6):
        elementary = [dict(ONE)] + [{} for _ in range(5)]
        for ell in range(6):
            if ell == j:
                continue
            difference = p_sub(roots[j], roots[ell])
            for _ in range(multiplicities[ell]):
                for s in range(5, 0, -1):
                    elementary[s] = p_add(
                        elementary[s], p_mul(difference, elementary[s - 1])
                    )
        for s in range(2, 6):
            equations[j, s] = elementary[s]
    return equations


def _check_direct_shift(multiplicities: Sequence[int], equations) -> None:
    """Independently expand f(alpha_j+T) and compare its Hasse coefficients."""
    roots = _root_coordinates(multiplicities)
    for j in range(6):
        coefficients: list[Polynomial] = [dict(ONE)]
        for ell in range(6):
            if ell == j:
                continue
            d = p_sub(roots[j], roots[ell])
            m = multiplicities[ell]
            factor = [
                p_scale(p_power(d, m - q), comb(m, q))
                for q in range(m + 1)
            ]
            updated = [{} for _ in range(len(coefficients) + m)]
            for i, old in enumerate(coefficients):
                for q, term in enumerate(factor):
                    updated[i + q] = p_add(updated[i + q], p_mul(old, term))
            coefficients = updated
        for s in range(2, 6):
            t_order = 20 - s - multiplicities[j]
            assert coefficients[t_order] == equations[j, s]


def audit_all_configurations():
    total, total_pairs, summaries = 0, 0, []
    for chart, (multiplicities, stabilizer) in enumerate(CONFIGURATIONS):
        equations = _construct_equations(multiplicities)
        _check_direct_shift(multiplicities, equations)
        assignments = _canonical_assignments(stabilizer)
        assert len(assignments) == EXPECTED_ORBIT_COUNTS[chart]
        pairs = 0
        for witnesses in assignments:
            generators = (
                equations[witnesses[0], 2],
                equations[witnesses[1], 3],
                equations[witnesses[2], 4],
                equations[witnesses[3], 5],
            )
            certificate, count = _unit_certificate(generators)
            assert certificate is not None, (chart, witnesses)
            assert _check_identity(certificate, generators)
            pairs += count
        total += len(assignments)
        total_pairs += pairs
        summaries.append({
            "chart": chart,
            "multiplicities": tuple(multiplicities),
            "orbits": len(assignments),
            "verified_bezout_identities": len(assignments),
            "buchberger_pairs": pairs,
        })
    assert total == sum(EXPECTED_ORBIT_COUNTS) == 673
    return {
        "prime": PRIME,
        "total_certificates": total,
        "total_buchberger_pairs": total_pairs,
        "charts": summaries,
    }


def main() -> None:
    started = perf_counter()
    result = audit_all_configurations()
    for chart in result["charts"]:
        print(
            f"chart {chart['chart']}: multiplicities={chart['multiplicities']}, "
            f"orbits={chart['orbits']}, "
            f"verified Bezout identities={chart['verified_bezout_identities']}, "
            f"Buchberger pairs={chart['buchberger_pairs']}"
        )
    print(
        f"prime=F_{PRIME}; certificates={result['total_certificates']}; "
        f"Buchberger pairs={result['total_buchberger_pairs']}; "
        f"seconds={perf_counter() - started:.2f}"
    )


if __name__ == "__main__":
    main()
