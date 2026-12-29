# Degree-20 frontier audit: support size versus root multiplicity

**Status:** research planning correction based on the current branch and Jandhyala's December 2026 multiplicity paper. No new exclusion theorem is claimed.

## 1. Two different parameters

The support size in the centered form
[
f(X)=X^{20}+\sum_{m\in S}a_mX^{20-m}
]
is (|S|), the number of nonzero nonleading coefficients. A root multiplicity (M) is the multiplicity of one particular root of (f). These parameters are not interchangeable.

The committed support evidence is much narrower: the published support reduction excludes |S| <= 2; the degree-20 triangular computation excludes all 760 support-three strata allowed by M <= 10; and the exact support-four work excludes 20 of the 2,990 support-four strata. The other 2,970 support-four strata and all support sizes >= 5 remain open in this workspace. No committed result here excludes every support with |S| <= 5.

## 2. What the December 2026 multiplicity theorem gives

Jandhyala, *Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees (8p^a)*, arXiv:2612.04894v1 (December 2026), proves that every root of a hypothetical degree-20 counterexample has multiplicity at most six. The paper's degree-20 computation handles multiplicities (7,8,9,10); it leaves the possibility (M\le6).

Thus the residual degree-20 problem includes all possible maximum-multiplicity cases (M=2,3,4,5,6) (a nontrivial polynomial has at least two distinct roots). Excluding the (M=6) case alone would not settle degree 20: one must still exclude (M\le5), unless a separate argument proves that every counterexample has a root of multiplicity six.

## 3. Relation to the current multiplicity-six checkpoint

[degree20_m6_lifting_checkpoint.md](degree20_m6_lifting_checkpoint.md) is a proposed attack on the (M=6) case. Its own status correctly says that the verifier must be reconstructed and independently reproduced, and that (M\le5) remains open. Keep its reported mask counts provisional until the exact recurrence, compatibility filter, precision bounds and all complete assignments are independently checked.

The checkpoint is not a continuation of Jandhyala's proof of (M\le6): it is an attempt to eliminate the remaining equality case (M=6).

## 4. Required coverage matrix

A degree-20 proof must cover both independent stratifications:

| Stratification | Already established | Still required |
|---|---|---|
| Coefficient support (|S|) | |S| <= 2 by the published support reduction; all |S| = 3 by the 760-case exact elimination; 20 of 2,990 cases with |S| = 4 | 2,970 remaining support-four cases and every |S| >= 5 |
| Maximum root multiplicity (M) | (M\ge7) excluded by Jandhyala; (M\le6) necessary | Exclude (M=2,3,4,5,6) |

The rows overlap but neither subsumes the other. A successful proof may combine them, but it must show that every remaining intersection of strata is covered.

## 5. Immediate mathematical target

The next degree-20 attack should not stop after the (M=6) lifting computation. Build a parallel exact classification for (M\le5), starting from the same normalized Hasse-derivative recurrence and keeping the exact nonvanishing conditions that certify the root multiplicity. The p-adic reductions at 2, 5, 17 and 19 should be used only where their hypotheses are verified for the chosen multiplicity; the (m\ge7) reductions in Jandhyala's paper cannot simply be copied to (m\le5).

All finite enumerations must be complete, with exact arithmetic and independently reproducible outputs. A residue solution is only a necessary condition; it is not a characteristic-zero counterexample. Conversely, a modular survivor is not evidence that a characteristic-zero example exists.
