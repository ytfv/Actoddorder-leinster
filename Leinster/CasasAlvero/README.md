# Casas–Alvero investigation

This directory is an isolated research workspace for the Casas–Alvero conjecture. It does not alter or reinterpret the existing odd-order Leinster-group development in the parent directory.

## Conjecture

Let \(P\in\mathbb C[x]\) be a nonconstant polynomial of degree \(n\). Suppose that for every \(i=1,\ldots,n-1\), the polynomials \(P\) and \(P^{(i)}\) have a common root (the common root may depend on \(i\)). The Casas–Alvero conjecture says that
\[
P(x)=c(x-a)^n
\]
for some \(a,c\in\mathbb C\), with \(c\ne0\).

The unrestricted characteristic-zero conjecture is open. This workspace records verifiable reductions and proof attempts; no claim of a proof is made.

## Normalisation

Work over an algebraically closed field of characteristic zero.

1. Divide by the leading coefficient, so that \(P\) is monic.
2. The condition for \(i=n-1\) says that \(P\) and its \((n-1)\)-st derivative share a root. Since the latter is a nonconstant linear polynomial, translate that common root to \(0\).
3. In this coordinate, \(P(0)=0\) and the coefficient of \(x^{n-1}\) is zero. Thus
   \[
   P(x)=x^n+a_{n-2}x^{n-2}+\cdots+a_2x^2+a_1x.
   \]
4. The desired conclusion is now exactly \(a_1=\cdots=a_{n-2}=0\).

Use Hasse derivatives
\[
D^{[i]}P(x)=\sum_{j=i}^n {j\choose i}a_jx^{j-i},
\]
where \(a_n=1\), \(a_{n-1}=a_0=0\). In characteristic zero, \(P^{(i)}=i!D^{[i]}P\), so the common-root condition is unchanged.

## Resultant formulation

For \(1\le i\le n-2\), define
\[
R_i(a_1,\ldots,a_{n-2})
=\operatorname{Res}_x(P,D^{[i]}P).
\]
Because \(P\) is monic, \(R_i=0\) if and only if \(P\) and \(D^{[i]}P\) have a common root over the algebraic closure. The \(i=n-1\) condition has already been built into the normalisation.

Consequently, the conjecture in degree \(n\) is equivalent to the assertion that the common zero locus of \(R_1,\ldots,R_{n-2}\) in affine \((n-2)\)-space is just the origin. Equivalently, by the Nullstellensatz,
\[
\sqrt{(R_1,\ldots,R_{n-2})}
=(a_1,\ldots,a_{n-2}).
\]
This is a precise algebraic target, not yet a proof. In particular, merely showing that the ideal has height \(n-2\) would suffice: the resultant equations are weighted-homogeneous under the natural scaling, so a nonzero common zero would generate a positive-dimensional scaling orbit. This height claim must itself be established, not assumed.

## Initial research programme

- Verify the normalisation and resultant equivalence symbolically in small degrees.
- Compute and factor the first resultant systems for small \(n\), retaining exact arithmetic.
- Identify structural relations among the \(R_i\), rather than treating them as unrelated equations.
- Compare any proposed height/regular-sequence argument with the known partial resultant-ideal methods; explicitly test every claimed independence or non-containment.
- Keep characteristic-zero arguments separate from reductions modulo primes. A modular obstruction is not automatically a characteristic-zero proof.
- Record every lemma with hypotheses, proof, and a list of dependencies. Failed approaches and counterexamples to intermediate claims belong here too.

## Literature checkpoints

These are starting points for verification, not endorsements of any claimed solution:

- Graf von Bothmer, Labs, Schicho, and van de Woestijne (2007), *The Casas-Alvero conjecture*, Journal of Algebra. Establishes important families, including prime-power degrees and twice prime-power degrees.
- Schaub and Spivakovsky, *A note on the Casas-Alvero Conjecture*, arXiv:2312.08742. Studies a resultant-ideal/height approach.
- Ghosh, *A conditional proof of the Casas-Alvero conjecture*, arXiv:2501.09272 (revised 2026). The result is conditional; it is not an unconditional resolution.
- Marashdeh, *A descent-set obstruction for the Casas-Alvero conjecture*, arXiv:2608.14726 (2026). Develops constraints using centred forms, supports, and descent-set determinants.
- *Root multiplicities of hypothetical Casas-Alvero counterexamples: degree twenty and the degrees 8p^a*, arXiv:2612.04894 (2026). Records recent multiplicity restrictions.

## Research log

Add dated entries below. Distinguish proved statements, computational evidence, conjectural heuristics, and open gaps.

