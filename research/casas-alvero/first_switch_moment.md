# First-switch moment obstruction

**Status:** An unconditional necessary condition for every nontrivial characteristic-zero Casas–Alvero polynomial. The proof is elementary: Newton identities, a Vandermonde determinant, and one Hasse derivative. It is not a proof of the conjecture. The Lean companion formalizes the final algebraic normalization identity; the Python companion provides exact QQ stress tests.

## Theorem

Let
\[
f(X)=\prod_{i=0}^{q}(X-a_i)^{m_i}\in\mathbb C[X]
\]
be a nontrivial monic Casas–Alvero polynomial of degree \(n\), with distinct roots and positive multiplicities. Translate the centroid to zero. The order-\((n-1)\) derivative has the centroid as its unique root, so the Casas–Alvero property makes zero a root. Relabel so \(a_0=0\), and write the nonzero distinct roots as \(a_1,\ldots,a_q\).

Put
\[
p_j=\sum_{i=1}^{q}m_i a_i^j.
\]
There is a least index \(2\le s\le q\le n-2\) such that \(p_s\ne0\). Moreover, the Hasse derivative of order \(n-s\) has a common root \(\alpha\) with \(f\), and
\[
\boxed{\alpha^s=\frac{p_s}{s\binom ns}.}
\]
In particular, \(\alpha\ne0\).

If \(R=\max_{1\le i\le q}|a_i|\) and \(\rho=\min_{1\le i\le q}|a_i|\), then
\[
\boxed{\frac{\rho}{R}\le n^{-1/s}\le n^{-1/q}.}
\]
Thus the nonzero roots cannot all lie on one circle centered at the centroid. More precisely, at least one root witnessing derivative order \(n-s\) lies inside the radius \(R n^{-1/s}\).

## Proof

The centroid condition gives \(p_1=0\). Since \(f\) shares a root with its first derivative in characteristic zero, it has a repeated root. It is nontrivial, so it has at least two distinct roots. Hence \(q+1\le n-1\), or \(q\le n-2\).

The moments \(p_1,\ldots,p_q\) cannot all vanish. The matrix taking the nonzero-root multiplicities to these moments is
\[
V=(a_i^j)_{1\le j,i\le q}
=\operatorname{diag}(a_1,\ldots,a_q)(a_i^{j-1})_{1\le j,i\le q}.
\]
Its determinant is, up to sign,
\[
\left(\prod_i a_i\right)\prod_{i<j}(a_j-a_i)\ne0.
\]
If all \(p_1,\ldots,p_q\) vanished, this invertible matrix would annihilate the nonzero multiplicity vector \((m_i)\), a contradiction. Since \(p_1=0\), the first nonzero moment has index \(2\le s\le q\).

Write
\[
f(X)=\sum_{j=0}^{n}\binom nj b_j X^{n-j},\qquad b_0=1,
\]
and let \(c_j=\binom nj b_j\). Newton's identities, applied successively for \(1\le j\le s\), give
\[
c_1=\cdots=c_{s-1}=0,\qquad c_s=-p_s/s.
\]
Thus
\[
b_1=\cdots=b_{s-1}=0,\qquad
b_s=-\frac{p_s}{s\binom ns}.
\]

For Hasse derivatives,
\[
f^{[n-s]}(X)
=\sum_{j=0}^{s}\binom nj b_j\binom{n-j}{s-j}X^{s-j}
=\binom ns\sum_{j=0}^{s}\binom sj b_jX^{s-j}.
\]
The vanishing of \(b_1,\ldots,b_{s-1}\) reduces this to
\[
\frac{f^{[n-s]}(X)}{\binom ns}=X^s+b_s.
\]
The Casas–Alvero property supplies a common root \(\alpha\) of \(f\) and this derivative. Since \(b_s\ne0\), \(\alpha\ne0\), and
\[
\alpha^s=-b_s=\frac{p_s}{s\binom ns}.
\]

