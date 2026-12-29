# Order-three centralizer condition: formalization status

This directory is a separate Lean development and does not modify the
existing Leinster formalization.

## Mathematical target

For a finite group G, study

(∗)  m₂(C_G(x)) ≤ 2 for every x : G with orderOf x = 3.

The Lean layer currently uses the equivalent rank-three obstruction as its
primitive target: no elementary abelian subgroup of order eight is
centralized by an element of order three.

## Formalized in Lean

- IsElementaryAbelianTwoRankThree E: E has order eight and every element
  has square one.
- CentralizesSubgroup E x.
- CentralizerCondition: no order-three element centralizes such an E.
- The equivalence between two quantifier orderings of that predicate.
- The local centralizer version of the same predicate.

These are definitions and elementary logical equivalences. They do not
yet constitute a formal proof of the numerical 2-rank equivalence, the
odd-quotient theorem, the odd-core theorem, or the classification.

## Corrected mathematical core

See CorrectedCore.md for:
- the rank-three obstruction interpretation;
- subgroup and odd-order quotient inheritance;
- the corrected odd-core reduction, proved without a Frattini argument;
- the correct quasisimple-component language.

See CLASSIFICATION_AUDIT.md for the specific gaps in the proposed
classification draft.

## Next Lean obligations

1. Prove that a finite group has 2-rank at most two iff it has no subgroup
   isomorphic to C₂³.
2. Formalize subgroup inheritance and odd-order quotient inheritance.
3. Formalize the corrected odd-core reduction.
4. Develop quasisimple components and central products before attempting
   component-counting theorems.
5. Formalize each simple-group family only after its centralizer classes
   and 2-rank computations have been independently checked.
6. Treat outer automorphism extensions with all possible intersection
   ranks E ∩ L, not only rank two.

## Proof integrity

No theorem is admitted on the basis of a paper proof alone. A result is
called formalized only after it compiles in the pinned Lean/Mathlib
environment. No sorry, new axiom, or opaque placeholder is to be used.

The full classification draft has not been imported as a certified theorem.
The current source manuscript and its audit must remain visibly marked as
research material until all proof obligations are discharged.
