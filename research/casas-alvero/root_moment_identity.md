# Centred second-moment restriction for Hasse witnesses

## Statement

Let \(f\in\mathbb R[X]\) be monic of degree \(n\ge 3\), and suppose its
distinct roots are all real. Let \(c\) be the multiplicity-weighted
centroid of its roots. The Hasse derivative of order \(n-1\) is linear
and has \(c\) as its unique root. Hence, if \(f\) is Casas--Alvero, then
\(c\) itself is a root of \(f\).

Assume there are at least three distinct roots, translate \(c\) to zero,
and list all differences from zero to the other roots, repeating each
difference according to its root multiplicity:
\[
D=(d_1,\ldots,d_q),\qquad q=n-m_0\ge2.
\]
Every \(d_i\) is real and nonzero, and the centroid equation gives
\[
\sum_i d_i=0.
\]
Writing \(e_2(D)=\sum_{i<j}d_id_j\), the exact identity
\[
2e_2(D)=\left(\sum_i d_i\right)^2-\sum_i d_i^2
\]
therefore gives
\[
e_2(D)=-\frac12\sum_i d_i^2<0.
\]

On the other hand,
\[
f(T)=T^{m_0}\prod_{i=1}^q(T+d_i).
\]
The order-\((n-2)\) Hasse derivative evaluated at zero is the coefficient
of \(T^{n-2}\), which is the coefficient of \(T^{q-2}\) in the remaining
product. That coefficient is exactly \(e_2(D)\). Consequently,
\[
f^{[n-2]}(0)=e_2(D)<0.
\]
So the centroid root cannot witness the Casas--Alvero condition for
the order-\((n-2)\) Hasse derivative.

There is a second elementary restriction. At either extreme root of a
real-rooted polynomial with at least three distinct roots, all differences
to the other roots have the same strict sign. The corresponding \(e_2\)
is a sum of positive pair-products, so the order-\((n-2)\) Hasse derivative
is also nonzero at either extreme root.

**Witness-location conclusion.** If a real-rooted Casas--Alvero polynomial
has \(k\ge4\) distinct roots, the order-\((n-2)\) derivative must be
witnessed at one of the \(k-3\) interior roots other than the centroid.
For \(k=3\), there is no such root, giving the real-rooted three-root
exclusion as a special case. The separate three-root argument in
three_root_obstruction.md is stronger: it excludes three distinct
roots over \(\mathbb C\), not just over \(\mathbb R\).

## Why this does not prove the collinear case

The argument only excludes the centroid and the two extreme roots as
possible witnesses. It does **not** exclude another interior root.

For example, let \(\alpha,\beta\) be the two real roots of
\(T^2+T-5\). The four simple real roots
\[
0,\quad 1,\quad \alpha,\quad \beta
\]
have centroid zero because \(\alpha+\beta=-1\). At the root \(1\),
the differences are \(1,1-\alpha,1-\beta\), and
\[
e_2= (1-\alpha)+(1-\beta)
 +(1-\alpha)(1-\beta)
 =3-2(\alpha+\beta)+\alpha\beta=0.
\]
Thus the order-two Hasse derivative can vanish at an interior root even
though it is strictly negative at the centroid. This particular polynomial
is not a Casas--Alvero polynomial (its roots are simple, so its first
derivative has no common root with it); the example only demonstrates why
the centroid calculation alone cannot be promoted to a no-collinear-roots
theorem.

## Formal certificate

RootMomentIdentity.lean proves the general list identity and the strict
negativity consequence for every nonempty list of nonzero real entries with
sum zero. The polynomial factorization and coefficient-extraction bridge
above are stated explicitly in this note; the Lean file isolates the exact
arithmetic core and introduces no axioms for those lemmas.

This is a necessary-condition tool for the real-rooted subproblem, not a
solution of the Casas--Alvero conjecture and not an exclusion of all
four-or-more-root real configurations.
