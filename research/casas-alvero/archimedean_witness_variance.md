# Rank-independent archimedean concentration of the high-derivative witness skeleton

**Status (29 December 2026).** The variance contraction and its Casas--Alvero consequences below are unconditional characteristic-zero inequalities. They are independent of the number of distinct roots. Together with the all-anchor finite-place diameter identity already recorded in \`all_anchor_witness_diameter.md\`, they give a new lower bound for the projective root-diameter height. They do **not** bound that height above and do not prove the unrestricted conjecture.

## 1. Variance contracts under differentiation

For a monic complex polynomial
\[
P(X)=\prod_{\nu=1}^{d}(X-\lambda_\nu)
\]
of degree \(d\ge2\), with roots repeated according to multiplicity, define its centroid and squared root variance by
\[
c(P)=\frac1d\sum_{\nu=1}^d\lambda_\nu,\qquad
V(P)=\sum_{\nu=1}^d|\lambda_\nu-c(P)|^2.
\]
For a nonconstant polynomial that is not monic, `c(P)` and `V(P)` mean the same quantities computed from its roots; multiplying a polynomial by a nonzero scalar does not change them. Thus `V(P')` is well-defined although (P') is not monic.

**Theorem.**
\[
\boxed{V(P')\le\frac{d-2}{d}\,V(P).}\tag{1}
\]
The derivative has degree \(d-1\) and the same centroid \(c(P)\), so the left side is computed around the same center.

### Proof by compression

Translate so that \(c(P)=0\). Let
\[
D=\operatorname{diag}(\lambda_1,\ldots,\lambda_d),\qquad
u=d^{-1/2}(1,\ldots,1)^T,\qquad
\Pi=I-uu^*.
\]
Then \(u^*Du=d^{-1}\sum_\nu\lambda_\nu=0\). Regard
\[
T=\Pi D|_{u^\perp}:u^\perp\longrightarrow u^\perp
\]
as a \((d-1)\)-dimensional compression.

In an orthonormal basis whose first vector is \(u\), the cofactor formula for the \((1,1)\)-minor gives
\[
\det(XI_{u^\perp}-T)
 =u^*\operatorname{adj}(XI-D)u
 =\frac1d\sum_{\nu=1}^d\prod_{\mu\ne\nu}(X-\lambda_\mu)
 =\frac1dP'(X).
\]
Thus the eigenvalues of \(T\), with algebraic multiplicity, are exactly the roots of \(P'\).

For any complex matrix, the sum of squared moduli of its eigenvalues is at most its squared Frobenius norm. This follows by unitary Schur triangularization: the eigenvalues are the diagonal entries of a unitarily similar upper-triangular matrix, and its squared Frobenius norm is the sum of squares of all entries. Hence
\[
V(P')\le\|T\|_F^2.
\]
The Frobenius norm is unchanged by extending \(T\) by zero on the span of \(u\), so
\[
\begin{aligned}
\|T\|_F^2
 &=\|\Pi D\Pi\|_F^2\\
 &=\operatorname{tr}(D^*\Pi D\Pi)\\
 &=\operatorname{tr}(D^*D)
   -u^*DD^*u-u^*D^*Du+|u^*Du|^2\\
 &=V(P)-\frac{V(P)}d-\frac{V(P)}d\\
 &=\frac{d-2}{d}V(P).
\end{aligned}
\]
Here \(D\) is diagonal, \(u^*Du=0\), and
\(u^*D^*Du=u^*DD^*u=d^{-1}\sum_\nu|\lambda_\nu|^2=V(P)/d\).
This proves (1). No distinctness assumption on the \(\lambda_\nu\) is used. \(\square\)

Iterating (1), and using that differentiation preserves the centroid, yields for \(1\le k\le n\):
\[
\boxed{
V\!\left(f^{(n-k)}\right)
\le \frac{k(k-1)}{n(n-1)}V(f).
}\tag{2}
\]
The product telescopes:
\(\prod_{d=k+1}^{n}(d-2)/d=k(k-1)/(n(n-1))\).
For \(k=1\), the derivative is linear and its variance is zero.

## 2. Consequence for the zero-cover witnesses

Let \(f\) be a nontrivial monic complex Casas--Alvero polynomial of degree \(n\), with distinct roots \(a_i\) of multiplicities \(m_i\), maximum multiplicity \(M=n-\delta\), and centroid \(c\). Choose a maximum-multiplicity root \(\alpha\). For each \(1\le k\le\delta\), choose a zero-cover witness \(w_k\) such that
\[
f^{[n-k]}(w_k)=0.
\]
Since ordinary and Hasse derivatives differ by a nonzero scalar in characteristic zero, \(w_k\) is also a root of \(f^{(n-k)}\). For \(k=1\), necessarily \(w_1=c\).

Write
\[
D_{\rm roots}=\max_{i,j}|a_i-a_j|.
\]
The weighted pairwise variance identity is
\[
V(f)=\sum_i m_i|a_i-c|^2
=\frac1n\sum_{i<j}m_im_j|a_i-a_j|^2.
\]
Separating the maximum-multiplicity label \(\alpha\) from the remaining total weight \(\delta\) gives
\[
\begin{aligned}
V(f)
&\le\frac1n\left(M\delta+\frac{\delta(\delta-1)}{2}\right)
       D_{\rm roots}^2\\
&=\delta\left(1-\frac{\delta+1}{2n}\right)D_{\rm roots}^2.
\end{aligned}\tag{3}
\]
Indeed, the pairs involving \(\alpha\) have total weight \(M\delta\), while the sum of pair weights among all other labels is at most \(\delta(\delta-1)/2\), since \(\sum_{i\ne\alpha}m_i^2\ge\sum_{i\ne\alpha}m_i=\delta\).

The centroid itself is close to \(\alpha\):
\[
|c-\alpha|
=\frac1n\left|\sum_{a_i\ne\alpha}m_i(a_i-\alpha)\right|
\le\frac{\delta}{n}D_{\rm roots}.\tag{4}
\]
On the other hand, (2) and (3) give, uniformly for every \(1\le k\le\delta\),
\[
\begin{aligned}
|w_k-c|^2
&\le V(f^{(n-k)})\\
&\le\frac{\delta(\delta-1)}{n(n-1)}
       \,\delta\left(1-\frac{\delta+1}{2n}\right)
       D_{\rm roots}^2.
\end{aligned}
\]
Consequently, with
\[
s_{n,\delta}
=\sqrt{\frac{\delta-1}{n-1}
                 \left(1-\frac{\delta+1}{2n}\right)},
\]
we have
\[
\boxed{
|w_k-c|\le\frac{\delta}{n}s_{n,\delta}D_{\rm roots}
\quad(1\le k\le\delta).
}\tag{5}
\]
Notice \(0\le s_{n,\delta}\le1\).

Define the maximum-multiplicity witness skeleton
\[
W_\alpha=\{\alpha,w_1,\ldots,w_\delta\}.
\]
This is a complete selected witness set: \(\alpha\) witnesses every derivative order below \(M\) by its multiplicity, and \(w_k\) witnesses order \(n-k\) for the remaining \(\delta\) orders. Equations (4)--(5) imply
\[
\begin{aligned}
|\alpha-w_k|
 &\le\frac{\delta}{n}(1+s_{n,\delta})D_{\rm roots},\\
|w_j-w_k|
 &\le\frac{2\delta}{n}s_{n,\delta}D_{\rm roots}
 \le\frac{\delta}{n}(1+s_{n,\delta})D_{\rm roots}.
\end{aligned}
\]
Therefore
\[
\boxed{
\operatorname{diam}_\infty(W_\alpha)
\le \varepsilon_{n,\delta}
       \operatorname{diam}_\infty(\mathrm{Roots}(f)),
\qquad
\varepsilon_{n,\delta}
=\frac{\delta}{n}\left(
1+\sqrt{\frac{\delta-1}{n-1}
                 \left(1-\frac{\delta+1}{2n}\right)}
\right).
}\tag{6}
\]
This estimate is independent of \(r\). In particular
\(\varepsilon_{n,\delta}\le2\delta/n\), so it is a strict contraction whenever \(\delta<n/2\), and is asymptotic to a constant multiple of \(\delta/n\) for sublinear deficiency.

The inequality applies separately at every complex embedding of a number field containing the roots and witnesses: its constant depends only on \(n,\delta\).

## 3. Combining with the finite-place witness-diameter theorem

The audited arbitrary-anchor recurrence in \`all_anchor_witness_diameter.md\` proves that, at every non-Archimedean place \(v\), the diameter of **every** complete selected witness set equals the full root diameter:
\[
D_v(W_\alpha)=D_v(\mathrm{Roots}(f)).
\]
At each Archimedean place, (6) gives
\[
D_v(W_\alpha)\le\varepsilon_{n,\delta}
                 D_v(\mathrm{Roots}(f)).
\]

By the standard algebraization step for the finite root/witness incidence system (as used in `padic_cluster_depths.md`), a hypothetical complex zero-cover has an algebraic realization with the same multiplicity profile and chosen witness incidences. Let \(K\) contain that realization's roots and selected witnesses, and use the standard normalized absolute values satisfying the product formula. For a finite set \(S\subset K\) with at least two points, define its homogeneous diameter height
\[
h_{\rm diam}(S)
=\sum_v\frac{[K_v:\mathbb Q_v]}{[K:\mathbb Q]}
       \log D_v(S).
\]
This height is nonnegative: for any distinct \(x,y\in S\),
\(D_v(S)\ge|x-y|_v\) at every place, and the weighted sum of
\(\log|x-y|_v\) is zero by the product formula.

The centroid-plus-one-witness obstruction in
\`centroid_two_label_obstruction.md\` ensures that a nontrivial CA witness skeleton has at least three distinct points, so its diameter height is defined. Since the normalized Archimedean weights sum to one, the local diameter equalities and inequalities give
\[
h_{\rm diam}(W_\alpha)
\le h_{\rm diam}(\mathrm{Roots}(f))+\log\varepsilon_{n,\delta}.
\]
Nonnegativity of the left side proves the new necessary condition
\[
\boxed{
h_{\rm diam}(\mathrm{Roots}(f))
\ge-\log\varepsilon_{n,\delta}.
}\tag{7}
\]
For example, when \(\delta<n/2\), the simpler bound
\[
h_{\rm diam}(\mathrm{Roots}(f))
\ge \log\frac{n}{2\delta}
\]
follows from \(\varepsilon_{n,\delta}\le2\delta/n\).

## 4. Why this does not close the unrestricted gap

This supplies a rank-independent Archimedean contraction of the *same marked witness skeleton* whose non-Archimedean diameter is forced to equal the full root diameter. It complements, rather than replaces, the lower comparison in \`all_anchor_witness_diameter.md\`: together the two estimates give
\[
\frac{1}{6n}D_\infty(\mathrm{Roots}(f))
\le D_\infty(W_\alpha)
\le\varepsilon_{n,\delta}D_\infty(\mathrm{Roots}(f)).
\]
The new upper bound is especially informative when \(\delta\ll n\).

However, (7) is a **lower** bound on the root-diameter height. The p-adic cluster-depth argument in \`padic_cluster_depths.md\` also supplies lower bounds. Neither currently supplies an upper bound for this height, and the Hasse recurrence does not bound the algebraic heights of the selected witnesses. Thus there is no contradiction yet.

The exact unresolved step is to obtain an upper bound for
\(h_{\rm diam}(\mathrm{Roots}(f))\), or a lift-level relation among the *same* marked labels which improves the finite-place diameter identities into a contradiction. The tensor-observability bound remains dependent on the number of interior root labels; this variance lemma does not reduce that number. It also does not establish \(\delta<q_{\max}\), where \(q_{\max}\) is the largest prime-power divisor of \(n\).

The lemma is a reusable uniform invariant, not a proof of the Casas--Alvero conjecture.
