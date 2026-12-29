# Hypothesis L: quadratic-flow tangent identity at a leading-form zero

Date: 2026-12-29

## Scope

This note gives an exact first-order identity for the special elementary-symmetric system in Ghosh §5. It sharpens the local deformation analysis but does **not** prove Hypothesis L or produce a counterexample.

Fix \(n\geq4\), a word \(\mathbf j\), and unused \(u\); impose \(z_{j_1}=z_u=0\). Put \(q=n-2\) and \(d_i=n-i\). Write
\[
E_i=e_{d_i}((z_k-z_{j_i})_{k=1}^n),\quad
F_i=e_{d_i+1}((z_k-z_{j_i})_{k=1}^n),\quad
\Gamma_i=F_i-z_{j_i}E_i.
\]
Thus \(Q_{i,\mathbf c}=E_i+c_i\Gamma_i\), with \(E_i\) homogeneous of degree \(d_i\) and \(\Gamma_i\) homogeneous of degree \(d_i+1\).

## Quadratic-flow identity

Let \(p\ne0\) be a common zero of \(E_2,\ldots,E_{n-1}\). Let \(\alpha_i=z_{j_i}(p)\), and let \(v\) be the tangent vector in the \(q\) free coordinates defined by
\[
v_k=z_k(p)^2.
\]
This is compatible with the two fixed zero coordinates, since \(0^2=0\).

For \(x_k=z_k-\alpha_i\), the variation of \(x_k\) along \(v\) is
\[
\dot x_k=z_k(p)^2-\alpha_i^2=x_k^2+2\alpha_i x_k.
\]
The elementary-symmetric identities
\[
\sum_k x_k e_{d-1}(x_{\widehat{k}})=d e_d(x),
\]
\[
\sum_k x_k^2 e_{d-1}(x_{\widehat{k}})
=e_1(x)e_d(x)-(d+1)e_{d+1}(x)
\]
therefore give, for \(d=d_i\),
\[
dE_i(p)[v]
=(e_1(x)+2d_i\alpha_i)E_i(p)-(d_i+1)F_i(p).
\]
Since \(E_i(p)=0\) and \(\Gamma_i(p)=F_i(p)\), this becomes the vector identity
\[
\boxed{J_E(p)v=-D\,\Gamma(p),\qquad
D=\operatorname{diag}(n+1-i)_{i=2}^{n-1}.}
\tag{1}
\]

This calculation is valid for repeated word indices, repeated root values, and either fixed coordinate coinciding in value with a selected coordinate.

## Left-kernel constraint

Let \(J_E(p)\) be the \(q\)-by-\(q\) Jacobian matrix of \((E_2,\ldots,E_{n-1})\) in the free coordinates. Euler's identity gives \(J_E(p)p=0\). Suppose it has the maximal possible rank \(q-1\), and let \(\lambda\) be a nonzero row vector spanning its left kernel. Applying \(\lambda\) to (1) yields
\[
\boxed{\sum_{i=2}^{n-1}\lambda_i(n+1-i)\Gamma_i(p)=0.}
\tag{2}
\]

This is an exact necessary relation at every smooth projective common zero of the leading forms.

## First-order test for a coefficient vector

Choose a projective affine chart through \([p]\), for example \(\ell(\eta)=1\) with \(\ell(p)=1\), and write \(\eta=p+w\) with \(w\in\ker(\ell)\). The rescaled zero equations are
\[
E_i(\eta)+t c_i\Gamma_i(\eta)=0,
\]
because \(Q_{i,\mathbf c}(t\eta)=t^{d_i}(E_i(\eta)+t c_i\Gamma_i(\eta))\).

At \((w,t)=(0,0)\), the derivative of these \(q\) equations is the square matrix with columns
\[
J_E(p)|_{\ker\ell}\quad\text{and}\quad(c_i\Gamma_i(p))_i.
\]
If \(\operatorname{rank}J_E(p)=q-1\), this matrix is nonsingular exactly when
\[
\sum_i\lambda_i c_i\Gamma_i(p)\ne0.
\tag{3}
\]
In that case the holomorphic inverse function theorem says that \((p,0)\) is an isolated zero in this projective chart times the scale parameter. In particular, no nonzero zero arc of \(Q_{\mathbf c}\) can approach the origin with projective direction \([p]\).

Thus, at a smooth projective leading-form zero, the all-ones fibre can be locally isolated in that direction whenever
\[
\sum_i\lambda_i\Gamma_i(p)\ne0.
\]
This shows why isolatedness at \(\mathbf c=(1,\ldots,1)\) is not automatically contradicted merely by the existence of a leading-form zero: it tests the direction \(\Gamma\), whereas the grid arcs test special weighted directions.

## Compatibility with the grid arc

