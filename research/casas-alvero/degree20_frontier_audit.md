# Degree-20 frontier audit: support size versus root multiplicity

**Status:** research planning correction based on the current branch and Jandhyala's December 2026 multiplicity paper. No new exclusion theorem is claimed.

## 1. Two different parameters

The support size in the centered form
[
f(X)=X^{20}+\sum_{m\in S}a_mX^{20-m}
]
is (|S|), the number of nonzero nonleading coefficients. A root multiplicity (M) is the multiplicity of one particular root of (f). These parameters are not interchangeable.

The existing exact support work excludes (|S|\le5), so any degree-20 counterexample would have at least six nonleading nonzero coefficients. This does **not** imply that a root has multiplicity at least six, or that a root-multiplicity case has been eliminated.

## 2. What the December 2026 multiplicity theorem gives

Jandhyala, *Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees (8p^a)*, arXiv:2612.04894v1 (December 2026), proves that every root of a hypothetical degree-20 counterexample has multiplicity at most six. The paper's degree-20 computation handles multiplicities (7,8,9,10); it leaves the possibility (M\le6).

Thus the residual degree-20 problem includes all possible maximum-multiplicity cases (M=2,3,4,5,6) (a nontrivial polynomial has at least two distinct roots). Excluding the (M=6) case alone would not settle degree 20: one must still exclude (M\le5), unless a separate argument proves that every counterexample has a root of multiplicity six.

## 3. Relation to the current multiplicity-six checkpoint

[degree20_m6_lifting_checkpoint.md](degree20_m6_lifting_checkpoint.md) is a proposed attack on the (M=6) case. Its own status correctly says that the verifier must be reconstructed and independently reproduced, and that (M\le5) remains open.

The checkpoint is not a continuation of Jandhyala's proof of (M\le6): it is an attempt to eliminate the remaining equality case (M=6).

## 4. Required coverage matrix

A degree-20 proof must cover both independent stratifications:

| Stratification | Already established | Still required |
|---|---|---|
| Coefficient support (|S|) | (|S|\le5) excluded by the current research files | (|S|\ge6) |
| Maximum root multiplicity (M) | (M\ge7) excluded by Jandhyala; (M\le6) necessary | Exclude (M=2,3,4,5,6) |

The rows overlap but neither subsumes the other. A successful proof may combine them, but it must show that every remaining intersection of strata is covered.

## 5. Immediate mathematical target

The next degree-20 attack should not stop after the (M=6) lifting computation. Build a parallel exact classification for (M\le5), starting from the same normalized Hasse-derivative recurrence and keeping the exact nonvanishing conditions that certify the root multiplicity. The p-adic reductions at 2, 5, 17 and 19 should be used only where their hypotheses are verified for the chosen multiplicity; the (m\ge7) reductions in Jandhyala's paper cannot simply be copied to (m\le5).

All finite enumerations must be complete, with exact arithmetic and independently reproducible outputs. A residue solution is only a necessary condition; it is not a characteristic-zero example. Conversely, a modular survivor is not evidence that a characteristic-zero example exists.


## 6. An elementary root-count constraint in the M≤5 branch

If a degree-20 CA polynomial has maximum root multiplicity at most 5, it must have at least five distinct roots. Indeed, if it had exactly four distinct roots, their multiplicities would all be 5 and
\[
f(X)=\prod_{i=1}^4(X-a_i)^5.
\]
For each root \(a_i\), the fifth Hasse derivative satisfies
\[
f^{[5]}(a_i)=\prod_{j\ne i}(a_i-a_j)^5\ne0,
\]
because the coefficient of \(T^5\) in \(f(a_i+T)\) is exactly that product. Thus \(f\) and \(f^{[5]}\) would have no common root, a contradiction. Since M≤5 and the degree is 20, there are at least four distinct roots; excluding the four-root case gives at least five.

Combine this with the exact \(\mathbb F_5\) quartic reduction in [degree20_p5_low_multiplicity.py](degree20_p5_low_multiplicity.py): the reduced quartic has three residue roots with multiplicity pattern \((2,1,1)\). The degree-20 roots are distributed among these three residue classes with total multiplicities \((10,5,5)\). The multiplicity-10 class contains at least two original roots because each original root has multiplicity at most 5. Since there are at least five roots in total, either that class contains at least three roots or at least one of the two multiplicity-5 classes splits into multiple original roots. This is a concrete cluster-splitting constraint for the next p-adic lifting stage; it does not yet exclude M≤5.
