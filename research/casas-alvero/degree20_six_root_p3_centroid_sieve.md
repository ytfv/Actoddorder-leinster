# Degree 20: the p=3 centroid-fibre refinement of the seven p=17 profiles

**Status:** exact necessary-condition sieve, conditional on the six-root p=2/p=5/p=19 census, the p=17 refinement, and the characteristic-zero-to-p-adic transfer. It eliminates six of the seven profiles. The last profile admits two distinct Hasse-Casas--Alvero residue configurations over F_3; neither is a characteristic-zero counterexample.

For a residue block of total root multiplicity \(w\), the coefficient-vanishing lemma gives
\[
\binom{20}{w}\not\equiv0\pmod3.
\]
Lucas's theorem therefore allows only
\[
w\in\{1,2,9,10,11,18,19,20\}.
\]
There must be at least two residue blocks.

The p=19 prime-plus-one reduction supplies a unique simple residue root, which is the reduction of the characteristic-zero centroid. In particular the distinguished centroid label has original multiplicity 1; relabel it as the first entry of each sorted profile. The centroid is the root of the linear Hasse derivative \\(F^{[19]}\\). Since \\(20\\equiv2\\pmod3\\), this derivative also has a unique root in characteristic 3, so the centroid label lies in its unique root block. If that block has weight \\(w_c\\) and the other block roots are \\(\\alpha_j\\), translating the centroid to zero gives the necessary linear relation
\[
\sum_{j\ne c} w_j\alpha_j=0\quad\text{in }\overline{\mathbb F}_3.
\]
The exact partition checker enumerates all set partitions of the six labelled multiplicities, applies the Lucas block-weight condition, and tests whether this linear relation can hold with distinct residue roots.

For completeness, the feasibility test in the script has a short exact justification over the infinite field \\(\\overline{\\mathbb F}_3\\). Discard the non-centroid block weights divisible by 3, since their coefficients in the relation are zero. With no remaining nonzero coefficients the relation is automatic; with exactly one it forces that block root to equal the centroid root 0, which is forbidden. With exactly two nonzero coefficients, the coefficients are 1 or 2: if they differ they are negatives and the relation forces the two block roots to coincide; if they agree, the roots can be chosen as \\(a,-a\\) with \\(a\\ne0\\), hence distinct. With at least three nonzero coefficients, the solution hyperplane is not contained in any coordinate-zero or pairwise-equality hyperplane. An infinite field cannot be covered by finitely many proper linear subspaces, so one can choose all non-centroid block roots nonzero and pairwise distinct. Any additional zero-coefficient blocks can then be assigned further distinct nonzero values. This proves the exact centroid_linear_feasible predicate used by the exhaustive partition checker.

For each of the six profiles
\[
\begin{gathered}
(1,2,2,4,5,6),\ (1,2,2,5,5,5),\ (1,2,3,3,5,6),\\
(1,2,3,4,4,6),\ (1,2,3,4,5,5),\ (1,2,4,4,4,5),
\end{gathered}
\]
the only centroid-compatible block pattern is \((11,9)\), with the centroid in the block of weight 11. The reduced polynomial is therefore, after an affine normalization,
\[
F(X)=X^{11}(X-1)^9.
\]
But its Hasse derivative of order 11 is nonzero at both roots:
\[
F^{[11]}(0)=(-1)^9=2,\qquad
F^{[11]}(1)=\binom{11}{2}=55=1
\quad(\bmod 3).
\]
Thus it is not Hasse-CA, and all six profiles are impossible.

The remaining profile is
\[
(1,1,2,5,5,6).
\]
It has three p=3-compatible block patterns, of which one is eliminated and two survive.

- The pattern \((9,11)\), with the centroid in the 11-block, gives \(X^{11}(X-1)^9\) and is eliminated by the order-11 Hasse derivative, as above.
- The pattern \((2,18)\), with the centroid in the 2-block, gives \(X^2(X-1)^{18}\). This is Hasse-CA: for every \(1\le k<20\), at least one of \(\binom2k,\binom{18}k\) vanishes modulo 3.
- The pattern \((1,9,10)\), with the centroid in the 9-block and the other roots at opposite residues, gives
  \[
  F(X)=X^9(X-1)(X+1)^{10}\quad\text{over }\mathbb F_3.
  \]
  This polynomial is also Hasse-CA. A direct check of all orders gives the following common-root choices:
  
  | Hasse order \(k\) | A common root |
  |---|---|
  | 1, 2 | 0 |
  | 3–8 | every root (the derivative is zero) |
  | 9 | 1 |
  | 10 | 0 |
  | 11 | 1 |
  | 12–17 | every root (the derivative is zero) |
  | 18 | 1 |
  | 19 | 0 |

Thus the p=3 sieve eliminates the first six multiplicity profiles and the \((9,11)\) pattern in the seventh, but it leaves **two** distinct residue configurations for \((1,1,2,5,5,6)\). The new Lean theorem `p3_three_block_1_9_10_is_hasseCA` checks every proper positive Hasse derivative of the three-block polynomial over \(\mathbb F_3\). This is a modular survivor, not a characteristic-zero counterexample.

Run:
```bash
python3 research/casas-alvero/degree20_six_root_p3_centroid_sieve.py
```


## Lean certificate

The finite partition step is also formalized in
`Degree20P3CentroidSieve.lean`. The kernel-checked theorems:
- enumerate every set partition of the six labelled multiplicities;
- verify that no admissible partition has three or more nonzero non-centroid coefficients, so the zero/one/two-coefficient feasibility test is exhaustive here;
- classify the exact block patterns for each of the seven p=17 profiles;
- check the order-11 endpoint values for (X^{11}(X-1)^9), and all proper endpoint Hasse checks for (X^2(X-1)^{18}).

The theorem is a finite arithmetic certificate conditional on the p=17 profile list. The proof that the characteristic-zero counterexample transfers to the required characteristic-three residue model is not formalized in this file.


The Lean certificate now also checks the generator itself: it returns exactly
203 objects, has no duplicate block-list representations, and every output
has nonempty blocks whose flattened labels sort to exactly
`[0,1,2,3,4,5]`. Thus the finite computation covers the complete set of
partitions of the six labelled multiplicities, rather than just validating
the profiles that happened to be generated. The file prints the axioms for
these three enumeration theorems as well as for the sieve results.
