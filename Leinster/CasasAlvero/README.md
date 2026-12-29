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
- V. Jandhyala, *Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees 8p^a*, Hexagon preprint 2612.04894v1 (20 December 2026), especially Lemmas 2.1–2.2. This is a computer-assisted preprint, not an arXiv paper or a Lean formalisation.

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

The note [Degree20CombinedConstraints.md](Degree20CombinedConstraints.md) combines the support-size reduction, the lower bound of five distinct roots, the degree-20 lower bound of four recycled roots, the p=19 centroid-simple-root reduction, the p=5 quartic classification, and the December 2026 multiplicity preprint. It records a route for coupling root-witness assignments with exact support-stratum equations. This is a reduction programme, not a proof of degree 20.

## Degree 20: current focused attack

The support-reduction equivalence is formalised in [SupportReduction.lean](SupportReduction.lean). The p=19 argument in [Degree20CentroidSimpleRoot.md](Degree20CentroidSimpleRoot.md) proves that the centroid is a simple root; the valuation-and-integrality lemma is proved in that note from the weak Nullstellensatz and the coefficient recurrence, so this reduction is self-contained. In centroid-centred normal form this gives \(a_1\ne0\).

### Support three

The support-three triangular elimination covers all 760 supports allowed by the older degree-20 multiplicity bound \(M\le10\). The corrected script [support_three_modular_certificate.py](support_three_modular_certificate.py) checks exact integer resultants, both Sylvester input degrees, degree preservation modulo 65521, and modular gcd 1. An independent same-CAS SymPy rerun reproduced all 760 cases; an independent second-CAS audit remains outstanding. See [Degree20SupportThree.md](Degree20SupportThree.md).

### Support four

The centroid-simple-root result reduces the support-four family to
\[
S=\{1,s,t,u\},\qquad 2\le s<t<u\le18,
\]
so there are 680 supports rather than 2,990. Twenty-nine supports have been fully excluded: \(\{1,2,3,u\}\) for \(u=4,\ldots,18\), and \(\{1,2,4,u\}\) for \(u=5,\ldots,18\). The first ten are checked by [support_four_examples.py](support_four_examples.py), the next six by [support_four_123_family.py](support_four_123_family.py), and the additional 13 by [support_four_124_family.py](support_four_124_family.py).

More importantly, [support_four_singular_sweep.py](support_four_singular_sweep.py) proves by exact integer-polynomial gcd calculations that
\[
\gcd(\Delta,A_0,B_0,C_0)=z(z-1)^2
\]
for **all 680** supports. Thus the singular Cramer branch is uniformly reduced to the impossible \(z=0\) case or the coincident-witness case \(z=1\). The coincident-witness branch at z=1 is now excluded for all 680 supports by the modular resultant certificate in [support_four_coincident_sweep.py](support_four_coincident_sweep.py). The singular branch is also excluded uniformly. The remaining 651 supports require only the nonsingular generic branch (Delta(z) != 0, z != 0,1) to be excluded. The workflow [cas-alvero-support-four.yml](../../.github/workflows/cas-alvero-support-four.yml) reruns the 29 fully excluded support-four cases and uploads the 680-row singular-branch certificate; the separate coincident-witness workflow still checks all 680 supports.

### Witness-assignment reductions

[TwoWitness.lean](TwoWitness.lean) formalises an all-degree sign reduction for the assignment \((\theta_a,\theta_b,\theta_c)=(1,\lambda,\lambda)\), deriving the binomial identities directly from Nat.choose. It forces a positive rational power of \(\lambda\), but the first-witness equation remains to be eliminated. The three-block exclusion has compiled auxiliary lemmas, while its full characteristic-zero argument remains outside Lean.

These are conditional and partial reductions, not a proof of degree 20. The unrestricted Casas–Alvero conjecture remains open.

## Attack 15: two distinct nonzero witness roots for support sizes five to seven

The exact recurrence sweep excludes every scenario with exactly two distinct nonzero active-derivative witnesses for all centred degree-20 gap supports of sizes 5, 6 and 7. It checks 1,007,216 support/scenario pairs in Q[z], each with gcd 1; the script also tests the recurrence against the Hasse derivative identity. This does not exclude three or more nonzero witness roots, does not cover support sizes 8 and above, and is not a proof of degree 20.

See [Attack15TwoRootSupportFiveToSeven.md](Attack15TwoRootSupportFiveToSeven.md) and [the sweep script](support_five_to_seven_two_root_sweep.py).

## Attack 16: three nonzero witness roots for one five-term support

For the single gap support {2,3,4,5,19}, all 50 surjective assignments of the five active Hasse derivatives to exactly three distinct nonzero witness roots are excluded by exact resultant gcds over Q[z]. The audit eliminates one ratio variable and checks that Res_y(G1,G2) and Res_y(G1,G3) are coprime for every assignment. This is support-specific and does not cover the other five-term supports or scenarios with four or more nonzero witness roots.

See [Attack16ThreeRootsSingleSupport.md](Attack16ThreeRootsSingleSupport.md) and [the exact resultant checker](support_2_3_4_5_19_three_root.py).
