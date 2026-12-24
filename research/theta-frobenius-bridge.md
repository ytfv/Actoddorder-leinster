# Theta–Frobenius bridge: rank-one identification and the remaining obstruction

## 1. The exact bridge

Let V be a one-dimensional vector space over F_q, and let C_p act faithfully
by a scalar of order p (so p divides q-1). The C_p-invariant subspaces of V
are exactly 0 and V. Their weighted order sum is

    Phi_1(q) = 1 + q.

The normal subgroups of the Frobenius semidirect product V ⋊ C_p are
the subgroups W ≤ V, together with the whole group. The corresponding
normal-subgroup order sum is therefore

    D(V ⋊ C_p) = Phi_1(q) + p*q = 1 + q + p*q.

Thus the familiar Frobenius expression is not merely analogous to the
theta expression: it is its rank-one, one-block specialization. The exact
arithmetic identity is formalised in Leinster/ThetaFrobeniusBridge.lean.

## 2. Higher-rank theta lift

The natural enlargement is V = F_q^m, with C_p acting by a nontrivial
scalar. Every F_q-subspace is invariant. If

    Phi_m(q) = sum_{W ≤ F_q^m} |W|
             = sum_{j=0}^m [m choose j]_q q^j,

then the same normal-subgroup classification gives

    D(V ⋊ C_p) = Phi_m(q) + p*q^m,
    |V ⋊ C_p| = p*q^m.

This is the desired structural bridge: the rank-one Frobenius core becomes
a theta-weighted module core. It replaces the product of local geometric
sums by a single subspace-lattice polynomial.

## 3. Why this does not yet skip arithmetic

The Leinster identity for this one-block group is exactly

    Phi_m(q) = p*q^m.

But Phi_m(q) ≡ 1 (mod q), since the zero subspace contributes 1 and every
nonzero subspace has order divisible by q. The right side is divisible by
q. Hence this one-block construction can never satisfy the identity.

This is a genuine structural obstruction, not a failure of a search:
the bare theta–Frobenius bridge is ruled out for every q>1 and m≥1.

To escape it, the next construction must add a second source of normal
subgroups whose weighted contribution changes the residue modulo q. A
kernel in a non-faithful cyclic complement, a second module block with
different action kernel, or a non-split extension may do this. But the
new contribution must be derived from the normal-subgroup lattice and
must cancel the theta residue exactly. If it merely supplies an external
cyclic correction factor, the original Diophantine problem has only been
renamed.

## 4. Concrete next target

For a complement C_(p^a) whose action has kernel C_(p^(a-1)), the expected
normal-subgroup sum in the scalar-module model is

    D = Phi_m(q) * (1 + p + ... + p^(a-1)) + p^a*q^m.

The Leinster condition becomes

    Phi_m(q) * (1 + p + ... + p^(a-1)) = p^a*q^m.

This is a more structured target than the original cyclic correction
equation, but it is still arithmetic. The useful next question is whether
a second theta block can make the left side factor or telescope into the
right side identically for an infinite parameter family. That requires a
new lattice classification; it is not established by the rank-one bridge.

## 5. Status

- Exact rank-one theta/Frobenius formula: formalised in Lean.
- Higher-rank invariant-subspace count and normal-subgroup classification:
  stated mathematically, not yet formalised in Lean.
- One-block no-go modulo q: proved by the displayed congruence argument,
  not yet formalised in Lean.
- An infinite family bypassing the arithmetic equation: not obtained.
