# Boundary-root Appell reduction of the unrestricted witness system

**Status:** Exact all-degree reformulation using one boundary root. It exposes a single Appell chain whose every member in the high-order window must meet the same interior-root factor. It is not yet a contradiction.

## Setup

Let \(f\in\mathbb C[X]\) be monic, nontrivial and Casas–Alvero, of degree \(n\), with distinct roots \(a_i\) of multiplicities \(m_i\). Set
\[
M=\max_i m_i,\qquad \delta=n-M.
\]
Choose any extreme root \(\alpha\) of the convex hull of the roots, and translate \(X\mapsto X+\alpha\), so that \(\alpha=0\). Write \(m=m_\alpha\) and \(N=n-m\), so \(N\ge\delta\). Then
\[
f(X)=X^m\Phi(X),\qquad \deg\Phi=N,\quad \Phi(0)\ne0.
\]
The convex-hull witness lemma in the repository says that a derivative of order at least \(M\) cannot vanish at a boundary root. Consequently every witness for the high-order window
\[
f^{(n-1)},f^{(n-2)},\ldots,f^{(M)}
\]
is a nonzero interior root of \(f\).

## The common Appell chain

There are unique coefficients \(b_0,\ldots,b_N\) with \(b_0=1\) such that
\[
f(X)=\sum_{j=0}^{N}\binom nj b_j X^{n-j}.
\tag{1}
\]
For \(0\le k\le N\), define the monic degree-\(k\) polynomial
\[
P_k(X)=\sum_{j=0}^{k}\binom kj b_jX^{k-j}.
\tag{2}
\]
A direct binomial identity gives
\[
\boxed{\displaystyle P_k(X)=\frac{f^{[n-k]}(X)}{\binom nk},}
\tag{3}
\]
where \(f^{[q]}\) denotes the \(q\)-th Hasse derivative. Thus the CA condition on the high-order window is exactly
\[
\boxed{\gcd(P_k,\Psi)\ne1\qquad(1\le k\le\delta),}
\tag{4}
\]
where
\[
\Psi(X)=\prod_{\substack{\beta\text{ an interior}\\\text{distinct root of }f}}
(X-(\beta-\alpha))^{m_\beta}.
\]
The polynomial \(\Psi\) has only the interior roots as its zero set; boundary roots other than \(\alpha\) are deliberately omitted. Every common root in (4) is nonzero because \(\alpha\) is a boundary root and cannot witness these derivatives.

The family \(P_k\) is one Appell sequence:
\[
\boxed{P_0=1,\qquad P_{k+1}'=(k+1)P_k.}
\tag{5}
\]
In particular \(P_1(X)=X+b_1\). Its unique root is the centroid
\[
c=-b_1=\frac1n\sum_i m_i(a_i-\alpha),
\]
and the \(k=1\) CA condition says \(c\) itself is a root of \(f\), as expected.

There is also a compact exponential-generating-function description. If
\[
A(t)=\sum_{j=0}^{N}b_j\frac{t^j}{j!},
\]
then
\[
\boxed{P_k(X)=k!\,[t^k]\big(A(t)e^{Xt}\big).}
\tag{6}
\]
Equivalently, \(f=A(D)X^n\), where \(D=d/dX\).

## A nonvanishing prefix from the boundary choice

For every \(1\le k\le\delta\), the derivative order \(n-k\) is at least \(M\). Since \(\alpha=0\) is a boundary root, the convex-hull witness lemma gives
\[
f^{[n-k]}(0)\ne0.
\]
By (3),
\[
\boxed{b_k=P_k(0)\ne0\qquad(1\le k\le\delta).}
\tag{7}
\]
Thus the high-order witness word cannot use the anchor \(0\); every \(P_k\) must meet the same nonzero interior-root set. This is stronger and cleaner than anchoring at a maximum-multiplicity root, which may itself be interior and may witness some high derivatives.

The full factor \(\Phi=f/X^m\) has coefficients
\[
\Phi(X)=\sum_{j=0}^{N}\binom nj b_jX^{N-j};
\]
in (2) only the prefix \(b_0,\ldots,b_\delta\) is used. The interior factor \(\Psi\) divides \(\Phi\), and its distinct-root count is the number \(t\) of interior root labels. The convex-hull geometry gives \(2\le t\le r-2\).

## Exact reduction of the remaining gap

A proof of the unrestricted conjecture would follow from a theorem ruling out the following coupled configuration:

- a monic polynomial \(\Psi\) whose roots are distinct nonzero interior nodes with positive integer multiplicities;
- a polynomial \(\Phi\) divisible by \(\Psi\), with \(f=X^m\Phi\) and \(\deg f=n\);
- the coefficients \(b_j\) extracted from \(f\) by (1), with \(b_1,\ldots,b_\delta\ne0\);
- the Appell family (2), for which every \(P_k\), \(1\le k\le\delta\), has a root in the fixed root set of \(\Psi\).

The witness assignment can be written as a word \(w_1,\ldots,w_\delta\) in the distinct roots of \(\Psi\), with
\[
P_k(w_k)=0,\qquad
b_k=-\sum_{j<k}\binom kj b_jw_k^{\,k-j}.
\tag{8}
\]
Unlike the two-label Pascal reduction, the alphabet may have \(t\) symbols, and the unknown nodes are complex. The common-Appell formulation records the coupling between all derivative orders without treating the root-centred coefficient sequences as independent.

The repository's all-degree sparse Taylor capacity lemma gives, for a root \(\beta\) assigned the index set \(K_\beta=\{k:w_k=\beta-\alpha\}\),
\[
m_\beta+|K_\beta|\le\delta.
\]
Summing these individual capacities does not bound \(t\) independently of \(r\). The Appell relations (5) and common divisor condition (4) are the additional global structure that a stronger argument must exploit.

No assertion that an arbitrary Appell sequence has this property is made: the coefficient vector of the sequence is coupled to the root factorization \(f=X^m\Phi\), and \(\Psi\mid\Phi\). The reduction is exact, but it has not yet yielded a root-count-independent inequality or an unconditional contradiction.


## Stress test: why the Appell property alone is insufficient

A tempting but false intermediate lemma is that a nontrivial Appell chain with \(b_1,\ldots,b_\delta\ne0\) cannot have every \(P_k\) vanish at one fixed nonzero point. For any \(c\ne0\), choose
\[
b_j=(-c)^j\qquad(0\le j\le N).
\]
Then
\[
P_k(X)=(X-c)^k
\]
for every \(k\le N\), so all members have the same nonzero root \(c\). But the associated polynomial is
\[
f(X)=X^m\sum_{j=0}^{N}\binom nj(-c)^jX^{N-j},
\qquad N=n-m<n,
\]
and
\[
\Phi(c)=c^N\sum_{j=0}^{N}(-1)^j\binom nj
=(-1)^N c^N\binom{n-1}{N}\ne0.
\]
Thus \(c\) is not a root of \(f\), and cannot be a Casas–Alvero witness. The common-root condition (4) must be used together with the divisibility \(\Psi\mid\Phi\); discarding that coupling makes the proposed Appell no-go false.

For a small exact instance, \(n=5,m=2,N=3,c=1\) gives
\[
f(X)=X^2(X^3-5X^2+10X-10),\qquad P_k(X)=(X-1)^k
\quad(1\le k\le3),
\]
while \(\Phi(1)=-4\). This is a counterexample to the overstrong Appell-only lemma, not a CA counterexample.
