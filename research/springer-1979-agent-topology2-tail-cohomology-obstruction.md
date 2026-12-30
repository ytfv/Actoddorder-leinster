# Stable H² bounds and compact-support/tail obstruction in the finite-integral-section branch

Actual setup: H hypothetical, S minimal denominator support, p∈S, A=H_S p-discrete and commensurated; H dense in G=G^S restricted product away from S; H p-dense; H embeds discretely in G_p×G because A p-discrete. L=H∩U_p for a sufficiently deep compact open U_p is torsionfree, p-dense there, and acts freely on the exterior product cube. V below is a nontrivial symmetric-power complex coefficient module. Some results are conditional on L locally virtually free, not proved for actual H.

## 1. Exact Mittag–Leffler reduction of degree two

Write H=∪ K_j ascending finitely generated subgroups, V finite-dimensional. Inhomogeneous group cochains satisfy C^r(H,V)=lim C^r(K_j,V) with surjective restrictions (arbitrary functions extend). The standard Milnor exact sequence for a countable inverse system of complexes gives
```
0→lim¹ H^{r−1}(K_j,V)→H^r(H,V)→lim H^r(K_j,V)→0.
```
Since H¹(K_j,V) is finite dimensional (cocycles determined by finitely many generator values) and H⁰ likewise, both inverse systems are Mittag–Leffler: descending images at each fixed stage stabilize. Thus
```
H¹(H,V) ≅ lim H¹(K_j,V),     H²(H,V) ≅ lim H²(K_j,V).
```
In particular no hidden lim¹ obstruction appears in degree two, and a global H² class vanishes iff all its finitely generated restrictions vanish.

A uniform bound dim H²(K_j,V)≤M would suffice for dim H²(H,V)≤M. More generally it is enough that the eventual image intersections
```
I_j = intersection_{k≥j} im[H²(K_k,V)→H²(K_j,V)]
```
have uniformly bounded dimension. Indeed any finite-dimensional subspace of the inverse limit injects at some sufficiently late coordinate (descending kernels stabilize to zero), and that coordinate lies in I_j. If every H²(K_j,V) is finite-dimensional, these images stabilize, transitions I_{j+1}→I_j are onto, and bounded dimensions give an eventually constant finite-dimensional inverse limit. Unbounded transient raw stage H² need not imply unbounded stable images: inverse systems with all transition maps zero show the distinction.

**Pinning imposes the opposite raw-stage bound.** Fix even n≥2, g=so(1⊕V_n), and k independent global H¹(H,V_n) classes. Choose fixed fg ZD core K₀ on which their restrictions are independent (same inverse-limit/descending-kernel argument). By finite-stage character pinning, for dimension n+2 there is a later stage after which every complex representation restricts on K₀ to one of the finite allowed symmetric-power sums. If any such later K_j had dim H²(K_j,g)<k, the orthogonal Kuranishi criterion from agent-topology2-symmetric-orthogonal-deformation.md applied to these restricted classes would give a formal orthogonal deformation with nonzero off-diagonal leading class even on K₀. Its generic restriction to K₀ is irreducible by the same saturated invariant-subspace/first-order lifting proof, hence after field embedding gives an even-dimensional irreducible orthogonal restriction, not one of the allowed odd-degree symplectic symmetric powers. Contradiction. Thus dim H²(K_j,g)≥k for every sufficiently late pinning stage. In particular if global H¹(H,V_n) is infinite, these raw-stage obstruction dimensions grow without bound. No upper bound on stable images I_j is furnished by pinning here.

The finite effective obstruction target is therefore a bound on *persistent* restrictions or on the span of formal obstruction classes from a chosen tangent slice, not finiteness of a particular fg presentation.

## 2. Compact virtual tree cochains

For compact opens U≤K^S of G, let A_U=H∩U. These finite-index subgroups of A are p-discrete. Use a cofinal sequence of torsionfree congruence-open A_U: impose deep identity at an exterior prime >3, so a rational finite-order element in it must have trace 2 and hence be identity (possible rational torsion traces are −2,−1,0,1,2). Work with the locally finite connected graphs Y_U=A_U\T_p and their flat coefficient local systems V.

