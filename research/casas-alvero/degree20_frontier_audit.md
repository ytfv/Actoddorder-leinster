# Degree-20 frontier audit: support size versus root multiplicity

**Status:** research planning correction based on the current branch and Jandhyala's December 2026 multiplicity paper. No new exclusion theorem is claimed.

## 1. Two different parameters

The support size in the centered form
[
f(X)=X^{20}+\sum_{m\in S}a_mX^{20-m}
]
is (|S|), the number of nonzero nonleading coefficients. A root multiplicity (M) is the multiplicity of one particular root of (f). These parameters are not interchangeable.

The published two-element-support reduction excludes (|S|\le2). The committed `Degree20SupportExperiments.md` records six individual support-three strata with exact unit-ideal computations, but does not exhaust all 816 support-three strata and says nothing uniform about support sizes four and five. Thus the present `main` branch does **not** establish (|S|\ge6). This distinction matters: sampled support-three exclusions cannot be promoted to a uniform theorem.

## 2. What the December 2026 multiplicity theorem gives

Jandhyala, *Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees (8p^a)*, arXiv:2612.04894v1 (December 2026), proves that every root of a hypothetical degree-20 counterexample has multiplicity at most six. The paper's degree-20 computation handles multiplicities (7,8,9,10); it leaves the possibility (M\le6).

A separate recycled-root theorem further sharpens the witness count: Marashdeh proves that a counterexample requires at least three recycled roots, and Massri proves there is no degree-20 counterexample with three recycled roots. Therefore a hypothetical degree-20 counterexample needs at least four recycled roots. In the centred support formulation, the origin covers the zero-coefficient derivative conditions; hence at least three distinct nonzero witness values must occur among the supported conditions. Thus support size three, if it occurs, must use three distinct nonzero witnesses, and support size four must use three or four. See [Massri, arXiv:1806.09561](https://arxiv.org/abs/1806.09561).

Thus the residual degree-20 problem includes all possible maximum-multiplicity cases (M=2,3,4,5,6) (a nontrivial polynomial has at least two distinct roots). Excluding the (M=6) case alone would not settle degree 20: one must still exclude (M\le5), unless a separate argument proves that every counterexample has a root of multiplicity six.

## 3. Relation to the current multiplicity-six checkpoint

The current main branch now records a different foothold: `degree20_p19_simple_root.md` proves that the centroid is a simple root, using only Jandhyala's integrality lemma and the degree-20 binomial normalisation. Translating this simple root to zero before the p=5 transfer leaves three quartic reductions and exactly 3,724 unordered residue-cluster profile types. The enumerator is in `degree20_p5_multiplicity_profiles.py`; its counts are reproducible, but it does not impose the full characteristic-zero witness equations. No M=6 elimination checkpoint is present in the current `research/casas-alvero/` directory.

## 4. Required coverage matrix

A degree-20 proof must cover both independent stratifications:

| Stratification | Already established | Still required |
|---|---|---|
| Coefficient support (|S|) | Sizes 1 and 2: published reductions. Size 3: all 816 witness patterns covered by the proposed finite certificates in PR #66. Size 4 with exactly two nonzero witnesses: all 21,420 assignments covered by the proposed modular certificates in PR #66. | Size 4 with three or four nonzero witnesses; sizes 5 through 18. |
| Maximum root multiplicity (M) | (M\ge7) excluded by Jandhyala; centroid is simple | Exclude remaining maximum-multiplicity cases (2\le M\le6) |

The rows overlap but neither subsumes the other. A successful proof may combine them, but it must show that every remaining intersection of strata is covered.

## 5. Immediate mathematical target

The immediate coefficient-support target is support size four with three or four distinct nonzero witnesses, followed by support sizes five through eighteen; the finite certificates for support sizes three and support size four with two witnesses are recorded in draft PR #66 and remain subject to CI and mathematical review. In parallel, refine the 3,724 simple-centroid p=5 cluster profiles by retaining the actual witness labels for derivative orders 5, 10 and 15, then derive the corresponding p=17 and p=19 local equations. Jandhyala's p-adic tables for a selected root of multiplicity (m\\ge7) cannot simply be copied to the centroid branch (m=1); its witness equations must be derived separately.

All finite enumerations must be complete, with exact arithmetic and independently reproducible outputs. A residue solution is only a necessary condition; it is not a characteristic-zero counterexample. Conversely, a modular survivor is not evidence that a characteristic-zero example exists.

## 6. Proposed support/witness reductions in PR #66

The draft [PR #66](https://github.com/ytfv/Actoddorder-leinster/pull/66) adds two layers of exact finite computation:

- It covers all 816 degree-20 support-size-three cases, combining the published one-witness obstruction, exact rational gcd tests for two witnesses, and finite-field quotient-algebra gcd certificates for three witnesses.
- It covers every support-size-four pattern with exactly two distinct nonzero witnesses: 3,060 supports times seven onto assignments, 21,420 cases in total, all certified by modular polynomial gcds.

The remaining coefficient-support cases are support size four with three or four nonzero witnesses, and support sizes five through eighteen. The PR computations remain proposed until their CI and mathematical review are complete. They are finite exclusions, not a proof of degree 20.

The p=19 simple-centroid theorem and the p=5 profile count of 3,724 necessary residue-cluster types remain independent filters. A full proof must combine them with the actual witness-label constraints without identifying characteristic-zero roots merely because their reductions coincide.