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

Jandhyala, *Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees (8p^a)*, arXiv:2612.04894v1 (December 2026), states Theorem B: every root of a hypothetical degree-20 counterexample has multiplicity at most six (as a computer-assisted theorem). The paper's degree-20 computation handles multiplicities (7,8,9,10); it leaves the possibility (M\le6).

### Source and verification status of Theorem B

The author's project page (https://vamshij.com/research/casas-alvero-degree-twenty/) describes the collaboration explicitly: Codex found the proof and first implementation; Claude wrote a second implementation with no shared code, re-derived the hand arguments, and added mutation tests; the author directed the work and accepts responsibility for the content. The page reports 19 mutation suites and 36 deliberately incorrect variants rejected. The public archive is https://github.com/jvvk/mathematics/tree/main/casas-alvero-degree-twenty, with the paper, both implementations, the 26-check manifest, and recorded outputs.

This is materially stronger than a single opaque AI-generated computation: there are two differently organised implementations, mutation testing, and a public reproduction archive. However, the author labels the December 2026 preprint **not peer reviewed**, and the result is **not formalised in a proof assistant**. The archive's manifest also records historical errata, superseded working logs, and some command lines reconstructed from source rather than preserved verbatim. Accordingly, this project should treat Theorem B as a serious, reproducible external computer-assisted theorem whose proof chain still deserves hostile mathematical and computational audit—not as a peer-reviewed or kernel-checked dependency, and not as something to dismiss solely because AI tools were used.

The relevant distinctions are:
- The existence of the two codebases, their no-shared-code claim, the mutation suites, and the archived outputs are inspectable facts.
- The mathematical correctness of all 26 checks and the p-adic lifting arguments remains an external proof obligation for our project.
- Our six-root profile calculation is conditional on Theorem B and on the characteristic-zero-to-p-adic transfer; it does not independently prove the multiplicity bound.

Thus the residual degree-20 problem includes all possible maximum-multiplicity cases (M=2,3,4,5,6) (a nontrivial polynomial has at least two distinct roots). Excluding the (M=6) case alone would not settle degree 20: one must still exclude (M\le5), unless a separate argument proves that every counterexample has a root of multiplicity six.

## 3. Relation to the current multiplicity-six checkpoint

[degree20_m6_lifting_checkpoint.md](degree20_m6_lifting_checkpoint.md) is a proposed attack on the (M=6) case. Its own status correctly says that the verifier must be reconstructed and independently reproduced, and that (M\le5) remains open.

The checkpoint is not a continuation of Jandhyala's proof of (M\le6): it is an attempt to eliminate the remaining equality case (M=6).


### Independent status of the multiplicity-six lift census

The finite-field *front end* is independently reproducible: `degree20_m6_r7_mask_audit.py` reconstructs the 135,254 characteristic-five labels, the 340 p=5/p=19-compatible masks, the first-unit-index histogram, and the 80 r=7 masks (76 with index 6 outside the marked set, four with index 6 inside). This validates the mask census and the factorisation/irreducibility data for the initial r=7 residue polynomial. It does **not** validate the subsequent Hensel eliminations.

The downstream r=6/r=7/r=8 lifting counts in `degree20_m6_lifting_checkpoint.md` remain specialist-reported rather than independently reproduced. The checkpoint itself records a concrete normalization gap: one proposed r=7 correction formula would force (B_8/B_7=6), but only three of the 76 masks have that ratio. It therefore requires a derivation of (B_7,B_8,L_i,Q), the scaling of the local parameter, and the residue-field embedding directly from the coefficient/witness recurrence before the claimed lifts can be certified. The later r=8 addendum reports 45 of 49 masks excluded and 40 unresolved overall, whereas an earlier tally in the same checkpoint reports 85 remaining before the r=8 pass; the per-mask ledger must reconcile these successive counts.

Until that reconstruction is complete, the safe status is: **340 masks in the exact front-end census; downstream lift exclusions provisional; no complete (M=6) exclusion.** A finite-field residue survivor is only a necessary condition, and a reported Hensel failure is useful only after the local parameterization, all degeneracies, and every coefficient in the lifting equations have been derived and checked.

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


## 6. A sharper root-count bound from the joint p=2/p=5 fibres

The residue classifications in [degree20_p5_low_multiplicity.md](degree20_p5_low_multiplicity.md) give a (2\times3) joint-fibre matrix for the twenty roots, counted with multiplicity. If the maximum characteristic-zero root multiplicity is (M), the allowed marginal patterns are:

- At (p=2): row sums ((4,16)) or ((16,4)) when (M\le4), and only ((16,4)) when (M\ge5).
- At (p=5): column sums ((5,10,5)), ((5,5,10)), or ((10,5,5)) when (M\le5), and only ((10,5,5)) when (M=6).

