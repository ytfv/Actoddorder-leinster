# Casas–Alvero research track

The unrestricted characteristic-zero Casas–Alvero conjecture remains open. This directory records formal Lean infrastructure and exact computational reductions. It does not claim a general solution.

## Formal Lean library

The aggregate import is Leinster.CasasAlvero:
- Basic.lean defines the common-root property and conjecture statement.
- P5Quartic.lean formalises the degree-20 p=5 quartic-resultant classification.
- ThreeBlockAuxiliary.lean contains auxiliary inequalities for a restricted witness-block argument.
- ModularSupport.lean formalises Lucas coefficient vanishing and the centred degree-20 characteristic-19 polynomial shape.

The p-adic normalisation used to apply the characteristic-19 lemma to characteristic-zero counterexamples remains an external input from Jandhyala's Lemma 2.1.

## Degree-20 reductions

- degree20_p19_simple_root.md proves that the order-19 centroid is simple, conditional on the p-adic normalisation.
- degree20_p5_multiplicity_profiles.py enumerates the 3,724 necessary p=5 residue-cluster profiles.
- degree20_support3_projective_sieve.py computes exact finite-field Gröbner certificates for all 816 support triples.
- degree20_support3_projective_sieve.md explains the recurrence, projective criterion, all-prime counts, and exact mathematical scope.
- attack-06-witness-recurrence.md gives the arbitrary-witness triangular recurrence.
- Degree20CombinedConstraints.md consolidates the published constraints and the support-three exclusion.

## Support-three result

The support-three computation excludes all 816 three-element supports using primes 2, 3, 5, 11, and 13. The results are reproduced by SymPy 1.14.0 and the CI workflow uploads the generated CSV table. This is computer-assisted evidence, not yet a Lean-checked Buchberger certificate.

For each fixed support, the support-three projective exclusion does not use a recycled-root theorem: the selected witnesses form a nonzero vector because each supported coefficient satisfies `D^[i]f(0)=a_i≠0`. The broader claim that support size three is the first possible stratum still uses the established coefficient-support lower bound. Supports of size at least four remain.

## Reproducible checks

From the repository root:

~~~sh
lake build Leinster.CasasAlvero
lake env lean research/casas-alvero/Degree20P3CentroidSieve.lean
python -m pip install sympy==1.14.0
python research/casas-alvero/degree20_support3_projective_sieve.py
python research/casas-alvero/degree20_p5_multiplicity_profiles.py
~~~

The separate full-repository Lean build has unrelated pre-existing Leinster failures. A green isolated Casas–Alvero target and the support-three computational exclusion do not constitute a proof of degree 20 or the unrestricted conjecture.

## External inputs

- M. F. Marashdeh, *A descent-set obstruction for the Casas–Alvero conjecture*, arXiv:2608.14726.
- C. Massri, *The Casas-Alvero conjecture for three recycled roots in degree 20*, arXiv:1806.09561.
- V. Jandhyala, *Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees \(8p^a\)*, Hexagon preprint 2612.04894v1.
- D. Laterveer and A. Ounaïes, *Constraints on hypothetical counterexamples to the Casas–Alvero conjecture*, for the five-distinct-root lower bound.
