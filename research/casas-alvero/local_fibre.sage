#!/usr/bin/env sage
"""Exact local-fibre tests for the Casas--Alvero Q-family.

Run with SageMath (which delegates primary decomposition to Singular):
    sage local_fibre.py --degree 5 --word 1,1,1,1 --grid-index 0,0,0
Indices in --grid-index are zero-based positions in the factors
[(n+1-i)/r : r=1,...,i-1], for i=2,...,n-1.

This is a research/regression tool, not a proof for arbitrary degree.
A fibre passes exactly when the origin is isolated in its affine zero set.
The script determines this from primary components: an irreducible component
contains the origin iff every generator of its prime radical vanishes there.
The local dimension is the maximum dimension among those components.
"""
import argparse
import json
import sys

from sage.all import QQ, PolynomialRing


def elementary_symmetric(values, degree):
    if degree < 0 or degree > len(values):
        return values[0].parent().zero()
    R = values[0].parent()
    coeffs = [R.one()] + [R.zero()] * degree
    for value in values:
        for k in range(degree, 0, -1):
            coeffs[k] += value * coeffs[k - 1]
    return coeffs[degree]


def make_ring(n):
    q = n - 2
    names = ["y%d" % k for k in range(1, q + 1)]
    return PolynomialRing(QQ, names=names, order="degrevlex")


def build_q_family(n, word, R):
    """word=(j_1,...,j_{n-1}); unused label is n; j_1 must be 1."""
    if len(word) != n - 1:
        raise ValueError("word must have length n-1")
    if word[0] != 1:
        raise ValueError("normalisation requires j_1=1")
    if any(j < 1 or j >= n for j in word):
        raise ValueError("word labels must lie in 1,...,n-1")
    y = list(R.gens())
    label_to_var = {}
    next_var = iter(y)
    z = []
    for label in range(1, n + 1):
        if label in (1, n):
            z.append(R.zero())
        else:
            label_to_var[label] = next(next_var)
            z.append(label_to_var[label])

    Qs = []
    for i in range(2, n):
        a = word[i - 1]
        shifted = [zk - z[a - 1] for zk in z]
        e_low = elementary_symmetric(shifted, n - i)
        e_high = elementary_symmetric(shifted, n + 1 - i)
        # Keep c_i symbolic only when needed; return the affine-linear pieces.
        Qs.append((e_low, e_high - z[a - 1] * e_low))
    return Qs


def grid_values(n, index_tuple):
    expected = n - 2
    if len(index_tuple) != expected:
        raise ValueError("grid-index must have n-2 entries")
    values = []
    for offset, i in enumerate(range(2, n)):
        choices = [QQ(n + 1 - i) / r for r in range(1, i)]
        k = index_tuple[offset]
        if k < 0 or k >= len(choices):
            raise ValueError("grid index out of range for i=%d" % i)
        values.append(choices[k])
    return values


def evaluate_at_origin(poly):
    return QQ(poly(*([0] * poly.parent().ngens())))


def local_dimension(ideal, R):
    """Return (local_dimension, number_of_minimal_components_through_origin)."""
    m = R.ideal(R.gens())
    primes = [Q.radical() for Q in ideal.primary_decomposition()]
    through_origin = []
    for P in primes:
        if all(evaluate_at_origin(g) == 0 for g in P.gens()):
            through_origin.append(P)
    if not through_origin:
        # The origin is not a zero of the specialised equations.
        return None, 0
    return max(P.dimension() for P in through_origin), len(through_origin)


def restricted_growth_words(n):
    """Canonical word patterns modulo relabelling of selected labels.

    The first label is 1; subsequent new labels appear in order 2,3,... .
    The distinguished unused label is n. This enumerates set partitions of
    the n-1 word positions, rather than all (n-1)^(n-2) raw words.
    """
    def extend(prefix, largest):
        if len(prefix) == n - 1:
            yield tuple(prefix)
            return
        for label in range(1, min(largest + 1, n - 1) + 1):
            prefix.append(label)
            yield from extend(prefix, max(largest, label))
            prefix.pop()

    yield from extend([1], 1)


def run_case(n, word, grid_index):
    R = make_ring(n)
    pieces = build_q_family(n, word, R)
    cvals = grid_values(n, grid_index)
    equations = [low + c * high for (low, high), c in zip(pieces, cvals)]
    I = R.ideal(equations)
    dim, components = local_dimension(I, R)

    # Check the premise at c=(1,...,1) separately.
    I_one = R.ideal([low + high for low, high in pieces])
    premise_dim, premise_components = local_dimension(I_one, R)
    if premise_dim != 0:
        status = "not-applicable-premise-not-isolated"
    elif dim == 0:
        status = "passes-at-this-grid-point"
    elif dim is None:
        status = "origin-not-on-this-fibre"
    else:
        status = "obstruction-positive-dimensional-component-through-origin"
    return {
        "degree": n,
        "word": list(word),
        "unused_label": n,
        "grid_index_zero_based": list(grid_index),
        "grid_coefficients": [str(c) for c in cvals],
        "origin_is_zero_at_grid_point": all(evaluate_at_origin(f) == 0 for f in equations),
        "grid_local_dimension": dim,
        "grid_components_through_origin": components,
        "premise_c_equals_one_local_dimension": premise_dim,
        "premise_components_through_origin": premise_components,
        "status": status,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, required=True)
    parser.add_argument("--word", required=True,
                        help="comma-separated j_1,...,j_(n-1), normalized j_1=1")
    parser.add_argument("--grid-index", required=True,
                        help="comma-separated zero-based grid indices")
    args = parser.parse_args()
    n = args.degree
    if n < 4:
        parser.error("degree must be at least 4")
    word = tuple(map(int, args.word.split(",")))
    grid_index = tuple(map(int, args.grid_index.split(",")))
    try:
        result = run_case(n, word, grid_index)
    except Exception as exc:
        print("ERROR: %s" % exc, file=sys.stderr)
        raise
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
