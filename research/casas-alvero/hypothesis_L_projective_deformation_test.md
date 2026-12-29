# Hypothesis L: projectivized deformation and augmented-Jacobian test

**Status: rigorous diagnostic, not a proof or counterexample to Hypothesis L.**  
This note isolates what the isolated-fibre premise says at a hypothetical nonzero leading-form zero. It is intended to prevent an invalid local-algebra shortcut and to give an exact test for a future structured counterexample.

## 1. Notation and the exact blow-up identity

Put (q=n-2), (d_i=n-i), and
[
\Gamma_i=F_i-z_{j_i}E_i.
]
Thus
[
Q_{i,\mathbf 1}=E_i+\Gamma_i,
]
where (E_i) and (\Gamma_i) are homogeneous of degrees (d_i) and (d_i+1), respectively.

Let
[
\mathcal B=\{[p]\in\mathbf P^{q-1}:E_i(p)=0\text{ for every }2\le i\le n-1\}
]
be the projective base locus of the leading forms.

Fix a chart (p_k\ne0), normalise (p_k=1), and write (x(w)) for the vector with (k)-th coordinate (1) and remaining coordinates (w\in\mathbf C^{q-1}). For (y=t,x(w)), homogeneity gives the exact identity
[
Q_{i,\mathbf 1}(t,x(w))
=t^{d_i}\big(E_i(x(w))+t\Gamma_i(x(w))\big).
\tag{1}
]
Consequently nonzero common zeros of (Q_{\mathbf 1}) approaching (0), in this chart, are exactly solutions with (t\ne0), (t\to0) of the (q)-equation system
[
H(w,t):=\big(E_i(x(w))+t\Gamma_i(x(w))\big)_{i=2}^{n-1}=0.
\tag{2}
]
At a base point (p=x(w_0)), one has (H(w_0,0)=0).

## 2. The augmented-Jacobian criterion

Define the square (q\times q) matrix
[
\mathcal J_{p,k}
=
\left[
\left(\frac{\partial E_i(x(w))}{\partial w_\ell}
\Big|_{w=w_0}\right)_
{\substack{2\le i\le n-1\\ \ell\ne k}}
\;\middle|\;
\big(\Gamma_i(p)\big)_{i=2}^{n-1}
\right].
\tag{3}
]
The first (q-1) columns differentiate in projective directions; the last is the deformation direction (t).

**Lemma.** If (det\mathcal J_{p,k}\ne0), then ((w_0,0)) is a simple isolated zero of (2). In particular, there is no nonzero analytic arc of common zeros of (Q_{\mathbf 1}) whose projective direction tends to ([p]).

**Proof.** The derivative of (H) with respect to the (q) variables ((w,t)) at ((w_0,0)) is exactly (3). If its determinant is nonzero, the holomorphic inverse-function theorem says that (H^{-1}(0)) consists locally only of ((w_0,0)). Equation (1) then excludes solutions with (t\ne0) sufficiently close to zero. \(\square\)

There is also a useful necessary condition in the opposite direction: if (0) is not isolated for (Q_{\mathbf1}), choose nonzero zeros (y_m\to0), pass to a subsequence for which a coordinate of maximal modulus is fixed, and normalise that coordinate to (1). Compactness of projective space gives a limiting ([p]\in\mathcal B). The inverse-function theorem then forces
[
\det\mathcal J_{p,k}=0
]
in that chart. Thus **any non-isolated (Q_{\mathbf1})-fibre must accumulate at an augmented-Jacobian-singular point of the leading base locus.**

In particular, if every point of (\mathcal B) has nonzero augmented determinant (in one, equivalently every, projective chart), then (0) is isolated for (Q_{\mathbf1}), even if (\mathcal B\ne\varnothing). The proof is by contradiction using the same projective compactness argument: any sequence of nonzero zeros approaching (0) has a projective limit in (\mathcal B), where the inverse-function theorem excludes it.

This does **not** produce a structured counterexample: it does not show that the special elementary-symmetric forms (E_i,\Gamma_i) admit such a base point. It does show exactly what a deformation-theoretic disproof would need to certify: a nonempty (\mathcal B), together with the absence of branches for the fixed deformation (E+t\Gamma). A nonzero determinant at every base point is a sufficient, readily checkable certificate for that absence.

## 3. Why isolatedness and initial orders alone do not imply regular initial forms

The following two-variable model has the same adjacent-degree pattern as the (n=4) system, but it does **not** have the special symmetric identities:
[
E_2=x^2,\qquad E_3=xy,\qquad
\Gamma_2=y^3,\qquad\Gamma_3=y^2.
]
Then
[
Q_{2,\mathbf1}=x^2+y^3,\qquad
Q_{3,\mathbf1}=xy+y^2=y(x+y).
]
Their common zero at the origin is isolated: (y=0) forces (x=0), while (x=-y) reduces the first equation to (y^2(1+y)=0), whose only solution near (0) is (y=0). Yet (E_2,E_3) have the nonzero projective common zero ([0:1]).

In the chart (y=1), with (w=x), the augmented Jacobian at (w=0,t=0) is
[
\begin{pmatrix}0&1\\1&1\end{pmatrix},
]
which is invertible. The local intersection algebra has basis (1,y,y^2,x) (using (xy=-y^2), (y^3=0), and (x^2=0)), so its length is (4), strictly larger than the product (2\cdot1=2) of the initial degrees.

This is **not** a counterexample to Hypothesis L: it does not satisfy Ghosh's elementary-symmetric/Möbius identities and does not supply the prescribed grid arcs. It is a counterexample to the abstract inference
[
\text{isolated zero of }(E_i+\Gamma_i)
\quad\Longrightarrow\quad
(E_i)\text{ is a regular sequence}.
]
Therefore any proof of the desired implication must exploit the specific symmetric structure; local complete-intersection theory and the lower bound on intersection multiplicity cannot suffice by themselves.

## 4. Exact remaining structured question

For the prescribed (E_i,\Gamma_i), the unresolved implication remains
[
Q_{\mathbf1}^{-1}(0)\text{ isolated at }0
\quad\Longrightarrow\quad
\mathcal B=\varnothing.
\tag{4}
]
The Möbius-transform construction in Ghosh's Theorem 5.2 gives an exact nonzero arc at a point of the special grid whenever (\mathcal B\ne\varnothing). The present lemma analyses a different deformation, namely the fixed coefficient vector (\mathbf1). It does not identify the two limiting coefficient vectors and hence does not close (4).

The next concrete algebraic target is to compute or constrain (3) using the elementary-symmetric identities at a hypothetical (p\in\mathcal B), and then to analyse the singular case if the determinant must vanish. No all-degree conclusion is claimed here.
