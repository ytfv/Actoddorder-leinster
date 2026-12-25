# Odd-order Leinster groups — Lean formalisation

Research target: prove or disprove whether there are infinitely many pairwise
non-isomorphic nonabelian finite groups of odd order satisfying

\[
D(G)=\sum_{N\triangleleft G}|N|=2|G|.
\]

## Strategy status

**Theta lifting is shelved and is not an active research direction.** Do not spend further time on theta lifts, theta-style prime recovery, or Lean formalisation of that route unless this decision is explicitly reversed. Existing notes or experimental artifacts, if any, are archival only and must not be treated as current proof obligations. The infinitude problem remains open in this repository; pursue independent structural constructions or obstructions instead.

See [`research/strategy-status.md`](research/strategy-status.md) for the standing decision.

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

## Additional finite candidate

A third arithmetic target uses
\[
H=\big((C_7)^2\times C_{13}\times C_{19}\big)\rtimes C_3,
\qquad G=H\times C_{103697}.
\]
Its proposed normal-subgroup sum is (D(H)=65,989), and
\[
\sigma(103697)=114,114,\qquad
65,989\cdot114,114=2\cdot3,765,134,373.
\]
The explicit normal-subgroup classification and calculation are recorded in
[`research/module-kernel-candidate.md`](research/module-kernel-candidate.md).
The arithmetic is checked in `Leinster/ModuleKernelArithmetic.lean`;
the group-theoretic classification is not yet formalised in Lean. This is
another finite target, not an infinitude construction.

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
