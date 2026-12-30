# Compact-chain duality, actual local coinvariant vanishing, and finite-length quotient obstruction

Status: rigorous partial results for finite-adelically discrete NIU branch of Springer 19.79; no proof of nonidentity unipotent existence.

Retain notation of research/springer-1979-agent-rank-support-smooth-cohomology.md and research/springer-1979-agent-rank-smooth-coinduction-hecke.md: minimal infinite support S, A=H_S, complementary group G=G^S, V=Sym^n(C²) with n≥1, and congruence-smooth virtual cohomology W_c. Fix p∈S. Let L₀,L₁,L_e be the adjacent p-tree H-cell stabilizers. Their complementary projections are closed discrete (intersection with K^S lies in finite p-stabilizers of discrete A). We have exact sequence

    0 → M₀ → M₁ → W_c → 0,

where M₀ is the sum of smooth coinduced V from L₀,L₁ and M₁ coinduced from L_e. The established shift is H^k(H,V)=H_sm^{k−1}(G,W_c).

## 1. Exact compact-chain module and smooth duality

Put N₀=cInd_{L₀}^G V* ⊕ cInd_{L₁}^G V*, N₁=cInd_{L_e}^G V*, with compact support modulo the corresponding discrete subgroup. Pair compact induction with smooth coinduction by

    (f,F) ↦ ∫_{L\G} <f(g),F(g)> dg.

All local groups and L are unimodular, so the quotient measure exists; integrability follows from compact quotient support. For compact open U≤K^S, compact-induced U-fixed functions form the direct sum over L\G/U of the finite-stabilizer invariant fibers; coinduced fixed functions form the product of the dual fibers. The pairing weights each double coset by vol(U)/|L∩gUg⁻¹|, a nonzero scalar. Thus the smooth dual of N_j is exactly M_j. The reverse smooth dual is larger than compact induction when infinitely many nonzero fibers occur, because the full algebraic dual of a product need not be finite support.

Let D=H∩U. By dense H and open U the double cosets identify with D-orbits of the corresponding p-tree cells. In the above pairing, the transpose of the p-tree coboundary becomes the ordinary finite-support cellular boundary (identifying finite-stabilizer invariants with coinvariants via averaging and the nonzero measure weights). Therefore it restricts to a boundary ∂:N₁→N₀, and on U-invariants its complex is the p-tree chain complex computing H_*(D,V*) (D acts with finite stabilizers). Since D is Zariski dense, H₀(D,V*)=0; the boundary is surjective on every such fixed space, hence surjective globally. Define

    Z_c = ker(∂:N₁→N₀).

Then

    0 → Z_c → N₁ → N₀ → 0,                 (1)
    Z_c^U ≅ H₁(D,V*),
    W_c ≅ Z_c^∨ (smooth contragredient).     (2)

For (2), smooth dual is exact: on U-fixed functionals it is ordinary linear dual of U-invariant spaces, using the exact averaging projector. Alternatively pair finite-support homology at each D with its full cohomology dual. Importantly, W_c^∨ is the smooth bidual of Z_c, not necessarily Z_c itself.

The noncompactness in this construction is real, not a formal possibility: L\G/K^S ≅ L\H/A ≅ A\H/L, i.e. A-orbits of the corresponding p-tree cells. Minimal-support A is infinite rank and not a p-lattice by the earlier arithmetic-lattice obstruction; these orbit sets are infinite. Finite stabilizer orders are uniformly bounded for rational SL₂, so L has infinite covolume in G. By shrinking U to a torsion-free congruence subgroup D≤A, all fibers are nonzero and infinitely many, so the bidual distinction really occurs.

### Derived coinvariants

Using the compact-open-induced cellular resolution P_* of the trivial smooth G-module (restricted product of complementary trees),

    Hom_G(P_*,Z_c^∨) = ((P_*⊗ Z_c)_G)^*.

The complex on the right before dualizing computes smooth derived coinvariants H_*^sm(G,Z_c). Indeed each P_j is a sum of compact-open inductions, so (P_j⊗-) _G is exact by compact averaging. For projective coefficient modules cInd_U^G C it has zero positive homology, since it becomes the augmented contractible cellular chain complex modulo compact U (exact coinvariants). Thus it is a homological resolution computation of derived coinvariants. Ordinary linear dual is exact. In particular

    H¹(H,V) = ((Z_c)_G)^*,
    H²(H,V) = H₁^sm(G,Z_c)^*.

For N=cInd_L^G V*, this cellular homology is H_*(L,V*): terms identify with finite-support L-cell chains, with finite stabilizers since L discrete in G. This proves the needed homological Shapiro directly, with no use of left-adjoint claims for compact induction from nonopen closed subgroups. The long exact sequence of (1) recovers the p-tree homology Mayer–Vietoris sequence. This is a finite-support dual reformulation, not itself a nonvanishing claim.

## 2. Actual compact-chain vanishing under every complementary factor

