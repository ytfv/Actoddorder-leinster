# Fixed-witness deformation across overlapping cyclic grids and conjugation cycles

This strengthens the [tree-of-cliques web](springer-1979-agent-growth2-fixed-witness-cyclic-tree-web.md). Its new web has genuine incidence cycles, but the group identities around these cycles are still consequences of free-group multiplication, not arbitrary additional nonfree relators of H.

Keep the fixed actual h and infinite-support ψ from the [cyclic deformation](springer-1979-agent-growth2-infinite-support-cyclic-phi.md), with ψ(U_m(tr h))=U_m(τ) and τ≠tr h. Retain h unpowered and choose q-Schottky conjugate powers b_i as in the tree web. Enumerate the independent free factors
```
a₁=h, a₂=b₁, a₃=b₂, … ,
F_* = *_{i≥1} ⟨a_i⟩ ≤ H.
```
Each a_i is an H-conjugate of h^(M_i), M_i positive (M₁=1), and hence its whole Lucas coefficient sequence is matched by ψ to that of an element conjugate to h'^(M_i), where tr h'=τ.

## 1. The actual infinite ordered grid

Use the following subset E of the actual H:
```
E = { a₁^(n₁) a₂^(n₂) ⋯ : n_i∈Z, finitely many nonzero }.
```
Even its two-factor subgrid has infinitely many conjugation cycles. In the notation a,b, its rows a^i⟨b⟩ are cyclic cliques and its columns ⟨a⟩b^j=b^j⟨b^(−j) a b^j⟩ are cyclic cliques. The square 1,a,ab,b,1 has exact edge relation
```
a · b · (b⁻¹ a⁻¹ b) · b⁻¹ = I.
```
This is no longer a tree of clique incidences: each rectangle has four distinct overlapping cliques.

For arbitrary x,y∈E write x=∏ a_i^r_i, y=∏ a_i^s_i in the fixed order. If they differ at exactly one index j, their relative element is a conjugate of a_j^(s_j−r_j), by their common suffix. If they differ in at least two indices, x⁻¹y is **primitive in the free group F_***. Indeed cancel the common prefix, writing j for the first differing index. The resulting reduced syllable word has one central occurrence of a_j with exponent s_j−r_j, and only larger labels on both sides. Cyclic reduction removes common suffix syllables or merges their boundary powers; it does not delete the unique a_j occurrence. If there is some later differing index, the cyclically reduced word has at least two factor labels (the last differing index survives as well). A cyclically reduced proper power of syllable length≥2 repeats its cyclic sequence of labels, impossible with the unique a_j occurrence. This proves primitivity.

Consequently all nonidentity relative elements between grid vertices have one of two types:

* conjugate power of a single free generator;
* cyclically primitive element not conjugate into any cyclic factor.

If two second-type relative elements are in the same rational matrix torus, they commute in the actual H and hence in its actual free subgroup F_*. Centralizers in a free group are cyclic, so primitivity makes them exactly equal or inverse. Such a torus cannot also occur in the first type, by the cyclically reduced syllable length distinction. Two first-type elements in one torus have primitive roots equal or inverse, since each root is conjugate to one of the free generators. These observations remove all extra ambiguity in assigning determinant factors, even though the same relative element can occur at many different edges of the grid.

## 2. Actual fixed-witness target on every row/column cycle

Choose a complex representation σ of the free group F_* by σ(a_i)=B_i', where B_i' is a conjugate of h'^(M_i). Take all these conjugators generically and a generic complex base vector v'. We may ensure distinct grid elements give distinct projective target lines. For every mixed relative word, the first differing label occurs exactly once in its reduced expression; varying that generator's conjugacy class changes the product nontrivially, because the corresponding nonzero power of h' is noncentral. Thus the scalar condition for that word is proper algebraic; for pure conjugate powers it is automatically noncentral. Once noncentral, fixing the chosen projective base line is a proper condition on v'. There are countably many conditions, avoid them all by the uncountability/generic parameter argument.

For actual determinants use v=(1,z)^T with z transcendental. Write q_g(z)=det(v,g v) and for each maximal rational torus T occurring in relative elements write q_g=c_g Q_T. Under NIU the distinct Q_T have no common irreducible factors: sharing an irrational eigenline gives both by Galois, and sharing a rational line gives a common triangular form whose commutator is unipotent, forcing commuting. No Q_T is constant (degree-zero nonscalar would be triangular repeated-eigenvalue).

Extend ψ to a multiplicative φ on Q(z)* by assigning each Q_T independently. For a first-type torus, choose the primitive root r conjugate to a_j, and set
```
φ(Q_T)=det(v',σ(r)v') / ψ(c_r).
```
Every relative element in that torus is a power r^k. The Lucas identity ψ(U_k(tr r))=U_k(tr σ(r)) follows from a_j being an actual H-conjugate of h^(M_j). Thus all those determinant ratios are matched, including every repeated row/column relation.

For any second-type torus choose its primitive occurring relative element r and make the same assignment. Every other occurrence in that torus is r or r⁻¹, so oddness and the target representation guarantee consistency. Distinct Q_T are coprime, so unique factorization of rational functions permits all assignments simultaneously, with arbitrary nonzero values on unused factors.

We obtain a SINGLE φ extending the fixed ψ with
```
φ(det(xv,yv)) = det(σ(x)v',σ(y)v')   for every x,y∈E.
```
Consequently every Plücker identity on the entire infinite ordered grid is preserved, including identities across arbitrary rectangles and higher-dimensional grids, with fixed changed trace φ(tr h)=τ. The target products and conjugation cycles within the grid are exactly consistent, not approximate.

## 3. Remaining obstruction

This provides a genuine extension across infinitely many overlapping-clique cycles (unlike the earlier tree-incidence construction). But the *group relations* behind these cycles are only free-group multiplication identities. The full H may impose additional commuting/equality/proper-power relations between the mixed relative words; then the torus-label assignment need not be independent, and the coefficient ψ constraints for mixed powers may force the standard trace. The present method does not prove that these additional constraints can be solved for an arbitrary finite H subset.

The chosen grid uses each free factor once in a fixed order; it does not cover the full free subgroup F_* (mixed words with repeated labels can yield mixed proper powers), nor H. The original full-H extension, unipotent, and short collision remain unproved.