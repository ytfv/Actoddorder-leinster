# Integral intertwiner obstruction and a nonsplit rigid example

This note isolates the arithmetic restriction-scheme issue in Springer 19.79. It does not prove that the missing characteristic-p specialization forces unipotents for the split rational image.

## 1. Exact local intertwiner obstruction

Let K≤SL₂(Q) be Zariski dense and p-adically dense, A=K∩SL₂(Z_p). Fix h∈K with nonzero Cartan distance 2n (n>0), and C=A∩h⁻¹Ah. Since K is dense, C is dense in K_p∩h⁻¹K_ph, where K_p=SL₂(Z_p). In particular C is Zariski dense.

Consider the Z_p-module of intertwiners of the two natural integral representations of C,

    I={M∈M₂(Z_p): M c=(h c h⁻¹)M for every c∈C}.

Schur's lemma over Q_p gives M=a h for a∈Q_p, because h⁻¹M commutes with the Zariski-dense C. The minimal entry valuation of h is −n by its Cartan decomposition. Thus

    I=p^n Z_p · h.

Every determinant of an element of I is divisible by p^(2n), so no integral determinant-one intertwiner exists. The reduction of the generator p^n h has rank one. This obstruction depends on local tree distance, not on the existence of any exact rational unipotent in K.

There is also a finite-precision certificate. After changing the integral bases in the source and target lattices, one may take h=diag(p^(−n),p^n) and transform the source/target images of C accordingly; the source closure becomes K_p∩h⁻¹K_ph, which contains U(p^(2n)) and L(1). Choose two elements c₁,c₂ of the transformed C arbitrarily closely approximating these respective matrices. This uses only p-adic density, not their exact membership.

Suppose an integral M with determinant congruent to one mod p^N satisfied the intertwining equations for these two c_i mod p^N, with N>4n and c_i approximations sufficiently deep (for example accuracy p^(N+2n)). Put X=h⁻¹M. Then [X,c_i] has entries in p^(N−n) Z_p. After substituting the indicated approximants and dividing by p^(2n) when testing U, this implies [X,E₁₂] and [X,E₂₁] have entries in p^(N−3n) Z_p. Hence X=aI+E with E∈p^(N−3n)M₂(Z_p). Therefore M=a h+hE with hE∈p^(N−4n)M₂(Z_p). Since M is integral and N>4n, necessarily a∈p^n Z_p, and M reduces to a scalar multiple of the rank-one matrix p^n h. This contradicts det M≡1 mod p.

Thus sufficiently high finite-precision extension of the natural p-integral vertex representation already fails at this pair of intertwinings. Semisimple trace equality on C alone would not detect the failure; invertibility of an actual intertwiner is lost.

## 2. Why global split rational form is essential: a rigid anisotropic example

A missing p-integral fiber can coexist with unipotent-freeness and a genuinely isolated natural character if the rational algebraic form is nonsplit.

Choose a quaternion division algebra D/Q ramified at infinity and at one finite prime r, split at distinct finite primes p,q. Let G=SL₁(D), and let K₀ be its norm-one S-arithmetic subgroup obtained from a maximal order by inverting p,q. Standard arithmetic lattice theory gives an irreducible cocompact lattice K₀ in SL₂(Q_p)×SL₂(Q_q): D is anisotropic over Q, both finite factors split, and the remaining real factor is compact. Strong approximation gives dense projections. Replace K₀ by a torsion-free finite-index subgroup K; local densities persist since the two local groups have no proper finite-index subgroup.

No nonidentity element of K is unipotent: in a division algebra the equation (g−1)²=0 implies g=1. Its natural complex representation from the real Hamilton quaternion algebra takes values in SU₂. The image is dense there by strong approximation away from either split prime, and finite-index passage preserves density in the connected compact group. The adjoint representation V=sl₂(C) is therefore unitary (use the invariant inner product from its compact form) and has no invariant vectors for any subgroup whose compact real image is dense.

**Claim.** H¹(K,V)=0, hence the natural complex character is locally isolated.

Here is a direct proof using the compact square-complex quotient of T_p×T_q. Torsion-freeness and discreteness make the cellular action free. Thus twisted cellular cochains on the finite quotient compute group cohomology and are finite-dimensional Hilbert spaces using the unitary metric on V.

The cochains have the horizontal/vertical bigrading inherited from the product. The differential is the sum of the horizontal differential and the signed vertical differential. On upstairs equivariant cochains the adjoints are the corresponding finite incidence sums, because the coefficient metric is invariant and each incidence in the quotient contributes once. The horizontal and vertical operators commute with the other direction's unsigned operators and adjoints (the factors are independent and transports commute in each square), so the signed cross terms in the Hodge Laplacian cancel. The Laplacian is the sum of the horizontal and vertical Laplacians, and preserves the bigrading.

In degree one any harmonic cochain splits into harmonic horizontal and vertical components. A harmonic horizontal component is vertically closed; its equivariant lift is therefore constant along the connected q-tree for each fixed oriented p-edge. Its coefficient vector must then be invariant under the K-stabilizer of that p-edge, because an element stabilizing the edge preserves the horizontal coordinate and only changes the q-coordinate. Similarly a vertical component has values invariant under q-edge stabilizers.

Each p-edge stabilizer has dense compact real image. Indeed the S-arithmetic subgroup inverting q alone is dense in the product of the other local factors including the compact real group, by strong approximation away from q. Its intersection with the p-edge compact open (and integral conditions outside p,q) is still dense in the compact real factor since these finite-adelic conditions are open. Passing to K imposes finite index, which cannot change density in the connected compact real group. That subgroup lies in the p-edge stabilizer. Similarly for q-edge stabilizers using p alone.

Consequently each coefficient is invariant under dense SU₂ and must vanish. Thus both harmonic components are zero. Finite-dimensional Hodge theory on the compact quotient proves H¹(K,V)=0. The usual tangent-space criterion for an irreducible representation implies local character rigidity.

At the split p-factor K is dense, so its natural local representation is p-unbounded. Its vertex stabilizer is profinitely dense by the same local finite-index argument as in the split rational setting. For any h of positive Cartan distance the intertwiner computation in Section 1 applies exactly as written; the p-integral natural vertex representation lacks extension on the natural p-local branch.

This is **not** a counterexample to Springer or to an implication formulated for K≤SL₂(Q): the rational central simple algebra generated by the natural complex representation is D, not M₂(Q), and the arithmetic K has nontrivial finite quotients. It shows why local monomorphism, rigidity, trace semisimplicity and absence of unipotents do not by themselves imply integral specialization in rank one. The split rational form/global no-finite-quotient hypotheses must enter in a genuinely additional way.

The example also highlights why compactness/unitarity in the elementary harmonic argument cannot be imported into the original split case. For a thin rational K its product-tree quotient may have infinite volume and the real adjoint representation is not unitary. Ordinary H¹ need not be computed by square-integrable harmonic cochains on that infinite quotient.
