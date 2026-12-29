# Casas–Alvero research track

This directory is an isolated research track inside the repository. It does not modify or import the odd-order Leinster development.

**Status date:** 2026-12-29  
**Target:** the unrestricted characteristic-zero Casas–Alvero conjecture.

## Conjecture

Let K be a field of characteristic zero and let f in K[X] be monic of degree n. If

    gcd(f, f^[i]) != 1    for every 1 <= i <= n-1,

where f^[i] is the i-th Hasse–Schmidt derivative (equivalently f^(i)/i! in characteristic zero), then

    f(X) = (X-a)^n

for some a in K.

The common root may depend on i. This dependence is essential.

## Research status and source discipline

The unrestricted characteristic-zero statement remains listed as open in the Formal Conjectures catalogue as checked on 2026-12-29. Soham Ghosh's v3 preprint (10 November 2026) proves the conjecture in every degree conditional on Hypothesis L, a uniform local Łojasiewicz estimate. The same paper proves unconditional uniform estimates on a nonempty Zariski-open coefficient set, but explicitly notes that nonemptiness does not imply that the required finite rational grid is contained in that open set.

Do not state that the full conjecture is solved. Do not repeat the inaccurate claim that all degrees through 19 are settled without a primary-source degree-by-degree audit. The secure known families summarized in Ghosh's v3 introduction include degrees p^k, 2p^k, 3p^k (p>3), 4p^k (p>4, with stated exceptions), 5p^k and further computationally classified cases, as well as degree 12. A December 2026 preprint by Jandhyala claims that every root of a hypothetical degree-20 counterexample has multiplicity at most 6 (improving Massri's bound 10). The result is computer-assisted and not peer reviewed. The author's current project page describes the work as AI-assisted: it reports that the main proofs and first implementation were developed with Codex, that Claude re-derived the hand arguments and built a second implementation with mutation tests, that Codex reviewed four rounds of fixes, and that the author directed and takes responsibility for the work. The preprint is not peer reviewed, and we have not independently audited its full proof. Treat M ≤ 6 as a serious but not-yet-independently-verified preprint claim, not as an established theorem.

## Current attack sequence

- [Attack 09: type-two preprint audit](attack-09-type-two-preprint-audit.md) records Giraudin's degree-20 type-at-least-three claim and a third, independently written C verifier for its q=2^31-1 finite computation. The full 193,448,101-case execution is run by a targeted GitHub Actions job; until that job passes and the transfer proof is audited, this remains a preprint claim, not an imported theorem.
- [Attack 01: finite grid obstruction](attack-01-grid-obstruction.md) identifies the local obstruction ideal and separates it from the global fibre obstruction.
- [Audit 01: homogeneous obstruction equivalence](attack-01-equivalence-audit.md) records Ghosh's Theorem 5.2: the uniform estimate is equivalent to the absence of a nonzero common zero of the lowest homogeneous forms.
- [Attack 02: local grid fibres](attack-02-local-grid-fibres.md) gives an exact local-algebra formulation at rational grid points, but now explicitly records that this is not automatically an easier problem than the homogeneous obstruction.
- [Attack 03: first-change grid compression](attack-03-first-change-compression.md) implements Ghosh's Theorem 7.1 and Corollary 7.2: for each word, only the disjoint slices F_nu indexed by its first-change set need be tested; words with empty first-change set are disposed of by that corollary.
- [Attack 03: residual degree-20 equations](attack-03-residual-degree20.md) derives exact elementary-symmetric witness equations conditional on the unverified M ≤ 6 claim; the 282-profile enumeration is conditional as well.
- [Attack 04: four-root calculation](attack-04-four-root-exclusion.md) gives 22 exact modular coprimality certificates under the claimed M ≤ 6 bound. This is explicitly a redundant rederivation: Castryck–Laterveer–Ounaïes (2014), Theorem 13, already prove unconditionally that every CA polynomial has at least five distinct roots.
- [Attack 04B: support/scenario elimination](attack-04-support-scenario-degree20.md) exactly excludes all 816 degree-20 support triples \(S\subseteq\{2,\ldots,19\}\), \(|S|=3\), in the three-distinct-nonzero-witness scenario. The inference that this is the only possible scenario for a CA counterexample is conditional on Massri's 2018 preprint excluding degree-20 counterexamples with three recycled roots. The generalized exact resultant/gcd checker is [support_scenario_degree20_all_triples.py](support_scenario_degree20_all_triples.py).
  An independent monomial-reduced exact rerun is available in [support_scenario_degree20.py](support_scenario_degree20.py); it also checks all 816 supports and has a direct Gröbner cross-check for (2,3,4).
  Fast regression assertions are in [test_support_scenario_degree20.py](test_support_scenario_degree20.py).
