# Hypothesis L: virtual-root interpretation and radial defect audit

Date: 2026-12-29

## Scope

This note records an exact reformulation and a small structural observation for the all-degree gap in Ghosh, arXiv:2501.09272v3, Theorem 5.2. It is not a proof or counterexample.

Fix (n,\mathbf j,u), put (d_i=n-i), (a_i=z_{j_i}), and write
[
E_i=e_{d_i}((z_k-a_i)_{k=1}^n),\quad
F_i=e_{d_i+1}((z_k-a_i)_{k=1}^n),\quad
H_i=F_i-a_iE_i.
]
Then (Q_{i,\mathbf c}=E_i+c_iH_i).

## 1. Exact virtual-root identity

For every (c_i\ne0), elementary-symmetric addition gives
[
Q_{i,\mathbf c}
=c_i e_{d_i+1}((z_k-a_i)_{k=1}^n\sqcup\{c_i^{-1}-a_i\}).
]
Indeed (e_{d_i+1}(x_1,\ldots,x_n,b)=e_{d_i+1}(x_1,\ldots,x_n)+b e_{d_i}(x_1,\ldots,x_n)).

Thus (c_i) is equivalent to appending a virtual root (c_i^{-1}) to the root list ((z_1,\ldots,z_n)), separately for each derivative order. At (c_i=1), all components use the same appended root (1).

Let (f(X)=\prod_{k=1}^n(X-z_k)) and (P(X)=(X-1)f(X)). With Hasse derivatives,
[
f^{[i]}(a_i)=(-1)^{d_i}E_i,
qquad
P^{[i]}(a_i)=(-1)^{d_i+1}Q_{i,\mathbf1}.
]
The second identity follows by expanding (P(X)=\prod_{w\in\{z_1,\ldots,z_n,1\}}(X-w)) at (X=a_i).

So the all-ones fibre is a partial Casas--Alvero incidence system for the augmented degree-((n+1)) polynomial (P=(X-1)f): derivative orders (2,\ldots,n-1) are witnessed at the selected roots, while the double root (0) already witnesses order (1). The order-(n) condition is absent. This interpretation does not supply that missing condition.

At a grid coordinate (c_i=(n+1-i)/r), the virtual root is (r/(n+1-i)). Hence the grid fibres correspond to order-dependent appended roots, whereas the all-ones fibre uses a common appended root.

## 2. Radial defect at a homogeneous common zero

Suppose (p\ne0) and (E_i(p)=0) for all (i). Homogeneity gives
[
Q_{i,\mathbf1}(tp)=t^{d_i+1}F_i(p).
]
Here (H_i(p)=F_i(p)) because (E_i(p)=0).

If (j_i=j_{i-1}) (where (i\ge3)), then
[
F_i(p)=e_{n-i+1}((z_k-z_{j_i})_k)(p)=E_{i-1}(p)=0.
]
Thus the radial defect (Q_{i,\mathbf1}(tp)) vanishes identically in every component whose selected witness agrees with the immediately preceding one. Only positions where the selected label changes can contribute to this radial defect.

If all (F_i(p)) vanished, then (Q_{\mathbf1}(tp)=0) for every (t), contradicting the isolated-zero premise. Therefore any hypothetical homogeneous base point compatible with the premise must have (F_i(p)\ne0) for at least one index with (j_i\ne j_{i-1}).

This is only a necessary condition. It does not imply that a nonzero analytic arc of zeros of (Q_{\mathbf1}) exists: the nonzero radial defect at witness-change positions must be cancelled by a non-radial deformation, and no general solvability argument for those cancellation equations is known here.

## 3. Relation to the exact grid arc and the remaining gap

Ghosh's Theorem 5.2 proves
[
V(E_2,\ldots,E_{n-1})=\{0\}
\quad\Longleftrightarrow\quad
\text{uniform isolation near }\mathscr G_n.
]
The implication from a nonzero homogeneous common zero to a grid arc uses a Möbius transformation and generally approaches a grid point, not the all-ones coefficient vector. Therefore isolatedness of (Q_{\mathbf1}) does not directly contradict that arc.

The remaining implication is precisely
[
0\text{ isolated for }Q_{\mathbf1}
\quad\Longrightarrow\quad
V(E_2,\ldots,E_{n-1})=\{0\}.
]
The virtual-root formulation makes the missing bridge geometric: one must show that an underlying degree-(n) Casas--Alvero configuration forces non-isolatedness of the partial incidence scheme for ((X-1)f), despite the fact that the derivative witnesses at adjacent orders may change roots.

No proof of that bridge, and no counterexample satisfying the isolatedness premise, is established by this note.
