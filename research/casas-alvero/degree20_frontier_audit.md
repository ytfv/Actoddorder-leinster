# Degree-20 frontier audit: support size versus root multiplicity

**Status:** research planning correction based on the current branch and Jandhyala's December 2026 multiplicity paper. No new exclusion theorem is claimed.

## 1. Two different parameters

The support size in the centered form
[
f(X)=X^{20}+\sum_{m\in S}a_mX^{20-m}
]
is (|S|), the number of nonzero nonleading coefficients. A root multiplicity (M) is the multiplicity of one particular root of (f). These parameters are not interchangeable.

The published two-element-support reduction excludes (|S|\le2). The branch for PR #99 contains a separate witness-system sweep of all 816 support-three strata and all six bijective assignments of three distinct nonzero active-order witnesses. Each of the 4,896 systems has an explicit finite-field unit-ideal certificate, with a standard-library verifier that reconstructs the equations and checks the identity. Together with the published recycled-root input and the p-adic normalisation recorded in SupportThreeWitnessSweep.md, this is a strong computation-backed candidate for excluding support size three in characteristic zero; it is not yet a Lean theorem or independently reviewed proof. It says nothing uniform about support sizes four and above. The older six coefficient-resultant samples remain separate and do not themselves classify all support-three ideals.

## 2. What the December 2026 multiplicity theorem gives

Jandhyala, *Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees (8p^a)*, arXiv:2612.04894v1 (December 2026), proves that every root of a hypothetical degree-20 counterexample has multiplicity at most six. The paper's degree-20 computation handles multiplicities (7,8,9,10); it leaves the possibility (M\le6).

Thus the residual degree-20 problem includes all possible maximum-multiplicity cases (M=2,3,4,5,6) (a nontrivial polynomial has at least two distinct roots). Excluding the (M=6) case alone would not settle degree 20: one must still exclude (M\le5), unless a separate argument proves that every counterexample has a root of multiplicity six.

## 3. Relation to the current multiplicity-six checkpoint

The research branch records a different foothold: `degree20_p19_simple_root.md` proves that the centroid is a simple root, using Jandhyala's integrality lemma and the degree-20 binomial normalisation. Translating this simple root to zero before the p=5 transfer leaves three quartic reductions and 3,724 unordered residue-cluster profiles. The added `degree20_p5_labelled_witness_profiles.py` expands these into 690,438 ordered choices for the witnesses to derivative orders 5, 10 and 15. It preserves the fact that the order-10 witness must be a different root from both other witnesses, while the order-5 and order-15 witnesses may coincide. This still records residue-level possibilities only; it does not impose the full characteristic-zero witness equations or higher p-adic lifting conditions. No M=6 elimination checkpoint is present in the current `research/casas-alvero/` directory.

## 4. Required coverage matrix

A degree-20 proof must cover both independent stratifications:

| Stratification | Already established | Still required |
|---|---|---|
| Coefficient support (|S|) | (|S|\le2) excluded by published work; all 816 support-three witness systems are computationally excluded on the PR branch, subject to audit of the characteristic-zero descent | Uniformly exclude support sizes (4\le|S|\le18) |
| Maximum root multiplicity (M) | (M\ge7) excluded by Jandhyala; centroid is simple | Exclude remaining maximum-multiplicity cases (2\le M\le6) |

The rows overlap but neither subsumes the other. A successful proof may combine them, but it must show that every remaining intersection of strata is covered.

## 5. Immediate mathematical target

The next degree-20 attack is to combine the 3,724 simple-centroid p=5 cluster profiles with the newly enumerated 690,438 labelled choices for the order-5, order-10, and order-15 witnesses, then derive higher-precision local equations. In particular, the order-5 and order-15 witnesses have the same residue but need not be the same root; the order-10 witness is necessarily a different root. The independent p=17 and p=19 constraints must be imposed on the same characteristic-zero witness assignment, not merely on separate residue profiles. Jandhyala's p-adic tables for a selected root of multiplicity (m\ge7) cannot simply be copied to the centroid branch (m=1); its witness equations must be derived separately.

All finite enumerations must be complete, with exact arithmetic and independently reproducible outputs. A residue solution is only a necessary condition; it is not a characteristic-zero counterexample. Conversely, a modular survivor is not evidence that a characteristic-zero example exists.
