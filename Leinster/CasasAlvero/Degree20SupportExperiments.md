# Degree-20 support-stratum experiments

**Status:** exploratory exact computations; not yet a certified proof package.

The first unresolved support size after the published two-element-support reduction is three. In degree 20 the coefficient indices are (1,ldots,18), so there are
[
inom{18}{3}=816
]
candidate supports of size three.

For a support (S), the script [support_stratum.py](support_stratum.py) forms the reduced equations
[
Q_1=R_1/a_1^2,qquad Q_i=R_i/a_i (i\ge2, i\in S),
]
and adds (z\prod_{j\in S}a_j-1=0). The latter equation restricts to the algebraic torus where every supported coefficient is nonzero. If the resulting ideal is the unit ideal over \(\mathbb Q\), the stratum has no points over \(\overline{\mathbb Q}\), hence none over \(\mathbb C\).

## Initial tested supports

Exact SymPy computations over \(\mathbb Q\) returned the unit ideal for the following samples:

| Degree | Support | Outcome |
|---:|---|---|
| 20 | \(\{1,2,3\}\) | Empty torus stratum |
| 20 | \(\{1,5,10\}\) | Empty torus stratum |
| 20 | \(\{4,9,15\}\) | Empty torus stratum |

The computation for support \(\{8,12,18\}\) did not finish within the available execution window and is not counted as a result.

These samples are not representative evidence for all 816 supports. The exact Gröbner computations should be rerun from the committed script, with a recorded software version and preferably explicit ideal-membership certificates, before treating individual exclusions as part of a formal proof.

## Immediate objective

Run all 816 supports with a resource-bounded queue, record each status separately (unit ideal / non-unit / timeout), and prioritise supports whose reduced equations have unusually low degree or sparse structure. A timeout is not evidence that a support is possible. A non-unit ideal is not itself a counterexample: the torus and all original equations must be checked.

### Additional exact tests

A second batch of three degree-20 support strata also returned the unit ideal over \(\mathbb Q\):

| Support | Outcome |
|---|---|
| \(\{1,2,4\}\) | Empty torus stratum |
| \(\{1,3,5\}\) | Empty torus stratum |
| \(\{2,3,4\}\) | Empty torus stratum |

The total is now six individually tested supports. The support \(\{8,12,18\}\) computation timed out and remains unclassified. These are isolated cases only; no extrapolation to all 816 supports is justified.

## External degree-20 constraint

Vamshi Jandhyala's December 2026 preprint, [Root multiplicities of hypothetical Casas-Alvero counterexamples: degree twenty and the degrees \(8p^a\)](https://hexagonmath.org/2612.04894v1), proves that in degree 20 every root of a hypothetical counterexample has multiplicity at most 6. Jandhyala's bound alone implies at least four distinct roots, since three roots of multiplicity at most six account for at most 18 degrees. Independently, Laterveer and Ounaïes prove that every hypothetical Casas–Alvero counterexample has at least five distinct roots. The degree-20 argument in Jandhyala's preprint is computer-assisted and uses reductions at several primes; both are literature constraints, not results newly proved by this repository.

This multiplicity bound and the support-stratum elimination are different constraints. A future combined attack should encode both the derivative-witness assignment and the root-multiplicity partition, rather than treating the 816 support patterns as the only combinatorial state space.


## 2026-12-29 — support-three witness-root sweep

The six support examples and the timeout above refer specifically to the older **coefficient-resultant** script. They do not classify all coefficient-resultant ideals over \(\mathbb Q\). A separate route now covers every support-size-three *Casas–Alvero witness system*:

- SupportThreeWitnessSweep.md derives the witness equations from Marashdeh's triangular recurrence and explains the valuation argument needed to pass from a characteristic-zero hypothetical solution to a finite-field solution.
- support_three_witness_sweep.py checks all 816 supports and all six assignments of three distinct nonzero witnesses to the active Hasse orders.
- support_three_witness_prime_table.csv records the first prime found for each support. The distribution is 665 supports at 5, 118 at 2, 2 at 3, 25 at 11, and 6 at 13.
- Both SymPy 1.14.0 Gröbner methods (f5b and buchberger) returned unit ideals for all 4,896 systems per method and the same prime table.

This is not the same computation as testing the 816 coefficient-resultant ideals. The characteristic-zero implication uses the recycled-root input (zero plus the three active-order witnesses) and a p-adic normalization; see the new note for the full argument. The current package still lacks explicit Bézout certificates and a Lean proof object, so record this as a reproducible partial-result candidate rather than a formally certified theorem or a solution of degree 20.
