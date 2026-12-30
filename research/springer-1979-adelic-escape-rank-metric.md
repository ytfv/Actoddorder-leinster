# A rank-metric nonescape criterion in the finite-adelically dense branch

Assume H≤SL2(Q) contains no nonidentity unipotent. Write ||h||_∞ for the largest absolute value of the four entries. For any nonzero rational column vector v, the map H→Q², h↦hv, is injective: equality means h_2^{-1}h_1 fixes a nonzero vector, hence is unipotent (determinant one), and therefore identity.

For any positive integer D and fixed R>0 it follows immediately that

# {h∈H : Dh∈M₂(Z), ||h||_∞≤R} ≤ (2 floor(RD)+1)².

This exact rank-metric bound is stronger than the generic Euclidean packing bound on the three-dimensional real group.

## Counting finite-adelic cosets

Suppose further H is dense in SL2(A_f). Set Khat=∏_p SL2(Z_p). Let B_D be the finite set of right Khat-cosets g Khat such that Dg has all entries integral at every prime (this condition is invariant under right multiplication by Khat). Every coset has an H representative and its entries then have common denominator dividing D.

Write D=∏ p^{n_p}. At p, a Cartan double coset has representative diag(p^r,p^-r) with r≥0. Integrality of Dg is equivalent to r≤n_p. The associated right compact cosets correspond to vertices of the same type at distance 2r from the standard vertex in the (p+1)-regular Bruhat–Tits tree. For r≥1 their number is (p+1)p^{2r-1}; including r=0 gives

#B_D = ∏_{p|D} [1+Σ_{r=1}^{n_p}(p+1)p^{2r-1}]
      = ∏_{p|D} (p^{2n_p+1}-1)/(p-1).

In particular for squarefree D,

#B_D = D² ∏_{p|D}(1+1/p+1/p²).

The product grows unboundedly as D runs through primorials, by divergence of Σ_p 1/p.

For any fixed R let b_H(D,R) be the fraction of B_D cosets admitting an H representative of norm at most R. The preceding bound implies

b_H(D,R) ≤ (2 floor(RD)+1)² / #B_D
        ≤ (2R+1)² / ∏_{p|D}(1+1/p+1/p²)  (squarefree D).

Thus b_H(D,R) tends to zero along primorials. This is a rigorous quantitative escape-of-mass requirement on every unipotent-free finite-adelically dense rational subgroup. Conversely, any fixed positive lower bound on these fractions along an unbounded-product sequence, or uniform bounded-real representatives for these cosets, forces a nonidentity rational unipotent in H.

If Γ=H∩SL2(Z), two H representatives of the same right Khat-coset differ by right multiplication by Γ, so b_H is exactly a measure of how many finite Hecke cosets have H representatives in an archimedean compact modulo that choice. No assumption about finite covolume is used in the count.

## Why local density does not yet suffice

For a fixed p and D=p^n, there are only O(D²) cosets, at the same exponent as the injectivity bound. Naive real-metric packing is weaker: h_i^-1 h_j has denominator at most D², so absence of trace two implies a real separation at least c/D on a bounded region, allowing O(D³) points. For the special horocycle family U(k/D)Khat, relative denominators are at most D but there are only D cosets, while the corresponding real metric packing bound is O(D^{3/2}). The many-prime count avoids these exponent deficits through the unbounded Euler product.

However finite-adelic density provides no real bound on representatives. Even separate real density does not supply joint real/adelic approximation with integrality outside D; rational points are discrete in the full archimedean-finite adelic product. Infinite-area Γ can permit Hecke representatives to escape every compact. Neither the absence of finite quotients nor finite-stage character contraction has been shown to preclude this escape. Applying finite-volume Hecke equidistribution here would assume the missing arithmeticity conclusion.

The new criterion is therefore precise but conditional. It does not solve Springer 19.79.
