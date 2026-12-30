# A split coefficient in the minimal discrete branch forces many conjugacy classes and escape

This is conditional on the existence of a rationally split noncentral a in the actual residual A. It uses exact support/complementary density, not ambient approximation. It does not establish that split existence or a unipotent.

Assume the usual minimal-support setup: S is a finite nonempty set of primes, A=H∩SL₂(Z[1/S]) is Zariski-dense and individually discrete at every p∈S, and H projects densely onto G^S=∏'_{q∉S}SL₂(Q_q). Write K^S=∏_{q∉S}SL₂(Z_q). Let a∈A have distinct rational eigenvalues λ,λ⁻¹, with λ=A₀/B₀ in lowest terms (A₀ signed, B₀>0). Since A is p-discrete and a has infinite order, it is p-hyperbolic at every p∈S: integral p-adic trace would give bounded powers and contradict discreteness. Thus v_p(λ)≠0 at every p∈S. Outside S, λ is a local unit. Put
```
N_m=|A₀^(2m)−B₀^(2m)|,  k_q=v_q(N_m) (q∉S).
```
All prime factors of N_m are outside S, and N_m grows as max(|A₀|,B₀)^(2m).

## 1. Fixed vertices and exact virtual conjugacy correspondence

For any regular semisimple x∈A, let X_x=(G^S/K^S)^x be the set of fixed exterior vertices (tuples of standard SL₂-orbit tree vertices, standard at almost all primes). Let T_H=C_H(x). Then
```
T_H \ X_x  ≅  {A-conjugacy classes in (H·x)∩A}.
```
Indeed each vertex v can be written h⁻¹K^S by complementary density and openness of K^S. Fixedness is equivalent to hxh⁻¹∈A. A different representative h' of v differs from h by left multiplication by A, giving the same A-conjugacy class. If h'xh'⁻¹=b hxh⁻¹b⁻¹ with b∈A, then h'⁻¹ b h∈T_H maps v to v'. The converse follows by reversing this computation.

For x=a^m the centralizer T_H is independent of m, since no eigenvalue power is scalar.

## 2. Large finite family of fixed vertices

At each exterior q, the split torus centralizer of a has an axis in the q-tree. In a local eigenbasis a^m acts by diag(λ^m,λ^(−m)). Its fixed subtree includes the tube of radius k_q=v_q(λ^(2m)−1) around this axis. This follows equally from the lattice description of a vertex off the axis: at distance r its transverse coordinate is taken modulo q^r; scaling the coordinate by λ^(2m) preserves it when r≤v_q(λ^(2m)−1).

If k_q≥1, choose one vertex on the axis whose parity equals k_q modulo 2 (relative to the standard even SL₂ orbit). There are exactly (q−1) q^(k_q−1) vertices at distance k_q from the axis with that projection: q−1 branches leave the axis and every further step has q choices. These vertices are even and fixed by a^m. If k_q=0 choose the standard vertex, which is on the axis since a is integral there and distinct eigenvalues remain distinct mod q. Taking the product over q yields a finite family
```
Y_m ⊂ X_(a^m),   |Y_m|=∏_{q|N_m}(q−1)q^(k_q−1)=φ(N_m).
```
This construction works even at primes where the rational eigenbasis is not integral: parity exists on every apartment and the tube statement is invariant under the local change of basis.

Every t∈T_H taking two members of Y_m to each other has zero rational eigenvalue valuations at every exterior prime. Indeed it is a translation along each split axis (not a Weyl inversion), so must preserve the prescribed projection vertex, hence have zero translation length. Write
```
T_ext = {t∈T_H : v_q(eigenvalue(t))=0 for all q∉S}.
```
The subgroup T_A=T_H∩A has finite index in T_ext: at all but finitely many exterior primes, the eigenbasis is integral with unit determinant so local torus units fix the original standard vertex automatically; at each remaining prime the unit subgroup of the split torus is compact and hence its orbit of the original vertex is finite. The simultaneous standard-vertex stabilizer is exactly T_A.

Discreteness of A at one p∈S shows T_A is cyclic up to ±I. The valuation map on the p-split torus takes values in Z; its kernel in T_A is finite (compact intersection with discrete), and rational torsion eigenvalues are only ±1. Thus choose a generator a_0 modulo center and write a=±a_0^r, r≠0. On Y_m the element a^m fixes every vertex, and the center acts trivially, so T_A orbits meet Y_m in at most |r|m points. Allowing T_ext multiplies this bound by its fixed finite index over T_A. (It suffices to count full orbits since a^m fixes every point of X_(a^m) and T_H commutes with it.)

By the exact correspondence, the number C_m of A-conjugacy classes of H-conjugates of a^m inside A is therefore
```
C_m ≥ φ(N_m)/(C m) ≫ N_m/(m log log(3N_m))
     ≫ max(|A₀|,B₀)^(2m)/(m(1+log m)).
```
The standard uniform totient estimate φ(n)≫n/log log(3n) is used only for the last quantitative form. The exponential form C_m≥exp((2log max(|A₀|,B₀)−o(1))m) also follows elementarily from φ(n)/n≥2^(−ω(n)) and ω(n)=o(log n).

## 3. Forced escape in the p-tree quotient

All these conjugacy classes have the same p-translation length
```
L_p(m)=2m |v_p(λ)|.
```
In a discrete subgroup of SL₂(Q_p), the number of elements moving a base vertex o at most D is O_A(p^D), by the bound on the number of tree vertices in a ball and the finite vertex stabilizer. If an A-conjugacy class has an axis representative meeting the radius-R ball about o, it has an element representative moving o by at most L_p(m)+2R. Consequently the number of such classes is at most O_A(p^(L_p(m)+2R)).

If |S|≥2, some p∈S satisfies |v_p(λ)|log p<log max(|A₀|,B₀). Indeed the latter is the maximum of the sums of the positive and negative valuation contributions; distinct single prime powers cannot be equal. For that p, and any fixed
```
0<δ < (log max(|A₀|,B₀)−|v_p(λ)|log p)/log p,
```
the proportion of the lower-bounded conjugacy families which admit an axis representative within δm of o is exponentially small as m grows. Thus a split element in this minimal branch forces genuine linear escape of many periodic axes, rather than compact return.

If S={p}, then |λ|=p^k or p^(−k) up to sign, and N_m≈p^L_p(m). Using the critical summability of the residual A proved in the prior topology notes, uniformly bounded return of all these classes is also impossible: distinct classes supply distinct elements of displacement ≤L_p(m)+O(1); their contribution to Σ_{g∈A} p^(−d(o,go)) is ≫1/(m(1+log m)), which diverges. There is no duplication between positive m because their traces/translation lengths differ. This conclusion is conditional on that summability and does not claim a pointwise linear escape in the singleton case.

## 4. Scope

These class proliferation and escape estimates are actual consequences of a split a, p-discreteness of A, and complementary density; no assumption of full rational torus membership is needed. They strengthen the arithmetic obstruction to a simple compact-return proof. In an infinite-covolume quotient there can be arbitrarily many escaping periodic axes of a fixed length, so neither estimate contradicts the actual open branch by itself. The missing step is using full Springer uniqueness to rule out this escape, or independently forcing a split coefficient / partner collision. No such step is proved here.