#!/usr/bin/env python3
"""Exact exclusion of the M=5, r=6 Casas--Alvero witness mask J=13178.

Run in research/casas-alvero:
    python degree20_m5_r6_mask13178_exact_exclusion.py

Requires SymPy.  All calculations are exact over Z, Q, or F_19.  The script
reconstructs E_0,E_1,E_2 from the normalized binomial-basis recurrence,
reconstructs the 15 phase vectors from the factorization of the residual
root polynomial, exhausts every E_1/E_2 phase branch, and verifies the final
characteristic-zero resultant.
"""
from __future__ import annotations

import argparse
import json
from math import comb
from pathlib import Path

import sympy as sp

N, M, J, P = 20, 5, 13178, 19
A = sp.Symbol("A")


def load_inputs() -> tuple[dict, dict, dict]:
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase-checkpoint", type=Path,
                        default=here / "degree20_m5_r6_p19_e2_phase_checkpoint.json")
    parser.add_argument("--cross-prime-census", type=Path,
                        default=here / "degree20_m5_p19_p17_census.json")
    parser.add_argument("--signed-gradient", type=Path,
                        default=here / "degree20_m5_r5_signed_gradient_checkpoint.json")
    args = parser.parse_args()
    return (json.loads(args.phase_checkpoint.read_text()),
            json.loads(args.cross_prime_census.read_text()),
            json.loads(args.signed_gradient.read_text()))


def ff_add(a: list[int], b: list[int]) -> list[int]:
    return [(x + y) % P for x, y in zip(a, b)]


