# Fixed-witness determinant deformation on an infinite overlapping cyclic web

This extends the positive [cyclic deformation](springer-1979-agent-growth2-infinite-support-cyclic-phi.md) beyond isolated cyclic slices. It uses the transcendental-base determinant domain already in the other agents' notes; the new part is an actual infinite overlapping web with one fixed trace changed. It does not extend across arbitrary nonfree H relations.

Choose the actual infinite-order h supplied by the cyclic note, hyperbolic at a chosen fresh q, and an odd multiplicative ψ:Q*→C* such that
```
ψ(U_m(t_h))=U_m(τ),  ψ(tr h)=τ≠tr h
```
for every m≥1, where τ>2 is transcendental. The identity holds for negative m by oddness.

## 1. An actual infinite free web subgroup retaining h

The cyclic q-hyperbolic action of ⟨h⟩ on P¹(Q_q) minus its two fixed endpoints admits a compact open fundamental region (diagonalize locally, use a finite interval of valuation shells). Choose infinitely many pairwise disjoint attracting/repelling clopen disks inside that fundamental region, leaving a reserve disk. All their h^n-translates for nonzero n are disjoint from that region.

Since H_q is dense, for each chosen domain pair select g_i∈H carrying the eigenline pair of h into the corresponding disks (the ordered-pair action is locally transitive; prescribe small neighborhoods of a determinant-one map). For a sufficiently large positive M_i, the matrix
```
b_i = g_i h^(M_i) g_i⁻¹
```
has strong pingpong in the chosen pair by north-south dynamics.

Relative pingpong gives an actual free product
```
F_* = ⟨h⟩ * ⟨b₁⟩ * ⟨b₂⟩ * ⋯  ≤ H
```
with h unpowered: reduced words either move the reserve disk by h^n or into one of the other disks or its translates. In particular all indicated generators have infinite order and all their defining free-product relations are exactly realized.

For each b_i, the fixed ψ also matches its entire Lucas sequence under the alternate power of h:
```
ψ(U_m(tr b_i)) = ψ(U_(M_i m)(tr h)/U_(M_i)(tr h))
               = U_m(T_(M_i)(τ)).
```

## 2. A tree of overlapping cyclic cliques

Construct a subset E of F_* as follows. Begin with the full cyclic clique ⟨h⟩. At each step introduce one previously unused generator b_i, choose an attachment vertex w_i already in E, and add the full clique w_i⟨b_i⟩. Since b_i is a new free generator, that clique intersects the previously constructed subset only in w_i. One can attach arbitrarily many further cliques at arbitrary existing vertices. The incidence graph consisting of clique and group-element vertices is a tree.

For x,y in E, the unique path between them crosses successive different clique labels. The relative word x⁻¹y is the product of the corresponding nonzero powers of their labels in path order. If at least two cliques occur, each label occurs just once (different cliques have different generators), so the word is cyclically reduced and not a proper power: a cyclically reduced proper power of length≥2 repeats its syllable labels. Such a word also determines its oriented path uniquely, including endpoints. The sequence of labels determines the cliques and their intersection points, and the first and last exponents determine the endpoints relative to the junctions. Thus distinct ordered cross-clique pairs cannot give the same relative word, except reversal giving inverse.

In a free group the centralizers of nontrivial elements are cyclic. Therefore all these primitive cross-clique relative words belong to mutually different maximal tori of H, except the inverse-oriented pair: if two were in the same rational matrix torus they would commute in F_* and hence, by primitivity, be equal or inverse. No such torus is that of a clique generator (the relative word uses at least two labels). Within one clique the relative words are precisely powers of its label.

## 3. One global multiplicative map on the selected determinant web

Use the fixed transcendental base vector v=(1,z)^T with z indeterminate. For any nonscalar rational g∈H let q_g(z)=det(v,g v). By NIU this is a nonconstant squarefree polynomial of degree one or two (degree one occurs when one fixed line is infinity). Its finite roots are the eigenlines of g. Distinct maximal tori have pairwise coprime q-polynomials: sharing an irrational root forces sharing its rational Galois conjugate; sharing a rational fixed line makes the commutator triangular unipotent, so NIU forces commuting. For each torus T fix a monic polynomial Q_T and write q_g=c_g Q_T with c_g∈Q* for all its nonscalar g.

Choose h'∈SL₂(C) of trace τ, and define a target representation σ:F_*→SL₂(C) by sending h→h' and each b_i→a chosen conjugate B_i' of h'^(M_i). This is possible because the subgroup is free. Choose a target base vector v' not an eigenvector of h', and the conjugators for B_i' successively generically so all the projective lines σ(x)v' for x∈E are distinct. At each new clique, the nonzero powers of B_i' can avoid every previously chosen point: for each power and point the forbidden condition on a complex conjugator is a proper algebraic subset (a noncentral semisimple conjugacy class moves a given line nontrivially). There are only countably many such conditions, whose union cannot cover the complex conjugator variety. Within a new clique choose v' not fixed by B_i', so its powers remain distinct.

Now extend the fixed ψ:Q*→C* to a multiplicative φ:Q(z)*→C*. For a clique-label torus generated by a=h or b_i, prescribe
```
φ(Q_T) = det(v',σ(a)v') / ψ(c_a).
```
Because q_(a^m)=U_m(tr a)q_a, the fixed Lucas identity ensures that for any pair x,y within that clique the image of det(xv,yv) is exactly det(σ(x)v',σ(y)v'). Common left factors cancel on both sides.

For every other torus appearing in cross-clique edges, there is precisely one unoriented pair x,y labeling it, by Section 2. Prescribe independently
```
φ(Q_T)=det(σ(x)v',σ(y)v') / ψ(c_(x⁻¹y)).
```
Reversal is consistent because q_(g⁻¹)=−q_g and ψ is odd. All these prescribed values are nonzero. Since the Q_T are pairwise coprime, unique factorization in Q(z)* allows these assignments simultaneously: within a reducible quadratic choose arbitrary nonzero value for one linear factor and assign the other to realize the specified product; irreducible factors and degree-one polynomials directly receive the values. Assign anything nonzero to all unused monic irreducible polynomials. This yields one odd multiplicative φ with the fixed restriction ψ on Q*.

Consequently
```
φ(det(xv,yv))=det(σ(x)v',σ(y)v')   for all x,y∈E.
```
All Plücker identities on this entire infinite orbit subset hold, including those involving points from different overlapping cyclic cliques, and φ(tr h)=τ≠tr h. This extends the fixed cyclic witness coherently without moving h or the transcendental basepoint.

## 4. Exact scope: no arbitrary cycles of H relators

The clique web has all overlaps at attachment vertices and all multiplication along its actual tree paths. It is not an arbitrary finite subset of H and in particular does not incorporate the cycles/identifications caused by a fixed nonfree trace-pinning presentation of H. On a cyclic incidence graph, relative words may repeat a torus label in different paths; then the independently prescribed φ(Q_T) must agree, exactly the lost freedom. Nor does E include the full free subgroup F_* orbit: general mixed words there may be proper powers of mixed primitive words, imposing Lucas constraints for new trace values not supplied by the fixed ψ.

Thus this is a positive actual fixed-witness partial deformation on one infinite overlapping web, not an all-H kernel or a representation of H. The required extension to arbitrary cycles of full H relations, or a direct unipotent from their obstruction, remains open.