**Theorem.** For every q∉S, Z_c^{G_q}=0, where G_q=SL₂(Q_q) is the single embedded complementary factor. Indeed N_j^{G_q}=0.

Proof. Suppose a nonzero function in cInd_L^G V* (one of the p-cell stabilizers L) is fixed by G_q. By smoothness it is also fixed by some compact open C in the product of the other complementary factors. Put J=G_q×C, an open subgroup of G. Choose g at which the function is nonzero. By equivariance and invariance it is nonzero throughout LgJ. The image of this double coset in L\G is both open and closed (J open; the other double cosets are open), hence is compact since contained in the compact quotient support.

Thus (L∩gJg⁻¹)\gJg⁻¹ is compact. Choose h∈H∩gJ by density, so gJg⁻¹=hJh⁻¹. Projecting away the compact complement C, the subgroup L'=L∩hJh⁻¹ projects to a discrete cocompact lattice in G_q: discreteness follows by taking a convergent subsequence in the compact other projection if a q-projection sequence converges; the kernel is finite (indeed rational diagonal projection is faithful). Compactness of its quotient follows from the compact double coset.

As a subgroup of H, L' is commensurated: L is a p-vertex/edge stabilizer and H∩hJh⁻¹ is a complementary full-q/compact-other preimage; all their conjugates have finite-index intersections because compact opens are commensurable and the single full factor remains full. Their intersection inherits commensuration. Since H is dense in G_q, the lattice L'_q has dense commensurator.

Margulis's classical characteristic-zero commensurability criterion makes this single nonarchimedean lattice arithmetic. This is incompatible with its rational split realization: in the arithmetic description all archimedean factors are compact; adjoint traces of a finite-index arithmetic subgroup, under the q-embedding, are the rational adjoint traces of its given matrices, hence are the same rational numbers in the defining number field. Their values at the compact archimedean factors must remain bounded (by adjoint dimension). But a rational subgroup giving a q-adic lattice is Zariski dense (Borel density), hence Zariski dense in SL₂(R); it contains a hyperbolic real element whose powers have unbounded adjoint traces. Contradiction. This uses the same classical local-lattice exclusion as the saturated-edge note, not Greenberg–Shalom. ∎

Only a single complementary factor was required, so no unsupported irreducibility or joint-density assumption on a new product lattice is involved.

### Consequence: actual W_c has no trivial quotient under any local factor

For any compact open C in other factors, put Z=Z_c^C and W=W_c^C. Then W is the smooth G_q-dual of Z (averaging over C). Choose adjacent vertex compact opens K₀,K₁ in G_q and I their intersection, with averaging maps P_i. Local coinvariants are

    W_{G_q} = coker[ W^I → W^{K₀}⊕W^{K₁} ],
    x ↦ (P₀ x, −P₁ x).

Indeed coinvariants for each compact subgroup are invariants by averaging; coinvariants for the generated group are the pushout of those two quotients. The pushout source can be W^I since averaging over I does not alter either vertex projection. The displayed map is the algebraic transpose of

    Z^{K₀}⊕Z^{K₁} → Z^I,   (a,b)↦a−b.

Its kernel is Z^{G_q}, zero by the theorem. A transpose of an injective linear map is surjective even in infinite dimensions, by extension of a functional from a subspace. Thus W_{G_q}=0. Taking the filtered union over C (coinvariants commute with colimits) gives

    (W_c)_{G_q}=0  for every q∉S.             (3)

In particular (W_c)_G=0. This is unconditional within the finite-adelically discrete NIU setup, unlike the earlier conditional geometric virtual-coinvariant criterion. It concerns trivial QUOTIENTS of W_c, not invariant vectors; the latter would give H¹(H,V). Such an invariant vector, if present, cannot be a direct trivial summand.

## 3. Actual finite-support cycles give admissible subquotients, not necessarily quotients

Z_c is nonzero. Shrink U at a complementary odd prime to a torsion-free principal congruence subgroup (the principal congruence kernel in SL₂(Z_q), q odd, is torsion-free), so D≤A is torsion-free free of infinite rank. Then H₁(D,V*)≠0: the free cellular chain group in degree one is an infinite direct sum of copies of V*, mapping to the finite-dimensional degree-zero group. Hence some nonzero z∈Z_c^U is a finite-support cycle. This also handles the possibility −I∈A and odd n, when the full A-fixed cohomology could vanish.

