# A finite semisimple-label Plücker pinning countermodel

This is a rigorous obstruction to a **local** proposed gluing implication, not a counterexample to Springer 19.79. The ambient group here is SL₂(Q), which contains unipotents. Nevertheless the finite table constructed below contains no noncentral trace-±2 relative labels. Its determinant quadratics can be arranged coprime except forced identical/inverse relative labels and an intentional single-torus cyclic family. An actual fixed h has an entire nonstandard cyclic Lucas deformation, which cannot extend to the finite table.

Consequently finite semisimplicity/coprimeness and private-prime arithmetic independence of orbit labels do not themselves guarantee gluing across multiplication relators, even when the generators are replaced by generic semisimple factors and all relators are triangulated with independent movable frames. Full NIU of H outside the finite table remains essential; this result does not rule out a future argument exploiting that global condition.

## 1. Explicit finite pinning equations

Use rational matrices U=U(1), V=V(1) (upper and lower unit shears), and D_q=diag(q,q⁻¹), q=2,3,5. They satisfy

```
D_q U D_q⁻¹ = U^(q²)
D_q⁻¹ V D_q = V^(q²)
(U V⁻¹ U)^4 = I
(U V⁻¹)^6 = I
```

Consider ANY solution in SL₂(C). If λ is an eigenvalue of the image of U, the conjugacy equations imply λ^(q²) ∈ {λ,λ⁻¹}. Thus the order of λ divides one of 3,5; one of 8,10; and one of 24,26, forcing λ=1. Likewise for V. Therefore the images of U,V have trace two.

Write x=tr(UV⁻¹) for the images. Cayley–Hamilton gives tr(UV⁻¹U)=2x−2. The order-dividing-4 relation forces 2x−2∈{-2,0,2}, and the order-dividing-6 relation forces x∈{-2,-1,1,2}. Hence x∈{1,2}. In the case x=2, UV⁻¹ is finite-order trace two and therefore I. The other torsion relation then gives U=V=I. In the case x=1, tr(UV)=3, and tr(U^n V)=n+2 for every nonnegative integer n, by U^n=I+n(U−I).

For any integer t>2 let h=U^(t−2)V and add the corresponding relator. The actual rational trace is t, and EVERY complex solution of the finite system has tr(h)∈{2,t}.

## 2. Choose h with a genuinely flexible cyclic Lucas family

Choose an integer t>2 such that the Lucas values U_m(t), m≥2, are multiplicatively independent, using the same CRT/primitive-divisor mechanism as the existing fixed-witness note. Here U_1(t)=1, U_2(t)=t and U_{m+1}=tU_m−U_{m−1}.

For completeness, for each 2≤m≤30 choose distinct large prime q_m≡1 mod 2m with q_m∤2m. Select λ of order 2m in F_{q_m}^*, put t_0=λ+λ⁻¹. Then U_m(t_0)=0 but U_j(t_0)≠0 for 1≤j<m. The root is simple: derivative of λ^m−λ^(−m) at this root is 2m λ^(m−1)≠0, λ−λ⁻¹≠0, and d(λ+λ⁻¹)/dλ≠0. Choose a lift modulo q_m² giving valuation exactly one. CRT gives such t>2 simultaneously. For m>30, the Bilu–Hanrot–Voutier primitive divisor theorem for the Lucas pair (roots of z²−tz+1) gives a prime divisor of U_m not dividing earlier U_j. This pair is nondegenerate with coprime nonzero sum t and product 1. In any multiplicative relation use the primitive prime for the largest index to force that exponent zero; downward induction proves independence.

Fix transcendental t'∈C. The odd multiplicative assignment U_m(t)↦U_m(t') and −1↦−1 extends to an odd homomorphism φ:Q^*→C^* by divisibility of C^*. For any rational v not on an h-eigenline,
```
det(h^i v,h^j v)=U_{j−i}(t) det(v,hv)
```
with the natural extension to negative indices. Applying φ produces a rank-two skew determinant kernel on the entire cyclic orbit, realized by powers of a complex determinant-one matrix of trace t' and suitable initial vector/scale. The cyclic deformation is therefore genuinely available.

The goal here is to show that no odd multiplicative φ with φ(t)=t' can preserve the Plücker identities of a certain larger finite rational orbit table, even though all relative labels in that table are semisimple.

