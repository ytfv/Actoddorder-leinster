# Research notes: odd-order Leinster groups

## Objective

Find infinitely many pairwise non-isomorphic finite nonabelian groups of odd order satisfying

    D(G) := sum_{N normal in G} |N| = 2|G|.

A proof must establish the exact normal-subgroup classification used to compute D and a genuinely infinite family (for example, unbounded orders or infinitely many distinct prime supports).

## Known small odd-order example from our earlier search

The project must use this as its baseline; it was supplied in an earlier conversation and was overlooked in the first version of these notes.

Let
    A = C_7 × C_13 × C_19 × C_49 × C_17
and let C_27 act with image of order 3 on C_7, C_13, C_19, and trivially on C_49, C_17. Equivalently, write
    G = ((C_7 × C_13 × C_19) ⋊ C_27) × C_833.

The recorded order is
    |G| = 7 · 13 · 19 · 49 · 17 · 27 = 38,886,939.

The earlier normal-subgroup classification gave the sum as
    D(G) = 13·8·14·20·57·18 + 27·7·13·19·57·18
         = 29,877,120 + 47,896,758
         = 77,773,878
         = 2|G|.

This is a concrete odd-order Leinster example, not merely a numerical ratio candidate. The next formalisation task is to encode the action explicitly in Lean and independently machine-check the normal-subgroup classification and the displayed sum. Do not treat the arithmetic identity alone as a proof of the classification.

## Literature checked

1. **Joris Nieuwveld, A note on Leinster groups (2020 course note).** The note records two odd-order examples:
   - Brunault's example (C_127 semidirect C_7) × C_(3^4 11^2 19^2 113), order 355433039577;
   - (C_7 semidirect C_(3^2)) × (C_(19^2) semidirect C_5) × C_(11^2·197), order 2710624455.
   The note uses δ(G)=D(G)/|G|, and states multiplicativity when factors have disjoint Jordan–Hölder decompositions. It describes a cyclic-extension method and a recursion for numerical solutions. The displayed ZM-family has an even parameter 2t; that construction cannot simply be quoted as an odd-order family.

2. **S. J. Baishya, On Leinster groups of order pqrs, arXiv:1911.04829.** It proves nonexistence at order pqrs and classifies the p²qr case as Q20 × C19 or Q28 × C13. It records useful structural input: if D(G) ≤ 2|G|, every abelian quotient of G is cyclic; for coprime-order factors, D is multiplicative; and for odd-order Leinster groups, the number of normal subgroups is even.

3. **Tom De Medts and Attila Maróti, Perfect numbers and finite groups (2013).** This is the source cited by Nieuwveld for multiplicativity and the cyclic-extension method. The exact hypotheses (disjoint composition-factor sets, not merely coprime order in arbitrary contexts) must be preserved in formal statements.

4. **Google DeepMind FormalConjectures, Wikipedia/LeinsterGroup.lean.** This contains an open Lean statement of infinitude of Leinster groups, but it is not a proof and is not specific to odd order. It is useful as a comparison for statement design only.

## Current exploratory arithmetic: a warning

Leinster/Arithmetic.lean currently proves

    (75803 / 46683) * (1026 / 833) = 2,

and proves that 7 divides both 46683 and 833. Thus this is only a numerical cancellation. The coprime-factor multiplicativity theorem does not justify multiplying corresponding group ratios for factors of these orders. No group construction follows from this identity.

## Formalisation priorities

1. Encode the 38,886,939-order example explicitly as a semidirect product and prove the action laws.
2. Formalise its normal subgroups and verify the exact sum D(G)=2|G| in Lean.
3. Make the definition of D unambiguous and prove elementary lower bounds from the trivial and whole subgroups.
4. Formalise the parity obstruction: for odd-order G, a Leinster equality forces an even number of normal subgroups.
5. Formalise the exact coprime/direct-product theorem with its precise hypotheses.
6. Formalise the normal-subgroup lattice of relevant metacyclic groups C_m semidirect C_n, with explicit action data and all divisibility conditions.
7. Only then formalise a cyclic-extension/recursion equation and search for an odd-order recursion preserving disjoint prime support.

## Research discipline

Finite searches and numerical ratio identities are discovery tools, not infinitude proofs. A proposed family is accepted only after its normal subgroups are classified and the exact sum is verified symbolically. All work in this project is confined to this repository.