Let
```
C_c^r = colim_U C_c^r(Y_U,V),   
C^r = colim_U C^r(Y_U,V)       (r=0,1),
W_comp = H¹(C_c^•),  W_ord=H¹(C^•)=W_c(V).
```
Refinement pullbacks preserve finite cell support (finite covers). H acts by commensuration and local tree isometries, and the same compact-open approximation construction as in 42d06d1d19eb743b4561b71cba6968b07a37931e extends these actions smoothly to G. Here all cochain spaces and limits are algebraic; no norm completion is used.

**Compact module identification.** C_c^r can be realized as H-equivariant V-valued functions on T_p^{(r)}×G, right locally constant in G and compactly supported modulo H. A right-U-invariant function is determined by its values at exterior coordinate 1 because H dense on G/U; these values are A_U-equivariant cell data. Compact support modulo H and U means finite cell-orbit support on Y_U. The H action on T_p has finitely many cell orbits (p-density, type preserving), with stabilizers B_i commensurable with L=H∩U_p. They are discrete in G (compact p condition and mixed discreteness). Taking one local cell per orbit gives
```
C_c^r ≅ finite direct sum of c-Ind_{B_i}^G(V|_{B_i}),
```
where compact induction from a closed discrete subgroup means right locally constant equivariant functions with compact support modulo that subgroup. This is a function-space identity, not an assertion that c-Ind is projective in the smooth G category.

## 3. Under local virtual-freeness of L, ALL compact tree modules are smooth-cohomologically acyclic

Assume L locally virtually free, so every B_i and its subgroups have complex cohomological dimension ≤1 (filtered-union homology duality and finite-index inheritance). Let M=c-Ind_B^G V for one such B. For finite Q outside S, write G=..., with open subgroup G_Q×K^{S∪Q}. Taking invariants under the compact K^{S∪Q}, the restriction M^K is a direct sum over B\G/(G_Q×K) of compact induced modules from discrete subgroups D≤G_Q (images of B∩x(G_Q×K)x^-1). The images are discrete because B is discrete and the other coordinates compact; projection to any nonempty finite set is injective on rational group elements, and the compact factor kernel in any event finite. Their cd≤1. Each compactly supported function meets only finitely many double cosets, because they are open, giving DIRECT SUM rather than product.

For m=|Q|, the finite product X_Q of trees has compactly supported cellular cohomology concentrated in top degree m, equal to the tensor Steinberg module St_Q (each infinite locally finite tree has H_c^0=0, only H_c^1, and use finite-product compact cochain Künneth). For a discrete subgroup D≤G_Q,
```
H_sm^k(G_Q,c-Ind_D^G_Q V) ≅ H_c^k(D\X_Q,V)
                         ≅ H_{m−k}(D,St_Q⊗V).
```
First equality: the finite-orbit compact-open cellular resolution computes smooth cohomology as compact-open invariants, which here are exactly compactly supported cell data on the quotient with twisted coefficients. Second: reverse the compact cellular cochain complex of X_Q; it is a projective D-resolution of St_Q, since all cell stabilizers finite (over C finite-group invariants/coinvariants exact), and its homology after tensor V and coinvariants is compactly supported quotient cohomology in reversed degree. This argument does not use compact induction from nonopen B as a projective smooth module. Thus each summand vanishes when m−k>1. Direct sums commute with this smooth cohom computation (finite cell orbit set).

The full restricted-product cellular cochain complex is the inverse limit of the finite-Q complexes, with surjective coordinate restrictions (finite products of cell-type invariants; add coordinates with the other factors at standard vertices). Compact K^{S∪Q} invariants are exact by averaging, so the finite complexes compute the relevant smooth cohom above. For each fixed k, both H^k and H^{k−1} of these finite complexes vanish eventually as m→∞. Milnor then yields
```
H_sm^k(G,M)=0 for every finite k≥0.
```
In particular BOTH C_c^0 and C_c^1 are acyclic in all degrees, including invariants.