Finally,
\[
|p_s|\le\sum_{i=1}^{q}m_i|a_i|^s
\le(n-m_0)R^s\le(n-1)R^s.
\]
Because \(2\le s\le n-2\),
\[
s\binom ns=n\binom{n-1}{s-1}\ge n(n-1).
\]
Therefore \(|\alpha|^s\le R^s/n\). Since \(\alpha\) is a nonzero root of \(f\), \(|\alpha|\ge\rho\), proving \(\rho/R\le n^{-1/s}\). The inequality \(s\le q\) gives \(n^{-1/s}\le n^{-1/q}\).

## Hostile exact tests: why the first-switch witness matters

### A near-CA family missing exactly that derivative

For every \(q\ge2\), set
\[
G_q(X)=X^2(X^q-1)=X^{q+2}-X^2.
\]
Its centroid is zero, its nonzero roots are the \(q\)-th roots of unity, and
\[
p_1=\cdots=p_{q-1}=0,\qquad p_q=q.
\]
Thus its first nonzero moment is \(s=q\). Every proper Hasse derivative except the one of order \(2=n-s\) vanishes at zero. The exceptional derivative is
\[
G_q^{[2]}(X)=\binom{q+2}{2}X^q-1,
\]
which has no common root with \(G_q\): its roots have modulus \(\binom{q+2}{2}^{-1/q}<1\), while the nonzero roots of \(G_q\) have modulus one, and zero is not its root. Exact gcd checks over \(\mathbb Q[X]\) are included for \(2\le q\le20\).

This is not a Casas–Alvero counterexample. It is a deliberate near-miss showing that the first-switch derivative is precisely the condition that prevents all nonzero roots from lying on a single centered circle. It also explains why one cannot infer the radial inequality from the earlier moment vanishings alone.

### A second near-miss realizing the \(s=2\) witness

For \(t\ge1\), define
\[
R_t^2=2t+7+\frac5t,\qquad
F_t(X)=X^2(X^2-1)(X^2-R_t^2)^t.
\]
It is centered, has degree \(n=2t+4\), and its second root moment is
\[
p_2=2+2tR_t^2=n(n-1).
\]
Thus \(s=2\), and its normalized Hasse derivative of order \(n-2\) is exactly \(X^2-1\), with common roots \(\pm1\). The radial scale is attained at the level of the witness equation: the minimum-to-maximum nonzero root-radius ratio is \(1/R_t\), of order \(n^{-1/2}\).

The exact verifier checks every proper Hasse order for \(1\le t\le15\). In this range, the only orders with no common root are exactly the even integers \(k\) with \(t\le k\le2t\). Consequently \(F_t\) is also a near-miss rather than a CA polynomial. The finite computation is evidence about the stress test only; no all-\(t\) classification is asserted.

### Unequal-multiplicity cancellation: a check against false rigidity

The vanishing of the first \(q-1\) moments does not force equal multiplicities, equal radii, or a regular \(q\)-gon. Consider
\[
H(X)=X(X-1)^2(X^2+2X+3)=X^5-4X^2+3X.
\]
Its nonzero roots are \(1\) with multiplicity two and \(-1\pm i\sqrt2\) with multiplicity one each. Directly,
\[
p_1=2+(-1+i\sqrt2)+(-1-i\sqrt2)=0,
\qquad
p_2=2+(-1+i\sqrt2)^2+(-1-i\sqrt2)^2=0,
\]
while \(p_3=12\). Thus \(q=s=3\), with unequal multiplicities and nonconstant root moduli. The normalized order-2 Hasse derivative is \(X^3-2/5\), and its gcd with \(H\) is one; all other proper Hasse orders have a common root (order one at \(1\), orders three and four at zero). This is another exact near-miss, not a CA counterexample. The verifier checks these statements over \(\mathbb Q\) using exact algebraic expressions for the roots.

## A stronger product constraint when \(s=q\)

There is additional structure in the extremal case where the first nonzero moment is the last one detected by the Vandermonde argument. Let
\[
P(X)=\prod_{i=1}^{q}(X-a_i),\qquad N=\sum_{i=1}^{q}m_i=n-m_0.
\]
Assume \(p_1=\cdots=p_{q-1}=0\), so \(s=q\).