The chosen root of multiplicity (M) lies in the ((0,0)) cell, so that cell has size at least (M). Every joint cell containing (q>0) roots counted with multiplicity must contain at least (\lceil q/M\rceil) distinct characteristic-zero roots, because no root has multiplicity greater than (M). Summing over the six cells gives a lower bound on the total number of distinct roots.

The complete integer enumeration is [degree20_joint_fibre_root_count.py](degree20_joint_fibre_root_count.py). It checks every (2\times3) nonnegative integer matrix with the allowed marginals and (n_{00}\ge M), and gives:

| Maximum root multiplicity (M) | Minimum number of distinct roots |
|---:|---:|
| 2 | 11 |
| 3 | 8 |
| 4 | 7 |
| 5 | 5 |
| 6 | 4 |

The script also prints a matrix attaining each minimum, so these are sharp for the residue-marginal constraints alone (not necessarily realizable by a CA polynomial). In particular, the (M\le4) cases require at least seven distinct roots. This is stronger than the elementary bound (\lceil20/M\rceil) and provides a more focused target for the low-multiplicity attack, but it is not a contradiction.

## 7. The centroid root is simple; every hypothetical degree-20 example has at least five roots

The all-support obstruction in [degree20-linear-coefficient-obstruction.md](degree20-linear-coefficient-obstruction.md), applied with $p=19$, says that the coefficient of $X$ in a centered degree-20 CA polynomial is nonzero. The common root with the derivative of order 19 is the centroid; in centered coordinates this root is $0$. Since the constant coefficient is also zero and the coefficient of $X$ is nonzero, the centroid is a **simple** root.

Jandhyala's December 2026 degree-20 multiplicity theorem gives multiplicity at most six for every root of a hypothetical counterexample. Therefore, if there were only four distinct roots, their total multiplicity would be at most
\[
1+6+6+6=19,
\]
where the $1$ is the simple centroid root. This contradicts degree 20. The four-root matrix calculation in [degree20_p5_low_multiplicity.md](degree20_p5_low_multiplicity.md) independently gives the conditional pattern $(4,5,5,6)$; the simple-centroid obstruction now excludes that pattern as well.

Consequently every hypothetical degree-20 counterexample has at least **five distinct roots**, for all maximum-multiplicity cases $M\le6$, not just for $M\le5$. If it has exactly five distinct roots, one multiplicity is $1$ (the centroid), and the other four positive multiplicities are at most six and sum to $19$. Their possible sorted values are
\[
(1,1,6,6,6),\ (1,2,5,6,6),\ (1,3,4,6,6),\
(1,3,5,5,6),\ (1,4,4,5,6),\ (1,4,5,5,5).
\]
This is a necessary multiplicity list only; it does not settle the five-root case or degree 20. The four-root arithmetic implication is kernel-checked in [Degree20RootCount.lean](Degree20RootCount.lean); the p-adic obstruction and multiplicity theorem remain separate mathematical inputs.


## 8. The (p=19) centroid singleton sharpens the joint-fibre bound

The degree-one-above-a-prime argument in [degree20-linear-coefficient-obstruction.md](degree20-linear-coefficient-obstruction.md) gives more than a nonzero linear coefficient. After centering at the centroid and making the valuation normalization at (19), the reduction is
[
\bar f(X)=X^{20}+\bar a_{19}X
          =X(X-1)^{19}
]
after scaling the nonzero residue root to (1). Here (\bar a_{19}\ne0): otherwise the reduction would be (X^{20}), contradicting the existence of a unit root. Hence exactly one root, the simple centroid root, lies in the (19)-adic zero fibre; the other nineteen roots lie in the (1)-fibre.

In the joint (p=2,p=5) matrix, mark the cell containing this centroid root. It is distinct from the chosen root of multiplicity (M\ge2). If a cell has total multiplicity (q>0) and contains the centroid, it contributes at least
[
1+\left\lceil\frac{q-1}{M}\right\rceil
]
distinct roots; every other nonempty cell contributes at least (\lceil q/M\rceil). If the centroid lies in cell ((0,0)), that cell has size at least (M+1).

The exhaustive refinement is [degree20_joint_three_prime_root_count.py](degree20_joint_three_prime_root_count.py). It checks every allowed (2\times3) matrix and every possible nonempty centroid cell. The resulting bounds are:

| Maximum root multiplicity (M) | Minimum number of distinct roots |
|---:|---:|
| 2 | 11 |
| 3 | 8 |
| 4 | 7 |
| 5 | 5 |
| 6 | 5 |

The (M=6) lower bound improves from four to five: the two-prime matrix alone gave four; the (p=19) singleton raises it to five. Thus **every hypothetical degree-20 counterexample has at least five distinct roots**, and the (M\le4) cases have at least seven. The bounds are sharp for the three-prime marginal constraints alone, not asserted to be realized by CA polynomials. This is a stronger necessary condition, not a contradiction.