## 3. Replace nonsemisimple generators and triangulate the pinning relators

For each original generator x in the finite system choose generic rational S_x in SL₂(Q) so that both S_x and T_x=S_x⁻¹x are noncentral semisimple. These conditions exclude proper algebraic subsets of SL₂ and so can be met over Q. Replace every occurrence of x by S_x T_x (and inverse by reversed inverse factors). We can retain h itself as a semisimple generator, including the defining relator using the factors of U,V. Reconstruct x by the product of its two assigned matrices.

Read each substituted relator with left prefixes p₀=I, p_i=g_i p_{i−1}, p_N=I (reverse the letter-list if necessary to match the written product). Consecutive differences are conjugate to g_i and semisimple. For this polygon choose a single generic rational r and triangulate by vertex triples (p_{i−1},p_i,r). All left edge labels are noncentral semisimple. More strongly the three projective relative elements in any triangle have pairwise disjoint eigenline sets: with A=p_{i−1}⁻¹p_i and B=p_{i−1}⁻¹r, the elements are A,B,A⁻¹B up to inverse. Choose B avoiding both eigenlines of A and requiring B,A⁻¹B semisimple. If A and A⁻¹B had a common eigenline, so would A and B; likewise if B and A⁻¹B did. These are finite open conditions on r across the polygon and can all hold.

If prefix vertices repeat nonconsecutively, no problem: separate triangles use independent frames. Adjacent vertices are distinct projectively by the generic noncentral generators. Duplicate identical relators may simply be treated separately.

## 4. Independent right markers produce an all-semisimple finite relative label table

For each triangle T choose two independent generic rational matrices C_T,D_T (right markers). For its three vertices p include the six elements p C_T,p D_T. For the cyclic witness take two additional independent markers C₀,D₀ and include C₀,D₀,h C₀,h D₀,h² C₀,h² D₀.

Call the whole resulting finite group-element set E. Its relative elements are of the form M_i⁻¹ A M_j, where M_i,M_j range over the independent markers and A is one of finitely many fixed rational matrices determined by the prefix vertices.

All cross-marker relative elements (i≠j) are generically noncentral semisimple. Same-marker elements are conjugate to one of the triangle differences from §3 or a nontrivial power of h; these are already semisimple. Distinct markers cannot yield coincident projective table vertices generically. Consequently all non-identical table pairs have noncentral semisimple relative labels.

The usual coprime-determinant-quadratic condition can also be imposed generically, except forced projective equality/inverse of relative labels and same-marker cyclic powers. Indeed a noncentral semisimple g has two eigenlines, precisely the roots of det(v,gv). For two different relative expressions:
- If both involve two distinct markers and their unordered marker-index pairs differ, a marker occurring only in one expression can vary that matrix arbitrarily, avoiding eigenlines of the other.
- If the unordered marker pairs agree, invert one expression if needed to write X=M_i⁻¹ A M_j and Y=M_i⁻¹ B M_j. If A,B are proportional then the projective labels are forced identical (or inverse before orientation swap). Otherwise X⁻¹Y=M_j⁻¹ A⁻¹B M_j is noncentral and has at most two eigenlines. Fix M_j, vary M_i to make X preserve neither, ruling out common eigenlines of X,Y.
- If one expression is diagonal in marker indices and the other is not, an independent marker from the latter can avoid the former's eigenlines.
- Two diagonal expressions in different markers can be independently conjugated to have disjoint eigenlines.
- Two diagonal expressions in the same marker are triangle pairs checked above, or the intentional h-power family.

These are finitely many nonempty algebraic open conditions on a product of SL₂ varieties. The product is irreducible, and its rational points are Zariski dense (standard rational big cell), so simultaneous rational markers exist. In particular no hidden unipotent relative labels are needed for the table; local quadratic independence resembles the finite NIU construction. Choose a rational base v=(1,n) outside all finitely many eigenlines, so every determinant for distinct table vertices is nonzero.

This statement concerns determinant polynomials before specializing v. It makes no stronger assertion about arithmetic independence of all specialized values; existing private-prime lemmas may be used on the distinct coprime factors. Such independence still cannot overcome the following algebraic obstruction.

