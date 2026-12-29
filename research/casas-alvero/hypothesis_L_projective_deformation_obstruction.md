# Hypothesis L: projective deformation obstruction audit

Date: 2026-12-29

## Status

This is a new obstruction audit, **not** a proof of Hypothesis L and **not** a counterexample to Ghosh's elementary-symmetric family. It gives (a) the exact projective deformation problem left by the known Möbius arc, (b) a hostile homogeneous model showing why isolatedness of one coefficient fibre cannot by itself control the grid fibres, and (c) a precise transfer lemma that would close the gap if proved from the special symmetric identities.

The exact equivalence and full Möbius arc are already recorded in
`ghosh_hypothesis_L_exact_equivalence_audit.md`; the present note adds a deformation-theoretic diagnosis.

## 1. Blow-up form of the family

Write
[
d_i=n-i,qquad H_i=F_i-z_{j_i}E_i,
qquad Q_{i,mathbf c}=E_i+c_iH_i.
]
Thus (E_i) and (H_i) are homogeneous of degrees (d_i) and (d_i+1), respectively. For a nonzero vector write (y=somega), with ([omega]inmathbf P^{q-1}) and choose a projective chart, say (omega_{k_0}=1). Then
[
Q_{i,mathbf c}(somega)
=s^{d_i}igl(E_i(omega)+s c_iH_i(omega)igr).
]
Consequently, a nonzero common zero approaching the origin is exactly a solution with (s\ne0), (s\to0), of
[
E_i(omega)+s c_iH_i(omega)=0qquad(i=2,ldots,n-1)
]
in one of the finitely many projective charts.