def ff_mul(a: list[int], b: list[int], modulus: list[int]) -> list[int]:
    """Multiply in F_19[t]/(monic modulus), low-degree-first."""
    degree = len(modulus) - 1
    work = [0] * (2 * degree - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            work[i + j] = (work[i + j] + x * y) % P
    for k in range(len(work) - 1, degree - 1, -1):
        c = work[k] % P
        for j in range(degree):
            work[k - degree + j] = (work[k - degree + j] - c * modulus[j]) % P
    return [x % P for x in work[:degree]]


def ff_pow(a: list[int], exponent: int, modulus: list[int]) -> list[int]:
    degree = len(modulus) - 1
    result = [1] + [0] * (degree - 1)
    while exponent:
        if exponent & 1:
            result = ff_mul(result, a, modulus)
        a = ff_mul(a, a, modulus)
        exponent >>= 1
    return result


def ff_eval(poly: list[int], x: list[int], modulus: list[int]) -> list[int]:
    degree = len(modulus) - 1
    value = [0] * degree
    for coefficient in reversed(poly):
        value = ff_add(ff_mul(value, x, modulus),
                       [coefficient % P] + [0] * (degree - 1))
    return value


def reconstruct_phase_vectors(ordered_roots_g: list[list[int]]) -> list[list[int]]:
    """Build the additive root coordinates from H's 1+3+5+5 factorization.

    The cubic and quintic factors split in F_(19^3) and F_(19^5).  These
    fields intersect in F_19, so their compositum's additive span has basis
    (1,u,u^2,v,v^2,v^3,v^4), of dimension 3+5-1=7.
    """
    g3 = [7, 8, 18, 1]                    # T^3-T^2+8T+7
    g5a = [17, 18, 7, 2, 0, 1]           # T^5+2T^3+7T^2-T-2
    g5b = [1, 1, 0, 12, 2, 1]            # T^5+2T^4-7T^3+T+1
    assert sp.Poly(sum(c * A**i for i, c in enumerate(g3)), A,
                   modulus=P).is_irreducible
    assert sp.Poly(sum(c * A**i for i, c in enumerate(g5a)), A,
                   modulus=P).is_irreducible
    assert sp.Poly(sum(c * A**i for i, c in enumerate(g5b)), A,
                   modulus=P).is_irreducible

    # Roots of the cubic Frobenius orbit, represented in (1,u,u^2).
    u = [0, 1, 0]
    cubic_orbit = []
    x = u
    for _ in range(3):
        cubic_orbit.append(x)
        x = ff_pow(x, P, g3)

    # Roots of g5a, represented in (1,v,v^2,v^3,v^4).
    v = [0, 1, 0, 0, 0]
    quintic_a_orbit = []
    x = v
    for _ in range(5):
        quintic_a_orbit.append(x)
        x = ff_pow(x, P, g5a)

    # The checkpoint's ordered rootsG list fixes the labels for the second
    # quintic orbit.  Verify every listed element is a root in F_19[v].
    quintic_b_orbit = ordered_roots_g
    assert len(quintic_b_orbit) == 5
    assert all(ff_eval(g5b, x, g5a) == [0] * 5 for x in quintic_b_orbit)
    assert {tuple(x) for x in quintic_b_orbit} == {
        tuple(ff_pow([6, 5, 18, 1, 13], P**j, g5a)) for j in range(5)
    }

    vectors = [[0] * 7, [1, 0, 0, 0, 0, 0, 0]]
    vectors += [[x[0], x[1], x[2], 0, 0, 0, 0] for x in cubic_orbit]
    vectors += [[x[0], 0, 0, *x[1:]] for x in quintic_a_orbit]
    vectors += [[x[0], 0, 0, *x[1:]] for x in quintic_b_orbit]
    assert len(vectors) == 15 and all(len(x) == 7 for x in vectors)
    return vectors


phase_data, census, signed_gradient = load_inputs()

# 1. The mask survives all specified cross-prime and signed-gradient filters.
base_record = next(x for x in census["base"] if x["J"] == J)
assert base_record == {"J": J, "r": 6}
p17_records = [x for x in census["p17"]["p17"] if J in x["survivors"]]
assert [x["type"] for x in p17_records] == ["triple"]
assert J in census["p5"]["J"]
assert signed_gradient["initial"] == 528
assert len(signed_gradient["excluded"]) == 68
assert J in signed_gradient["remaining"]

# J uses the centroid root exactly at these indices, and a free root otherwise.
centroid_indices = [i for i in range(M, 19) if (J >> (i - M)) & 1]
free_indices = [i for i in range(M, 19) if i not in centroid_indices]
assert centroid_indices == [6, 8, 9, 10, 11, 13, 14, 17, 18]
assert free_indices == [5, 7, 12, 15, 16]

# Recheck the r=6 leading coefficient directly: freeze every free witness at
# zero and keep the exact centroid witnesses at one.
b_frozen: dict[int, int] = {20: 1, 19: -1}
for i in range(18, M - 1, -1):
    frozen_y = 1 if i in centroid_indices else 0
    b_frozen[i] = -sum(
        comb(N - i, j - i) * b_frozen[j] * frozen_y ** (j - i)
        for j in range(i + 1, N + 1)
    )
assert b_frozen[5] == 0 and b_frozen[6] == 2272257
assert b_frozen[6] % P == 9
assert all(comb(N, i) % P == 0 for i in range(5, 19))
assert (-15 * (comb(N, 5) // P) * pow(comb(N, 6) // P, -1, P)) % P == 13

# 2. Recompute E_0,E_1,E_2 directly from the normalized coefficient recurrence.
# For the first r=6 scale, replace every free witness y_i by q*z_i.  The
# coefficient of q^d is the exact degree-d homogeneous part E_d in F_19.
q = sp.Symbol("q")
zvars = {i: sp.Symbol(f"z{i}") for i in free_indices}
yq = {i: (sp.Integer(1) if i in centroid_indices else q * zvars[i])
      for i in range(M, 19)}
bq: dict[int, sp.Expr] = {20: sp.Integer(1), 19: sp.Integer(-1)}
for i in range(18, M - 1, -1):
    bq[i] = sp.expand(-sum(
        comb(N - i, j - i) * bq[j] * yq[i] ** (j - i)
        for j in range(i + 1, N + 1)
    ))
E_q = sp.expand(-1 + sum(sp.Integer(comb(N, i) // P) * bq[i]
                          for i in range(M, 19)))
E_poly = sp.Poly(E_q, q)
E0 = sp.Integer(E_poly.nth(0))
E1 = sp.Poly(E_poly.nth(1), *[zvars[i] for i in free_indices])
E2 = sp.Poly(E_poly.nth(2), *[zvars[i] for i in free_indices])
assert int(E0) == 4305843555
v19_E0 = 0
E0_reduced = abs(int(E0))
while E0_reduced and E0_reduced % P == 0:
    E0_reduced //= P
    v19_E0 += 1
assert v19_E0 == 1 and int(E0) % P == 0

linear_coefficients = {
    i: int(E1.coeff_monomial(zvars[i])) % P for i in free_indices
}
assert linear_coefficients == {5: 2, 7: 4, 12: 15, 15: 0, 16: 17}
L = [[i, c] for i, c in linear_coefficients.items() if c]

# Convert E_2 to the checkpoint's pair-coefficient format, and compare them.
quadratic_terms: list[list[int]] = []
for exponents, coefficient in E2.terms():
    if sum(exponents) != 2:
        continue
    indices: list[int] = []
    for i, exponent in zip(free_indices, exponents):
        indices.extend([i] * exponent)
    assert len(indices) == 2
    quadratic_terms.append([indices[0], indices[1], int(coefficient) % P])
quadratic_terms.sort(key=lambda x: (x[0], x[1]))
e1 = next(x for x in phase_data["E1"] if x["mask"] == J)
e2 = next(x for x in phase_data["E2"] if x["mask"] == J)
assert e1["F"] == free_indices and e1["L"] == L
assert e2["F"] == free_indices and e2["Q"] == quadratic_terms
assert e1["forced"] == [5, 16] and e2["forced"] == [5, 16]

# 3. Derive the residual phase polynomial H(T)=5T^14+T-6.
# The root polynomial after f=X^5(X-1)h has degree 14.  For r=6,
# b_5=-15*b_6*A+O(A^2), v_19(A)=1/13, and after scaling h(A*T)
# by its leading q-order only its constant, linear, and degree-14 terms
# survive.  Their constant/linear ratio is -15*C(20,5)/C(20,6)=-6;
# T=1 is a root because A=y_5 is itself a root of f, fixing the top
# coefficient as 5.  The checkpoint stores H low-to-high.
H_coeff = phase_data["H"]
assert H_coeff == [13, 1] + [0] * 12 + [5]
H_expr = sum(c * A**i for i, c in enumerate(H_coeff))
H = sp.Poly(H_expr, A, modulus=P)
assert H.degree() == 14 and int(H.eval(1)) % P == 0
assert H.gcd(H.diff()).degree() == 0
assert int(sp.discriminant(H_expr, A)) % P == 17

# Factorization over F_19.  The cubic and two quintics give the 7-dimensional
# additive span F_(19^3)+F_(19^5), since the fields meet in F_19.
g3 = sp.Poly(A**3 - A**2 + 8*A + 7, A, modulus=P)
g5a = sp.Poly(A**5 + 2*A**3 + 7*A**2 - A - 2, A, modulus=P)
g5b = sp.Poly(A**5 + 2*A**4 - 7*A**3 + A + 1, A, modulus=P)
factor_difference = sp.Poly(
    H_expr - 5*(A - 1)*g3.as_expr()*g5a.as_expr()*g5b.as_expr(), A
)
assert all(int(c) % P == 0 for c in factor_difference.all_coeffs())
phase_vectors = reconstruct_phase_vectors(phase_data["roots"]["rootsG"])
assert phase_data["fieldModuli"]["F3"] == [7, 8, 18, 1]
assert phase_data["fieldModuli"]["F5"] == [17, 18, 7, 2, 0, 1]
assert phase_data["fieldModuli"]["F5other"] == [1, 1, 0, 12, 2, 1]
assert [x + [0] * (3 - len(x)) for x in phase_data["roots"]["roots3"]] == [
    [0, 1, 0], [9, 10, 10], [11, 8, 9]
]
assert phase_data["roots"]["roots5"] == [
    [0, 1, 0, 0, 0], [10, 16, 18, 18, 8], [7, 13, 0, 11, 10],
    [12, 6, 1, 18, 11], [9, 2, 0, 10, 9]
]
assert phase_vectors == phase_data["vectors"]

# A nonzero residual phase is one of the 14 simple roots of H.  A zero phase
# is the exact root 0 (multiplicity 5).  Simplicity gives unique Hensel lifts,
# so equal phase labels mean the same exact root of f.

# 4. The first-order equation E_1=0, divided by A and scaled so y_5/A=1,
# is 2*T_5 + 4*T_7 + 15*T_12 + 17*T_16 = 0.  Exhaust all root identities.
vectors = phase_vectors
assert vectors[0] == [0] * 7
assert len({tuple(v) for v in vectors}) == 15
assert L == [[5, 2], [7, 4], [12, 15], [16, 17]]

def e1_zero(p7: int, p12: int, p16: int) -> bool:
    labels = {5: 1, 7: p7, 12: p12, 16: p16}
    out = [0] * 7
    for i, coefficient in L:
        for j in range(7):
            out[j] = (out[j] + coefficient * vectors[labels[i]][j]) % P
    return out == [0] * 7

e1_solutions = [(p7, p12, p16)
                for p7 in range(15)
                for p12 in range(15)
                for p16 in range(15)
                if e1_zero(p7, p12, p16)]
assert e1_solutions == [(k, k, 1) for k in range(15)]
assert len(e1_solutions) == len(e1["sols"]) == 15

# 5. Substitute T_5=T_16=1, T_7=T_12=k, T_15=l into E_2.  Its exact
# reduction in F_19 is 2(k-1)^2 + 14*l^2 + 10*l = 0.
root_symbol = {5: "one", 7: "k", 12: "k", 15: "l", 16: "one"}
monomial_coefficients = {"one": 0, "k": 0, "k2": 0, "l": 0, "l2": 0}
for i, j, coefficient in quadratic_terms:
    a, bvar = root_symbol[i], root_symbol[j]
    pair = {a, bvar}
    if pair == {"one"}:
        key = "one"
    elif pair == {"k"}:
        key = "k2"
    elif pair == {"l"}:
        key = "l2"
    elif pair == {"one", "k"}:
        key = "k"
    elif pair == {"one", "l"}:
        key = "l"
    else:
        raise AssertionError((i, j, a, bvar))
    monomial_coefficients[key] += coefficient
monomial_coefficients = {k: v % P for k, v in monomial_coefficients.items()}
assert monomial_coefficients == {"one": 2, "k": 15, "k2": 2,
                                 "l": 10, "l2": 14}

# Exhaust every exceptional phase branch.  Let S={0} union Z(H).
U = sp.Symbol("U")
G0 = sp.Poly(14*A**2 + 10*A + 2, A, modulus=P)
assert H.gcd(G0).degree() == 0
NormK = sp.Poly(sp.resultant(H_expr, U - 2*(A - 1)**2, A), U, modulus=P)
NormL = sp.Poly(sp.resultant(H_expr, U + 14*A**2 + 10*A, A), U, modulus=P)
assert NormK.degree() == 14 and NormL.degree() == 14
assert [int(c) % P for c in NormK.all_coeffs()] == [
    6, 3, 18, 8, 13, 5, 4, 18, 7, 2, 13, 1, 8, 1, 0
]
assert [int(c) % P for c in NormL.all_coeffs()] == [
    6, 0, 0, 0, 0, 0, 0, 0, 15, 15, 18, 7, 5, 0, 2
]
assert NormK.gcd(NormL).degree() == 0

# Branches:
# (i) l=0: 2(k-1)^2=0, hence k=1.
# (ii) l!=0,k=0: H(l)=0 and G0(l)=0, contradicted by gcd(H,G0)=1.
# (iii) l!=0,k!=0: H(k)=H(l)=0 and U=2(k-1)^2=-14*l^2-10*l;
#      the two norm polynomials would share U, contradicted by gcd=1.
# Therefore the only phase assignment is (T5,T7,T12,T15,T16)=(1,1,1,0,1).
phase = {5: 1, 7: 1, 12: 1, 15: 0, 16: 1}
assert len(e2["phases"]) == 1
assert {int(k): v for k, v in e2["phases"][0].items()} == phase

# 6. Lift the sole surviving phase pattern to exact characteristic zero.
# By unique simple-root Hensel lifting the witnesses at phase 1 are exactly
# A=y_5, while the phase-0 witness is exactly 0.  The mask centroid labels
# have witness value exactly 1.
y_exact = {
    i: (sp.Integer(1) if i in centroid_indices else
        (A if phase[i] == 1 else sp.Integer(0)))
    for i in range(M, 19)
}
b = {20: sp.Integer(1), 19: sp.Integer(-1)}
for i in range(18, M - 1, -1):
    b[i] = sp.expand(-sum(
        comb(N - i, j - i) * b[j] * y_exact[i] ** (j - i)
        for j in range(i + 1, N + 1)
    ))

X = sp.Symbol("X")
fX = sp.expand(sum(comb(N, i) * b[i] * X**i
                   for i in range(M, N + 1)))
E = sp.expand(-1 + sum(sp.Rational(comb(N, i), P) * b[i]
                       for i in range(M, 19)))
assert sp.expand(fX.subs(X, 1) - P*E) == 0

# The Casas--Alvero witness y_5=A is a root of f, so f(A)=0.  The centroid
# root is 1, so f(1)=0 and hence E(A)=0.  Both yield polynomials in Z[A].
Ppoly = sp.Poly(sp.cancel(fX.subs(X, A) / (2*A**6)), A, domain=sp.QQ)
Rpoly = sp.Poly(sp.cancel(E / 51), A, domain=sp.QQ)
assert Ppoly.degree() == 14 and Rpoly.degree() == 15
assert all(c.q == 1 for c in Ppoly.all_coeffs())
assert all(c.q == 1 for c in Rpoly.all_coeffs())
assert Ppoly.primitive()[0] == 1 and Rpoly.primitive()[0] == 1
EXPECTED_P = [
    64859505791, -695313556660, 2941494573530, -4682630998140,
    -8684407386525, 64499032112160, -172956807015480,
    289979919316920, -337445133885405, 281000329102220,
    -167346492835522, 69536833648100, -19074036966075,
    3082543846200, -220181703300,
]
EXPECTED_R = [
    140907104, -1547601120, 6765462960, -11656758880,
    -16836393600, 145515495840, -408914986480, 713778256620,
    -867899741280, 762042458320, -485989753392, 221969011745,
    -70133773060, 14371569030, -1688566100, 84428305,
]
assert [int(c) for c in Ppoly.all_coeffs()] == EXPECTED_P
assert [int(c) for c in Rpoly.all_coeffs()] == EXPECTED_R

# Exact resultant certificate over Z (not a numerical or modular-only test).
res = sp.resultant(Ppoly.as_expr(), Rpoly.as_expr(), A)
assert res != 0 and sp.gcd(Ppoly, Rpoly).degree() == 0
EXPECTED_RESULTANT = int(
    "-1483311526956715461607931105736910734887009626608780590624339129484069087229317132822424012180736681763106070608621401900676502338124511103229338033892166859218177477121739023453335991349502830447732117505122768554454570000"
)
assert int(res) == EXPECTED_RESULTANT
assert int(res) % 3 == 1

print(json.dumps({
    "status": "EXCLUDED",
    "mask": J,
    "r": 6,
    "p17_compatible_type": "triple",
    "free_indices": free_indices,
    "centroid_indices": centroid_indices,
    "E0": int(E0),
    "v19(E0)": v19_E0,
    "E1_coefficients_mod_19": linear_coefficients,
    "E2_terms_mod_19": quadratic_terms,
    "phase_vector_table_reconstructed": True,
    "phase_vectors": phase_vectors,
    "E1_phase_assignments": e1_solutions,
    "E2_phase_assignment": phase,
    "H_factorization_mod_19": [
        "T-1", "T^3-T^2+8T+7",
        "T^5+2T^3+7T^2-T-2",
        "T^5+2T^4-7T^3+T+1",
    ],
    "disc(H)_mod_19": int(sp.discriminant(H_expr, A)) % P,
    "gcd(H,14T^2+10T+2)_degree": H.gcd(G0).degree(),
    "NormK_descending_mod_19": [int(c) for c in NormK.all_coeffs()],
    "NormL_descending_mod_19": [int(c) for c in NormL.all_coeffs()],
    "gcd(NormK,NormL)_degree": NormK.gcd(NormL).degree(),
    "P_descending_coefficients": [int(c) for c in Ppoly.all_coeffs()],
    "R_descending_coefficients": [int(c) for c in Rpoly.all_coeffs()],
    "resultant_res_A(P,R)": str(int(res)),
    "resultant_mod_3": int(res) % 3,
    "gcd_degree": sp.gcd(Ppoly, Rpoly).degree(),
}, indent=2))
