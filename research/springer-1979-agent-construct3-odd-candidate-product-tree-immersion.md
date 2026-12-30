# Product of finite-place trees for the odd candidate

This is an exact local analysis, not an all-word NIU certificate. It identifies why the most immediate product-tree CAT(0) combination proof fails.

Use the s=6 matrices A,B,F of the earlier notes, a=216/46655, and work projectively. Set T=AF³, of order three, and C0=<A,T>. The prospective abstract group is

 G0=(C₂*C₃) *_{<F³>} D∞,

where F³=A T in the first factor, D∞=<F,B | B²=1, BFB=F^-1>. It surjects to the actual matrix group. We do not assume injectivity.

## Two local trees

At p=2, A fixes an edge (ramified quadratic order Z₂[i]), T fixes a vertex (its trace is 1 and its reduction has irreducible quadratic polynomial), and the product F³ has translation length 6. The two fixed sets are therefore disjoint, at distance 3. The bridge free-product argument gives C0≅C₂*C₃, with minimal subtree X the Bass–Serre tree whose edges have length 3. Let L be the F-axis, also the F³-axis in X. Its translation period for F³ consists of precisely two Bass–Serre edges, so the A-type and T-type vertices on L are each one orbit under <F³>.

At p=31, a has valuation -1, F is integral, and A=L(a)J L(-a) fixes the unique vertex v1=L(a)v0 (since -1 is nonsquare mod31), distance 2 from the standard vertex v0. Let v be their intermediate vertex. F fixes v, since F is diagonal and preserves the initial direction of this bridge. F^n fixes v1 iff its L(a)-conjugate is integral, equivalently 31 divides 6^n-6^-n, equivalently 3|n since 36 mod31 has order 3. Hence C0 fixes v1, and the three F-translates of the final bridge edge give distinct directions at v. The D∞ factor fixes v0; the two translates of the first bridge edge are distinct (B interchanges the coordinate directions). At v1, A moves the direction toward v; T=AF³ does also, because F³ fixes the bridge. T² moves it as well, since T has order 3.

## A natural tree-of-spaces immersion

Subdivide G0's graph of groups as C0 — <F> — D∞, with edge groups <F³> and <F>, respectively. Use vertex spaces X,L,L at these vertex types, and strips L×[0,1] at the two edge types. Gluing via translates of the F-axis yields a CAT(0) tree of spaces Y, on which G0 acts. There is a natural equivariant map from Y to T₂×T₃₁: horizontal spaces map to their p=2 trees, and strips to the corresponding p=31 bridge edges.

At the middle and D∞ vertices, distinct incident strips point in distinct p=31 directions, by the calculations above. At a C0 vertex, two distinct incident strips may have the same p=31 direction, but their horizontal axes in X are disjoint. To see this, suppose L∩gL is nonempty for g∈C0. The intersection contains a Bass–Serre vertex (any interior intersection extends along the same edge). By translating on either side by powers of F³, reduce g to a stabilizer of a chosen A-type or T-type vertex. Thus

 g∈<F³><A><F³> ∪ <F³><T><F³>.

Since the nonidentity powers of A or T move the bridge direction at v1, and F³ fixes it, the two incident strip directions coincide only if g∈<F³>, i.e. they are the same strip. Consequently the induced link map is injective, even though the global map is not known injective.

## Precise obstruction: the links are not full

At a T-type vertex on an axis L, X has three horizontal directions. A strip glued along L provides squares in just the two horizontal directions of L. The ambient product link also has the edge joining the strip's vertical direction to the third horizontal direction, but Y does not. This edge cannot be supplied by another strip along the third branch with the same vertical direction, since distinct strips with coincident vertical direction have disjoint axes.

Thus the link map is NOT full, and Y→T₂×T₃₁ is not a CAT(0) local isometry. In particular link injectivity cannot be promoted to an isometric embedding or proper diagonal action by the standard local-isometry theorem. Projected p=31 backtracking corresponds to passage between disjoint horizontal axes, but controlling repeated/nested backtracks globally remains necessary.

If properness on a finite product of finite-place trees were established, every rational unipotent would fix a point in that product (each local unipotent is conjugate into a compact open subgroup), so its infinite cyclic subgroup would violate properness. Such a certificate for this already all-locally-nondiscrete group would refute Greenberg–Shalom. Neither properness nor a nontrivial U is established here.