For nontrivial V, the compact graph differential C_c^0→C_c^1 is injective (global parallel section would be A_U-invariant, hence zero; on infinite connected graph finite support already suffices). Thus 0→C_c^0→C_c^1→W_comp→0 and the long exact sequence show
```
H_sm^k(G,W_comp)=0 for every finite k≥0.             (1)
```
This is a genuine vanishing theorem under local virtual-freeness of L, but NOT the desired ordinary virtual-cohomology vanishing.

## 4. In the actual tree-core geometry compact classes inject; invariant compact tangent is impossible

The p-tree limit set of A_U is full: finite-index passage preserves the nonempty limit set, commensuration by H preserves it, and p-density forces the entire tree boundary. Thus its minimal invariant subtree is T_p. Every edge in this minimal subtree lies on some hyperbolic axis (bridge of disjoint axes lies on an axis of a suitable product); the quotient Y_U has every edge on a cyclically reduced closed path.

Claim: removing any finite subgraph F from Y_U, each infinite component has infinite fundamental-group rank. Indeed boundary attachment set is finite by local finiteness. If an infinite component had finite rank, choose a maximal tree and the finitely many non-tree edges; include their endpoints, connecting tree paths and all attachment vertices in a finite connected core. Every outside edge then lies in a tree branch attached at at most one point, not on a reduced cyclic loop in the entire graph (all access to F occurs through the core). This contradicts full minimal subtree. Therefore infinite tail components have infinite rank; their lifted fundamental groups are nonabelian free and hence Zariski dense in SL2 (a proper algebraic subgroup is virtually solvable).

Let E^r=C^r/C_c^r be the quotient cochains, the directed limit of cochains outside finite subgraphs at finite congruence levels. Then
```
H⁰(E^•)=0.
```
Indeed an eventually parallel section on Y_U is parallel on every component outside a finite affected-edge core. On each infinite component its value would be invariant under ZD tail holonomy, zero for nontrivial V. Only finitely many finite components occur because the graph is connected locally finite and the removed subgraph finite; absorb them in a larger finite core. Hence the section was compactly supported. This holds stagewise and in the filtered limit.

The short exact sequence of two-term complexes now gives
```
0→W_comp→W_ord→H¹(E^•)→0.
```
Under L locally virtually free, (1) implies W_comp^G=0 and
```
H_sm^k(G,W_ord) ≅ H_sm^k(G,H¹(E^•))
```
for all k. By the earlier shifted smooth-cohomology theorem, ordinary H¹(H,V) and H²(H,V) are respectively degree zero and one smooth cohomology of this tail module H¹(E^•).

Thus the hoped-for compact finite-support off-diagonal deformation slice actually **cannot contain a nonzero global invariant tangent**, under local virtual-freeness of L and the actual first-kind tree-core geometry. Compact obstruction modules vanish, but the nonzero tangent and its effective obstructions, if any, must be genuinely noncompact/tail-supported. No finite-dimensional bound or acyclicity of the tail module is established. This isolates a more precise remaining difficulty rather than claiming a compact-support deformation argument works.

## 5. The tail coefficient module is genuinely large

At every torsionfree congruence-open A_U, the full-core quotient graph has infinite rank (otherwise A_U finitely generated and full-limit tree action would have finite quotient, contradicting critical convergence). Hence H¹(A_U,V) is the product ∏_{j∈N}V of values on free generators modulo finite-dimensional coboundaries, of Hamel dimension continuum (already sequences (λ^j)_j for distinct λ give continuum linearly independent vectors by finite Vandermonde determinants). Compact cell cochains on a countable graph, finite support, have only countable Hamel dimension. Thus the quotient of ordinary H¹ by the compact-image subspace has continuum dimension at every such stage.

These quotients inject under finite-cover pullback: if an ordinary class becomes compactly represented upstairs, apply cover transfer to the compact cochain; transfer preserves compact support and composed with pullback multiplies the original class by the finite degree, so that original class was compactly represented. Therefore the virtual tail module contains continuum-dimensional subspaces from its individual finite stages. It is not made finite-dimensional or admissibly small by discarding compact support. Any finite effective obstruction bound must come from cancellation in its smooth H¹, not from a finite-dimensional tail coefficient space.