Lagrange interpolation at the distinct points \(a_i\) gives
\[
\sum_i\frac{a_i^j}{P'(a_i)}=0\quad(0\le j\le q-2),
\qquad
\sum_i\frac{a_i^{q-1}}{P'(a_i)}=1.
\]
Thus the vector with coordinates \(1/(a_iP'(a_i))\) lies in the one-dimensional kernel of the \((q-1)\times q\) moment matrix \((a_i^j)\). The multiplicity vector lies in the same kernel, so for some nonzero constant \(C\),
\[
m_i=\frac{C}{a_iP'(a_i)}.
\]
It follows that
\[
p_q=C\sum_i\frac{a_i^{q-1}}{P'(a_i)}=C.
\]
The partial-fraction identity
\[
\frac1{P(X)}=\sum_i\frac1{P'(a_i)(X-a_i)}
\]
evaluated at \(X=0\) gives
\[
\sum_i\frac1{a_iP'(a_i)}=-\frac1{P(0)},
\qquad C=-N P(0).
\]

Let \(\alpha=a_h\) be the common witness from the first-switch theorem. Since
\[
\alpha^q=\frac{p_q}{q\binom nq},
\]
we obtain the exact product identity
\[
\boxed{\quad
\prod_{i\ne h}a_i=(-1)^{q+1}
\frac{q\binom nq}{N}\,\alpha^{q-1}.
\quad}
\]
Writing \(K=q\binom nq/N\), the product of the other root moduli is \(K|\alpha|^{q-1}\). Since it is at most \(R^{q-1}\) and \(\rho\le|\alpha|\),
\[
\frac{\rho}{R}\le K^{-1/(q-1)}
\le n^{-1/(q-1)}.
\]
For the last inequality, \(N\le n-1\) and
\[
K\ge\frac{q\binom nq}{n-1}
=\frac{n}{n-1}\binom{n-1}{q-1}\ge n,
\]
where \(1\le q-1\le n-3\).

### Corollary: three distinct roots are impossible

If \(q=2\), then \(s=q=2\). Let the two nonzero roots be \(a,b\), with multiplicities \(u,v\), so \(N=u+v\). The centroid condition gives \(ua+vb=0\). If the first-switch witness is \(a\), the product identity forces
\[
b=-\frac{n(n-1)}{N}a,
\]
hence \(u/v=n(n-1)/N\). But \(u/v\le N-1\), while \(n\ge N+1\) implies \(n(n-1)/N\ge N+1\), a contradiction. The case where the witness is \(b\) is symmetric. Thus no nontrivial characteristic-zero CA polynomial has exactly three distinct roots.

The \(s=q\) hypothesis is essential for this product identity: when \(s<q\), the first \(s-1\) moment equations leave a higher-dimensional kernel and the argument does not isolate a unique barycentric-weight vector.

## What this does and does not close

This provides a root-geometry constraint that does not require a bound on the number of distinct roots. It generalizes the second-moment/centroid calculation to the first nonzero complex power sum, with an exact identification of the derivative order and its witness.

It does **not** yield a uniform radial contraction as \(q\) grows: the first family has \(s=q\), so \(n^{-1/s}\) approaches one. The second family shows that even the \(s=2\) witness equation and its radial scale can coexist with failures at intermediate derivative orders. The remaining global obstacle is to couple the full list of Hasse-witness equations to these first-switch constraints strongly enough to rule out unbounded distinct-root count. No such amplification or contradiction is proved here.

## Reproduction

Run the command: python3 research/casas-alvero/first_switch_moment.py. The script uses exact rational arithmetic through SymPy 1.14.0. The Lean file named FirstSwitchMoment.lean kernel-checks the final normalization identity without sorry or added axioms. The Lean file is intentionally a small algebraic certificate, not a formalization of the complete Newton/Vandermonde/radius argument.
