# Casas–Alvero research track

The unrestricted characteristic-zero Casas–Alvero conjecture remains open. This directory records reductions and experiments; no file here should be read as claiming a general proof.

## Current formal interface

- [Basic.lean](../../Leinster/CasasAlvero/Basic.lean) defines the characteristic-zero root-witness property and the conjecture statement.
- [P5Quartic.lean](../../Leinster/CasasAlvero/P5Quartic.lean) formalises the degree-20 p=5 quartic classification over `ZMod 5`, using exact resultants to encode common factors over the algebraic closure.\n- [ModularSupport.lean](../../Leinster/CasasAlvero/ModularSupport.lean) formalises Lucas-based coefficient vanishing and the degree-20 characteristic-19 centred shape; it also proves that the centred order-19 witness is simple when the reduction has a nonzero root.

## Degree-20 p=5 branch

- [degree20_p5_low_multiplicity.md](degree20_p5_low_multiplicity.md) records the exact quartic resultant calculation and its three survivors.
- [degree20_p5_low_multiplicity.py](degree20_p5_low_multiplicity.py) reproduces the finite-field calculation.
- [degree20_p5_multiplicity_profiles.md](degree20_p5_multiplicity_profiles.md) derives the residue-cluster multiplicity constraints and records the 3,724 unordered marked profile types remaining after coupling the p=19 simple-centre result to the p=5 cluster masses.
- [degree20_p5_multiplicity_profiles.py](degree20_p5_multiplicity_profiles.py) enumerates and checks those profiles using only the Python standard library.
- [degree20_combined_constraints.md](degree20_combined_constraints.md) records the combined support, distinct-root, and multiplicity constraints.

## Other approaches

- [SupportReduction.md](SupportReduction.md) records the support and recycled-root reduction from Marashdeh's 2026 preprint.
- [tensor_observability_audit.md](tensor_observability_audit.md) records the tensor-state recurrence and the remaining dimension-compression problem.
- [support_stratum.py](support_stratum.py) tests individual saturated resultant support strata over the rationals.

## Reproducible checks

From the repository root:

~~~sh
lake env lean Leinster/CasasAlvero/Basic.lean
lake env lean Leinster/CasasAlvero/P5Quartic.lean\nlake build Leinster.CasasAlvero.ModularSupport
python -m py_compile research/casas-alvero/degree20_p5_multiplicity_profiles.py
python research/casas-alvero/degree20_p5_multiplicity_profiles.py
~~~

The p=5 profile enumerator checks necessary residue-class constraints only. It does not establish that any profile lifts to characteristic zero, and it does not eliminate all profiles. The outstanding mathematical task is to couple the residue-class and witness constraints to the p=17 and p=19 local equations, or obtain a different rigorous exclusion.

## External inputs and status

- Jandhyala's December 2026 preprint proves the degree-20 root-multiplicity bound of six by a computer-assisted finite case analysis at p=2,5,17,19.
- Marashdeh's August 2026 preprint proves structural constraints including at least five distinct roots and at least three recycled roots.
- These are cited inputs, not results newly proved by this repository. In particular, the Jandhyala multiplicity theorem is not yet formalised here.
