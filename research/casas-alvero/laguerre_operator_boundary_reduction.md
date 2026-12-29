# Boundary normalization and the Laguerre operator

**Purpose.** Recast the unrestricted many-interior-root problem as a stability/interpolation problem for one degree-δ polynomial. This is an exact reduction, not a proof of the remaining interpolation statement.

## 1. Boundary normalization

Let f be a nontrivial monic Casas–Alvero polynomial of degree n, and **assume** that a root A of maximum multiplicity M lies on the boundary of the convex hull of the roots. This assumption is automatic in the exactly-two-interior-label case, because then the pairwise Pascal inequality and the fact that all high witnesses are assigned to those two labels give m_i+m_j≤M. It is not currently known for three or more interior labels; the reduction below is conditional on a boundary maximum.

Translate A to 0. Choose a supporting line through 0 and rotate coordinates so all roots lie in the closed right half-plane. Then
\[
f(z)=z^M g(z),\qquad \deg g=\delta=n-M,\quad g(0)\ne0.
\]
All roots of g lie in the closed right half-plane. Gauss–Lucas puts every root of f^(q) in that closed half-plane. If a root of f^(q) lay on the supporting line, the strict boundary case of Gauss–Lucas would force it to be a root of f; the boundary multiplicity lemma would then force multiplicity at least q+1>M. Hence every root of f^(q), q≥M, is in the open right half-plane.

The centroid c of the roots of f is a root of f because it is the unique root of f^(n−1); it is not on the supporting line, so c is a root of g in the open right half-plane. Every high-order CA witness is also a root of g in the open right half-plane.

## 2. Exact Laguerre-operator identity

Let E=zD be the Euler differential operator. For every polynomial g,
\[
\boxed{D^M(z^M g)=\prod_{j=1}^{M}(E+j)g.}
\tag{1}
\]
Proof on monomials: for g(z)=z^\ell, both sides equal
\[
\frac{(M+\ell)!}{\ell!}z^\ell
=\prod_{j=1}^{M}(\ell+j)z^\ell.
\]
Write
\[
h:=f^{(M)}=L_Mg,\qquad L_M:=\prod_{j=1}^{M}(E+j).
\]
Then for every s=0,…,δ−1,
\[
h^{(s)}=f^{(M+s)}
\]
has a common root with g. In other words, there must be a finite set C of roots of g in the open right half-plane such that
\[
\boxed{\forall s\in\{0,\ldots,\delta-1\},\quad
\exists c_s\in C:\ h^{(s)}(c_s)=0,\quad h=L_Mg.}
\tag{2}
\]
The centroid c is one of the roots of g and is the centroid of h as well. Indeed, if g is monic and its roots sum to nc, the coefficients of z^δ and z^(δ−1) are multiplied by (δ+1)_M and (δ)_M respectively under L_M, whose ratio is δ/(δ+M)=δ/n; hence the roots of h sum to δc. Thus h^(δ−1)(c)=0, as required by (2).

This formulation retains the crucial half-plane geometry and all marked derivative witnesses. It does not replace them by an unmarked root-count profile.

## 3. Hostile test: a tempting stronger lemma is false

A tempting shortcut would be to claim that g and L_Mg are always coprime when the roots of g lie in the right half-plane and the centroid c of f is a root of g. This is false, even with all roots positive real.

Let
\[
s_0=\frac{299+11\sqrt{65}}{98},\qquad
g(z)=(z-1)(z^2-4z+s_0).
\]
Since 0<s_0<4 and s_0\ne3, the three roots 1 and 2±√(4−s_0) are distinct and positive. Their sum is 5. With M=2 and f(z)=z^2g(z), the degree is n=5 and the centroid is 1, which is a root of g.

