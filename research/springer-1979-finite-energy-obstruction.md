# Finite-energy obstruction in the two-tree branch

This does not solve Springer 19.79; it explains why the finite-covolume harmonic-map methods do not directly bridge the remaining gap.

Let K be a finitely generated torsion-free discrete subgroup of SL2(Q_p) × SL2(Q_q) with dense projections to both factors, and assume K has infinite covolume. Let X = T_p × T_q be the product of the Bruhat–Tits trees, with their usual graph metrics. The action is free on vertices: a vertex stabilizer is compact in the ambient product, hence intersects discrete K in a finite subgroup, which is trivial by torsion-freeness. SL2 preserves the two vertex types. Let rho:K→Isom(H²) be any nonelementary representation (in particular one with dense real image).

**Proposition.** There is no rho-equivariant vertex map f:X^(0)→H² of finite discrete edge-energy E(f)=Σ_[xy] d(f(x),f(y))², summed over K-orbits of unoriented edges.

Proof. Assume such a map exists. A sequence minimizing the finite nonnegative energy admits a convergent subsequence pointwise: for a fixed base vertex x and a finite generating set S, paths from x to sx give uniform bounds on d(f(x),rho(s)f(x)), by Cauchy–Schwarz along the finite paths. Since rho is nonelementary, its generators' joint displacement sublevel sets in H² are compact (a divergent sequence with bounded displacements would converge to a common fixed point on the boundary). Values at every other vertex are bounded via a finite edge path. Properness of H², countability of the vertex set, diagonal extraction and Fatou's lemma give an equivariant energy minimizer.

Write E=E_p+E_q for the energies of horizontal and vertical edges. At each vertex x let B_p(x) be the unique squared-distance barycenter of the images of its p-neighbors. Replace f(x) by f'(x)=mid(f(x),B_p(x)). Equivariance is preserved. For each p-edge xy the CAT(0) midpoint inequality with crossed pairing gives

d(f'(x),f'(y))² ≤ [d(f(x),B_p(y))² + d(B_p(x),f(y))²]/2.

Summing over unoriented p-edge orbits turns the right side into half the sum of d(B_p(x),f(y))² over all p-neighbors y of each representative vertex x. The variance inequality for barycenters bounds this by E_p(f) − (deg_p/2) Σ_[x] d(f(x),B_p(x))². For a q-edge, p-neighbors pair naturally across its parallel translates in the square complex. The CAT(0) barycenter contraction for the 2-Wasserstein metric and aligned midpoint pairing give

d(f'(x),f'(y))² ≤ ½ d(f(x),f(y))² + (1/(2 deg_p)) Σ_p-parallel neighbor edges x'y' d(f(x'),f(y'))².

Each edge orbit is counted with the same degree, hence E_q(f')≤E_q(f). All sums are legitimate by nonnegativity and the finite initial energy. Minimality forces f=B_p. Exchanging factors shows separate q-harmonicity too.

Now fix a q-edge e=(y,y') and set D(x)=d(f(x,y),f(x,y'))² for x∈T_p. Separate p-harmonicity and barycenter contraction give D(x)≤deg_p^−1 Σ_{x'~x}D(x'). This descends to the regular quotient multigraph A_e\T_p where A_e=Stab_K(e); it acts freely on T_p vertices as any element fixing x and e would fix a product vertex. This quotient graph is connected and infinite: if finite, density of K in SL2(Q_q) implies K transitive on q-edges, so lifting both endpoints of a single representative q-edge would exhibit finitely many K-orbits of all product vertices, contradictory to infinite covolume. The sum of D over A_e vertex orbits is bounded by E_q(f), since these orbits biject the K-orbits of q-edges whose second coordinate lies in the orbit of e. A nonnegative summable subharmonic function on a connected infinite regular graph vanishes: a positive maximum is attained and the subharmonic inequality propagates it to every vertex, contradicting summability. Thus D=0. All vertical edges collapse; switching factors collapses all horizontal edges. f constant contradicts nonelementary rho. QED.

This proof uses only finite energy, not the arithmetic or absence of unipotents. It shows that finite energy cannot be supplied merely by finite generation of a thin subgroup. In particular invoking the splitting conclusions of lattice harmonic-map superrigidity to rule out thin rational K would need a different device. See Gelander–Karlsson–Margulis, https://arxiv.org/abs/math/0606256 , for harmonic maps and superrigidity of irreducible lattices, and the Greenberg–Shalom hypothesis survey, https://arxiv.org/abs/2308.07785 . For a split rational K with dense real image in the two-finite-place branch, lattice superrigidity already excludes finite covolume; we cannot assume finite covolume to exclude K.

## Independent closed-loop obstruction

For a torsion-free discrete K as above and h∈K with real hyperbolic rho(h), finite energy would also force C_K(h) to act cocompactly on the product's vertex minset Min(h), provided both tree actions preserve vertex types (as here). On every vertex x in Min(h), the combinatorial distance to hx is a fixed positive integer L; the edge path projects to a loop of length L. Its energy counting multiplicities is at least ℓ_H²(rho(h))²/L, hence its distinct edges have energy at least ℓ²/L².

If C_K(h) has infinitely many minset vertex orbits, they map to infinitely many K-vertex orbits: over any fixed product vertex orbit, h-conjugates obtained from representatives all move a fixed vertex by L, hence form a finite set by properness and local finiteness. Equal conjugates correspond to the same C_K(h) orbit. In a locally finite quotient, infinitely many starting vertex orbits give infinitely many mutually edge-disjoint length L loops by greedy extraction. Each has the positive lower energy bound, impossible.

For rational h split at both p and q, a minset contains a plane (a split local unit fixes its apartment pointwise). If h has centralizer intersection of rank at most one, it cannot act cocompactly on this plane. This is an arithmetic obstruction to finite energy, but the general proposition above avoids any assumption about centralizer ranks.

## Remaining gap

Finite energy is absent, rather than an available source of rigidity. Infinite-energy equivariant harmonic maps need not satisfy the summability/variational splitting argument; a local energy minimizer on an infinite graph can carry nontrivial boundary data. This approach does not yet produce a core-visible ordinary H¹(K,Ad rho) class, an alternative representation, or a unipotent. The previous compact quaternion Hodge rigidity argument relies on a finite quotient and a unitary coefficient system, neither applicable to this rational split thin branch.