## 5. Plücker gluing of the whole finite table would reimpose the pinned trace

Suppose odd multiplicative φ on Q* preserves every actual Plücker identity on the table E v, extending by φ(0)=0. The numbers φ(det(ev,fv)) form an alternating rank-two matrix (nonzero anchor determinant and vanishing Pfaffians of all principal 4×4 submatrices). Explicitly choose anchor indices a,b, D_ab≠0. Set z_a=(1,0), z_b=(0,D_ab), z_e=(D_eb/D_ab,D_ae), where D_ef=φ(det(ev,fv)). Plücker then gives det(z_e,z_f)=D_ef for every pair. This realizes all table points in C² with the prescribed determinant kernel.

For every oriented triangle edge from p to q with left label g=q p⁻¹, the source frame pair is (p C_T,p D_T) and target pair is (q C_T,q D_T). The complex determinants of the source and target frames are equal since actual left translation by g preserves determinants. Hence these frame pairs define a unique determinant-one map R_g carrying both source vectors to their corresponding targets.

If the same actual left label g occurs elsewhere, its target/source cross determinants obey det(gu,gu')=det(u,u'). Applying φ preserves these exact equalities because all involved points are in the table. Thus the coordinates of every source vector relative to a chosen source frame are identical to the target coordinates relative to its target frame, and all occurrences give the SAME R_g. Include both edge orientations (no additional table points) so R_(g⁻¹)=R_g⁻¹. The same argument works for the cyclic witness h edges.

In each triangle, matrix composition automatically gives R_(r q⁻¹) R_(q p⁻¹)=R_(r p⁻¹), since the maps agree on the two vectors of the common starting frame. Multiplying these identities along the original relator polygon telescopes all diagonals R_(r p_i⁻¹), proving the original substituted relation in the matrices R_g. This works for every relator. Reconstruct original generator images from R_{S_x}R_{T_x}; all finite pinning equations in §1 follow. Hence tr(R_h)∈{2,t}.

But the cyclic witness points C₀v,h C₀v,h² C₀v satisfy the determinant ratio
```
det(C₀v,h² C₀v) / det(C₀v,h C₀v) = t.
```
Their assigned complex vectors are successive powers of R_h by the edge consistency argument, so the same ratio is tr(R_h) by Cayley–Hamilton. Consequently tr(R_h)=φ(t). This is impossible for the prescribed t' transcendental.

Thus the entire finite marked table admits no extension of the chosen nonstandard cyclic Lucas deformation.

## Interpretation for commutator-product polygons

Perfectness supplies relations x=∏[a_j,b_j] for boundary variables. Independent witness variables alone give no multiplication relations among different boundaries: the group with just such relations is free on witnesses after eliminating the x. Individual commutator polygons can be realized over C with arbitrary boundary matrix (commutator map surjective on SL₂(C) except immaterial exceptional cases handled by two commutators). Repeating polygons does not force cross-boundary holonomy unless witnesses/edge transformations are genuinely synchronized.

The triangle construction above makes precise what synchronization entails. Different right frames are gauge changes. Repeated actual left labels, detected through cross-frame determinants, force the same transition matrix; products around a closed relation loop are invariant under frame changes up to initial-frame conjugation. Therefore the exact synchronization reintroduces the original finite representation equations, and arithmetic freedom of determinant labels only realizes an already consistent assignment. Markers can hide those equations if dual-anchor/equivalent overlap copies are omitted, but then multiplication is not verified.

This is a concrete countermodel to a gluing inference based solely on finite semisimplicity, coprime determinant polynomials, generic movable frame choices, perfectness, and an independently deformable fixed cyclic witness. It is **not** a countermodel with global NIU: SL₂(Q) contains shears, and the hidden relator expressions include them. A valid positive proof must use global NIU in a way not captured by any of these finite local label tests, or establish an independent finite representation deformation theorem for the actual NIU stage.

## Strengthening: a single-commutator witness and single-commutator relator edges

The same countermodel can meet the extra local condition that the fixed Lucas witness itself is a noncentral split semisimple single commutator, and every substituted relator polygon edge is likewise a single semisimple commutator.

### Exact two-commutator factorization