Let \(r_i\) be the least positive integer with
\[
e_{d_i+r_i}((z_k(p)-\alpha_i)_k)\ne0,
\]
when such an integer exists; in Ghosh's construction the limiting coordinate is \(c_i(0)=(d_i+1)/r_i\). If no such coefficient occurs, then \(\Gamma_i(p)=0\) and that coordinate can be chosen freely.

If \(\Gamma_i(p)\ne0\), then
\[
F_i(p)=e_{d_i+1}((z_k(p)-\alpha_i)_k)\ne0,
\]
so \(r_i=1\) and \(c_i(0)=d_i+1\). If \(\Gamma_i(p)=0\), its contribution to the following sum vanishes. Consequently every grid limit \(\mathbf c(0)\) constructed from \(p\) satisfies
\[
\sum_i\lambda_i c_i(0)\Gamma_i(p)
=\sum_i\lambda_i(d_i+1)\Gamma_i(p)=0
\]
by (2). The grid point therefore lies in the first-order discriminant at \([p]\), as it must for the exact Möbius arc to exist.

This identifies the geometric role of the numerators \(n+1-i\) in \(\mathscr G_n\): they are the weights of the common quadratic flow \(z_k\mapsto z_k+t z_k^2\).

## What remains

The identity does not imply that the all-ones fibre is isolated or non-isolated. If the scalar in (3) vanishes, the derivative test is singular but higher-order terms may still make \((p,0)\) an isolated point. For example, in local coordinates \((w,t)\), the two equations
\[
w^2+t=0,\qquad w^2+2t+w^3=0
\]
have only \((0,0)\) as a nearby common zero, although their linearized coefficient direction is tangent to the rank-deficient image. So first-order tangency is not enough to produce an analytic arc.

The all-degree problem is now sharper at a smooth candidate \(p\): one must either prove that no projective common zero of \(E\) exists, or control the higher-order obstruction when the all-ones direction is tangent. For singular projective common zeros, one must also handle the higher-dimensional Jacobian kernel. No part of this note assumes \(E\) has only the origin as a common zero.

The derivation is independent of numerical searches and applies to every word, including repeated indices. It is a structural lemma, not a solution of Hypothesis L.


## Interpretation of a nonzero leading-form zero

For this particular family, the leading-form obstruction has a direct polynomial interpretation. Given \(p\), put
\[
P(X)=\prod_{k=1}^n(X-z_k(p)).
\]
For \(a=z_{j_i}(p)\), expansion about \(a\) gives
\[
P(X)=\sum_{s=0}^n(-1)^{n-s}
e_{n-s}((z_k(p)-a)_k)(X-a)^s.
\]
Therefore
\[
\frac{P^{(i)}(z_{j_i}(p))}{i!}
=(-1)^{n-i}E_i(p).
\]
Since \(z_{j_1}=z_u=0\), the polynomial \(P\) has a root at zero of multiplicity at least two. In particular \(P(0)=P'(0)=0\), so the missing order \(i=1\) is automatically witnessed at \(z_{j_1}=0\). The equations \(E_i(p)=0\), \(2\leq i\leq n-1\), supply witnesses for every remaining derivative order. If \(p\ne0\), at least one root is nonzero, and \(P\) is not a pure power. Thus every nonzero leading-form common zero gives a nontrivial characteristic-zero Casas–Alvero polynomial with a multiple root.

Conversely, suppose \(P\) is a nontrivial Casas–Alvero polynomial with a multiple root \(\alpha\). Translate \(\alpha\) to zero and list its \(n\) roots with multiplicity as \(z_1,\ldots,z_n\). Choose two distinct labels \(j_1,u\) among the copies of the root zero. For each derivative order \(i\geq2\), choose a root label witnessing \(P^{(i)}\); if that label is \(u\), replace it by \(j_1\), which has the same root value. This produces a word \(\mathbf j\) avoiding \(u\), with \(z_{j_1}=z_u=0\), and \(E_i(\mathbf y)=0\) for every \(i=2,\ldots,n-1\). Since \(P\) is nontrivial, the resulting \(\mathbf y\ne0\).

Consequently,
\[
\begin{aligned}
&\exists(\mathbf j,u),\ \exists\,\mathbf y\ne0:
E_2(\mathbf y)=\cdots=E_{n-1}(\mathbf y)=0\\
&\qquad\Longleftrightarrow
\text{there exists a nontrivial Casas--Alvero polynomial with a multiple root.}
\end{aligned}
\tag{4}
\]

This does **not** itself disprove Hypothesis L: the hypothesis is conditional on the all-ones fibre \(Q_{u,\mathbf 1}\) having an isolated zero. A leading-form zero gives a grid arc by Ghosh's Möbius construction, but to obtain a counterexample to the conditional statement one must also verify isolatedness of that all-ones fibre. The tangent test (3) gives a local sufficient test at smooth projective leading-form zeros, but it does not handle all directions or singular points automatically.
