# Ghosh Hypothesis L: a universal first-jet identity at the grid corner

**Status: audited partial lemma; not a proof of Hypothesis L.**

This note sharpens the existing exact-equivalence and grid-arc audits. It gives a simultaneous first-order deformation at one distinguished grid point for every nonzero common zero of the leading forms. It does not establish an exact deformation or close the all-degree implication.

## 1. Setup

Fix \(n\geq4\), a word \(\mathbf j\), and an unused label \(u\). Work on the slice
\[
z_{j_1}=z_u=0.
\]
Put \(q=n-2\), \(d_i=n-i\), and
\[
E_i=e_{d_i}\bigl((z_k-z_{j_i})_{k=1}^n\bigr),\qquad
F_i=e_{d_i+1}\bigl((z_k-z_{j_i})_{k=1}^n\bigr),
\]
\[
\Gamma_i=F_i-z_{j_i}E_i.
\]
Thus \(Q_{i,\mathbf c}=E_i+c_i\Gamma_i\), with \(E_i\) and \(\Gamma_i\) homogeneous of degrees \(d_i\) and \(d_i+1\).

Let \(p\ne0\) be a common zero of \(E_2,\ldots,E_{n-1}\). Define a tangent vector \(v\) on the free coordinates by
\[
v_k=z_k(p)^2\qquad(k\notin\{j_1,u\}).
\]
The two fixed coordinates have velocity zero, which also equals their squared coordinate values.

## 2. Directional-derivative identity

Fix \(i\), abbreviate \(a=z_{j_i}(p)\), \(d=d_i\), and \(x_k=z_k(p)-a\). Since \(x_{j_i}=0\), the induced velocity of \(x_k=z_k-z_{j_i}\) is
\[
\dot x_k=z_k(p)^2-a^2=x_k^2+2ax_k.
\]
Differentiating the elementary symmetric polynomial gives
\[
DE_i(p)[v]
=\sum_{k=1}^n(x_k^2+2ax_k)e_{d-1}(x_{\widehat{k}}).
\]
The standard elementary-symmetric identities are
\[
\sum_k x_k e_{d-1}(x_{\widehat{k}})=d\,e_d(x)
\]
and
\[
\sum_k x_k^2 e_{d-1}(x_{\widehat{k}})
=e_1(x)e_d(x)-(d+1)e_{d+1}(x).
\]
Consequently
\[
DE_i(p)[v]
=\bigl(e_1(x)+2ad\bigr)E_i(p)-(d+1)F_i(p).
\]
At the common zero \(p\), \(E_i(p)=0\), and hence \(\Gamma_i(p)=F_i(p)\). We obtain
\[
\boxed{DE_i(p)[v]+(n+1-i)\Gamma_i(p)=0
\quad\text{for every }i=2,\ldots,n-1.}
\tag{1}
\]

Thus every projective base point admits a simultaneous first-order deformation at the maximal grid corner
\[
\mathbf g^{\max}=(n-1,n-2,\ldots,2)\in\mathscr G_n.
\]
Indeed, for \(Y(t)=p+tv\),
\[
E_i(Y(t))+t g_i^{\max}\Gamma_i(Y(t))=O(t^2).
\]
After the outer homogeneous rescaling \(y(t)=tY(t)\), this gives
\[
Q_{i,\mathbf g^{\max}}(y(t))=O(t^{d_i+2})
\]
for all \(i\). This is a common first jet, not an exact common-zero arc.

## 3. Consequence of isolatedness at the all-ones parameter

If \(Q_{\mathbf1}^{-1}(0)\) is isolated at \(0\), then any nonzero common zero \(p\) of the leading forms must satisfy
\[
(\Gamma_2(p),\ldots,\Gamma_{n-1}(p))\ne0.
\]
For if every \(\Gamma_i(p)=0\), homogeneity gives
\[
Q_{i,\mathbf1}(\lambda p)
=\lambda^{d_i}E_i(p)+\lambda^{d_i+1}\Gamma_i(p)=0
\]
for every \(\lambda\), contradicting isolatedness.

Since \(\Gamma_i(p)=F_i(p)=A_{i,1}\), in the notation of the exact Möbius-arc construction, at least one first shifted elementary symmetric coefficient \(A_{i,1}\) is nonzero. For that index the first nonzero shifted coefficient has index \(r_i=1\), so the exact arc from Ghosh's construction has limiting coordinate
\[
c_i(0)=\frac{d_i+1}{r_i}=d_i+1=n+1-i.
\]
Therefore a hypothetical failure satisfying the isolatedness premise has an exact grid arc on a boundary stratum: at least one coefficient is at its maximal grid value. This is a necessary restriction, not an exclusion.

## 4. Why the first jet does not settle the implication

Equation (1) gives a first-order lift at \(\mathbf g^{\max}\), not at \(\mathbf1\), and does not prove that the first jet extends to an exact formal or convergent arc. Higher-order obstructions can prevent extension of an infinitesimal deformation.

For clarity, even in a local system with the same leading-degree pattern \(2,1\), first-order solvability at the all-ones coefficient does not contradict an isolated zero. Consider
\[
E_1=x^2,\quad \Gamma_1=2xy^2,\qquad
E_2=x,\quad \Gamma_2=y^2.
\]
The all-ones system is
\[
x^2+2xy^2=0,\qquad x+y^2=0.
\]
Substitution gives \(-y^4=0\), so its only common zero is \((0,0)\). Yet \(p=(0,1)\) is a nonzero common zero of \(E_1,E_2\), and the linearized equations
\[
DE_i(p)[w]+\Gamma_i(p)=0
\]
have the solution \(w=(-1,0)\). This example is only a local-algebra warning; it is not claimed to arise from the special elementary-symmetric family.

## 5. Exact remaining frontier

The earlier exact-equivalence audit establishes that the requested uniform inequality is equivalent to
\[
V(E_2,\ldots,E_{n-1})=\{0\}.
\]
A nonzero projective base point gives an exact nonzero analytic arc whose limiting coefficient is in the prescribed grid. The new identity adds that, under isolatedness of \(Q_{\mathbf1}\), at least one coordinate of that limiting grid point is maximal, and every base point has a simultaneous first jet at the all-maximal grid corner.

What remains unproved is precisely whether the special higher-order elementary-symmetric identities force such a first jet to extend, force a nonzero zero of \(Q_{\mathbf1}\), or otherwise rule out the base point. No counterexample satisfying the isolatedness premise is produced here. No finite computation is used as an all-degree argument.
