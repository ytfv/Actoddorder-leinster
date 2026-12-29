# Two-interior witness-word obstruction: exact finite census

**Status: partial attack only.** This note gives an exact reduction and a reproducible finite computation. The unrestricted Casas–Alvero conjecture remains open. The proposed all-degree gcd lemma below is **not proved** and must not be used as a theorem.

## 1. Geometric reduction if there are exactly two interior root labels

Let \(f\) be a nontrivial monic characteristic-zero Casas–Alvero polynomial of degree \(n\). Write \(M\) for the maximum root multiplicity and \(\delta=n-M\).

The branch already establishes that every nontrivial CA polynomial has at least two distinct root labels in the relative interior of the convex hull. It also establishes the pairwise Pascal-witness inequality
\[
u+v+|K_a|+|K_b|\le n
\]
for any two interior labels \(a,b\), where \(u,v\) are their multiplicities and \(K_a,K_b\) are the assigned high-derivative witness indices. If there are exactly two interior labels, then \(K_a\sqcup K_b=\{1,\ldots,\delta\}\), so \(u+v\le M\). Consequently no maximum-multiplicity root is interior: at least one maximum-multiplicity root lies on the convex-hull boundary.

Choose such a maximum root as \(0\). The unique root of \(f^{(n-1)}\) is the centroid, and the CA condition makes it a root of \(f\). It is an interior root label; choose it as \(1\) by scaling. Let the other interior root be \(t\), so \(t\ne0,1\).

The boundary-witness lemma forces every common root of \(f\) and \(f^{(n-k)}\), for \(1\le k\le\delta\), to be one of these two interior labels. Thus there is a binary witness word
\[
w_1=1,\qquad w_k\in\{1,t\}\quad(2\le k\le\delta).
\]
This reduction uses only the branch's already-recorded geometric lemmas. It does not assume that \(t\) witnesses a derivative; all words, including the all-\(1\) word, are covered below.

## 2. Correct normalized coefficient system

Write
\[
f(X)=\sum_{j=0}^{\delta}\binom nj b_j X^{n-j},
\qquad b_0=1.
\]
The omitted higher-index terms are zero because \(X=0\) has multiplicity at least \(M=n-\delta\). The normalized Hasse derivative of complementary degree \(k\) is
\[
F_k(X):=\frac{f^{[n-k]}(X)}{\binom nk}
      =\sum_{j=0}^{k}\binom kj b_jX^{k-j}.
\]
Here \(f^{[q]}\) denotes the Hasse derivative. In particular \(F_1(X)=X+b_1\), so the centroid normalization \(w_1=1\) gives \(b_1=-1\).

For each \(k\), the selected witness condition \(F_k(w_k)=0\) is equivalent to the exact triangular recurrence
\[
b_k=-\sum_{j=0}^{k-1}\binom kj b_jw_k^{k-j}.
\tag{1}
\]
The distinction between \(b_j\) and the actual coefficient of \(X^{n-j}\), namely \(\binom njb_j\), is essential. Dropping the latter binomial factor in the final polynomial gives false apparent examples.

Since \(0\) is a root of multiplicity at least \(M\), factor
\[
f(X)=X^M\Phi(X),\qquad
\Phi(X)=\sum_{j=0}^{\delta}\binom nj b_jX^{\delta-j},
\quad n=M+\delta.
\]
The two remaining root labels force
\[
\Phi(1)=0,\qquad \Phi(t)=0.
\tag{2}
\]

## 3. Exact finite calculation

The checker two_interior_witness_word_census.py constructs (1) over \(\mathbb Z[T]\), forms the two exact polynomials \(\Phi(1)\) and \(\Phi(T)\) over \(\mathbb Q[T]\), verifies every recurrence identity, and computes their polynomial gcd with SymPy 1.14.0. It uses no floating-point arithmetic.

