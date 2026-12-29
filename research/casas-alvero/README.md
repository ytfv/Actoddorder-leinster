# Casas–Alvero research track

The unrestricted characteristic-zero Casas–Alvero conjecture remains open. This track develops a formal Lean interface, finite-characteristic reductions, and separate witness-pattern obstructions. No current file proves the full conjecture.

## Lean library

The aggregate module is Leinster.CasasAlvero:
- Basic.lean defines the root-witness property and conjecture statement.
- P5Quartic.lean treats the degree-20 p=5 quartic reduction by exact polynomial resultants.
- ModularSupport.lean proves Lucas-based coefficient-vanishing results and the centred degree-20 characteristic-19 shape.
- Degree20P3CentroidSieve.lean checks exact characteristic-three residue-block patterns for the seven degree-20 multiplicity profiles surviving the p=17 sieve; its conclusions are conditional on that external p=17 survivor list.
- ThreeBlockAuxiliary.lean proves real-analytic helper inequalities for one restricted three-consecutive-witness-block argument. It does not formalise the full polynomial argument or arbitrary witness assignments.

## Degree 20: current reductions

- degree20_p19_simple_root.md records why the order-19 centroid is simple, conditional on Jandhyala's p-adic integral normalisation.
- degree20_p5_multiplicity_profiles.md describes the three p=5 residue quartics and the resulting finite profile filter.
- degree20_p5_multiplicity_profiles.py enumerates the compatible p=5 multiplicity profiles using only the Python standard library.
- degree20_p5_low_multiplicity.md records the finite-field quartic calculation.
- degree20_support3_projective_sieve.md documents the finite-field exclusion of every one of the 816 degree-20 support-three strata.
- degree20_support3_projective_sieve.py reproduces all 816 homogeneous Gröbner computations and writes the certificate CSV.
- Degree20CombinedConstraints.md now derives that, in a support-three stratum, the three supported derivative orders must be witnessed by three distinct non-centroid roots, using the four-recycled-root bound.

The p=5 enumerator leaves 3,724 necessary residue-cluster profiles after imposing the simple-centroid condition, the per-root multiplicity cap six, and at least five distinct roots. Separately, the support-three projective sieve now finds finite-field Gröbner certificates for all 816 three-element coefficient supports. This excludes that support stratum, conditional on the published support and four-recycled-root reductions. Supports of size at least four remain.

## Provenance of external inputs

- Jandhyala's December 2026 preprint gives the degree-20 per-root multiplicity bound six by a computer-assisted analysis and supplies the p-adic integral normalisation used in the centroid argument.
- Laterveer and Ounaïes prove that any hypothetical Casas–Alvero counterexample has at least five distinct roots.
- Marashdeh's 2026 preprint gives a general lower bound of three recycled roots. Massri's degree-20 result excludes the case of exactly three, so any degree-20 counterexample would require at least four recycled roots.

These are external results, not theorems proved by this repository. In particular, the Jandhyala multiplicity cap and valuation normalisation have not yet been formalised here.

## Immediate proof gap

The p=5 profile sieve does not couple the 3,724 partitions to the full labelled witness assignment. The support-three exclusion is separate and computer-assisted: it has not yet been converted into a Lean-checked Gröbner certificate. The main remaining degree-20 task is to treat supports of size at least four. Jandhyala's detailed degree-20 witness tables in Sections 5–9 concern a selected root of multiplicity at least seven, so those tables cannot simply be applied to the centroid branch, whose selected root has multiplicity one. A new simple-centroid witness analysis, or a different global obstruction, is still required.

## Reproducible checks

From the repository root:

~~~sh
lake build Leinster.CasasAlvero
python -m py_compile research/casas-alvero/degree20_p5_multiplicity_profiles.py
python research/casas-alvero/degree20_p5_multiplicity_profiles.py
~~~

A green isolated Leinster.CasasAlvero build is not the same as a green full-repository build, and neither is a proof of the conjecture.