The cyclic smooth submodule G·z has an irreducible quotient (choose a maximal proper submodule by Zorn; a union of proper submodules cannot contain the generator). Every irreducible smooth complex representation of this countable restricted product is admissible, as follows. For any product compact open U (standard K outside finitely many F), the Hecke algebra H(G,U) is a finite module over its central commutative subalgebra obtained by tensoring the local centers for F with the commutative spherical Hecke algebras for the other primes. Here use the classical Bernstein finiteness-over-center theorem for local Hecke algebras over C (stated e.g. in M.-F. Vignéras, ICM 2022 survey slides, https://www.mathunion.org/fileadmin/IMU/ICM2022/Presentation-slides/15-Marie-France%20Vign%C3%A9ras.pdf). In an irreducible smooth G-module π, π^U if nonzero is simple over this Hecke algebra (standard idempotent/compact averaging argument). It is countable-dimensional since π is generated by one smooth vector and G/U' is countable for every open subgroup U'. By Dixmier's lemma over uncountable C the center acts by scalars: a nonscalar central endomorphism would have inverses T−λ for all λ, giving uncountably many linearly independent vectors in a cyclic orbit. Since the Hecke algebra is finite over the central subalgebra, the simple module π^U is finite-dimensional. Arbitrary compact opens contain such product opens, proving admissibility.

Therefore Z_c has an actual irreducible admissible subquotient from a finite-support cyclic submodule. Smooth dual exactness and admissible irreducible duality give an irreducible admissible subquotient of W_c too. This is not a proof that either full module admits an irreducible quotient (an infinitely generated module might have no maximal submodule), nor does it control that constituent's Satake parameters.

## 4. Every finite-length quotient of actual W_c is low-degree acyclic

A stronger obstruction follows from (3). Let M be any finite-length smooth quotient of W_c. Then

    H_sm⁰(G,M)=H_sm¹(G,M)=0.

Proof. Since composition factors are irreducible admissible, Flath's tensor-product theorem applies (restricted products with almost all spherical Hecke algebras commutative): each is a restricted tensor product of local irreducible admissibles, spherical at all but finitely many primes. See e.g. Sakellaridis, automorphic representations notes, §29, https://math.jhu.edu/~sakellar/automorphic/automorphic-20141020.pdf; the theorem concerns admissible representations of restricted products, not an assumption that M is automorphic. There are finitely many composition factors, so choose q outside all their nonspherical places.

On M^{I_q} let P,Q be the two vertex averages, and C=(P−Q)² the central Hecke operator of the previous note. Every simple local Iwahori module with C=0 is trivial or sign: ker(P−Q) is stable under P and Q (if Pv=Qv then both preserve the equality), and is nonzero when (P−Q)²=0. Simplicity forces P=Q, and a simple module over a single idempotent has P=Q=0 or 1. In the K-spherical case sign is excluded, so C=0 exactly for the trivial local representation.

As M has finite length, on I_q-invariants there is a polynomial annihilating C with finitely many roots (it is scalar on each local-factor invariant space of every composition factor, and exact compact invariants preserve the filtration). Decompose into generalized eigenspaces. They lift to a direct decomposition of G-submodules: generate each eigenspace as a G-submodule; I_q-averaging its translates gives only Hecke operators (and other-factor actions) commuting with C, so its I_q-invariant space is exactly that eigenspace. The sum generates M since every simple composition factor is I_q-spherical and compact invariants exact. Any nonzero intersection of these submodules would contain an I_q-fixed vector (again every composition factor is I_q-spherical), impossible for distinct eigenvalues. Thus the zero block, if nonzero, is a direct summand and finite-length quotient of M.

But a simple quotient of the zero block would have trivial q-component: all composition factors are spherical there and C=0. This contradicts (3), inherited by all quotients. Therefore C is invertible on M^{I_q}. The local Hecke test gives H_sm⁰(G_q,M)=H_sm¹(G_q,M)=0. Restrict any global smooth 1-cocycle to G_q, remove a coboundary (H¹ local zero), then its other-factor values lie in zero q-invariants by commutativity. Global H⁰/H¹ vanish. ∎

In particular every irreducible quotient of W_c, if one exists, has a nontrivial local component at every complementary prime. No finite-length quotient can detect a global invariant vector of W_c; any such vector is killed by all these quotients. If residual finite-length separation of W_c were proved, it would imply H¹(H,V)=0. No such separation is established; W_c has large product-valued compact invariants and is not admissible.

For comparison, under the no-coinvariants condition, a finite-dimensional local Iwahori-fixed module M_q has a simple Euler-type inequality: M_q=ker P+ker Q, so

    dim H_sm¹(G_q,M)
      = dim(im P∩im Q) + dim(ker P∩ker Q)
      ≥ dim H_sm⁰(G_q,M).

This rank identity requires finite dimension. It cannot be applied directly to actual W_c, whose compact fixed spaces can be infinite-dimensional.

## Conclusion

The compact-chain dual Z_c supplies an actual finite-support framework and proves an unconditional local coinvariant obstruction in this branch. It also shows finite-length quotient methods cannot detect the desired low-degree classes: all such quotients of W_c are acyclic in degrees 0 and 1. Admissible subquotients do exist, but invariant submodules or genuinely infinite-length extensions may still contribute. Neither H¹(H,V) nonzero/zero nor H²(H,V) zero is established for the actual group. The Springer unipotent gap remains.
