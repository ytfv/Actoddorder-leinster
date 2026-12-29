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


## 5. Blow-up chart: the exact role of the isolated-fibre premise

Let q=n-2 and choose a coordinate y_0 which is nonzero at a hypothetical leading-form base point p. Normalize p by y_0=1. On the corresponding blow-up chart write
\[
y=t(v_1,\ldots,v_{q-1},1).
\]
Since E_i and Gamma_i are homogeneous of degrees d_i and d_i+1,
\[
Q_{i,\mathbf1}(y)
=t^{d_i}\Phi_i(t,v),\qquad
\Phi_i(t,v)=E_i(v,1)+t\Gamma_i(v,1).
\tag{4}
\]
For t≠0, the common-zero equations Q_{i,\mathbf1}=0 are exactly \Phi_i=0. A leading base point p is a zero \Phi(0,v_0)=0 on the exceptional divisor t=0.

The origin-isolated premise for Q_{\mathbf1} therefore says that the zero set of \Phi near (0,v_0) has no points with t≠0. It does **not** say that (0,v_0) cannot be an isolated zero of the q equations \Phi_2,...,\Phi_{n-1} in the q-dimensional chart with coordinates (t,v).

For example, in the toy system from Section 3, the blow-up equations in the chart y=t, x=tv are
\[
\Phi_2(t,v)=v^2+2tv,\qquad
\Phi_3(t,v)=v+3t.
\]
Their only common zero near (0,0) is (0,0): substituting v=-3t gives 3t^2=0. Thus the exceptional-divisor base point is itself an isolated complete-intersection point, and there is no fixed-c=1 branch with t≠0. At c=(3,2), the equations change and a branch appears.

More generally, if the square Jacobian
\[
D_{(t,v)}\Phi(0,v_0)
\]
is invertible, the holomorphic inverse function theorem makes (0,v_0) an isolated zero of \Phi. Singularity of this Jacobian is necessary for a positive-dimensional local branch, but not sufficient: higher-order terms can still isolate the zero, as in elementary examples such as (v,t^2).

Thus a valid proof of Hypothesis L needs a special identity forcing every possible leading base point to be non-isolated in this blow-up chart for the *fixed* coefficient vector c=1 (or another argument excluding the base point). The known Möbius deformation does not do this: it moves the coefficients to the grid, and its tangent ratios are (d_i+1)/r_i. Conversely, a genuine counterexample to Hypothesis L would require a base point of the special E_i for which the blow-up fibre \Phi has an isolated zero at t=0, together with the isolatedness of the original c=1 fibre. No such special-family point is known here.

## 6. Base locus and the Casas--Alvero assertion: quantifiers

Fix the word j and unused index u throughout this section. A nonzero common zero p of E_2,...,E_{n-1} is precisely a nontrivial degree-n Casas--Alvero polynomial equipped with the *specified labelled witness assignment* and with the repeated root at the two positions j_1 and u.

Indeed, define
\[
f(X)=\prod_{k=1}^n(X-z_k(p)).
\]
The two indices j_1 and u give a root 0 of multiplicity at least two, so f and f^{[1]} share 0. For every i=2,...,n-1, the identity
\[
f^{[i]}(z_{j_i}(p))
=(-1)^{n-i}E_i(p)
\]
shows that f and its i-th Hasse derivative share the root z_{j_i}(p). Since p≠0, f is not X^n. Thus f is a nontrivial Casas--Alvero polynomial with the specified witness word.

Conversely, any nontrivial monic degree-n Casas--Alvero polynomial over an algebraically closed field of characteristic zero can be encoded by *some* word and unused index: choose a common root of f and f^{[1]}, which has multiplicity at least two; translate it to 0 and assign two of its root indices to j_1 and u. For each i=2,...,n-1 choose an index j_i witnessing the common-root condition for f and f^{[i]}. The resulting nonzero root vector p satisfies all E_i(p)=0.

Therefore the precise statements are:
\[
V(E^{\mathbf j,u}_2,\ldots,E^{\mathbf j,u}_{n-1})\setminus\{0\}\ne\varnothing
\]
if and only if there is a nontrivial Casas--Alvero polynomial realizing that fixed labelled word and unused-index placement; and
\[
\bigcup_{\mathbf j,u}
\left(V(E^{\mathbf j,u}_2,\ldots,E^{\mathbf j,u}_{n-1})\setminus\{0\}\right)
\ne\varnothing
\quad\Longleftrightarrow\quad
\text{a nontrivial degree-n Casas--Alvero polynomial exists}.
\tag{5}
\]
Thus proving the leading-form base-locus exclusion for **every** word and unused index is equivalent to the Casas--Alvero conjecture. For one fixed word, the base-locus statement is only the corresponding labelled subproblem.

The remaining implication specific to Hypothesis L is subtler:
\[
\text{the fixed-c=1 blow-up fibre has no }t\ne0\text{ points near the exceptional divisor}
\ \Longrightarrow\
\text{the exceptional divisor contains no common zero}.
\]
For arbitrary homogeneous-plus-higher-order systems it is false (Section 3). Whether the special elementary-symmetric identities force it for all words satisfying the isolated-fibre premise is the unresolved question.


## 7. Exact radical-ideal formulation of the missing local-algebra step

In the same chart, let w=v-v_0 and work in the convergent local ring
\[
R_p=\mathbb C\{t,w_1,\ldots,w_{q-1}\},\qquad
I_p=(\Phi_2,\ldots,\Phi_{n-1}).
\]
The analytic Nullstellensatz gives the exact equivalence
\[
t\in\sqrt{I_p}
\quad\Longleftrightarrow\quad
\text{the germ }V(I_p)\text{ at }(0,v_0)\text{ has no point with }t\ne0.
\tag{6}
\]
The forward implication is immediate from t^N in I_p for some N. For the reverse implication, t vanishes on the analytic zero germ, so it belongs to the radical ideal.

It follows that the fixed-fibre isolatedness premise is equivalent to
\[
t\in\sqrt{I_p}
\quad\text{at every projective base point }p\in V(E_2,\ldots,E_{n-1})\subset\mathbb P^{q-1}.
\tag{7}
\]
For this equivalence, cover the projective base locus by the finitely many coordinate charts; compactness of projective space handles directions outside the base locus, where the vector E is bounded away from zero. Thus there is no hidden assumption of a finite base locus.

The all-degree implication sought in Hypothesis L can therefore be stated as the following special-family radical assertion:
\[
\left[
t\in\sqrt{(\,E_i(v,1)+t\Gamma_i(v,1)\,)_{i=2}^{n-1}}
\text{ in the local ring at every projective base point }v_0
\right]
\Longrightarrow
V_{\mathbb P^{q-1}}(E_2,\ldots,E_{n-1})=\varnothing.
\tag{8}
\]
In (8), the radical is taken in the corresponding convergent local ring at (0,v_0), as in (6). A counterexample to Hypothesis L would require a nonempty projective base locus for the special elementary-symmetric forms for which this radical condition holds at every base point. The toy system in Section 3 has exactly this phenomenon for its single projective base point, but is not a special elementary-symmetric system.

Equivalently, failure of this radical membership at some base point gives a local analytic component on which t is not identically zero; by analytic curve selection it yields a nonzero convergent arc. This is the exact local-algebra form of the arc criterion in the question. This formulation turns the remaining problem into a concrete deformation-theoretic question about whether the exceptional parameter t is nilpotent in every local blow-up algebra. It does not solve that question.
