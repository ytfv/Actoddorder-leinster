# Boundary-root normalization and the Laguerre operator

**Status.** This is an unconditional exact reduction of a hypothetical nontrivial CA polynomial to a marked multipoint interpolation problem in a half-plane. The remaining interpolation nonvanishing statement is explicitly conjectural and is not used as a theorem. No full proof or counterexample is claimed.

This is complementary to [reduced_euler_beta_witness_capacity.md](reduced_euler_beta_witness_capacity.md): that note anchors at a maximum-multiplicity root and proves rootwise jet-capacity bounds; the present reduction anchors at an arbitrary boundary root and constructs a full consecutive witness sequence, including the initial repeated maximum-root block when the maximum is interior.

## 1. Normalize at a boundary root

Let f be a nontrivial monic Casas–Alvero polynomial of degree n. Choose any root B on the relative boundary of the convex hull of its distinct roots, and let m be its multiplicity. Such a boundary root exists. Translate B to 0 and rotate coordinates so that a supporting line through 0 has all roots in the closed right half-plane. Then
\[
f(z)=z^m g(z),\qquad d=n-m,\qquad g(0)\ne0,
\]
and all roots of g lie in the closed right half-plane.

We now choose a marked node c_s for every s=0,…,d−1 such that
\[
c_s\in Z(g)\cap\{\Re z>0\},\qquad
f^{(m+s)}(c_s)=0.
\tag{1}
\]
This is always possible, by a two-case argument.

- If some maximum-multiplicity root A (multiplicity M) lies on the boundary, choose B=A, so m=M. Then m+s≥M for every s, and the boundary-witness lemma says no boundary root can witness f^(m+s). Any CA witness lies strictly off the supporting line, hence in the open right half-plane and is a root of g.
- If no maximum-multiplicity root lies on the boundary, choose any boundary B. Then m<M and choose a maximum root A in the interior. For 0≤s<M−m, the order m+s is less than M, so A itself is a common root of f and f^(m+s) by multiplicity. For M−m≤s≤d−1, the derivative order is at least M, so the boundary-witness lemma forces every CA witness off the supporting line and into the open right half-plane. Thus all selected c_s are roots of f in the open right half-plane, hence roots of g.

So (1) is unconditional, including the case where every maximum-multiplicity root is interior. The argument does not assume that the chosen boundary root B has maximum multiplicity. In the second case, the existing [centroid-plus-one-witness obstruction](centroid_two_label_obstruction.md) further guarantees at least three distinct interior root labels; the initial marked block is the maximum root A, and the centroid is another interior label.

The centroid c of f is a root of f because it is the unique root of f^(n−1), and it lies in the relative interior of the root hull. Hence c is a root of g in the open right half-plane.

## 2. Exact Laguerre-operator identity

Let E=zD be the Euler differential operator. For every polynomial g,
\[
\boxed{D^m(z^m g)=\prod_{j=1}^{m}(E+j)g.}
\tag{2}
\]
Proof on monomials: for g(z)=z^\ell, both sides equal
\[
\frac{(m+\ell)!}{\ell!}z^\ell
=\prod_{j=1}^{m}(\ell+j)z^\ell.
\]
Write
\[
h:=f^{(m)}=L_mg,\qquad L_m:=\prod_{j=1}^{m}(E+j).
\]
The inverse operator also has an exact integral form:
\[
\boxed{g(z)=\frac1{(m-1)!}\int_0^1(1-t)^{m-1}h(tz)\,dt.}
\tag{2a}
\]
Indeed, on z^ℓ the integral multiplier is \(\frac1{(m-1)!}B(\ell+1,m)=\ell!/(m+\ell)!\), the reciprocal of the multiplier \((m+\ell)!/\ell!\) in (2). Thus every selected node c_s also satisfies the exact weighted-integral identity \(\int_0^1(1-t)^{m-1}h(tc_s)dt=0\). This may be useful for a half-plane nonvanishing argument, but no such argument is established here.

Then (1) is exactly
\[
\boxed{\forall s\in\{0,\ldots,d-1\},\quad
\exists c_s\in Z(g)\cap\{\Re z>0\}:\ h^{(s)}(c_s)=0,
\qquad h=L_mg.}
\tag{3}
\]
This is a full consecutive derivative-witness family: no derivative order is missing. All roots of g lie in the closed right half-plane, while every selected witness node lies in the open half-plane.