For \(2\le\delta\le12\) and \(2\le M\le20\), it exhausts every one of the \(2^{\delta-1}\) binary witness words. In every case
\[
\gcd_{\mathbb Q[T]}(\Phi(1),\Phi(T))=1.
\]
The exact case counts are:

| \(\delta\) | \(M\)-values | words per \(M\) | total gcd checks |
|---:|---:|---:|---:|
| 2 | 2–20 | 2 | 38 |
| 3 | 2–20 | 4 | 76 |
| 4 | 2–20 | 8 | 152 |
| 5 | 2–20 | 16 | 304 |
| 6 | 2–20 | 32 | 608 |
| 7 | 2–20 | 64 | 1,216 |
| 8 | 2–20 | 128 | 2,432 |
| 9 | 2–20 | 256 | 4,864 |
| 10 | 2–20 | 512 | 9,728 |
| 11 | 2–20 | 1,024 | 19,456 |
| 12 | 2–20 | 2,048 | 38,912 |
| **Total** | | | **77,786** |

Additional exact sweeps using the same recurrence and rational polynomial gcd:
- \(\delta=13,\ 2\le M\le20\): 77,824 words, all gcds \(1\).
- \(\delta=14,\ 2\le M\le10\): 73,728 words, all gcds \(1\).
- \(\delta=15,\ 2\le M\le6\): 81,920 words, all gcds \(1\).

A common complex zero of two rational polynomials would be algebraic over \(\mathbb Q\), and its minimal polynomial would divide their \(\mathbb Q[T]\)-gcd. Thus gcd \(1\) genuinely excludes every complex \(t\) in each checked case, not just rational or real values. The script's standard run is wired into a separate GitHub Actions workflow. The additional ranges can be reproduced by selecting a single \(\delta\)-slice with the documented CLI flags.

## 4. A normalization hostile test

If one mistakenly treats the \(b_j\) as the literal quotient coefficients, rather than multiplying by \(\binom nj\), false candidates appear. For example, the all-centroid recurrence gives \(b_j=(-1)^j\). The actual quotient satisfies
\[
\Phi(1)=\sum_{j=0}^{\delta}(-1)^j\binom nj
       =(-1)^\delta\binom{n-1}{\delta}\ne0
\]
for \(n=M+\delta\) and \(M\ge1\). Therefore a polynomial model obtained by dropping the binomial factors is not a Casas–Alvero candidate. The checker retains the factors throughout.

## 5. Exact remaining obstacle

The natural all-degree lemma suggested by the computation is:

> For every \(M\ge2\), \(\delta\ge2\), and every word \(w_2,\ldots,w_\delta\in\{1,T\}\), define \(b_0=1\), \(b_1=-1\), and define \(b_k\) by (1). With \(n=M+\delta\), let \(\Phi(X)=\sum_{j=0}^{\delta}\binom njb_jX^{\delta-j}\). Then \(\gcd_{\mathbb Q[T]}(\Phi(1),\Phi(T))=1\).

This statement is a **conjectural lemma**, supported only by the finite exact census above. No proof for arbitrary \(\delta,M\) is known here. A proof would exclude the exactly-two-interior-label branch, but would still leave the case of three or more interior labels. A counterexample to the gcd lemma would only be a witness-word algebraic model, not automatically a Casas–Alvero polynomial: the remaining root multiplicities, all lower derivative orders, and convex-hull incidence conditions would still have to be checked.

The present contribution therefore narrows the general geometric attack to a concrete, exact algebraic obstruction and supplies a reproducible finite certificate, but does **not** solve the unrestricted conjecture.

## 6. Formalization status

TwoInteriorWitnessWord.lean proves the triangular recurrence from the normalized Hasse-witness equation and formally derives \(b_1=-1\) from the centroid normalization. It uses no sorry and introduces no axioms. The broader root-factorization and complementary Hasse-coefficient bridge is already represented in TaylorCoeff.lean; the all-degree gcd lemma and the finite SymPy gcd computations are not claimed to be Lean-proved.