For any noncentral g∈SL₂(Q) and any a,b∈Q* with a²,b²≠1, first conjugate g by a rational GL₂ matrix to its companion form [[0,-1],[1,t_g]]. Put
```
X = [[a²,0],[c,a⁻²]], c = b²+b⁻²−a² t_g
Y = X⁻¹ g.
```
Then det X=det Y=1, tr X=a²+a⁻², tr Y=c+a² t_g=b²+b⁻². Both X,Y have distinct rational eigenvalues a^±2 and b^±2, respectively. Any split matrix with these eigenvalues is rationally SL₂-conjugate to the corresponding diagonal (scale one eigenvector to make the eigenbasis determinant one). Since
```
diag(a²,a⁻²) = [diag(a,a⁻¹), J],  J=[[0,1],[-1,0]],
```
each factor is a single commutator of rational determinant-one matrices. Undo the companion conjugation (GL₂ conjugation preserves SL₂ and commutator status). Therefore g is exactly a product of two noncentral split semisimple single commutators. Parameters may be chosen distinct and nonexceptional; this does not assert that all partial products of an arbitrary such factorization are semisimple.

In §3 replace each noncentral original generator by these two factors rather than arbitrary semisimple factors. All adjacent substituted polygon edges remain noncentral semisimple, sufficient for the triangle-marker proof. The generic triangulation diagonals are also noncentral semisimple and hence themselves products of two such single commutators. We make no claim that every triangulation diagonal is a single commutator.

### Fixed h a single commutator, with independent Lucas and finite pinning

Choose an integer a>1 so that t=a²+a⁻² has independent Lucas values U_m(t). For the finitely many early m use distinct primes q_m≡1 mod 4m, q_m>4m, choose residue a of exact order 4m, hence λ=a² has exact order 2m. The earlier simple-root argument applies; additionally d(a²+a⁻²)/da=2(a⁴−1)/a³≠0 in these residue fields. Lift modulo q_m² to v_{q_m}(U_m(t))=1, and CRT choose integer a>1. For m>30 apply BHV to the integral Lucas pair (a⁴,1), since
```
U_m(t)=a^(-2(m−1)) (a^(4m)−1)/(a⁴−1).
```
The primitive divisor does not divide a, so also gives an independent new prime of U_m(t). The previous largest-index argument proves independence.

Retain the finite pinning system for U,V and D₂,D₃,D₅ from §1. Add V_r=V(1/a), the relations V_r^a=V and D_q⁻¹V_r D_q=V_r^(q²) for q=2,3,5. These force V_r unipotent, and then V_r=I+(V−I)/a. In a nontrivial solution, tr UV=3 as before, so U,V are simultaneously conjugate over C to U(1),V(1). To see this directly, normalize nonidentity U to U(1). Writing V=[[1+d,b],[c,1−d]], trace UV=3 forces c=1, and determinant one forces b=−d²; conjugation by a suitable upper shear preserving U sets d=0.

Define
```
w(a)=U^a V_r⁻¹ U^a, w(1)=U V⁻¹ U,
D_a=w(a)w(1)⁻¹, h=D_a².
```
In the nontrivial normalized solution w(a)=[[0,a],[-1/a,0]], w(1)=[[0,1],[-1,0]], so D_a=diag(a,a⁻¹), h=diag(a²,a⁻²), and tr h=t. In the trivial U,V solution V_r=I, both words are I and tr h=2. These are finite group equations and pin tr h∈{2,t} as required. Actual h=[D_a,J] is a noncentral single commutator, and has the independently deformable Lucas family from the chosen a.

Keep h as a generator, replacing all other noncentral generators by their two single-commutator semisimple factors above. Apply the same finite generic triangle-marker construction and rank-two gluing argument. This version has actual single-commutator edges in all substituted defining-relation polygons before triangulation, and all finite table relative labels noncentral semisimple with the same generic coprimeness properties. The chosen nonstandard cyclic deformation still cannot extend.

It does **not** establish a counterexample under global NIU, or under a requirement that every pair of relative labels in every expanded commutator-witness polygon is semisimple. Indeed the hidden word expressions explicitly include unipotents. It does show that even single-commutator semisimple edge labels, independent Lucas witness including single-commutator status, coprime generic determinant quadratics of the marked table, and perfect ambient group do not remove the finite dual-anchor gluing obstruction.
