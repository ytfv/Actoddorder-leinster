# Degree-20 frontier audit: coefficient support versus root multiplicity

**Status:** corrected repository-wide coverage audit, 29 December 2026. This note separates proved reductions, computer-assisted exclusions, conditional external inputs, and open strata. It is not a proof of degree 20.

## 1. Two different parameters

In the centred normal form
\[
f(X)=X^{20}+\sum_{j\in S}a_jX^j,
\]
the coefficient support size is \(|S|\). A root multiplicity \(M\) is the multiplicity of one particular root. These parameters are not interchangeable.

In particular, excluding some coefficient supports does not imply a lower bound on root multiplicity, and a bound on root multiplicity does not exclude every coefficient support of a given size.

## 2. What the current branch actually establishes

### Root multiplicities

The December 2026 Jandhyala preprint claims, with a computer-assisted proof, that every root of a hypothetical degree-20 counterexample has multiplicity at most six. It treats the cases \(M=7,8,9,10\) and leaves \(M\le6\). The source reports two implementations and mutation tests, but this repository has not independently reproduced those computations. Treat the bound as an external conditional input until that audit is complete.

The p=5 low-multiplicity reduction in [degree20_p5_low_multiplicity.md](degree20_p5_low_multiplicity.md) classifies the resulting degree-four Hasse-CA reductions as three explicit polynomials. It does not eliminate those three cases, and it does not prove the characteristic-zero conjecture.

### Centroid simple root

The p=19 argument in [Degree20CentroidSimpleRoot.md](../../Leinster/CasasAlvero/Degree20CentroidSimpleRoot.md) forces the centroid to be a simple root. That note now proves the valuation-and-integrality lemma from the weak Nullstellensatz and coefficient recurrence, so the reduction no longer depends on Jandhyala's external lemma or separate multiplicity bound. In centroid-centred coordinates this gives \(a_1\ne0\), so every nonzero coefficient support contains 1. This is a conditional reduction, not an unconditional theorem established in Lean here.

### Support size three

Using the older degree-20 multiplicity bound \(M\le10\), the support-three script covers all 760 possibilities with minimum support index at most 10. It checks the exact triangular elimination and a degree-preserving modular resultant certificate at p=65521. The branch records a same-CAS SymPy rerun of all 760 cases; an independent second-CAS audit remains outstanding.

Consequently, conditional on the cited \(M\le10\) bound and correctness of the reproducible certificate, the entire support-size-three stratum is excluded. The stronger centroid-simple-root reduction narrows the actual support-three family to 136 supports, all already contained in that 760-case computation.

### Support size four

The self-contained centroid-simple-root argument in [Degree20CentroidSimpleRoot.md](../../Leinster/CasasAlvero/Degree20CentroidSimpleRoot.md) forces \(a_1\ne0\), so every support-four polynomial has the form
\[
P(x)=x^{20}+Ax+Bx^s+Cx^t+Dx^u,\qquad 2\le s<t<u\le18.
\]
There are \(\binom{17}{3}=680\) such supports.

For all 680 supports:

- The singular Cramer branch is reduced by the exact singular sweep to \(z=0\) or \(z=1\); \(z=0\) is impossible because the supported coefficient \(D\) is nonzero.
- The coincident-endpoint branch \(z=1\) is excluded by the modular resultant certificate in [support_four_coincident_sweep.py](../../Leinster/CasasAlvero/support_four_coincident_sweep.py).
- All 680 support-four cases are now locally excluded, including every distinct-endpoint generic branch. The generic gcd is lifted from the modular computation by exact minimum-valuation Sylvester matchings at the irreducible factors of \(z\Delta(z)\), together with degree preservation and Gauss' lemma. The scanner retries independent primes when the first prime has an accidental extra factor; \(\{1,2,7,14\}\) required the second prime 65519 after a spurious degree-20 factor at 65521. The four-chunk GitHub Actions rerun now requires exact lifts on every row; its artifacts are pending.

A full generic-branch scanner, support_four_generic_modular_scan.py, is also in the branch. It interpolates each resultant over a finite field, proves the resultant degree via a Sylvester maximum-weight matching, and computes guaranteed common factors using minimum-weight Sylvester valuations at irreducible factors of \(z\Delta(z)\). A row is an exact characteristic-zero gcd certificate only when the guaranteed factor has preserved degree and equals the complete modular gcd. The four-way GitHub Actions scan is configured, but the latest attempted run was canceled before producing artifacts; its output is not being counted as an exclusion.

The **support-four stratum is locally closed**: the singular Cramer, coincident-endpoint, and distinct-endpoint generic branches are excluded for all 680 supports. The CI rerun of the full exact-lift scan is pending; this local result is not being reported as a completed GitHub Actions run.

### Support sizes five and above

