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

**A group-theoretic proof is now recorded in research/candidate-proof.md.**
It classifies the normal subgroups of H and proves that every normal subgroup
of H × A splits, using the fact that the relevant central quotients of H are
3-groups. This is not the coprime direct-product theorem: the factors share
7. The Lean file currently checks the exact arithmetic; formalising the
normal-subgroup classification and Goursat argument remains outstanding.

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


## Reduction of the requested pair infinitude statement

The cyclic factor is allowed to have order 1. Consequently the requested
infinitude statement is equivalent to the existence of infinitely many
pairwise non-isomorphic nonabelian Leinster groups of odd order: in one
direction use the coprime direct-product normal-sum formula, and in the
other take u=1. See research/infinitude-reduction.md. The exact correction
factor search is still useful for constructing examples with u>1, but it
is not logically required for the infinitude theorem.

A shorter candidate-specific structural proof is now recorded in
`research/candidate-structure-simplification.md`: the action-kernel preimage
is cyclic of index three, so the normal-subgroup lattice can be described as
all its cyclic subgroups together with the whole core. This also sharpens the
normal-quotient center bound to an exponent dividing 27.

The remaining infinitude barrier and a warning against the trivial cyclic-factor-transfer construction are documented in `research/infinitude-barrier.md`.