- [Attack 05A: equal five-root exclusion](attack-05-equal-five-root-exclusion.md) unconditionally excludes the exact profile (4,4,4,4,4); this is now subsumed by the broader Attack 05B.
- [Attack 05B: five-root exclusion](attack-05-five-root-exclusion.md) unconditionally excludes every degree-20 CA polynomial with exactly five distinct roots. It checks all 84 five-part multiplicity profiles, 885 ordered tuples and 28,320 normalized witness assignments for derivative orders 18, 17 and 16 by exact Groebner bases over Q. It does not use the unverified M ≤ 6 claim.
- [Exact finite-field checker](finite_field_ca.py) and its tests support separate reduction/descent investigations. Positive-characteristic CA polynomials are not characteristic-zero counterexamples.
- [Degree-20 multiplicity-six sieve](degree20_multiplicity_sieve.py) extends the 5-adic/19-adic witness-pattern sieve reported in Jandhyala's December 2026 preprint from multiplicities 7 and 8 to exact multiplicity 6. It leaves 347 compatible patterns. The [r=6 staged exclusion](degree20-m6-r6-candidate-exclusion.md) records a candidate elimination of that branch, and [the staged audit script](degree20_m6_r6_staged_audit.py) now reproduces the complete finite search. An independent implementation and formal verification of the p-adic lemmas remain necessary. This does not address multiplicities at most five.

- [Degree-five exact grid scan](degree-5-local-grid-scan.md), implemented in [local_grid_fibres.py](local_grid_fibres.py), checks all 15 normalized witness patterns, the 15 premise fibres at c=1, and all 90 grid fibres over Q. Every checked global fibre is zero-dimensional, so the origin is isolated. This is a known-degree regression check, not new progress on the conjecture.

The exact three-witness support-size-three scan is complete: all 816 triples are excluded in Attack 04B. The reduction from arbitrary support-three CA polynomials to this unique witness pattern has two imported routes: Massri's degree-20 result, or Giraudin's stronger type-at-least-three claim (conditional on the type-two finite computation and descent proof, audited in Attack 09). The support-size-four stratum is now excluded in [Attack 07](attack-07-four-support-exclusion.md) by a minimum-valuation descent normalized at a root of minimum valuation among all roots, followed by exact finite-field support sieves. All 3,060 support quadruples are covered: the successive (p=2,5,17,19) screens leave 1,240, 252, 60 and 4 supports, and the four final residual triples are excluded modulo 13 by exact resultant/gcd certificates with independent Gröbner cross-checks. The proof does not use the unverified (M\leq6) claim or Massri's type-2 theorem. [Audit 07](attack-07-specialization-audit.md) records why this all-roots normalization repairs the earlier fixed-witness-chart gap. The same minimum-valuation/binomial-divisibility descent has now been extended to support size five: [Attack 08](attack-08-support-five-sieve.md) reduces 8,568 raw supports to 104 after binomial pruning, then to 58 by the p=17 residual-subset test, and to 38 after the independent p=13 and p=3 filters. This is only a necessary-condition sieve; the 38 supports remain unresolved. The exact enumerator is [sparse_five_support.js](sparse_five_support.js). An independent exact Python enumeration from all 8,568 raw supports is [degree20_five_support_frontier.py](degree20_five_support_frontier.py), with regression tests in [test_degree20_five_support_frontier.py](test_degree20_five_support_frontier.py); it independently reproduces the same 38 unresolved supports. [Attack 08B](attack-08b-char11-examples.md) records three explicit degree-20 Casas–Alvero polynomials over \(\mathbb F_{11}\) on three of the four residual four-term supports, so these cannot be discarded by a first reduction modulo 11; a higher-valuation/lifting obstruction is needed. Separately, [Attack 05B](attack-05-five-root-exclusion.md) gives an unconditional exact computer-assisted exclusion of all 84 five-distinct-root multiplicity profiles, using only the automatic bound M ≤ 16. Its normalized witness audit checks 28,320 canonical Gröbner ideals. Thus a degree-20 CA polynomial must have at least six distinct roots, subject to reproduction of the exact audit. The equal profile (4,4,4,4,4) is also excluded independently in [Attack 05A](attack-05-equal-five-root-exclusion.md). The unaudited global M ≤ 6 claim is not used.

