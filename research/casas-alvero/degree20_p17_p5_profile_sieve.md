# Deriving the seven degree-20 six-root profiles from the p=5 and p=17 reductions

**Result.** The seven profiles supplied to \`Degree20P3CentroidSieve.lean\` can be derived by an exhaustive exact p=5/p=17 residue-partition calculation. They need not be treated as an unexplained external list.

## Hypotheses and scope

Work in the degree-20 stratum with exactly six distinct roots. Use the already recorded facts that:

1. the centroid (the unique root of the order-19 Hasse derivative) is a simple root;
2. every root multiplicity is at most \(6\);
3. the p=5 transfer gives one of the three degree-four Hasse-CA polynomials \(U_1,U_2,U_3\) in \`degree20_p5_low_multiplicity.md\`;
4. the p=17 coefficient-vanishing and integral-reduction lemmas in \`Leinster/CasasAlvero/ModularSupport.lean\) apply.

This is a conditional six-root classification. It is not a proof of the degree-20 case: five-root and any other degree/root-count strata remain separate obligations, and the cited multiplicity cap and p-adic transfer are still external inputs.

## The p=5 filter

The three quartics have root multiplicities \((1,2,1)\), \((1,1,2)\), and \((2,1,1)\). Under \(X\mapsto X^5\), their three residue blocks in degree 20 therefore have total multiplicities \((5,10,5)\), up to ordering. The chosen simple centroid root lies in one of those blocks.

There are exactly 19 nondecreasing six-part partitions of 20 with largest part at most 6 and at least one part equal to 1. We label one such simple root \(C\) by 0 and enumerate all 203 set partitions of the six labels. Requiring the three p=5 block masses to be \(5,5,10\) leaves 13 multiplicity profiles.

## The p=17 filter, including extension-field completeness

For a residue block of total multiplicity \(s\), translate its residue to zero. The coefficient of \(X^s\) is nonzero because the block is exactly the set of roots with that residue. The coefficient-vanishing theorem and Lucas' theorem therefore require
\[
\binom{20}{s}\not\equiv0\pmod {17}.
\]
The exact allowed positive block masses are
\[
\{1,2,3,17,18,19,20\}.
\]

For each of the 13 p=5-compatible profiles, we enumerate every labelled partition into p=17 residue blocks satisfying this mass condition. The distinguished block contains \(C\) and is placed at residue 0. If the other blocks have masses \(w_i\) and distinct nonzero residues \(\beta_i\), the order-19 centroid equation is
\[
\sum_i w_i\beta_i=0\quad\text{in characteristic }17.
\]

This is solved algebraically, not by searching only in \(\mathbb F_{17}\):

- One nonzero coefficient is impossible.
- With two nonzero coefficients \(a,b\), a solution with distinct nonzero residues exists exactly when \(a+b\ne0\); if \(a+b=0\), the equation forces the two residues to coincide.
- If three or more coefficients are nonzero, distinct solutions can in general exist over the algebraic closure. The exhaustive p=5-filtered census finds no such case.
- A zero coefficient corresponds to a block of mass 17. The census also finds no free zero-coefficient block alongside two active blocks. The only all-zero case has one non-centroid block of mass 17.

Thus no unexamined extension-field family is discarded. All centroid-solvable configurations in this census have coordinates forced into \(\mathbb F_{17}\), up to the harmless scaling that sets one nonzero residue to 1.

Exactly three residue-polynomial shapes occur:

| Model | Residue polynomial | Hasse-CA status |
|---|---|---|
| A | \(X^3(X-1)^{17}\) | Every proper Hasse derivative has a root among \(0,1\). |
| B | \(X^{17}(X-15)(X-1)^2\) | Every proper Hasse derivative has a root among \(0,15,1\). |
| C | \(X(X-1)^{18}(X-16)\) | Fails at Hasse order 18: none of its three residue roots is a root of \(H^{[18]}\). |

The model counts, over the 13 p=5-compatible profiles, are 9 of type A, 1 of type B and 5 of type C. Model C is therefore rejected. Two further p=5-compatible profiles have no p=17 centroid-compatible partition at all.

## Output: the seven profiles

The surviving multiplicity profiles are exactly
\[
\begin{aligned}
&(1,1,2,5,5,6),\\
&(1,2,2,4,5,6),\\
&(1,2,2,5,5,5),\\
&(1,2,3,3,5,6),\\
&(1,2,3,4,4,6),\\
&(1,2,3,4,5,5),\\
&(1,2,4,4,4,5).
\end{aligned}
\]
This is exactly the list currently called \`p17SixRootProfiles\` in \`Degree20P3CentroidSieve.lean\`. The p=3 Lean sieve can therefore consume a list that is independently regenerated from the p=5/p=17 hypotheses, rather than relying on a bare seven-profile assertion.

## Reproduction

Run:

~~~sh
python research/casas-alvero/degree20_p17_p5_profile_sieve.py
cd research/casas-alvero
python -m unittest -v test_degree20_p17_p5_profile_sieve.py
~~~

The program uses only Python's standard library and exact integer arithmetic. It checks all 19 profiles, all 203 labelled partitions, all p=5-compatible profiles, the complete p=17 centroid classification, and all 19 Hasse orders of the three forced residue models.

## Remaining dependencies

This closes only the finite profile-list gap in the six-distinct-root branch. It does not formalize the external multiplicity cap or the p-adic transfer in Lean, does not settle the five-distinct-root branch, and does not prove the unrestricted Casas–Alvero conjecture.
