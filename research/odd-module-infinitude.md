# Odd-characteristic module route: mathematical dossier

This note records the next proposed infinitude construction. It is deliberately
conditional: the exact Leinster equation and an infinite parameter set have
not been found.

## 1. The representation

Let F = F_29 and let U = F^3. Define

- A = diag(7, 20, 23),
- B e_0 = e_2, B e_1 = e_0, B e_2 = e_1.

The checked matrix identities are A^7 = B^3 = 1 and BA = A^2 B.
The eigenvalues 7, 20, 23 are distinct, and their inverses in F_29 are
25, 16, 24, respectively. The inverse set is disjoint from the original set.

The intended representation-theoretic proof is short but still needs a Lean
formalisation:

1. Since A has three distinct eigenvalues in F, its spectral idempotents
   are polynomials in A. Any A-invariant subspace is therefore the direct
   sum of a subset of the three coordinate eigenspaces.
2. B cyclically permutes those three eigenspaces. A subspace invariant under
   both A and B must consequently be either 0 or U. This proves absolute
   irreducibility (the same eigenvalue/projector argument works after any
   field extension).
3. On the dual module, the eigenvalues of A are 25, 16, 24. An intertwiner
   from U to U* must commute with A, but the two spectra are disjoint, so
   the intertwiner is zero. In particular U and U* are not isomorphic.

The present Lean file proves the matrix identities, distinctness,
nonvanishing, nonidentity, and inverse-eigenvalue arithmetic. It does not
yet formalise the spectral-projector argument.

## 2. The proposed odd-order extension

Let H = C_7 ⋊ C_3 with the action encoded by BA = A^2 B. Let the additive
group of U be V, so |V| = 29^3, and let H act through the representation.
The proposed extension is E = V ⋊ H, of odd order 29^3 * 21.

Assuming the representation is faithful and irreducible, the normal
subgroups of E should be exactly:

- 1;
- V;
- the full preimages in E of normal subgroups of H.

Reason: for N normal in E, N intersect V is H-invariant, hence is 1 or V.
If it is V, N contains V and corresponds to a normal subgroup of H. If it
is 1, the commutator of N with V forces its image in H to act trivially on
V; faithfulness then forces that image to be trivial, so N = 1.

For H = C_7 ⋊ C_3, the normal subgroups are 1, C_7, H. Thus the predicted
normal-subgroup-order sum is

    D(E) = 1 + 29^3 * (1 + 7 + 21) = 1 + 29^3 * 29,

and

    |E| = 21 * 29^3,
    delta(E) = D(E)/|E| = (29^4 + 1)/(21 * 29^3).

This formula is conditional on the normal-subgroup classification above;
it has not yet been formalised or independently checked in Lean.

## 3. The actual Diophantine obstruction

If a cyclic correction C_n has composition factors disjoint from E, then
normal-subgroup-sum multiplicativity would reduce the Leinster equation to

    sigma(n)/n = 2 / delta(E)
               = 42 * 29^3 / (29^4 + 1).

For a varying field prime q with the same representation pattern (q ≡ 1
mod 7 and q odd), the corresponding target is

    sigma(n)/n = 42 * q^3 / (29 * q^3 + 1)

provided the H-action and normal-subgroup count remain unchanged.

Finding infinitely many q and n satisfying this exact equation, with the
required coprimality conditions, is the central unresolved arithmetic step.
A single module or a single corrected group is not an infinitude proof.

## 4. Formalisation order

1. Prove the spectral-projector lemma for a diagonal matrix with distinct
   eigenvalues over a field.
2. Prove that invariance under B forces the selected eigenspace subset to
   be empty or all three coordinates.
3. Formalise the dual-spectrum obstruction to a nonzero intertwiner.
4. Define the semidirect product action and prove the normal-subgroup
   classification for E.
5. Derive D(E) and the exact correction equation.
6. Search for, then prove, an infinite family of exact correction solutions.
7. Prove pairwise non-isomorphism, for example by strictly increasing group
   orders, and package the final theorem.

No theorem in this file claims the existence of infinitely many odd-order
Leinster groups.
