# Casas–Alvero research track

The unrestricted characteristic-zero Casas–Alvero conjecture remains open. This directory records reductions and experiments; no file here should be read as claiming a general proof.

## Current formal interface

- [Basic.lean](../../Leinster/CasasAlvero/Basic.lean) defines the characteristic-zero root-witness property and the conjecture statement.
- [P5Quartic.lean](../../Leinster/CasasAlvero/P5Quartic.lean) formalises the degree-20 p=5 quartic classification over `ZMod 5`, using exact resultants to encode common factors over the algebraic closure.
- [ModularSupport.lean](../../Leinster/CasasAlvero/ModularSupport.lean) formalises Lucas-based coefficient vanishing and the characteristic-19 centred shape `X^20 + a₁X`; under the normalized existence of a nonzero root it proves `a₁ ≠ 0`. The number-field/valuation bridge now has an independent root-moment, Newton-identity and Vandermonde proof in [degree20_p19_simple_root.md](degree20_p19_simple_root.md), without importing Jandhyala's Lemma 2.1. That algebraic-specialisation and valuation argument is not yet formalized in Lean.

## Degree-20 p=5 branch

- [degree20_p19_simple_root.md](degree20_p19_simple_root.md) derives the stronger p=19 residue-collapse statement: the centroid is simple and every other root reduces to the same nonzero residue after minimum-valuation normalization. The proof uses the Hasse root-difference formula, Newton descent of weighted moments and a Vandermonde determinant; it does not use Jandhyala's Lemma 2.1.
- [degree20_p5_low_multiplicity.md](degree20_p5_low_multiplicity.md) records the exact quartic resultant calculation and its three survivors.
- [degree20_p5_low_multiplicity.py](degree20_p5_low_multiplicity.py) reproduces the finite-field calculation.
- [degree20_p5_multiplicity_profiles.md](degree20_p5_multiplicity_profiles.md) derives the centroid-root residue-cluster multiplicity constraints and records the 3,724 unordered marked profile types remaining.
- [degree20_p5_multiplicity_profiles.py](degree20_p5_multiplicity_profiles.py) enumerates and checks those profiles using only the Python standard library.
- [degree20_combined_constraints.md](degree20_combined_constraints.md) records the combined support, distinct-root, and multiplicity constraints.

## Other approaches

- [SupportReduction.md](SupportReduction.md) records the support and recycled-root reduction from Marashdeh's 2026 preprint.
- [tensor_observability_audit.md](tensor_observability_audit.md) records the tensor-state recurrence and the remaining dimension-compression problem.
- [support_stratum.py](support_stratum.py) tests individual saturated resultant support strata over the rationals.

## Reproducible checks

From the repository root:

~~~sh
lake build Leinster.CasasAlvero
python -m py_compile research/casas-alvero/degree20_p5_multiplicity_profiles.py
python research/casas-alvero/degree20_p5_multiplicity_profiles.py
python -m unittest -v research/casas-alvero/test_degree20_p19_moment_descent.py
python research/casas-alvero/degree20_p19_moment_descent.py
~~~

The p=5 profile enumerator checks necessary residue-class constraints only. It does not establish that any profile lifts to characteristic zero, and it does not eliminate all profiles. The independent p=19 root-moment argument now proves centroid simplicity and the full residue collapse, and its order-18 Hasse equation shows that every algebraic realization must be ramified above 19 (ramification index at least 2). The new cluster-polynomial identity gives a witness dichotomy: each controlled Hasse order is either witnessed at the centroid (forcing the corresponding centered coefficient to vanish) or at a non-centroid root (forcing the corresponding Hasse derivative of the degree-19 cluster polynomial to have a root after reduction). In the all-simple-root case, if every witness were non-centroid, the cluster polynomial would be a p-th power, contradicting its two distinct residue roots; hence at least one high derivative must be witnessed at the centroid. This is still a reduction, not an exclusion. The remaining local analysis must control the ramified higher-order lift; the high-multiplicity p=17/p=19 tables from Jandhyala's proof do not apply unchanged.

## External inputs and status

- Jandhyala's December 2026 preprint claims the degree-20 root-multiplicity bound of six by a computer-assisted finite case analysis at p=2,5,17,19. This M ≤ 6 input remains external and unaudited in this repository. The p=19 centroid-simple-root and residue-collapse deduction no longer relies on that preprint's Lemma 2.1; see the independent root-moment and second-order ramification proof above.
- Marashdeh's August 2026 preprint proves structural constraints including at least five distinct roots and at least three recycled roots.
- These are cited inputs, not results newly proved by this repository. In particular, the Jandhyala multiplicity theorem is not yet formalised here.
