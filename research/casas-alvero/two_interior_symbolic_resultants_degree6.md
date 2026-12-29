# Symbolic resultant exclusion for two interior labels, deficiencies 2--6

**Status:** exact computer-assisted theorem for the exactly-two-interior-label branch in deficiencies \(2\le\delta\le6\), uniformly in the degree. This is not an unrestricted proof.

## Reduction being certified

Assume a nontrivial complex Casas--Alvero polynomial has exactly two distinct labels in the relative interior of the convex hull. Let \(M\) be its maximum root multiplicity and \(\delta=n-M\).

The existing pairwise Pascal-witness inequality gives \(u+v\le M\) for the two interior labels, because their high-derivative witness sets partition \(\{1,\ldots,\delta\}\). Neither interior label can therefore have multiplicity \(M\), so a maximum-multiplicity root lies on the boundary. Translate this root to \(0\).

The unique root of \(f^{(n-1)}\) is the weighted centroid, and the Casas--Alvero condition makes it a root of \(f\). Since the centroid is a strictly positive weighted average of the distinct root labels, it lies in the relative interior. Scale it to \(1\); write the second interior label as \(t\ne0,1\).

The boundary-witness lemma forces every witness of \(f^{(n-k)}\), \(1\le k\le\delta\), to be either \(1\) or \(t\). This yields a binary witness word \(w_1=1\), \(w_k\in\{1,t\}\) for \(2\le k\le\delta\).

## Correct coefficient recurrence and resultant

Write
\[
f(X)=\sum_{j=0}^{\delta}\binom{n}{j}b_jX^{n-j},
\qquad b_0=1,\quad n=M+\delta.
\]
The normalized complementary Hasse derivative is
\[
F_k(X)=\sum_{j=0}^{k}\binom{k}{j}b_jX^{k-j}.
\]
For each chosen witness \(w_k\), the equation \(F_k(w_k)=0\) gives
\[
b_k=-\sum_{j=0}^{k-1}\binom{k}{j}b_jw_k^{k-j}.
\tag{1}
\]
The quotient after removing \(X^M\) is
\[
\Phi(X)=\sum_{j=0}^{\delta}\binom{M+\delta}{j}b_jX^{\delta-j}.
\]
Because \(1,t\) are roots of \(f\), \(\Phi(1)=\Phi(t)=0\).

For a fixed binary word \(W\), recurrence (1) builds \(b_j(T)\in\mathbb Z[T]\). Define
\[
R_{\delta,W}(M)
=\operatorname{Res}_T\bigl(\Phi(1),\Phi(T)\bigr)
\in\mathbb Q[M].
\]
A common complex parameter \(t\) would force \(R_{\delta,W}(M)=0\).

The checker computes every \(R_{\delta,W}\) exactly, factors it over \(\mathbb Q\), and checks each factor:
- An irreducible factor of degree greater than one has no rational root, hence no integer root.
- Each linear factor has its unique rational root checked exactly; none is an integer at least \(2\).

It follows that no resultant vanishes at an integer \(M\ge2\), so no common complex \(t\) exists in any checked word.

## Exact symbolic census

Run the command
    python research/casas-alvero/two_interior_witness_word_symbolic_resultants.py
using SymPy 1.14.0. The output is:

| \(\delta\) | Binary words | Irreducible factors across all resultants | Linear factors | Maximum factor degree in \(M\) |
|---:|---:|---:|---:|---:|
| 2 | 2 | 5 | 4 | 2 |
| 3 | 4 | 15 | 12 | 6 |
| 4 | 8 | 40 | 33 | 12 |
| 5 | 16 | 99 | 83 | 20 |
| 6 | 32 | 234 | 198 | 30 |
| **Total** | **62** | **393** | **330** | |

All 62 resultants are nonzero at every integer \(M\ge2\). This is stronger than checking a finite interval of \(M\): the maximum multiplicity is an indeterminate throughout each resultant calculation.

The computation uses no floating-point approximations. It is an exact factorization/rational-root certificate, reproducible from the script. The Lean file TwoInteriorWitnessWord.lean formalizes the triangular coefficient recurrence and centroid normalization; it does not formalize the symbolic resultant calculations.

## Consequence and limitation

The exactly-two-interior-label branch is excluded whenever \(2\le\delta\le6\), with no upper bound on the degree. The earlier finite census also checks the candidate gcd lemma for larger deficiencies over finite ranges of \(M\), but those checks do not extend the uniform-in-\(M\) result.

The all-degree two-label gcd lemma remains open for \(\delta\ge7\). Moreover, this argument does not handle three or more distinct interior root labels, where the witness alphabet is no longer binary. Thus it is a genuine structural reduction but not a proof of the unrestricted Casas--Alvero conjecture.

A local symbolic run for \(\delta=7\) exceeded the available computation limit; no \(\delta=7\) claim is made.
