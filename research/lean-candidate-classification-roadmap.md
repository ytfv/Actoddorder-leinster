# Lean roadmap: classify the normal subgroups of CandidateCore

This note isolates the shortest route from the existing formal lemmas to the
normal-subgroup sum for the concrete core. It is a formalisation plan, not a
claim that the remaining theorems have already been checked by Lean.

## Existing checked building blocks in the source

In `Leinster/CandidateZM.lean` and
`Leinster/CandidateZMStructure.lean`, the repository already defines

- `CandidateCore = C_1729 ⋊ C_27`;
- the action kernel `CandidateL`, of cardinality 9;
- its preimage `CandidateH`, with `CandidateH.Normal`;
- `candidateHEquivProd : CandidateH ≃* CandidateV × CandidateL`;
- `candidateH_card : Nat.card CandidateH = 15561`;
- `candidateH_isCyclic`;
- the fixed-point-free action lemma and surjectivity of the action
  commutator map.

The index of `CandidateH` is 3 because the action image has order 3.

## The key simplification

Do not classify arbitrary normal subgroups by a large case split in the
semidirect-product coordinates. Use the cyclic index-three subgroup.

Let (G=	exttt{CandidateCore}), (H=	exttt{CandidateH}), and
(V=	exttt{CandidateV}). Then:

1. Every subgroup (Sle H) is characteristic in (H), because (H) is
   cyclic: an automorphism sends (S) to a subgroup of the same index, and
   a cyclic group has a unique subgroup of each index.
2. Since (H\triangleleft G), every such (S) is normal in (G).
3. If (N\triangleleft G) is not contained in (H), then (NH=G):
   the image of (N) in the order-three quotient (G/H) is nontrivial.
   Thus the quotient (G/N) is a homomorphic image of (H), hence cyclic
   and in particular abelian. Therefore (G'\le N).
4. The commutator subgroup is exactly (V). The quotient (G/V\cong C_{27}),
   and the commutators with a complement element acting by 653 are all of
   (V), because multiplication by (653-1=652) is invertible modulo
   1729. Hence (V\le N).
5. In (G/V\cong C_{27}), the image (H/V) is the unique subgroup of
   order 9. Since (N\not\le H), its image is not contained in (H/V).
   The only subgroup of (C_{27}) not contained in its order-nine subgroup
   is all of (C_{27}). Hence (N=G).

So the normal subgroups of (G) are precisely all subgroups of (H), plus
(G) itself. Since (H\cong C_{15561}), their order sum is

[
D(G)=\sigma(15561)+46683
=13\cdot8\cdot14\cdot20+46683
=75803.
]

## Lean lemma sequence

The following are the natural next declarations; names are suggestions.

- `candidateH_subgroup_characteristic`:
  for every `S : Subgroup CandidateH`, prove `S.Characteristic`.
  A useful Mathlib fact is
  `IsCyclic.subgroup_eq_iff_index_eq`; prove that an automorphism preserves
  subgroup index, then apply uniqueness of subgroups of a given index.
- `candidateH_subgroup_normal`:
  obtain `S.Normal` from `candidateH_subgroup_characteristic` and
  `candidateH_normal`, using `Subgroup.normal_of_characteristic`.
- `candidateCore_commutator_eq_V`:
  prove the derived subgroup is the image of the action-difference map.
  The already-proved surjectivity of
  `candidateZMScalarCommutatorHom` is the crucial ingredient.
- `candidateCore_normal_eq_top_of_not_le_H`:
  formalise the quotient argument above, preferably with
  `QuotientGroup.mk'` and the normal-subgroup commutativity/commutator API.
- `candidateCore_normal_iff`:
  combine the two cases to obtain the complete classification.

Once this classification is in place, the normal-subgroup sum is a divisor
sum over the cyclic group (H), plus the top subgroup. The arithmetic
identity is already recorded in `Leinster/Candidate.lean` and
`research/candidate-zm-normal-classification.md`.

## Why this still does not prove infinitude

This closes only the one concrete core. To get infinitely many Leinster
groups, the core or its correction factor must vary while preserving an
exact normal-subgroup-sum identity. The fixed-core (C_{3^t}) tower has
already been shown to match the fixed correction (C_{833}) only at (t=3).
The Pell cyclic-square route also has a prime-parameter obstruction. Neither
route currently supplies an infinite family.

The infinitude theorem in `Leinster/Infinitude.lean` correctly remains a
target plus a conditional packaging theorem; it must not be converted into
an axiom, an assumed family, or a theorem containing `sorry`.
