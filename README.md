# Odd-order Leinster groups — Lean formalisation

This repository is a Lean 4 / mathlib project for investigating whether there are infinitely many pairwise non-isomorphic nonabelian finite groups of odd order whose normal-subgroup orders sum to twice the group order.

For a finite group \(G\), define
\[
D(G)=\sum_{N\triangleleft G}|N|.
\]
The Leinster condition is \(D(G)=2|G|\).

## Research discipline

- Formalise definitions and exact counting lemmas before attempting infinitude.
- Keep computational searches separate from proofs; finite searches do not prove infinitude.
- State every coprimality, action, and normal-subgroup-classification hypothesis.
- Do not treat a numerical pattern as a theorem.
- All repository changes are confined to this repository.

## Initial formalisation targets

1. Define the sum over all normal subgroups of a finite group.
2. Prove the trivial/whole-subgroup contribution and basic abelian examples.
3. Formalise direct-product multiplicativity under coprime orders.
4. Formalise normal-subgroup classifications for candidate odd-order semidirect products.
5. Prove or refute a repeatable construction, including its exact parameter equation.

The initial Lean module contains the definitions only. Further results will be added after compilation and proof checking.