The centroid c is the centroid of h as well. Indeed, g is monic of degree d and its roots sum to nc, since f has m roots at 0 and centroid c. Under L_m, the coefficients of z^d and z^(d−1) are multiplied by (d+1)_m and (d)_m, respectively. Their ratio is
\[
\frac{(d)_m}{(d+1)_m}=\frac{d}{d+m}=\frac dn.
\]
Thus the roots of h sum to dc, so h^(d−1) has its unique root at c. This is consistent with (3), since c is a root of g.

The unrestricted conjecture is therefore reduced to excluding nonconstant g with roots in a closed half-plane and h=L_mg such that every derivative h^(s), s=0,…,d−1, shares a root with g in the open half-plane, with the centroid constraint above.

## 3. Hostile test: a tempting stronger lemma is false

A tempting shortcut would be to claim that g and L_mg are always coprime when the roots of g lie in the right half-plane and the centroid c of f is a root of g. This is false, even with all roots positive real.

Let
\[
s_0=\frac{299+11\sqrt{65}}{98},\qquad
g(z)=(z-1)(z^2-4z+s_0).
\]
Since 0<s_0<4 and s_0\ne3, the three roots 1 and 2±√(4−s_0) are distinct and positive. With m=2 and f(z)=z^2g(z), the degree is n=5 and the centroid is 1, which is a root of g.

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

Thus this f has a double boundary root at 0, three simple positive roots of g (all in the open right half-plane), and:
- f''=h shares a root with f;
- f'''=h' shares no root with f;
- f''''=h'' shares the centroid root 1 with f.

It is not a Casas–Alvero counterexample: the middle derivative order is missing. It is an exact counterexample to the shortcut “one high derivative sharing a root with g is impossible,” and shows why the *entire consecutive witness family* in (3) must be used.

It also defeats a centroid-only shortcut. The two roots of h' are \(1\pm\sqrt{(6-s_0)/10}\), both positive. Choose c_0 to be the positive common root of g and h, c_1 to be either root of h', and c_2=1. Then h^(s)(c_s)=0 for s=0,1,2 and all three marked nodes are positive, while g(c_2)=0; nevertheless g(c_1)\ne0. Thus even the full Abel–Goncharov derivative sequence plus the centroid root equation alone is insufficient: the root-value equations g(c_s)=0 at *every* marked node are essential.

## 4. Exact marked-witness recurrence

The boundary normalization gives a triangular system with no conjectural step. Write
\[
f(z)=\sum_{j=m}^{n}a_jz^j,\qquad a_n=1,
\]
and choose the marked node c_(q−m) for each q=m,…,n−1. The equation f^(q)(c_(q−m))=0 is equivalent to
\[
\boxed{a_q=-\sum_{j=q+1}^{n}\binom jq a_jc_{q-m}^{j-q}.}
\tag{4}
\]
This determines a_m,…,a_(n−1) successively in descending order as exact polynomials in the marked nodes. Every root c_i of g must then satisfy
\[
\boxed{\sum_{j=m}^{n}a_jc_i^j=0.}
\tag{5}
\]
Equations (4)–(5) are the multivariate marked-witness system for the unrestricted problem. The first M−m marked nodes in the second case of §1 are all the same maximum root A; the later nodes are genuine high-order CA witnesses. In the first case, all marked nodes are high-order witnesses.

For two witness labels, specializations of (4) reduce to the descent-set/Pascal obstruction and the exact two-interior resultants recorded elsewhere in this folder. For three or more labels, a multivariate nonvanishing theorem for (4)–(5) is still missing.

## 5. The exact multipoint matrix

