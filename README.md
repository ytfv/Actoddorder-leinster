# Odd-order Leinster groups — Lean formalisation

Research target: prove or disprove whether there are infinitely many pairwise
non-isomorphic nonabelian finite groups of odd order satisfying

\[
D(G)=\sum_{N\triangleleft G}|N|=2|G|.
\]

## Build

The project pins Lean and Mathlib to v4.38.0-rc2. GitHub Actions resolves
the Lake manifest, fetches the Mathlib cache, and runs lake build.

## Current candidate under investigation

Let
\[
H=(C_7\times C_{13}\times C_{19})\rtimes C_{27},
\]
where the complement acts through its quotient of order 3 by a nontrivial
scalar on each of the three prime-order factors, and let A=C833.

The proposed normal-subgroup sum for H is
\[
D(H)=13(1+7)(1+13)(1+19)+27(7\cdot13\cdot19)=75803.
\]
For the cyclic correction factor,
\[
D(A)=\sigma(833)=(1+7+49)(1+17)=1026.
\]
The orders satisfy
\[
|H||A|=(7\cdot13\cdot19\cdot27)\cdot833=38886939,
\]
and the numerical identity
\[
75803\cdot1026=2\cdot38886939
\]
holds exactly.

**This is not yet a proof that the candidate is Leinster.** The factors
share the prime 7, so the coprime direct-product theorem does not apply.
The missing step is to prove that every normal subgroup of H × A splits
as a product. A Goursat-type diagonal subgroup would have to be compatible
with conjugation by the complement; the nontrivial scalar action on the
7-primary part is the key obstruction to investigate.

## Formalisation status

- [x] Define the normal-subgroup order sum and Leinster predicates.
- [x] Prove the trivial and whole subgroup contributions.
- [x] Pin Lean/Mathlib and get the GitHub Actions build running.
- [x] Check the candidate's exact integer arithmetic in Lean.
- [ ] Formalise the normal-subgroup classification of H.
- [ ] Prove the required normal-subgroup splitting theorem for H × C833.
- [ ] Conclude or reject the candidate as an actual odd-order Leinster group.
- [ ] Find a repeatable construction and prove infinitude.

No infinitude claim is made until all structural steps are proved.