### 2026-12-29 — Workspace created

- Added this isolated directory under `Leinster/`.
- No existing Leinster-group source files were changed.
- Initial algebraic target: prove the resultant ideal above has radical equal to the homogeneous maximal ideal, or find a stronger structural reduction.

## First exact computations

The script `resultant_experiments.py` computes the Hasse-derivative resultants and a rational Groebner basis using exact arithmetic (SymPy over \(\mathbb Q\)). It is intended for reproducibility and exploration, not as a general-degree proof.

### Degree 3 — proved directly

Here \(P=x^3+a_1x\), and
\[
R_1=\operatorname{Res}(P,D^{[1]}P)=4a_1^3.
\]
Thus the only common zero is \(a_1=0\), proving the conjecture in degree 3.

### Degree 4 — proved directly

Here \(P=x^4+a_2x^2+a_1x\), and exact calculation gives
\[
R_1=-a_1^2(27a_1^2+4a_2^3),\qquad
R_2=a_2(216a_1^2+25a_2^3).
\]
If \(a_1=0\), then \(R_2=25a_2^4\), so \(a_2=0\). If \(a_1\ne0\), the equation \(R_1=0\) forces \(27a_1^2+4a_2^3=0\). Also \(a_2\ne0\), since otherwise \(R_2=216a_1^2\ne0\); hence \(R_2=0\) forces \(216a_1^2+25a_2^3=0\). The two linear equations in \(A=a_1^2\) and \(B=a_2^3\) have determinant
\[
\begin{vmatrix}27&4\\216&25\end{vmatrix}=675-864=-189\ne0,
\]
so \(A=B=0\), contradicting \(a_1\ne0\). Therefore the only common zero is the origin. This proves degree 4.

### Degree 5 — exact computational certificate of zero-dimensionality

For \(P=x^5+a_3x^3+a_2x^2+a_1x\), the three resultants factor as
\[
\begin{aligned}
R_1={}&a_1^2(256a_1^3-128a_1^2a_3^2+144a_1a_2^2a_3+16a_1a_3^4\\
&\qquad-27a_2^4-4a_2^2a_3^3),\\
R_2={}&a_2(10000a_1^3-4200a_1^2a_3^2+4320a_1a_2^2a_3+441a_1a_3^4\\
&\qquad-729a_2^4-98a_2^2a_3^3),\\
R_3={}&a_3(10000a_1^2-1800a_1a_3^2+1000a_2^2a_3+81a_3^4).
\end{aligned}
\]
A rational Groebner-basis computation in graded reverse lexicographic order returns a zero-dimensional ideal; its leading-monomial ideal contains
\[
a_1^{10},\qquad a_2^7,\qquad a_3^5.
\]
These pure powers certify zero-dimensionality. Each resultant is weighted-homogeneous for weights \(\mathrm{wt}(a_j)=5-j\). Hence any nonzero common zero would yield a nonconstant one-parameter scaling orbit of common zeros, contradicting zero-dimensionality. Therefore the common zero set is just the origin. This establishes degree 5 provided the exact Groebner computation is reproduced; the script records the computation and prints the full list of leading monomials. Unlike the degree-3 and degree-4 arguments, this is currently recorded as computer-assisted evidence pending an independently checkable certificate (for example, the explicit Groebner basis or a compact Buchberger certificate).

### 2026-12-29 — First computation log

- Exact resultants computed for degrees 3 through 6. Degree 6 produces substantially larger expressions; no conclusion is claimed from its factorisation alone.
- Exact Groebner calculation completed for degree 5: 26 basis elements; leading monomials include \(a_1^{10},a_2^7,a_3^5\).
- Degree 6 Groebner computation was interrupted before completion; no degree-6 result is claimed.
- The degree-4 hand proof and degree-5 computational result are new entries in this workspace, not a resolution of the general conjecture.


### Degree-20 combined constraints

The note [Degree20CombinedConstraints.md](Degree20CombinedConstraints.md) combines the support-size reduction, the lower bound of five distinct roots, the three-recycled-root obstruction, and the December 2026 root-multiplicity bound of six. It records a concrete route for coupling the root-witness assignments with the exact support-stratum equations. This is a reduction programme, not a proof of degree 20.


### 2026-12-29 — Degree-20 characteristic-five branches and three-block formalisation