## 7. Stronger root-count bound from the simple centroid root

The all-support prime-plus-one proposition in [degree20-linear-coefficient-obstruction.md](degree20-linear-coefficient-obstruction.md) shows that, after translating the centroid root to zero, the coefficient of X is nonzero. Thus every hypothetical degree-20 CA polynomial has a simple centroid root. Jandhyala's degree-20 theorem gives multiplicity at most six for every root.

If there were at most four distinct roots, the total degree would therefore be at most
\[
1+3\cdot6=19,
\]
which is impossible. Hence every hypothetical degree-20 CA polynomial has at least **five distinct roots**. This is stronger and simpler than the earlier four-root joint-fibre argument; the latter remains useful as a separate check on the simultaneous p=2 and p=5 residue partitions.


## 8. Exact sieve for the five-distinct-root case

If a hypothetical counterexample has exactly five distinct roots, the simple centroid root has multiplicity one and the other four multiplicities are positive, at most six, and sum to nineteen. The only sorted patterns are
[
(1,1,6,6,6),\
(1,2,5,6,6),\
(1,3,4,6,6),\
(1,3,5,5,6),\
(1,4,4,5,6),\
(1,4,5,5,5).
]
The maximum multiplicity is therefore five or six.

The joint (p=2,p=5) residue fibres and the (p=19) centroid singleton impose a further finite condition. Assign the root of multiplicity (M) to the ((0,0)) cell, the simple centroid to one of the six cells, and the remaining three roots to arbitrary cells. Their multiplicities must reproduce the allowed row and column sums. The exact enumeration is [degree20_five_root_multiplicity_patterns.py](degree20_five_root_multiplicity_patterns.py).

It excludes the first three patterns:
[
(1,1,6,6,6),quad(1,2,5,6,6),quad(1,3,4,6,6),
]
and leaves only
[
oxed{(1,3,5,5,6),quad(1,4,4,5,6),quad(1,4,5,5,5).}
]
The script finds compatible residue-cell assignments for each surviving pattern, so this is only a necessary-condition sieve. It does not show that any of the three patterns is realizable by a CA polynomial, and it does not eliminate the five-root case.

## 9. Exact multiplicity profiles if there are five distinct roots

The preceding three-prime fibre bound gives at least seven roots when (M≤4), so a five-root counterexample can only have maximum multiplicity (M=5) or (M=6). The simple centroid root and total degree 20 first leave six sorted numerical profiles:
\[
(1,1,6,6,6),\ (1,2,5,6,6),\ (1,3,4,6,6),\
(1,3,5,5,6),\ (1,4,4,5,6),\ (1,4,5,5,5).
\]

There is a further exact restriction from the joint residue matrix. The chosen root of multiplicity (M) is at joint cell ((0,0)), so its cell has total multiplicity at least (M). Consequently the p=2 zero-row total is 16 (the (4,16) option is impossible for (M≥5)); for (M=6), the p=5 zero-column total must be 10, while for (M=5) it may be 5 or 10. The simple centroid root is a distinct root, but it may occupy any of the six joint cells.

The exhaustive checker [degree20_five_root_profiles.py](degree20_five_root_profiles.py) assigns the five individual roots to all six cells and checks every allowed pair of margins. It leaves exactly:
\[
\boxed{(1,4,5,5,5),\quad (1,3,5,5,6),\quad (1,4,4,5,6).}
\]
More precisely, there are seven compatible matrices for the first profile, one for the second, and three for the third. The script is included in the GitHub Actions exact-arithmetic step. These are the only five-root multiplicity profiles compatible with the three-prime marginal constraints; they are not shown to arise from a Casas--Alvero polynomial, and no five-root case is yet excluded.

## 9. New exact exclusion of the six-distinct-root profile (29 December 2026)

The p=17 and p=3 centroid-fibre sieves, followed by a cross-prime witness-label intersection and a 24-system exact Groebner calculation, now exclude the only surviving six-distinct-root multiplicity profile:
\[
(1,1,2,5,5,6).
\]
See degree20_six_root_crossprime_witness_sieve.md and degree20_six_root_crossprime_groebner_exclusion.md. This closes the **exactly-six-distinct-roots** case conditional on the degree-20 multiplicity bound and the characteristic-zero/p-adic transfer used in the residue-fibre arguments.

It does not close the full maximum-multiplicity-six case: a hypothetical polynomial with maximum root multiplicity six may have seven or more distinct roots. The general m=6 lifting checkpoint still has unresolved witness masks, and the M≤5 branch with at least seven distinct roots remains open. In particular, this result must not be conflated with an exclusion of all polynomials having a root of multiplicity six.
