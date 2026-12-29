# Two-interior-root branch: Birkhoff tail and endpoint-integral reduction

**Status:** An unconditional all-degree reduction for the branch with exactly two distinct root labels in the relative interior of the convex hull; an exact finite audit; one explicit all-parameter coprimality lemma remains open. This is not a proof of the unrestricted Casas--Alvero conjecture, and no counterexample is claimed.

This checkpoint is on the isolated branch
`research/casas-alvero-birkhoff-interpolation`. It does not modify the shared research branch or any existing file.

## 1. Setup and the high-derivative tail

Let (P\in\mathbb C[X]) be a hypothetical nontrivial monic Casas--Alvero polynomial of degree (n\). Let (M\) be its maximum root multiplicity and put
[
\delta=n-M.
]
A nontrivial CA polynomial has (M\ge2) and (\delta\ge1).

The order-((n-1)) derivative has its unique zero at the centroid of the roots counted with multiplicity. The CA property therefore makes the centroid a root. Translate it to (0). Suppose, for this reduction, that exactly two distinct root labels lie in the relative interior of the convex hull. By a nonzero complex scaling, write them as (0) and (1).

The pairwise Pascal obstruction recorded in `pairwise_pascal_witness_obstruction.md` implies that neither of these two interior roots can have maximum multiplicity: applying its inequality to the two interior labels gives (m_0+m_1\le M). Thus a root \(\alpha\) of multiplicity (M) is a boundary root and is distinct from (0,1).

The convex-hull witness lemma in the current research checkpoints says that a boundary root cannot witness a derivative of order (q\ge M). Consequently, for every
[
q=M,M+1,\ldots,n-1,
]
the CA witness must be one of (0,1). Choose a binary word
[
\epsilon=(\epsilon_0,\ldots,\epsilon_{\delta-1})\in\{0,1\}^{\delta}
]
so that
[
P^{(M+\ell)}(\epsilon_\ell)=0
\qquad(0\le\ell<\delta).
\tag{1}
]
Here the ordinary and Hasse derivative conditions are equivalent because the characteristic is zero. The final entry is forced:
[
\epsilon_{\delta-1}=0,
]
since (P^{(n-1)}(X)=n!X) in centered monic coordinates.

Set (g=P^{(M)}). It has degree \(\delta\) and leading coefficient (n!/\delta!\). Normalize its leading coefficient to one:
[
g_\epsilon(X)=\sum_{j=0}^{\delta}c_jX^j,\qquad c_\delta=1.
]
For (\ell<\delta\), equation (1) is triangular in the coefficients. If \(\epsilon_\ell=0\), it gives (c_\ell=0\). If \(\epsilon_\ell=1\), divide (g_\epsilon^{(\ell)}(1)=0\) by \(\ell!\) to obtain
[
\boxed{
c_\ell=
\begin{cases}
0,&\epsilon_\ell=0,\\[2mm]
-\displaystyle\sum_{j=\ell+1}^{\delta}\binom{j}{\ell}c_j,
  &\epsilon_\ell=1.
\end{cases}}
\tag{2}
]
Descending from \(\ell=\delta-1\) to zero proves that (g_\epsilon\) is uniquely determined by the word, and all its coefficients are rational. The original derivative is
[
P^{(M)}=\frac{n!}{\delta!}g_\epsilon.
]
This is the two-endpoint Birkhoff interpolation polynomial attached to the word.

The all-degree centroid-plus-one-witness theorem in `centroid_two_label_obstruction.md` also shows that the word cannot be all zero: otherwise, choosing \(\alpha\) for the low derivative orders (1,\ldots,M-1\) and (0\) for all high orders would give a complete witness assignment using only two root labels. Thus, in the exactly-two-interior-root branch, at least one \(\epsilon_\ell=1\).

## 2. A further unconditional property: no derivative has a root inside the interval