A new 19-adic first-jet sieve is derived in
[Degree20P19JetSieve.md](../../Leinster/CasasAlvero/Degree20P19JetSieve.md).
It uses the centroid-simple-root reduction and the order-one repeated root
to write the normalized polynomial as
\[
Q(X)=X^{20}-X+19R(X),\qquad \operatorname{supp}(R)\subseteq S.
\]
All active derivative witnesses reduce to 1. Their Hasse-derivative
equations, together with the higher vanishing orders forced by the
multiplicity of the repeated root, give a triangular linear system over
\(\mathbb F_{19}\). This is a necessary condition, not an exclusion
of the supports that survive.

For support size five, the sieve reduces 2,380 possible supports to 122;
for size six, it reduces 6,188 to 302. Across all sizes containing 1, it
retains 6,680 of 131,072 supports. It also records the maximal possible
multiplicity of the repeated order-one witness: for size five the profile
is 85 with \(M_{\max}=2\), 23 with 3, 12 with 4, and 2 with 5;
no size-five support passes for \(M\ge6\). The script
[degree20_p19_jet_sieve.py](../../Leinster/CasasAlvero/degree20_p19_jet_sieve.py)
enumerates all cases in exact arithmetic, and its dedicated CI workflow
uploads the survivor table.

The surviving supports still require characteristic-zero exclusion. The
first concrete next target is the 122 support-five cases, split by their
allowed repeated-root multiplicity.


## 3. Corrected coverage matrix

| Degree-20 stratum | Current evidence | Remaining work |
|---|---|---|
| \(|S|\le2\) | Excluded by the published support/descent-set reductions | None for these strata |
| \(|S|=3\) | All 760 candidates allowed by the older \(M\le10\) bound have a degree-preserving modular gcd certificate; same-CAS rerun recorded | Independent second-CAS audit and verification of external multiplicity dependency |
| \(|S|=4\) | For all 680 centroid-normalised supports, singular, \(z=1\), and distinct-endpoint generic branches are locally excluded | GitHub Actions reproduction of the all-680 exact-lift scan is pending |
| \(|S|\ge5\) | Exact p=19 first-jet sieve: 122 of 2,380 support-five sets and 302 of 6,188 support-six sets survive; 6,680 of 131,072 supports overall | Characteristic-zero exclusion of the surviving supports, starting with the 122 support-five cases |

| Maximum root multiplicity | Current evidence | Remaining work |
|---|---|---|
| \(M\ge7\) | Excluded by Jandhyala's December 2026 preprint, conditional on independently auditing that external computer-assisted proof | Audit the source and computations |
| \(M=6\) | Not excluded in this repository | A complete characteristic-zero obstruction |
| \(M\le5\) | p=5 reduction narrows the quartic residue shape to three candidates | Exclude all three through the full characteristic-zero lifting constraints |

The support and multiplicity rows overlap. Neither row subsumes the other. Any combined proof must explicitly cover every intersection of the remaining strata.

## 4. Witness-pattern reduction worth auditing

A 12 December 2026 research note states a characteristic-zero three-block exclusion: if orders \(1,\ldots,m-1\) have witness \(c\), the next \(v\) orders have witness \(a\), and all remaining orders \(m+v,\ldots,n-1\) have witness \(b\), with \(m\ge2\), \(w\ge1\), and \(v\in\{1,2\}\), then \(P=(X-c)^n\). It permits coincident labels and arbitrary outer block lengths. The note explicitly does **not** cover arbitrary witness words, and says that its full theorem is a written proof rather than a full Lean formalisation. Its supporting Lean file checks auxiliary summation, sine-kernel, convexity, and quadratic lemmas.

This is a potentially useful restriction on witness assignments, but it is not integrated into the degree-20 certificates here. Before relying on it as a formal dependency, audit the complete written proof and port the required lemmas into the repository's Lean development. Source: [Three consecutive witness blocks for Casas–Alvero polynomials](https://gist.github.com/Magicalliuning/aec207f6fcae1458193e9125d0472d7b), created 12 December 2026.

## 5. Immediate research targets

1. Extend the support-stratification attack to \(|S|\ge5\); the complete support-four stratum is now locally excluded.
2. Independently audit the support-three computation in a second exact CAS.
3. Audit Jandhyala's multiplicity and p-adic reductions before treating them as unconditional dependencies.
4. Develop a complete attack on \(|S|\ge5\), keeping the root-multiplicity and witness-assignment constraints coupled rather than conflating them.
5. Formalise useful witness-pattern restrictions in Lean only after their hypotheses and complete proofs have been checked.

A modular survivor is not evidence of a characteristic-zero counterexample. A timeout is not an exclusion. A finite certificate is only as reliable as its exact reduction, degree checks, and reproducibility.

## 6. References

- Marashdeh, *A descent-set obstruction for the Casas–Alvero conjecture* (2026): https://arxiv.org/abs/2608.14726
- Jandhyala, *Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees \(8p^a\)*, Hexagon preprint 2612.04894v1 (December 2026): https://hexagonmath.org/2612.04894v1
- [Degree-20 support-three certificate](../../Leinster/CasasAlvero/Degree20SupportThree.md)
- [Degree-20 support-four frontier](../../Leinster/CasasAlvero/Degree20SupportFour.md)
