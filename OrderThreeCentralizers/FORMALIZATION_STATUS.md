# Order-three centralizer condition: formalization status

This directory is a separate Lean development and does not modify the
existing Leinster formalization.

## Mathematical target

For a finite group G, study

`(∗)  m₂(C_G(x)) ≤ 2` for every `x : G` with `orderOf x = 3`.

The initial Lean layer uses the rank-three obstruction as its primitive
target: no elementary abelian subgroup of order eight in G is centralized
by an element of order three.

## What is currently formalized

- `IsElementaryAbelianTwoRankThree E`: E has order eight and every element
  has square one.
- `CentralizesSubgroup E x`: every element of E commutes with x.
- `CentralizerCondition`: no order-three element centralizes such an E.
- The equivalence between two quantifier orderings of that predicate.
- The local centralizer version of the same predicate.

These are definitions and elementary logical equivalences. They do **not**
yet constitute a formal proof of the full classification.

## Required next formalization steps

1. Prove in Lean that a finite group has 2-rank at most two exactly when it
   has no elementary abelian subgroup of order eight. This connects the
   rank-free obstruction to the manuscript's numerical `m₂` notation.
2. Formalize subgroup inheritance and odd-order quotient inheritance.
3. Formalize the reduction involving the largest normal odd-order subgroup.
   The previous Frattini-style argument is not to be reused.
4. Formalize the simple-group classification family by family, with explicit
   centralizer calculations and verified parameter conditions.
5. Replace any direct-product assumption about the generalized Fitting
   subgroup by the correct quasisimple-component / central-product treatment.
6. Formalize almost-simple extensions and the general finite-group theorem.

## Proof integrity

No theorem in this development is admitted on the basis of a paper proof
alone. A result is called formalized only after it compiles in the pinned
Lean/Mathlib environment. No `sorry`, new axiom, or opaque placeholder is
to be used to make a target appear complete.

The complete source manuscript has not yet been imported verbatim: the
available conversation context contains its theorem summaries and selected
arguments, not the full source text. The source document should be added
alongside this status file when available, so that the formal statements
can be checked against the exact manuscript.
