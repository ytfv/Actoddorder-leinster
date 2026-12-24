# Odd-characteristic module route: mathematical dossier

This note records the next proposed infinitude construction. It is
conditional: the exact Leinster equation and an infinite parameter set have
not been found.

## 1. The representation

Let F = F_29 and U = F^3. Define A = diag(7, 20, 23), and let B be the
coordinate 3-cycle e_0 -> e_2 -> e_1 -> e_0. The Lean file checks

    A^7 = B^3 = 1,       BA = A^2 B,

and checks that 7, 20, 23 are distinct and have inverses 25, 16, 24.
The two eigenvalue sets {7,20,23} and {25,16,24} are disjoint.

The representation-theoretic proof to formalise is:

1. Since A has three distinct eigenvalues in F, its spectral idempotents
   are polynomials in A. Every A-invariant subspace is therefore a direct
   sum of a subset of the three coordinate eigenspaces.
2. B cyclically permutes those eigenspaces. A subspace invariant under
   both A and B must be either 0 or U. This also proves absolute
   irreducibility, since the same argument works after field extension.
3. On the dual module the A-eigenvalues are 25, 16, 24. An intertwiner
   U -> U* must commute with A, but the spectra are disjoint, so the
   intertwiner is zero. In particular U and U* are not isomorphic.

The current Lean module proves the matrix identities and finite-field
eigenvalue arithmetic. The spectral-projector and intertwiner arguments
are not yet formalised.

## 2. The proposed odd-order extension

Let H = C_7 ⋊ C_3 with the action encoded by BA = A^2 B. Let the additive
group of U be V, so |V| = 29^3, and let H act through the representation.
The proposed extension is E = V ⋊ H, of odd order 21 * 29^3.

Assuming the representation is faithful and irreducible, the normal
subgroups of E should be exactly 1, V, and the full preimages of normal
subgroups of H.

Indeed, for N normal in E, N intersect V is H-invariant, hence is 1 or V.
If it is V, N contains V and corresponds to a normal subgroup of H. If it
is 1, conjugating a lift of h in N by v in V shows that h acts trivially
on V. Faithfulness forces h=1, so N=1.

The normal subgroups of H are 1, C_7, H. Hence the predicted sum is

    D(E) = 1 + 29^3 * (1 + 7 + 21) = 1 + 29^4,

and

    |E| = 21 * 29^3,
    delta(E) = (29^4 + 1)/(21 * 29^3).

This count is conditional on the normal-subgroup classification and is
not yet formalised in Lean.

## 3. The parameterised correction equation

For a prime q with q congruent to 1 modulo 7, choose a primitive seventh
root z in F_q and use eigenvalues z, z^2, z^4 with the same 3-cycle.
The same proposed argument gives

    D(E_q) = 1 + 29 q^3,
    |E_q| = 21 q^3,
    delta(E_q) = (29 q^3 + 1)/(21 q^3).

The normal-quotient centers of E_q are 3-groups: for the normal subgroups
1, V, V⋊C_7, E_q, the quotient centers are respectively trivial, trivial,
C_3, and trivial. The Goursat centrality argument therefore shows that
every normal subgroup of E_q×C_n splits whenever 3∤n, even if n shares
the primes 7 or q with E_q. Thus the exact Leinster equation becomes

    sigma(n)/n = 42 q^3/(29 q^3 + 1).

Lean now formalises this rational target and proves that it is strictly
increasing in q. It does not prove that the target is an abundancy ratio of
an odd integer n. That exact arithmetic problem is the main obstruction.

## 4. Formalisation order

1. Prove the spectral-projector lemma for a diagonal matrix with distinct
   eigenvalues over a field.
2. Prove that invariance under B forces the selected eigenspace subset to
   be empty or all three coordinates.
3. Formalise the dual-spectrum obstruction to a nonzero intertwiner.
4. Define the semidirect product action and prove the normal-subgroup
   classification for E_q.
5. Derive D(E_q) and the exact correction equation.
6. Find, then prove, infinitely many q and n satisfying the correction
   equation and the required oddness and coprimality-to-3 conditions.
7. Prove pairwise non-isomorphism, for example using strictly increasing
   orders, and package the final theorem.

No theorem in this file claims the existence of infinitely many odd-order
Leinster groups.

## 4. A parity filter on the correction equation

Write A_q=42q^3 and B_q=29q^3+1. Since q is an odd prime with
q≡1 (mod 7), an odd cyclic correction C_n must have the reduced
denominator of A_q/B_q odd: that reduced denominator divides n.

If q≡3 (mod 4), then q^3≡3 (mod 4), so B_q≡0 (mod 4), whereas
A_q≡2 (mod 4). Their gcd therefore removes only one factor of 2,
leaving the reduced denominator even. This is impossible for odd n.
Consequently any q that works must satisfy q≡1 (mod 4), hence
q≡1 (mod 28).

For q≡1 (mod 28), both the reduced numerator and denominator of
A_q/B_q are odd: A_q has exactly one factor of 2 and B_q≡2 (mod 4).
Thus σ(n) must be odd. The classical parity criterion for the divisor
sum then forces n to be a square. This is a useful necessary condition
for any search for cyclic corrections; it does not prove that a correction
exists.