The central opportunity is to turn Ghosh's analytic hypothesis into a finite algebraic membership problem at the explicitly defined grid points. The paper already gives an exact algebraic description of the maximal admissible coefficient open set. Our first task is to understand, compute and exploit its obstruction ideals, not to re-prove the generic estimate.

## Working rules

1. Keep all Casas–Alvero work under `research/casas-alvero/` (and, later, a separate `CasasAlvero/` namespace if formalisation becomes useful).
2. Do not alter `Leinster.lean`, `Leinster/`, existing workflows, or the root `lakefile.lean` as part of this track.
3. Record the exact statement and hypotheses of every imported theorem.
4. Separate proved facts, conditional facts, computations, and conjectural steps.
5. Every computational result must include exact input, algorithm, completeness scope, reproducible code and an independent check.
6. No numerical evidence is to be described as proof.
7. Before claiming novelty or current openness, check later papers, preprints and the exact special case.

## Primary references

- S. Ghosh, [A conditional proof of the Casas-Alvero conjecture](https://arxiv.org/abs/2501.09272), v3, 10 November 2026.
- S. Ghosh, [A dimension bound towards the Casas-Alvero conjecture](https://arxiv.org/abs/2402.18717).
- H. Graf von Bothmer, O. Labs, J. Schicho, C. van de Woestijne, [The Casas-Alvero conjecture for infinitely many degrees](https://doi.org/10.1016/j.jalgebra.2007.07.014).
- W. Castryck, R. Laterveer, M. Ounaïes, [Constraints on counterexamples to the Casas-Alvero conjecture and a verification in degree 12](https://doi.org/10.1090/S0025-5718-2013-02758-0).
- C. Massri, [The Casas-Alvero conjecture for three recycled roots in degree 20](https://arxiv.org/abs/1806.09561).
- V. Jandhyala, [Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees 8p^a](https://hexagonmath.org/2612.04894v1) (Hexagon v1, December 2026; AI-assisted, computer-assisted preprint, not peer reviewed; our branch has not independently audited Theorem B).
- D. N. Giraudin, [Recycled roots under reduction and descent in the Casas–Alvero problem](https://hexagonmath.org/2611.00040v1) (Hexagon v1, November 2026; record metadata says primarily AI-generated and no human understanding; provenance statement reports AI review/exact computation and no professional mathematician review; see Attack 09).
- [Formal Conjectures: CasasAlvero](https://google-deepmind.github.io/formal-conjectures/src/FormalConjectures/Paper/CasasAlvero/).


## Exact local-fibre computation

The first executable research harness is [local_fibre.sage](local_fibre.sage). It constructs the specialised Ghosh equations over \(\mathbb Q\), computes a primary decomposition using SageMath/Singular, and reports the maximum dimension of a component containing the origin. This is the local dimension at the origin, not the dimension of the whole affine fibre.

Example:

```sh
sage research/casas-alvero/local_fibre.sage \
  --degree 5 --word 1,1,1,1 --grid-index 0,0,0
```

The word is normalised by \(j_1=1\), with unused label \(u=n\). Grid indices are zero-based in the factor order \(i=2,\ldots,n-1\). The helper `restricted_growth_words(n)` enumerates canonical set-partition patterns modulo relabelling of selected labels.

**Execution status:** the harness has been committed, but SageMath/Singular is not installed in the current execution environment, so no primary-decomposition output is being reported as computed. The degree-four defining-polynomial formulas were independently cross-checked by exact symbolic expansion. Before treating any higher-degree result as evidence, run the harness under SageMath and independently verify its primary-decomposition certificates.


## Degree-five exact algebraic regression

The SymPy-based `local_grid_fibres.py` is a conservative exact screen. It computes a Gröbner basis over \(\mathbb Q\) and certifies origin-isolation whenever the *whole affine fibre* is zero-dimensional. If a global fibre is positive-dimensional, it reports the case as inconclusive; it does not confuse components away from the origin with local obstructions.

The recorded degree-five run checks 15 normalized set-partition patterns, all 6 grid points per pattern, and the \(\mathbf c=\mathbf 1\) premise for each pattern: 90/90 grid fibres and 15/15 premise fibres are globally zero-dimensional. Reproduce with:

```sh
cd research/casas-alvero && python -m unittest -v test_local_grid_fibres.py
python local_grid_fibres.py 5
```

Degree five is already covered by known results. This scan validates the equation builder and provides a regression case for the local-fibre machinery; it is not evidence for a new degree.

## Reduced-grid enumerator

`grid_reduction.py` enumerates the first-change slices from Ghosh's Corollary 7.2 using exact rational arithmetic. Run its regression tests with:

```sh
cd research/casas-alvero && python3 -m unittest -v test_grid_reduction.py
```

The test suite exhausts every normalized restricted-growth word through degree eight, checks factorial slice counts and disjointness, and reproduces aggregate specialization counts through degree ten. This is a combinatorial/indexing regression test, not a check of the homogeneous polynomial systems.


## Degree-20 multiplicity-six sieve regression

The exact sieve has been extended to multiplicity six. An independent implementation reproduces the multiplicity-seven and multiplicity-eight counts reported in Jandhyala's unaudited submission, then obtains 494 candidates modulo 19^2, 137,522 modulo-5 labels, and 347 compatible survivors at multiplicity six. Matching those source-reported counts is a regression check, not validation of the external M ≤ 6 proof. This is a necessary-condition filter, not an exclusion. See [the full regression note](degree20-multiplicity-six-sieve.md) and `test_degree20_multiplicity_sieve.py`.

## Degree 20: residual witness equations

Jandhyala's 20 December 2026 Hexagon v1 preprint **claims** that every root of a hypothetical degree-20 counterexample has multiplicity at most 6. The author's current project page reports an AI-assisted discovery process, a second independent implementation, mutation testing, re-derivation of the hand arguments and multiple rounds of review; the preprint remains not peer reviewed, and our branch has not completed an independent audit of its proof. Treat M ≤ 6 as a research claim rather than an imported theorem. [Attack 03: residual degree-20 witness equations](attack-03-residual-degree20.md) derives exact high-order equations conditional on that bound; it also shows that order 19 forces a root to be the weighted centroid.

Conditional on the unaudited claim (M\leq6), there are 282 unordered multiplicity profiles; this remains a separate conditional sieve and is not used by the support-four descent. Independently, [Attack 05B](attack-05-five-root-exclusion.md) excludes exactly five distinct roots unconditionally, without a global multiplicity bound, by checking 28,320 normalized witness assignments.

Primary source and provenance: V. Jandhyala, [Root multiplicities of hypothetical Casas-Alvero counterexamples: degree twenty and the degrees 8p^a](https://hexagonmath.org/2612.04894v1), Hexagon v1 (20 December 2026).


## Degree-20 residual-profile computations

- `degree20_multiplicity_profiles.py` enumerates the 282 profiles with all parts at most 6.
- `degree20_multiplicity_sieve.py` implements the 5-adic/19-adic necessary-condition sieve for multiplicities 6, 7 and 8. It is a filter only; surviving sets are not counterexamples.
- `degree20_four_root_exclusion.py` gives exact rational polynomials and independent mod-19 coprimality checks for all 22 normalized four-root assignments. Run `python3 degree20_four_root_exclusion.py` and `python3 -m unittest -v test_degree20_four_root_exclusion.py`.
- `degree20_five_root_exclusion.py` checks all 28,320 normalized five-root witness assignments across all 84 multiplicity profiles by exact Gröbner bases over Q; `test_degree20_five_root_exclusion.py` also verifies the Hasse root-difference identity directly.


## Additional degree-20 computations

- `degree20-m6-sieve.md` records the exact 19-adic/5-adic sieve: 347 of 494 multiplicity-six witness subsets survive.
- `degree20-m6-linear-obstruction.md` records the cyclotomic first-order test: 75 of 182 first-unit-index-six patterns are eliminated; 107 remain.
- `support_scenario_degree20_all_triples.py` runs the exact resultant/gcd calculation for all 816 support triples and three distinct nonzero witnesses. Use `--min-first-exponent 3` to reproduce the 680-case extension.
- `degree20_four_root_exclusion.py` is the independent four-root profile exclusion. Its exact modular resultant certificates are listed in Attack 04.
- The supplementary [four-term witness-scenario scan](supplement-four-term-witness-slice.md) independently excludes all six three-witness partitions for the 15 supports \((2,3,4,m_4)\), \(5\leq m_4\leq19\), by exact rational resultants. For \((2,3,4,5)\), all four projective charts of the all-distinct system are also unit ideals over \(\mathbb F_{1009}\), using the integral-chart reduction lemma. This is a cross-check of a small slice of the already completed support-size-four exclusion, not the next open support target.


**Literature correction:** Castryck–Laterveer–Ounaïes, Theorem 13, already establish at least five distinct roots for every complex CA polynomial. See [arXiv:1208.5404](https://arxiv.org/abs/1208.5404). The four-root calculation above is a reproducibility check only. Jandhyala's [degree-20 multiplicity preprint](https://hexagonmath.org/2612.04894v1) is not peer reviewed. Its author's current page reports two independent implementations, mutation testing and internal review, but our independent audit is incomplete; the M ≤ 6 claim therefore remains conditional in this research track.

## Degree 20: six-root profile (6,6,2,2,2,2)

The separate [Attack 11 note](attack-11-six-root-662222.md) treats the exact six-root multiplicity profile \((6,6,2,2,2,2)\), without assuming the global M <= 6 preprint claim. It enumerates the four possible placements of the centroid root and a valuation-minimal non-centroid root, then all 1,349 symmetry-reduced witness assignments for Hasse orders 18,17,16,15. The local exact run returned unit ideals over F_19 in every case under both SymPy 1.14.0 algorithms, f5b and buchberger. The test suite independently compares all 96 root-difference equations with direct Taylor-shift coefficients. This is a profile-specific computer-assisted result candidate; the characteristic-zero valuation descent still needs specialist review and the PR CI run must pass before treating the computation as reproducibly accepted.

A second unconditional profile-specific candidate is recorded in [Attack 12](attack-12-six-root-444422.md): multiplicities \((4,4,4,4,2,2)\). It has the same four-chart structure and 1,349 symmetry-reduced witness systems. Local runs with both f5b and buchberger found all ideals unit over F_19; all 96 root/order identities also agree with direct Taylor-shift expansion. It uses no global M <= 6 hypothesis. The dedicated six-root profile workflow is configured to rerun both profile scans and retain their CSV audit tables as an Actions artifact; CI is pending.

A third profile-specific candidate is [Attack 13](attack-13-six-root-443333.md): multiplicities \((4,4,3,3,3,3)\). Its four valuation-normalized charts again give 1,349 symmetry-reduced witness systems; local exact runs with f5b and buchberger found every ideal unit over F_19, and all 96 direct Taylor/Hasse checks agree. It uses no global M <= 6 assumption. The dedicated CI workflow now reruns all three profiles under both algorithms and uploads six CSV audit tables; the run is pending.


### Independent finite-field certificate audit (PR #125)

The three six-root profile computations above now have a second, SymPy-free sparse Buchberger path in `degree20_six_root_profiles_independent_buchberger.py`. It tracks representations through the reductions and emits explicit identities
\[
1=Q_{18}F_{18}+Q_{17}F_{17}+Q_{16}F_{16}+Q_{15}F_{15}
\]
for all 4,047 chart/witness systems over \(\mathbb F_{19}\). The separate standard-library script `verify_degree20_six_root_profiles_bezout.py` does not import the generator: it reconstructs each Hasse equation as a direct Taylor coefficient and checks every identity coefficient-by-coefficient, while checking complete chart/orbit coverage and rejecting duplicates or omissions. The dedicated workflow uploads the JSONL certificate table as an Actions artifact. The latest run is queued/pending; until it completes successfully, this is a committed verification path, not a claimed CI pass. The p-adic/Nullstellensatz transfer and the three profile-specific exclusions still require specialist mathematical review, and none of this proves the full conjecture.
