# Hypothesis L: first-order deformation audit

Date: 2026-12-29

## Scope and notation

This is an additional audit of the exact implication in Ghosh's Hypothesis L. It is not a proof or a counterexample for the elementary-symmetric family.

Write
\[
H_i=F_i-z_{j_i}E_i,\qquad Q_{i,\mathbf c}=E_i+c_iH_i,
\]
so that \(H_i\) is homogeneous of degree \(d_i+1\) and \(E_i\) is homogeneous of degree \(d_i=n-i\).

## Blow-up and the first-order obstruction

On the blow-up chart write \(\mathbf y=s\boldsymbol\omega\), with a projective direction \([\boldsymbol\omega]\in\mathbb P^{q-1}\). For every coefficient vector,
\[
Q_{i,\mathbf c}(s\boldsymbol\omega)
=s^{d_i}\bigl(E_i(\boldsymbol\omega)+s c_iH_i(\boldsymbol\omega)\bigr).
\]
Thus a nonzero common zero of the leading forms gives a point of the strict transform on the exceptional divisor \(s=0\).

Suppose \(p\in\mathbb P^{q-1}\) is such a common zero and is a simple isolated projective zero in the sense that the differential
\[
D E_p:T_p\mathbb P^{q-1}\longrightarrow\mathbb C^q
\]
has rank \(q-1\). Let \(\lambda=(\lambda_i)\neq0\) span the left kernel of this differential. If a branch with fixed limiting coefficient vector \(\mathbf c^0\) has an expansion
\[
\boldsymbol\omega(s)=p+s v+O(s^2),
\]
then the coefficient of \(s\) in the strict-transform equations gives
\[
D E_p(v)+(c_i^0H_i(p))_i=0.
\]
In particular, a necessary first-order condition for such a branch is
\[
\boxed{\sum_i\lambda_i c_i^0H_i(p)=0.}
\]

The exact Möbius arc associated with a nonzero common zero of the \(E_i\) supplies a branch at its limiting grid point \(\mathbf g\in\mathscr G_n\), and hence forces
\[
\sum_i\lambda_i g_iH_i(p)=0
\]
whenever the simple-point hypothesis above applies. The fixed fibre \(\mathbf c^0=\mathbf1\), however, has the different first-order obstruction
\[
\sum_i\lambda_iH_i(p).
\]
Isolatedness in the fibre \(\mathbf c=\mathbf1\) is consistent with this latter scalar being nonzero. Even when it vanishes, higher-order obstructions may remain. Consequently this calculation does not prove Hypothesis L; it identifies a concrete identity that a simple-point deformation argument would have to supply.

For non-simple projective zeros, the left kernel has dimension greater than one and the same calculation gives a system of first-order obstruction equations. Higher-order lifting remains necessary in either case.

## Why degree and homogeneity alone cannot bridge the fibres

The following exact model has the same degree pattern \((2,1)\) and uses an actual point of \(\mathscr G_4\), but it is **not** the elementary-symmetric family in the question.

Take \(q=2\), variables \((x,y)\), and
\[
E_2=xy,\quad H_2=2y^3,\qquad
E_3=x,\quad H_3=3y^2.
\]
The degrees are \(\deg E_2=2,\deg H_2=3,\deg E_3=1,\deg H_3=2\), as required by the degree pattern. The grid for \(n=4\) contains \(\mathbf g=(3,2)\). The family is
\[
Q_{2,c_2}=xy+2c_2y^3,\qquad
Q_{3,c_3}=x+3c_3y^2.
\]

At \(\mathbf c=\mathbf1\), the second equation gives \(x=-3y^2\), and substitution into the first gives \(-y^3=0\). Hence the origin is the only common zero (in particular it is isolated).

At the grid point \(\mathbf g=(3,2)\), the equations become
\[
xy+6y^3=0,\qquad x+6y^2=0.
\]
They have the exact nonzero analytic arc
\[
(x,y)=(-6t^2,t),\qquad t\neq0,
\]
of common zeros tending to the origin. Thus the conclusion of Hypothesis L does not follow from isolatedness at \(\mathbf1\), the degree pattern, and homogeneity alone.

For the leading system, the projective common zero is \(p=[0:1]\). In the chart \(y=1\), both leading equations are \(x/y\), so one may take \(\lambda=(1,-1)\). Then
\[
\lambda\cdot(H_2(p),H_3(p))=2-3=-1\neq0,
\]
whereas
\[
\lambda\cdot(g_2H_2(p),g_3H_3(p))=3\cdot2-2\cdot3=0.
\]
This explicitly separates the fixed-\(\mathbf1\) first-order obstruction from the grid obstruction.

The model is only a warning against generic local-algebra or degree arguments. It is **not** a counterexample to Hypothesis L, because its \(E_i,H_i\) have not been shown to arise from any word and unused index via the prescribed elementary-symmetric identities.

## Exact remaining target

The paper's Theorem 5.2 identifies the uniform estimate with
\[
V(E_2,\ldots,E_{n-1})=\{0\}.
\]
A nonzero common zero of these forms, with \(z_{j_1}=z_u=0\), is exactly a nontrivial degree-\(n\) Casas--Alvero configuration: for \(P(X)=\prod_k(X-z_k)\), the equations \(E_i=0\) say that the Hasse derivative \(P_i\) vanishes at \(z_{j_i}\), while the double root at zero supplies the witness for \(i=1\).

Accordingly, this audit does **not** close the required implication
\[
\mathbf0\text{ isolated for }Q_{\mathbf1}
\quad\Longrightarrow\quad
V(E_2,\ldots,E_{n-1})=\{\mathbf0\}.
\]
The special elementary-symmetric identities must rule out the separated-obstruction phenomenon exhibited by the model, or a different marked-witness descent must rule out the projective point \(p\). No such all-degree identity or descent is established here. No counterexample to the actual Hypothesis L is produced.