The exceptional fibre (s=0) is the projective base locus
[
B=V_+(E_2,ldots,E_{n-1})\subsetmathbf P^{q-1}.
]
If (B=\varnothing), compactness gives the uniform estimate (indeed, Ghosh's Theorem 5.2 gives exponent (q) on every compact coefficient set).

If (B\ne\varnothing), the isolatedness of (Q_{\mathbf1}) says only that the section
[
E_i(\omega)+sH_i(\omega)=0
]
has no solution with (s\ne0) sufficiently small. It does not, as a formal deformation-theoretic statement, rule out a solution for a different coefficient section
[
E_i(\omega)+s c_iH_i(\omega)=0.
]
Ghosh's Lemma 5.1 constructs precisely such solutions with (\mathbf c(s)\to\mathbf g\in\mathscr G_n) from every (p\in B). The unresolved assertion is therefore a **grid-to-diagonal transfer**: the special elementary-symmetric structure must force a grid arc to entail a diagonal arc, or otherwise contradict diagonal isolatedness.

## 2. An exact hostile model (not a Ghosh counterexample)

The following shows that the implication is false for arbitrary homogeneous pieces having exactly the degree pattern and coefficient dependence of the question.

Take (n=4), (q=2), and variables (x,y). The grid is
[
\mathscr G_4=\{3\}\times\{2,1\}.
]
Define abstract homogeneous forms
[
E_2=xy,\qquad H_2=y^3,qquad
E_3=x,\qquad H_3=\frac32y^2.
]
Their degrees are (2,3,1,2), as required for an arbitrary family of the shape (E_i+c_iH_i). Put
[
Q_{2,\mathbf c}=xy+c_2y^3,
\qquad
Q_{3,\mathbf c}=x+\frac32c_3y^2.
]

At the all-ones coefficient vector,
[
Q_{3,\mathbf1}=0\implies x=-\frac32y^2,
]
and hence
[
Q_{2,\mathbf1}
=y\left(-\frac32y^2+y^2\right)
=-\frac12y^3.
]
Thus the origin is the **only** common zero of (Q_{\mathbf1}), so it is isolated.

But the exact grid point (mathbf g=(3,2)\in\mathscr G_4) gives
[
Q_{2,\mathbf g}=y(x+3y^2),\qquad
Q_{3,\mathbf g}=x+3y^2.
]
Therefore
[
y(t)=t,qquad x(t)=-3t^2,qquad mathbf c(t)=(3,2)
]
is an exact nonzero algebraic arc of common zeros tending to ((0,mathbf g)). Also
[
V(E_2,E_3)=V(xy,x)=V(x)
]
is a nontrivial line.

This is **not** a counterexample to Hypothesis L: these (E_i,H_i) have not been realized as the specified elementary symmetric functions for any word and unused index. It does prove that neither the degree pattern, nor linearity in the coefficients, nor isolatedness at (mathbf c=mathbf1), nor the numerical shape of the grid is enough on its own. A proof must use identities special to the actual (E_i,H_i).

## 3. First-order obstruction at a smooth projective base point

Let (p\in B) be a point at which the projective zero scheme of the (E_i) is smooth of dimension zero in the chosen chart. The chart has (q-1) coordinates (v), and the Jacobian
[
J_p=D_v(E_2,ldots,E_{n-1})(p)
]
is a (q\times(q-1)) matrix of rank (q-1). Let (\lambda\ne0) span its left kernel.

A holomorphic branch (v(s)) of
[
E_i(v(s))+s c_iH_i(v(s))=0,qquad v(0)=p,
]
must satisfy, after differentiation at (s=0),
[
J_pv'(0)+(c_iH_i(p))_{i=2}^{n-1}=0.
]
In particular,
[
\sum_{i=2}^{n-1}\lambda_i c_iH_i(p)=0. 	ag{*}
]

For the Ghosh Möbius arc, the limiting grid coefficient in component (i) is (g_i=(d_i+1)/r_i), where (r_i) is the first nonzero shifted elementary-symmetric coefficient. Hence that arc forces (*) with (c_i=g_i). The fixed all-ones section would instead require (*) with (c_i=1), although that first-order condition alone is not sufficient for an analytic branch: higher-order obstructions may remain.

The hostile model above realizes the distinction explicitly. At (p=[0:1]), use the chart (y=1). Then
[
J_p=\begin{pmatrix}1\\1\end{pmatrix},
\qquad \lambda=(1,-1),
\qquad (H_2(p),H_3(p))=(1,3/2).
]
Thus
[
\lambda\cdot(H_2(p),H_3(p))=-1/2\ne0,
]
whereas
[
\lambda\cdot(3H_2(p),2H_3(p))=0.
]
The diagonal deformation is already obstructed to first order, while the grid deformation is tangent and in fact has the exact arc above.

For singular points of (B), the cokernel of the Jacobian is not enough; one must control higher obstruction classes in the local deformation algebra.

## 4. A precise sufficient lemma still needed

One sufficient route to Hypothesis L is the following special transfer statement.

> **Elementary-symmetric grid-to-diagonal transfer (target).** For every allowed ((n,\mathbf j,u)), if (p\ne0) is a common zero of (E_2,ldots,E_{n-1}), then the actual elementary-symmetric identities produce a nonzero analytic (or convergent Puiseux) arc
> [
> y(s)\to0,\qquad Q_{\mathbf1}(y(s))=0.
> ]
> Equivalently, no such (p) can coexist with isolatedness of (Q_{\mathbf1}).

This target is stronger than the known Möbius construction: that construction gives an arc after allowing the independent coefficients to tend to a grid point, not with the coefficients fixed at one. The hostile model shows that a general deformation argument cannot supply the transfer. A valid proof must establish it from additional identities among the actual shifted elementary symmetric functions (or use an alternative local-algebra argument that yields the same conclusion).

## 5. Audit conclusion

- No actual word, unused index, grid point, or arc disproving Hypothesis L has been found.
- The exact grid arc from a nonzero homogeneous zero is valid, but its limit is generally not (mathbf1).
- Isolatedness at (mathbf1) excludes arcs for that one coefficient section only.
- The homogeneous implication remains the missing step; the toy model is a diagnostic countermodel to abstract arguments, **not** a counterexample to the original special family.
- No full Casas--Alvero result, generic-open-set argument, or finite computation is being promoted to a proof of Hypothesis L.


## 6. Local-algebra formulation: the missing standard-basis property

Let (R=\mathbb C[[y_1,\ldots,y_q]]), with maximal ideal (\mathfrak m=(y_1,\ldots,y_q)), and let
[
I=(Q_{2,\mathbf1},\ldots,Q_{n-1,\mathbf1})\subset R.
]
If the origin is an isolated common zero of (Q_{\mathbf1}), then (I) is (\mathfrak m)-primary. Since there are (q) generators in a (q)-dimensional regular local ring, they form a system of parameters (and hence a regular sequence).

Assuming each (E_i\ne0), its order is (d_i=n-i), and
[
\operatorname{in}_{\mathfrak m}(Q_{i,\mathbf1})=E_i
]
because (H_i) has degree (d_i+1). But the initial ideal of the *whole ideal*,
[
\operatorname{in}_{\mathfrak m}(I),
]
need not equal the ideal generated by the initial forms of the displayed generators:
[
(E_2,\ldots,E_{n-1})\subseteq\operatorname{in}_{\mathfrak m}(I).
]
The first ideal can fail to be (\mathfrak m)-primary even though the second is (\mathfrak m)-primary. The extra initial forms arise from cancellations between generators and their multiples. This is exactly the loophole in trying to infer the homogeneous conclusion merely from isolatedness of (Q_{\mathbf1}).

The hostile (n=4) model exhibits this explicitly. Its diagonal ideal is
[
I=(x+\tfrac32y^2,\ xy+y^3).
]
The combination
[
(xy+y^3)-y(x+\tfrac32y^2)=-\tfrac12y^3
]
shows that (I=(x+\tfrac32y^2,y^3)), so
[
\mathbb C[[x,y]]/I\cong\mathbb C[[y]]/(y^3)
]
has finite length (3). Nevertheless, the initial forms of the two original generators are (x) and (xy), which have the common projective zero ([0:1]). The additional initial form (y^3) is generated by the cancellation above.

This suggests a concrete local-algebra route for the actual elementary-symmetric family:

1. Prove that the actual generators (Q_{i,\mathbf1}) form a standard basis for the (\mathfrak m)-adic filtration, i.e.
   [
   \operatorname{in}_{\mathfrak m}(I)=(E_2,\ldots,E_{n-1}).
   ]
   Since (I) is (\mathfrak m)-primary by the premise, this would immediately imply that the homogeneous ideal ((E_i)) is (\mathfrak m)-primary and hence has no nonzero common zero.

2. A potentially weaker numerical certificate is to prove that the local complete-intersection length is exactly the product of the orders,
   [
   \operatorname{length}_{R}(R/I)=\prod_{i=2}^{n-1}(n-i)=(n-2)!.
   ]
   For a system of parameters in a regular local ring, the local intersection-multiplicity bound is at least the product of the orders, with equality precisely when the initial forms constitute a regular sequence. Establishing this length identity from the special symmetric identities would therefore also settle the homogeneous base-locus question.

Neither standard-basis property nor the length identity has been proved here for Ghosh's forms. The point is to replace the unsupported inference “isolated generators imply isolated leading forms” by an exact algebraic target: control all cancellations among the (Q_{i,\mathbf1}), not just their separate lowest-degree pieces.