- Classified the degree-four Hasse-CA reductions at (p=5) when a selected root has multiplicity at most five. The exact candidates are (T(T-1)^2(T-2)), (T(T-1)(T-3)^2), and (T^2(T-1)(T+1)); for multiplicity at least six the reduction is forced to the third candidate. This is a necessary modular reduction, not an exclusion of degree-20 counterexamples. The SymPy verification is now run in the Lean build workflow.
- Added `research/casas-alvero/attack-05-three-block-exclusion.md` to record the precise scope of the characteristic-zero three-consecutive-block theorem and the gap between its written proof and the auxiliary Lean lemmas.
- Imported `Leinster.CasasAlvero.ThreeBlockAuxiliary` into `Leinster.lean`, so the library build checks the analytic lemmas rather than silently leaving the file uncompiled.
- Current limitation: the full Casas–Alvero conjecture and the remaining degree-20 witness patterns are still open.


### 2026-12-29 — simple centroid and marked p=5 residue clusters

- The p=19 normalisation gives a simple-root proposition: the degree-20 centroid is a root by the order-19 condition, and its reduction is the unique simple root of \(\bar f=X^{19}(X-1)\). See [degree20_p19_simple_root.md](../../research/casas-alvero/degree20_p19_simple_root.md).
- Selecting this simple centroid for the p=5 transfer fixes the residue-zero class to contain a part \(1\). Across the three classified quartics \(U_1,U_2,U_3\), the standard-library enumerator leaves 1,225, 1,225 and 1,274 residue-cluster profile types, respectively (3,724 total). See [degree20_p5_multiplicity_profiles.md](../../research/casas-alvero/degree20_p5_multiplicity_profiles.md).
- Added an exact Lean finite-field classification in Leinster/CasasAlvero/P5Quartic.lean, asserting the three Hasse-resultant-zero quartics over ZMod 5. The aggregate module Leinster.CasasAlvero imports the basic interface, this p=5 classification, and the three-block auxiliary lemmas; Leinster.lean imports the aggregate module so the library build checks all three.
- CI now runs both the exact SymPy p=5 resultant verifier and the pure-Python residue-profile enumerator before the Lean build.
- These are necessary reductions only. The full order-by-order characteristic-zero witness equations are still unaccounted for, and no degree-20 or general proof is claimed.


## Focused support-size-three attack

[ATTACK-001.md](ATTACK-001.md) treats the case of exactly two distinct
nonzero derivative witnesses. It derives the triangular Hasse-derivative
recurrence and reduces each support/assignment to two univariate equations.
An exact SymPy scan for every support triple and all three assignments in
degrees 5 through 24 tested 26,565 cases and found no positive-degree rational
gcd. A second recurrence-based scanner
[scripts/scan_three_support_two_witness_modular.py](scripts/scan_three_support_two_witness_modular.py)
uses modular certificates: per-degree local runs through degree 70 cover
2,593,503 cases with no uncertified case. The Gauss-lemma criterion and the
pending full CI rerun are recorded in ATTACK-001.md.

The equal-witness assignment (1, lambda, lambda) also has an all-degree sign
reduction: its second witness equation is binomial with positive leading
coefficient and negative constant term, forcing lambda^a to be a positive
rational. The remaining first-witness equation has not yet been eliminated;
the abstract sign calculation is formalised in TwoWitness.lean.

For degree 20, the three-distinct-nonzero-witness case is now also excluded
for every one of the 816 support triples. The proof of the finite-field
certificate criterion and the complete prime count are in
[Degree20ThreeWitnessScan.md](Degree20ThreeWitnessScan.md); the scanner is
[scripts/scan_degree20_three_witness.py](scripts/scan_degree20_three_witness.py).
It certifies 812 supports at prime 1009 and four at prime 1013.

Combining the support-size-three computations with the published one-witness
and support-size-one/two reductions eliminates every degree-20 support triple.
A further exact scan, documented in
[Degree20FourSupportTwoWitness.md](Degree20FourSupportTwoWitness.md), eliminates
all 21,420 support-size-four assignments with exactly two distinct nonzero
witness roots. Thus a degree-20 counterexample with support size four would
need at least three distinct nonzero witnesses among its four supported
derivative conditions. Support size four with three or four witnesses, and
support sizes five through eighteen, remain open.

All exact witness-pattern scans are wired into
[casas-alvero-exact-scans.yml](../../.github/workflows/casas-alvero-exact-scans.yml).


## Three-block witness reduction

The restricted three-consecutive-witness-block argument and its exact limitations are recorded in [attack-05-three-block-exclusion.md](../../research/casas-alvero/attack-05-three-block-exclusion.md). The auxiliary inequalities are compiled by the isolated target `lake build CasasAlvero`; this does not formalise the repeated-integration argument or prove the general conjecture.