For every endpoint word and every \(0\le\ell<\delta\),
[
g_\epsilon^{(\ell)}(x)\ne0\qquad(0<x<1).
\tag{3}
]
Indeed, suppose (g_\epsilon^{(\ell)}) had a zero (u\in(0,1)). It also has its prescribed endpoint zero \(\epsilon_\ell\). Rolle's theorem gives a zero of (g_\epsilon^{(\ell+1)}) strictly between (u) and that endpoint. This is again in ((0,1)). Since the next derivative has its own prescribed endpoint zero, the argument iterates. At the final stage (g_\epsilon^{(\delta-1)}), which is a nonzero linear polynomial, would have both an interior zero and its prescribed endpoint zero. Contradiction.

In particular, each real polynomial (g_\epsilon^{(\ell)}) has a strict constant sign on ((0,1)). This is an all-degree theorem; the exact Sturm checks below are only a regression of the endpoint indexing and recurrence.

## 3. The two endpoint-integral equations

The root \(\alpha\) of multiplicity (M\) satisfies
[
P^{(j)}(\alpha)=0\qquad(0\le j<M).
]
The unique polynomial with this (M\)-jet and (M\)-th derivative
\((n!/\delta!)g_\epsilon\) is
[
P(X)=
\frac{n!}{\delta!(M-1)!}
\int_{\alpha}^{X}(X-t)^{M-1}g_\epsilon(t)\,dt.
\tag{4}
]
This integral is a polynomial antiderivative, not a path-dependent analytic integral. Its leading coefficient is one.

Since (P(0)=P(1)=0), substituting these endpoints into (4) gives
[
A_{M,\epsilon}(\alpha)=0,\qquad
B_{M,\epsilon}(\alpha)=0,
\tag{5}
]
where
[
A_{M,\epsilon}(X)=\int_0^X t^{M-1}g_\epsilon(t)\,dt,
\qquad
B_{M,\epsilon}(X)=\int_X^1(1-t)^{M-1}g_\epsilon(t)\,dt.
\]
Write (A=X^M\bar A) and (B=(1-X)^M\bar B). If \(\alpha\notin\{0,1\}\), equation (5) is equivalent to
[
\bar A_{M,\epsilon}(\alpha)=
\bar B_{M,\epsilon}(\alpha)=0.
\tag{6}
]

There are compact coefficient formulas. With
[
g_\epsilon(X)=\sum_{j=0}^{\delta}c_jX^j,qquad
g_\epsilon^{[r]}(1)=\sum_{j=r}^{\delta}\binom{j}{r}c_j,
]
one has
[
\boxed{
\bar A_{M,\epsilon}(X)=
\sum_{j=0}^{\delta}\frac{c_j}{M+j}X^j,
\qquad
\bar B_{M,\epsilon}(X)=
\sum_{r=0}^{\delta}
\frac{(-1)^r g_\epsilon^{[r]}(1)}{M+r}(1-X)^r.
}
\tag{7}
]
Thus the obstruction is an exact gcd question over \(\mathbb Q[X]\).

## 4. Why a common zero would be an exact counterexample

The implication is stronger than a necessary condition. Fix any \(M\ge1\), \(\delta\ge1\), and binary word with \(\epsilon_{\delta-1}=0\). If the two polynomials in (6) have a common zero \(\alpha\notin\{0,1\}\), define (P\) by (4). Then:

- (P\) is monic of degree (n=M+\delta\);
- (P\) has a root of multiplicity at least (M\) at \(\alpha\);
- equation (6) gives the two additional roots (0,1\);
- for (1\le q<M\), (P^{(q)}(\alpha)=0\);
- for (q=M+\ell\), equation (1) gives (P^{(q)}(\epsilon_\ell)=0\), and \(\epsilon_\ell\in\{0,1\}\) is a root of (P\).

So every derivative of order (1,\ldots,n-1\) shares a root with (P\). Since (0,1,\alpha\) are distinct, this is a nontrivial characteristic-zero Casas--Alvero polynomial: an exact counterexample to the conjecture.

Consequently, any actual counterexample would force a nonconstant common factor in one of these explicit pairs. The universal coprimality statement below is a sufficient exclusion of this entire three-anchor witness pattern, and in particular of the exactly-two-interior-root branch.

## 5. The remaining conjectural lemma