The operator gives
\[
h=L_2g=20z^3-60z^2+6(4+s_0)z-2s_0.
\]
Direct exact resultants are
\[
\operatorname{Res}_z(g,h)
=16s_0(s_0-4)(49s_0^2-299s_0+416)=0,
\]
but
\[
\operatorname{Res}_z(g,h')
=216(s_0-6)(81s_0^2-392s_0+336)\ne0.
\]
The last inequality is exact: the quadratics 49s²−299s+416 and 81s²−392s+336 are coprime, and s_0 is not 6. Also h''(z)=120(z−1), so h'' shares the centroid root 1 with g.

Thus this f has a double boundary root at 0, three simple positive interior roots, and:
- f''=h shares a root with f;
- f'''=h' shares no root with f;
- f''''=h'' shares the centroid root 1 with f.

It is not a Casas–Alvero counterexample: the middle derivative order is missing. It is an exact counterexample to the shortcut “one high derivative sharing a root with g is impossible,” and shows why the *entire consecutive witness family* in (2) must be used.

## 4. Precise remaining obstacle

Conditional on a boundary maximum, the remaining problem is to exclude nonconstant g with roots in a closed half-plane, at least one selected root in its open half-plane, and h=L_Mg such that every derivative h^(s), s=0,…,δ−1, shares a root with g in the open half-plane, together with the centroid constraint above. The separate case where every maximum-multiplicity root lies in the interior is not covered by this reduction.

A viable proof must use the whole marked sequence c_0,…,c_(δ−1), not just gcd(g,h), root multiplicity profiles, or the fact that h is half-plane-rooted. The exact example in §3 rules out the first of those shortcuts. No general multipoint interpolation theorem has been proved here; no Lean formalization or full Casas–Alvero proof is claimed.


## 5. Marked-witness recurrence in the boundary coordinate

The same reduction gives a triangular exact system. Write
\[
f(z)=\sum_{j=M}^{n}a_jz^j,\qquad a_n=1,
\]
and choose one marked witness \(\omega_q\in Z(g)\cap\{\Re z>0\}\) for each q=M,…,n−1. The equation f^(q)(ω_q)=0 is equivalent to
\[
\boxed{a_q=-\sum_{j=q+1}^{n}\binom jq a_j\omega_q^{j-q}.}
\tag{3}
\]
This determines a_M,…,a_(n−1) successively in descending order as exact polynomials in the marked witnesses. Every interior root c_i of f must then satisfy the additional equations
\[
\boxed{\sum_{j=M}^{n}a_jc_i^j=0.}
\tag{4}
\]
For two witness labels, specializations of (3) reduce to the descent-set/Pascal obstruction already proved. For three or more labels, (3)–(4) is the multivariate marked-witness system that must be shown inconsistent under the common-half-plane condition. A row-count argument alone is insufficient: the repository's exact multipoint rank counterexamples show that incomplete derivative families can have nontrivial kernels.


## 6. The exact multipoint matrix still to control

Write
\[
g(z)=\sum_{\ell=0}^{\delta}b_\ell z^\ell,
\qquad
h(z)=\sum_{\ell=0}^{\delta}(M+\ell)_{\underline M}b_\ell z^\ell,
\]
where \((x)_{\underline M}=x(x-1)\cdots(x-M+1)\). For a nonzero witness node c_i, the conditions g(c_i)=0 and h^(s)(c_i)=0 become
\[
\sum_{\ell=0}^{\delta}b_\ell c_i^\ell=0,
\]
\[
\sum_{\ell=0}^{\delta}(M+\ell)_{\underline M}
(\ell)_{\underline s}b_\ell c_i^\ell=0.
\tag{5}
\]
The second equation is imposed at one selected node c_(i(s)) for each s=0,…,δ−1. Thus the global obstruction is a rectangular generalized confluent-Vandermonde system with t root-value rows and δ marked derivative rows.

A natural candidate is that this full consecutive system has trivial kernel when the nodes lie in a common open half-plane. This is **only a conjectural interpolation lemma** at present: it is not used as a theorem in this repository. The exact example in §3 shows that omitting even one middle derivative row can leave a nonzero kernel. A proof must exploit all δ rows and the half-plane geometry, not merely the number of rows.


## 7. Centroid-reflection constraint on every marked witness

There is also a direct geometric condition on the marked nodes. Let c be the centroid of f, and let b be a common root of f and f^(n−k), where k=n−q≥2. The roots of f^(n−k) have centroid c and lie in the convex hull H of the roots of f, by the coefficient formula and iterated Gauss–Lucas. Removing the root b, the remaining k−1 roots have average
\[
\boxed{\frac{kc-b}{k-1}=c+\frac{c-b}{k-1}\in H.}
\tag{6}
\]
For the quadratic derivative (k=2), this says that if b witnesses f^(n−2), then the reflected point 2c−b is also a root of f^(n−2) and lies in H.

This is an unconditional necessary condition, but it is not yet a contradiction: the reflected point need not be a root of f, and a convex hull can contain it. It may be useful when combining the marked sequence with the supporting half-plane and the operator system (5).
