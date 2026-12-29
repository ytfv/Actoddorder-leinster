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

Thus the residual degree-20 problem includes all possible maximum-multiplicity cases (M=2,3,4,5,6) (a nontrivial polynomial has at least two distinct roots). Excluding the (M=6) case alone would not settle degree 20: one must still exclude (M\le5), unless a separate argument proves that every counterexample has a root of multiplicity six.

## 3. Relation to the current multiplicity-six checkpoint

The current main branch now records a different foothold: `degree20_p19_simple_root.md` proves that the centroid is a simple root, using only Jandhyala's integrality lemma and the degree-20 binomial normalisation. Translating this simple root to zero before the p=5 transfer leaves three quartic reductions and exactly 3,724 unordered residue-cluster profile types. The enumerator is in `degree20_p5_multiplicity_profiles.py`; its counts are reproducible, but it does not impose the full characteristic-zero witness equations. No M=6 elimination checkpoint is present in the current `research/casas-alvero/` directory.

## 4. Required coverage matrix

A degree-20 proof must cover both independent stratifications:

| Stratification | Already established | Still required |
|---|---|---|
| Coefficient support (|S|) | (|S|\le2) excluded by the published two-element-support result; six individual support-three examples tested | Uniformly exclude all support sizes (3\le|S|\le18) |
| Maximum root multiplicity (M) | (M\ge7) excluded by Jandhyala; centroid is simple | Exclude remaining maximum-multiplicity cases (2\le M\le6) |

The rows overlap but neither subsumes the other. A successful proof may combine them, but it must show that every remaining intersection of strata is covered.

## 5. Immediate mathematical target

The next degree-20 attack should refine the 3,724 simple-centroid p=5 cluster profiles by retaining the actual witness labels for derivative orders 5, 10 and 15, then derive the corresponding p=17 and p=19 local equations. In parallel, the coefficient-support route still needs complete coverage beyond the six sampled support-three cases. Jandhyala's p-adic tables for a selected root of multiplicity (m\ge7) cannot simply be copied to the centroid branch (m=1); its witness equations must be derived separately.

All finite enumerations must be complete, with exact arithmetic and independently reproducible outputs. A residue solution is only a necessary condition; it is not a characteristic-zero counterexample. Conversely, a modular survivor is not evidence that a characteristic-zero example exists.