> **Endpoint-integral coprimality conjecture.** For every (M\ge1), every \(\delta\ge1\), and every binary word \(\epsilon\in\{0,1\}^{\delta}\) with \(\epsilon_{\delta-1}=0\) and at least one entry equal to (1\), the polynomials
> [
> \bar A_{M,\epsilon},\quad \bar B_{M,\epsilon}
> ]
> in (7) are coprime in \(\mathbb Q[X]\).

This is **not proved**. It must not be used as a theorem. For the all-zero word, (g_\epsilon=X^\delta), so \(\bar A\) is a nonzero multiple of (X^\delta\), while
[
\bar B(0)=\int_0^1(1-t)^{M-1}t^\delta\,dt
=\frac{(M-1)!\,\delta!}{(M+\delta)!}\ne0.
]
That word is therefore coprime by inspection and is not part of the conjectural cases.

The finite computation is encouraging but not a proof:

- For \(\delta=2,\ldots,11\), \(M=1,\ldots,15\), and every nonzero binary word with final entry zero, exact gcds over \(\mathbb Q[X]\) found no common factor: **30,540 pairs checked**.
- For every word with final entry zero through \(\delta=10\), exact Sturm computations checked every derivative of (g_\epsilon\): **1,023 words and 9,217 derivative checks**. No derivative had a root in ((0,1)), in agreement with the Rolle proof of (3).

Run the reproducible audit with:
```sh
python3 research/casas-alvero/two_point_birkhoff_audit.py
```
It requires `sympy==1.14.0`. The script uses rational coefficients and exact Sturm/gcd algorithms; it uses no floating-point root approximations.

## 6. Lean certificate and exact scope

`TwoPointBirkhoff.lean` proves the general algebraic kernel statement: a nonzero polynomial of degree below \(\delta\) cannot have its Hasse derivative of every order (0,\ldots,\delta-1\) vanish at an arbitrary order-dependent point. This gives the nonsingularity/uniqueness core without assumptions on the interpolation nodes. Its `#print axioms` declarations expose dependencies. The file contains no `sorry` and introduces no axioms.

The Lean file does not formalize the convex-hull witness lemma, the Rolle argument, or the endpoint-integral coprimality conjecture. The Python finite audit does not prove that conjecture either.

## 7. Precise remaining obstacle

This attack substantially compresses the exactly-two-interior-root case: after selecting the maximum-multiplicity root, the high derivative tail is one of (2^{\delta-1}) rational Birkhoff polynomials, and the remaining root is forced to be a common zero of the two explicit degree-at-most-\(\delta\) endpoint moment polynomials.

The missing step is an all-\(\delta\), all-\(M\) proof that the two reduced moment polynomials are coprime (or, more narrowly, that they have no common zero compatible with the boundary-root geometry). No argument proving that claim has been found here. Configurations with three or more distinct interior root labels are also not addressed by this reduction. The unrestricted Casas--Alvero conjecture therefore remains open in this work; no full proof or counterexample is claimed.


## 8. Unbounded-M resultant exclusion for deficiency at most five

A supplementary symbolic resultant certificate now proves the endpoint-integral coprimality statement for every positive integer maximum multiplicity M, provided the deficiency satisfies 1 <= delta <= 8. This is an infinite family of total degrees n=M+delta, not a finite-degree sweep.

For each nonzero endpoint word with final entry zero, form

    R_{delta,epsilon}(M) = Res_X(Abar_{M,epsilon}(X), Bbar_{M,epsilon}(X)) in Q(M).

The defining coefficients have only denominators M+j with j>=0, so none vanish at a positive integer M. After clearing denominators and taking the primitive integer numerator r_{delta,epsilon}(M) in Z[M], a positive integer zero would have to divide the nonzero constant term r_{delta,epsilon}(0), by the rational-root theorem. The exact verifier enumerates every positive divisor of its absolute value and checks that none is a root. Thus every resultant is nonzero for all integer M>=1, and the two endpoint moment polynomials are coprime for all such M.

The complete word census is:

| Deficiency delta | Nonzero words | Positive divisors tested | Maximum resultant degree |
|---:|---:|---:|---:|
| 2 | 1 | 1 | 2 |
| 3 | 3 | 14 | 6 |
| 4 | 7 | 171 | 12 |
| 5 | 15 | 1,982 | 20 |
| 6 | 31 | 58,570 | 30 |
| 7 | 63 | 865,566 | 42 |
| 8 | 127 | 30,067,749 | 56 |
| **Total** | **247** | **30,994,053** | **56** |

The script `two_point_low_deficiency_resultants.py` clears a common denominator first and computes the scaled resultant fraction-free in the exact ring Z[M]. Since the common denominator is strictly positive for M>=1, this scaled resultant has the same positive-integer zero set as the desired resultant. Factors M+j (j=0,...,delta), whose roots are nonpositive, are stripped before applying the rational-root theorem. The script enumerates every positive divisor and emits SHA-256 digests of the complete primitive coefficient vectors. The all-zero word is coprime directly as explained in Section 5. No floating-point calculation is used.

**Consequence:** the exactly-two-interior-root reduction is fully excluded when delta<=8, for arbitrarily large n. This is stronger than the earlier M<=15 gcd sweep, but it is still only a bounded-deficiency result.

## 9. Updated precise remaining obstacle

For the exactly-two-interior-root branch, the endpoint-integral coprimality statement is now proved for delta<=8 and every M>=1. The unresolved cases begin at delta>=9, where the number of endpoint words grows as 2^(delta-1) and the symbolic resultant numerators become larger. The all-degree claim for arbitrary delta remains unproved. More importantly, configurations with three or more distinct interior root labels are still not covered by this two-endpoint reduction. The unrestricted Casas--Alvero conjecture therefore remains open; no full proof or counterexample is claimed.

## 10. Deficiency-seven obstruction to the resultant method

The first direct rational-function resultant implementation timed out on delta=7. Rewriting it as a denominator-cleared fraction-free resultant in Z[M] made the entire delta=7 census tractable: all 63 words were computed and certified. A subsequent symbolic-field attempt at delta=8 was interrupted by the execution time limit; no partial output from that run is used. The fraction-free method and modular divisor screen completed delta=8 as well. The next unresolved deficiency is delta=9.

## 11. Fraction-free resultant formulation

Let D_delta(M)=product_{j=0}^delta (M+j). Both D_delta*Abar and D_delta*Bbar lie in Z[M][X], and

    Res_X(D_delta*Abar, D_delta*Bbar) = D_delta(M)^(2*delta) Res_X(Abar,Bbar).

For positive M, D_delta(M) is nonzero. Thus the scaled polynomial resultant has exactly the same positive-integer zeros as the desired rational-function resultant. Its factors M+j for j=0,...,delta have only nonpositive roots, and the verifier strips all such factors before normalizing the remaining polynomial to a primitive member of Z[M]. This produces a nonzero constant term and makes the rational-root divisor test directly applicable. This avoids the large intermediate rational functions that caused the initial delta-seven timeout.

## 12. Exact modular screening at deficiency eight

For delta=8, the primitive resultant numerators have degree at most 56 and large constant terms. Enumerating and evaluating all positive divisors directly was needlessly expensive. The verifier therefore uses three fixed primes, 1009, 1013, and 1019, to evaluate each candidate divisor by modular Horner evaluation. If an integer d were a root over Z, it would necessarily evaluate to zero modulo every one of these primes. Candidates failing any one screen are therefore rigorously excluded. Every divisor surviving all three screens is then evaluated exactly over Z.

The full delta=8 sweep covered all 127 nonzero endpoint words and enumerated **30,067,749** positive divisors. Exactly one candidate survived all three modular screens; its exact integer polynomial evaluation was nonzero. Thus there is no positive integer resultant root for any delta=8 word. This is a deterministic certificate: modular arithmetic only rejects impossible roots, and every survivor receives exact evaluation.

The combined exact all-M endpoint coprimality census through delta=8 consists of **247** nonzero endpoint words and **30,994,053** positive-divisor candidates, with maximum primitive resultant degree 56. The all-zero word is handled analytically. The new script pins SymPy 1.14.0 and NumPy 2.2.6; NumPy is used only for bounded integer modular arithmetic, never floating point.