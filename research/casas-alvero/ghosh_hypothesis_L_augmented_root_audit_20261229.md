# Hypothesis L: appended-root identity and a filtered-local-algebra obstruction

Date: 2026-12-29

## 1. Exact appended-root identity

Put d_i=n-i and
\[
\Delta_i=(z_k-z_{j_i})_{k=1}^n,\qquad
E_i=e_{d_i}(\Delta_i),\qquad
F_i=e_{d_i+1}(\Delta_i),\qquad
\Gamma_i=F_i-z_{j_i}E_i.
\]
For c_i\ne0, the elementary-symmetric addition identity
\[
e_{d_i+1}(a_1,\ldots,a_n,b)
=e_{d_i+1}(a_1,\ldots,a_n)+b\,e_{d_i}(a_1,\ldots,a_n)
\]
gives the exact formula
\[
\boxed{
Q_{i,\mathbf c}
=c_i\,e_{d_i+1}\bigl(\Delta_i\sqcup\{c_i^{-1}-z_{j_i}\}\bigr).
}
\tag{1}
\]
In particular,
\[
Q_{i,\mathbf 1}
=e_{n+1-i}\bigl((z_k-z_{j_i})_{k=1}^n,\ 1-z_{j_i}\bigr).
\tag{2}
\]

Let
\[
P(X)=(X-1)\prod_{k=1}^n(X-z_k).
\]
For a monic polynomial with roots w_1,...,w_{n+1}, its i-th Hasse derivative at alpha is
\[
P^{[i]}(\alpha)
=(-1)^{n+1-i}e_{n+1-i}((w_\ell-\alpha)_{\ell=1}^{n+1}).
\]
Consequently
\[
\boxed{
P^{[i]}(z_{j_i})=(-1)^{n+1-i}Q_{i,\mathbf1}(\mathbf y).
}
\tag{3}
\]
Since z_{j_1}=z_u=0, P has a double root at zero, so P and P^{[1]} already share zero. Thus the all-ones fibre is exactly the partial Casas--Alvero incidence system for the degree-(n+1) polynomial P, with the extra root fixed at 1 and the derivative orders 2,...,n-1 witnessed at the selected roots z_{j_i}. The order-n condition is not imposed.

More generally, (1) says that c_i corresponds to a virtual appended root a_i=c_i^{-1}, separately for each derivative order. At a grid coordinate c_i=(n+1-i)/r_i, this virtual root is
\[
a_i=\frac{r_i}{n+1-i}.
\]
This makes explicit why the all-ones fibre and the special-grid fibres encode different geometric configurations: c_i=1 uses the same appended root 1 for every i, while a general grid point uses order-dependent virtual roots.

## 2. The arc's integer r_i records a marked-witness persistence length

Suppose p is a nonzero common zero of all E_i, let alpha_i=z_{j_i}(p), and set
\[
A_{i,r}=e_{n-i+r}((z_k(p)-\alpha_i)_{k=1}^n).
\]
If f(X)=prod_k(X-z_k(p)), then
\[
A_{i,r}=(-1)^{n-i+r}f^{[i-r]}(\alpha_i).
\]
Therefore the first nonzero index
\[
r_i=\min\{r\in\{1,\ldots,i-1\}:A_{i,r}\ne0\}
\]
has a direct witness meaning: alpha_i is a common root of f and of the consecutive Hasse derivatives of orders i,i-1,...,i-r_i+1, but not of order i-r_i. The coefficient-grid limit in Ghosh's Möbius arc is exactly
\[
c_i(0)=\frac{n+1-i}{r_i}.
\]
If all A_{i,r} for 1<=r<i vanish, the same identities give E_i=Gamma_i=0 along the transformed arc, and the grid coordinate can be chosen as n+1-i (r_i=1).

This reframes the grid coordinates as local persistence data of each marked derivative witness. It does not, by itself, link those data to isolatedness of the all-ones fibre.

## 3. Why degree filtration and isolatedness alone cannot prove the missing implication

The following two-variable model has exactly the same degree pattern as the n=4 family (degrees 2 and 1 for the leading forms, with one-higher-degree corrections):
\[
\widehat E_2=x^2,\quad \widehat\Gamma_2=2xy^2,
\qquad
\widehat E_3=x,\quad \widehat\Gamma_3=3y^2,
\]
and
\[
\widehat Q_{2,\mathbf c}=x^2+2c_2xy^2,\qquad
\widehat Q_{3,\mathbf c}=x+3c_3y^2.
\]
At the all-ones coefficient vector, the origin is isolated: from
\[
\widehat Q_{3,\mathbf1}=0\implies x=-3y^2
\]
we obtain
\[
\widehat Q_{2,\mathbf1}=3y^4,
\]
so the only common zero is (0,0).

But the leading forms have the nonzero common zero p=(0,1):
\[
\widehat E_2(p)=\widehat E_3(p)=0.
\]
At the numerical n=4 grid point (c_2,c_3)=(3,2), there is an exact nonzero analytic arc:
\[
y(t)=t,\qquad x(t)=-6t^2,
\]
because
\[
\widehat Q_{3,(3,2)}(x(t),y(t))=0,
\qquad
\widehat Q_{2,(3,2)}(x(t),y(t))
=x(t)(x(t)+6y(t)^2)=0.
\]
Thus the all-ones fibre is isolated, yet the initial homogeneous system has a base point and a grid arc exists.

**This is not a counterexample to Hypothesis L.** The model does not arise from the special elementary-symmetric forms E_i and Gamma_i. It proves only that no argument using isolatedness at c=1, the degree sequence, and generic filtered-local-algebra facts alone can establish Hypothesis L. The special symmetric identities must supply the missing obstruction.

## 4. Status

The exact special-family equivalence and the Möbius grid-arc construction are audited in the repository's ghosh_hypothesis_L_exact_equivalence_audit.md and ghosh_hypothesis_L_grid_arc_audit.md. The degree-four case is handled separately in ghosh_hypothesis_L_degree4.md.

The all-degree implication still to be proved or disproved is
\[
Q_{\mathbf1}^{-1}(0)\text{ is isolated at }0
\quad\Longrightarrow\quad
V(E_2,\ldots,E_{n-1})=\{0\}.
\]
No proof or genuine counterexample to this implication is claimed here.
