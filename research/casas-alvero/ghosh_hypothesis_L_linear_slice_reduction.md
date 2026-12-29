# Hypothesis L: eliminate the unique linear equation in the all-ones fibre

**Date:** 29 December 2026  
**Status:** exact local reduction; no all-degree proof or counterexample.

This note gives a sharper local formulation of the implication still needed in Hypothesis L. It eliminates the only equation with a nonzero linear term in the all-ones fibre. The result is a square system in \(n-3\) variables whose initial forms are the restrictions of the leading \(E_i\) to a fixed hyperplane.

## 1. The last equation has a canonical linear part

Put \(q=n-2\), \(d_i=n-i\), and
\[
a=z_{j_{n-1}},\qquad
L=\sum_{k=1}^n z_k-na.
\]
On \(z_{j_1}=z_u=0\), \(L\) is a nonzero linear form in the \(q\) free coordinates. Indeed, if \(a=0\), all its free-coordinate coefficients are \(1\); if \(a\) is free, its coefficient is \(1-n\) and every other free-coordinate coefficient is \(1\).

For \(i=n-1\), \(d_i=1\), so
\[
E_{n-1}=e_1((z_k-a)_k)=L,\qquad
F_{n-1}=e_2((z_k-a)_k).
\]
Since \(\Gamma_{n-1}=F_{n-1}-aE_{n-1}\), the all-ones equation is exactly
\[
\boxed{Q_{n-1,\mathbf1}=(1-a)L+F_{n-1}.} \tag{1}
\]
Its linear part is \(L\); all remaining terms have degree at least two.

For \(i\le n-2\), \(d_i\ge2\), so \(Q_{i,\mathbf1}=E_i+\Gamma_i\) has order at least two at the origin. Thus (1) is the unique equation with a nonzero linear part.

## 2. Analytic elimination

Choose a free linear coordinate \(x\) with nonzero coefficient in \(L\), and let \(s=(s_1,\ldots,s_{q-1})\) denote the other free coordinates. The holomorphic implicit-function theorem applied to (1) gives a unique convergent power series
\[
x=\phi(s),\qquad \phi(0)=0,
\]
whose graph is the local zero set of \(Q_{n-1,\mathbf1}\).

Write \(\phi=\phi_1+\phi_{\ge2}\), where \(\phi_1\) is its linear part. Differentiating (1) at zero shows
\[
L(s,\phi_1(s))=0.
\]
Hence the tangent hyperplane of this graph is
\[
H=\ker L.
\]

For \(2\le i\le n-2\), define the reduced functions
\[
\widetilde Q_i(s)=Q_{i,\mathbf1}(s,\phi(s)).
\]
Because \(E_i\) is homogeneous of degree \(d_i\), \(\Gamma_i\) has degree \(d_i+1\), and \(\phi-\phi_1=O(\|s\|^2)\), the first nonzero homogeneous candidate of \(\widetilde Q_i\) is
\[
\boxed{\operatorname{in}_{d_i}(\widetilde Q_i)
=E_i|_H.} \tag{2}
\]
More precisely,
\[
\widetilde Q_i(s)=E_i(s,\phi_1(s))+O(\|s\|^{d_i+1}).
\]
This formula remains valid if \(E_i|_H\) vanishes identically: in that case it says only that the order is at least \(d_i+1\).

The analytic graph parametrization gives an exact equivalence:
\[
Q_{\mathbf1}^{-1}(0)\text{ is isolated at }0
\quad\Longleftrightarrow\quad
\widetilde Q_2^{-1}(0)\cap\cdots\cap
\widetilde Q_{n-2}^{-1}(0)
\text{ is isolated at }0.
\tag{3}
\]
Thus the premise of Hypothesis L is a finite-colength condition for \(q-1\) convergent power series in \(q-1\) variables.

## 3. The remaining obstruction in the eliminated chart

The homogeneous leading system has a nonzero common zero precisely when there is a nonzero \(p\in H\) with
\[
E_2(p)=\cdots=E_{n-2}(p)=0,
\]
because \(E_{n-1}=L\). By (2), this is exactly a nonzero projective common zero of the initial forms of the reduced system.

Consequently the missing implication in Hypothesis L can be restated as the following special initial-form assertion:

> For the reduced functions obtained by eliminating (1), if their common zero at the origin is isolated, then their degree-\(d_i\) initial forms \(E_i|_H\), \(2\le i\le n-2\), have no nonzero common zero.

This is now a problem about \(n-3\) equations in \(n-3\) variables, rather than \(n-2\) equations with one redundant linear direction. It does not invoke a generic coefficient argument.

## 4. Why this reduction is not already a proof

Finite colength of a power-series ideal does not in general imply that its lowest-degree homogeneous parts generate an ideal of finite colength. Higher-order terms can remove a projective base locus of the initial forms. An abstract two-variable example already recorded in the branch demonstrates exactly this failure for the same degree pattern.

The special issue here is whether the translated elementary-symmetric forms, after the specific graph substitution \(\phi\) forced by (1), prohibit that phenomenon. Neither the implicit-function theorem nor the ordinary tangent-cone criterion supplies this prohibition.

A viable next step would be an identity for the restrictions \(E_i|_H\) and the higher terms of \(\widetilde Q_i\) that forces every projective base point of the former to give a non-isolated zero of the latter. No such identity is proved in this note.

## 5. Audit and scope

- The coefficient of every free coordinate in \(L\) is nonzero, so the graph elimination is always available for every word and unused index.
- The sign in (1) follows from \(Q_{i,\mathbf1}=E_i+\Gamma_i\) and \(\Gamma_i=F_i-aE_i\).
- The degree estimate in (2) uses only \(\phi-\phi_1=O(2)\) and homogeneity; it does not assume \(E_i|_H\ne0\).
- The argument is local analytic and exact, not a finite computation.
- It neither proves nor disproves Hypothesis L for \(n\ge5\). The unconditional degree-four case remains as recorded in the degree-four audit.

**Conclusion:** the all-ones isolatedness premise can be reduced to an isolated zero of a square \((n-3)\)-variable system. The unresolved step is precisely the special symmetric assertion that its initial homogeneous forms already have no projective base point.