Write
\[
g(z)=\sum_{\ell=0}^{d}b_\ell z^\ell,
\qquad
h(z)=\sum_{\ell=0}^{d}(m+\ell)_{\underline m}b_\ell z^\ell,
\]
where \((x)_{\underline m}=x(x-1)\cdots(x-m+1)\). For a nonzero witness node c_i, the conditions g(c_i)=0 and h^(s)(c_s)=0 become
\[
\sum_{\ell=0}^{d}b_\ell c_i^\ell=0,
\]
\[
\sum_{\ell=0}^{d}(m+\ell)_{\underline m}
(\ell)_{\underline s}b_\ell c_s^\ell=0.
\tag{6}
\]
The second equation is imposed once for every s=0,…,d−1. Keeping just the root-value rows for the distinct selected witness nodes C⊂Z(g)∩{Re z>0} gives a rectangular generalized confluent-Vandermonde system with one value row for each selected node and d marked derivative rows. These nodes all lie in the open right half-plane. Boundary roots of g give additional value rows, which can only strengthen the system and need not be used in the candidate lemma.

A natural candidate is that this full consecutive system has trivial kernel for distinct selected witness nodes in a common open half-plane. This is **only a conjectural interpolation lemma** at present: it is not used as a theorem in this repository. The exact example in §3 shows that omitting even one middle derivative row can leave a nonzero kernel. A proof must exploit all d rows and the half-plane geometry, not merely the number of rows. The exact small-deficiency checks [laguerre_three_node_rank_d3_d4.py](laguerre_three_node_rank_d3_d4.py) (m=1,…,5; d=3,4), [laguerre_three_node_rank_d5.py](laguerre_three_node_rank_d5.py) (m=2; d=5), [laguerre_three_node_rank_d6.py](laguerre_three_node_rank_d6.py) (m=2; d=6), and [laguerre_three_node_rank_d7.py](laguerre_three_node_rank_d7.py) (m=2; d=7) certify full column rank for three distinct nodes. The d=6 and d=7 checks reduce 729 and 2187 assignments to 122 and 365 node-permutation orbits, respectively, and prove each pairwise-resultant gcd is a nonzero constant. The exact two-node checks [two_interior_matrix_gcd_d9_d10.py](two_interior_matrix_gcd_d9_d10.py) also certify the corresponding rank obstruction for m=2, d=9,10, checking all 512 and 1024 assignments by a univariate gcd. The separate [d=11 check](two_interior_matrix_gcd_d11.py) certifies all 2048 assignments in the same way. The [d=12 check](two_interior_matrix_gcd_d12.py) certifies all 4096 assignments. These are finite diagnostics only, not a general proof.

## 6. Centroid-reflection constraint on every marked witness

Let c be the centroid of f, and let c_s be a common root of f and f^(n−k), where k=n−m−s≥2. The roots of f^(n−k) have centroid c and lie in the convex hull H of the roots of f, by the coefficient formula and iterated Gauss–Lucas. Removing the root c_s, the remaining k−1 roots have average
\[
\boxed{\frac{kc-c_s}{k-1}=c+\frac{c-c_s}{k-1}\in H.}
\tag{7}
\]
For the quadratic derivative (k=2), this says that if c_s witnesses f^(n−2), then the reflected point 2c−c_s is also a root of f^(n−2) and lies in H.

This is an unconditional necessary condition, but it is not yet a contradiction: the reflected point need not be a root of f, and a convex hull can contain it. It may be useful when combining the marked sequence with the supporting half-plane and the operator system (6).

## 7. Precise remaining obstacle

The boundary normalization and operator identity are unconditional. The missing step is a theorem excluding a nonconstant polynomial g with all roots in a closed half-plane, a marked sequence c_0,…,c_(d−1) of roots in the open half-plane, and
\[
(L_mg)^{(s)}(c_s)=0\qquad(0\le s<d),
\]
subject also to the centroid constraint inherited from f. The exact recurrence (4) and matrix (6) retain all witness labels; no residue-profile or row-count shortcut is being substituted for them.

No general multipoint interpolation theorem has been proved, no Lean formalization has been completed, and no full Casas–Alvero proof or counterexample is claimed.


When the chosen boundary root is itself a maximum-multiplicity root (m=M), the existing per-node load theorem [boundary_max_witness_load_bound.md](boundary_max_witness_load_bound.md) adds the exact restriction
\[
m_i+\#\{s:c_s=c_i\}\le d
\]
for every interior root c_i of multiplicity m_i. This is a useful extra constraint on (6), but its sum over nodes does not force a contradiction. When no maximum root is on the boundary, the first M−m entries of the marked sequence are all the same interior maximum root A; the remaining entries are high-order witnesses. Both cases are retained in the unconditional reduction above.
