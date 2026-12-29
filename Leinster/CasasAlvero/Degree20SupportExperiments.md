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

Vamshi Jandhyala's December 2026 preprint, [Root multiplicities of hypothetical Casas-Alvero counterexamples: degree twenty and the degrees \(8p^a\)](https://hexagonmath.org/2612.04894v1), proves that in degree 20 every root of a hypothetical counterexample has multiplicity at most 6. Thus any degree-20 counterexample would have at least four distinct roots, since three roots of multiplicity at most six account for at most 18 degrees. The degree-20 argument in that preprint is computer-assisted and uses reductions at several primes; it is a literature constraint, not a result of this repository.

This multiplicity bound and the support-stratum elimination are different constraints. A future combined attack should encode both the derivative-witness assignment and the root-multiplicity partition, rather than treating the 816 support patterns as the only combinatorial state space.


## Subsequent complete support-size-three elimination

The earlier Gröbner examples above were exploratory samples. A later, more
systematic witness-variable elimination now covers every support of size three,
not merely those six samples:

- The one-nonzero-witness scenario is excluded by the published descent-set
  obstruction.
- The two-nonzero-witness scenario is excluded in degree 20 by the exact
  rational-polynomial gcd scan in [ATTACK-001.md](ATTACK-001.md).
- The three-nonzero-witness scenario is excluded for all 816 supports by the
  finite-field quotient-algebra certificates in
  [Degree20ThreeWitnessScan.md](Degree20ThreeWitnessScan.md).

For the third item, 812 supports are certified at (p=1009), and the remaining
four at (p=1013). The script
[scripts/scan_degree20_three_witness.py](scripts/scan_degree20_three_witness.py)
reconstructs the certificate table.

Thus the complete degree-20 support-size-three stratum is eliminated. The
remaining degree-20 problem starts at support size four. Neither the old
sample Gröbner calculations nor the new support-size-three elimination should
be represented as a proof of the full degree-20 case.


## Subsequent complete support-size-three elimination

The earlier Gröbner examples above were exploratory samples. A later, more
systematic witness-variable elimination now covers every support of size three,
not merely those six samples:

- The one-nonzero-witness scenario is excluded by the published descent-set
  obstruction.
- The two-nonzero-witness scenario is excluded in degree 20 by the exact
  rational-polynomial gcd scan in [ATTACK-001.md](ATTACK-001.md).
- The three-nonzero-witness scenario is excluded for all 816 supports by the
  finite-field quotient-algebra certificates in
  [Degree20ThreeWitnessScan.md](Degree20ThreeWitnessScan.md).

For the third item, 812 supports are certified at (p=1009), and the remaining
four at (p=1013). The script
[scripts/scan_degree20_three_witness.py](scripts/scan_degree20_three_witness.py)
reconstructs the certificate table.

Thus the complete degree-20 support-size-three stratum is eliminated. The
remaining degree-20 problem starts at support size four. Neither the old
sample Gröbner calculations nor the new support-size-three elimination should
be represented as a proof of the full degree-20 case.
