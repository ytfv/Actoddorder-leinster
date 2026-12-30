# Perfect rational groups: explicit good reductions and commensurator index bounds

Let P≤SL₂(Q) be nontrivial perfect, not necessarily finitely generated. Use the maximal trace-order coordinates from springer-1979-agent-construct3-perfect-maximal-order-integral-section.md, so P⊂SL₂(Z[1/S]), with S precisely the unbounded trace primes. At p∉S its invariant lattice class is unique, and its mod-p reduction is nontrivial perfect absolutely irreducible. In particular 2,3∈S.

## Explicit finite exceptional set without invoking strong approximation

Choose a fixed real hyperbolic element g∈P, with t=tr g and |t|>2. Such an element exists in any non-elementary real Möbius group (P is Zariski dense). Define

 F(T)=T(T²-1)(T²-4)(T⁴-3T²+1).

Then F(t)≠0. Claim: for every p∉S with p not dividing the numerator of F(t) in lowest terms, the reduction of P is all SL₂(F_p).

Indeed p≥5. By Dickson's subgroup classification for prime fields, a nontrivial perfect subgroup of PSL₂(F_p) is either the whole group or an exceptional A₅; Borel, cyclic, dihedral, A₄ and S₄ subgroups are solvable, and there is no proper subfield group for a prime field. See the classification of Dickson (Linear Groups, 1901), and the prime-field list in subgroup classification references. A proper A₅ image can occur only at p≡±1 mod5 (p=5 is the full group). If it occurs, every element has projective order 1,2,3 or5, whose determinant-one lifts have traces satisfying F(T)=0. In particular p divides F(t), excluded. A full projective image has full SL₂ lift: otherwise it would be an index-two subgroup of the perfect group SL₂(F_p).

This gives an explicit exceptional set, even for infinitely generated perfect P. For nested perfect stages the same g from the first stage gives a uniform finite exceptional set at every prime still bounded in later stages.

## Full good-prime p-adic closures

Call a bounded p with full reduction good. At p≥5 full reduction implies P is dense in SL₂(Z_p). Here is the elementary lifting argument. Lift the elementary unipotent U=I+N, N=[[0,1],[0,0]], mod p to h∈P. Writing h=U+pA mod p²,

 h^p ≡ U^p + p Σ_{i=0}^{p-1} U^i A U^{p-1-i} (mod p²).

Modulo p the sum is zero because its entries are polynomials in i of degree at most two, whose sums over F_p vanish for p≥5. Hence h^p≡I+pN mod p². Thus P meets the first congruence layer nontrivially. Its image there is invariant under all SL₂(F_p) by conjugation. The adjoint module sl₂(F_p) is irreducible for p≥5: a proper invariant subspace or its trace-orthogonal complement gives an invariant line; the perfect acting group has trivial scalar character, so a nonzero vector in that line would commute with all SL₂(F_p), necessarily scalar, impossible in traceless matrices at odd p. Consequently P surjects the first layer. Raising a lift of I+p^kA to the pth power gives I+p^(k+1)A mod p^(k+2), so all higher layers surject by induction. The closure is full.

For a finite set J of distinct good bounded primes, the diagonal image of P is dense in the product Π_{p∈J}SL₂(Z_p). Unlike the unbounded-product setting, this is a compact product, so projections of a closed subgroup are closed and Goursat applies. Each factor's continuous finite quotients are perfect (dense image of P), and its unique possible nonabelian finite simple quotient is PSL₂(F_p), since the mod-p kernel is pro-p. These simple quotients are distinct for distinct p. Any nontrivial common profinite quotient would admit a nontrivial finite simple quotient, necessarily nonabelian by perfectness. Thus there is no common quotient, even between one factor and the product of the others, and induction gives the asserted full product closure.

## Unbounded-place closure and one mixed place

At any p∈S, P is not individually discrete. Indeed a discrete rational projective group acts on the p-tree with finite vertex stabilizers cyclic of order 1,2,3. The canonical real rotation generators of such cyclic groups are preserved under conjugation, so in the quotient graph-of-groups abelianization all nontrivial edge relations merely identify same-prime generators (never invert/kill). If there is any nontrivial vertex group or a graph cycle, this makes a nontrivial abelian quotient; if neither, the group is trivial. Thus a nontrivial perfect P cannot be discrete there.

Its local closed subgroup consequently has nonzero p-adic Lie algebra, invariant under the Zariski-dense P and hence all sl₂(Q_p) by simplicity. So the closure is open. Since p∈S, a trace-negative valuation element is hyperbolic and diagonalizable over Q_p (its discriminant is t²(1-4/t²), a square by Hensel, also at p=2). In its eigenbasis the open closure contains small upper and lower elementary root groups. Conjugating by arbitrary positive/negative powers of the hyperbolic diagonal expands the parameters to all Q_p. The root groups generate SL₂(Q_p), so the closure is full.

For ONE unbounded p and any finite set J of good bounded primes, the mixed diagonal closure is likewise the whole product G×K, where G=SL₂(Q_p), K=Π_{q∈J}SL₂(Z_q). Indeed the closed subgroup C⊂G×K projects closedly onto G because K is compact, and the projection is dense hence surjective. Let N={k:(1,k)∈C}. This is closed normal in K (normal in the dense projection, hence normal by continuity). The induced homomorphism G→K/N is continuous: inverse image of a closed subset is a projection of a closed subset of G×K, and thus closed. It must be trivial, because K/N is profinite and G has no nontrivial finite quotients (the divisible additive root groups have trivial finite images and generate G). Therefore C=G×N and density in K implies N=K. This argument does not assert simultaneous density for multiple unbounded factors.

## Exact local squareclass realization

At a good p, lift the determinant-one companion matrix [[2+p,-1],[1,0]] modulo p² to P using full closure. Its trace has discriminant t_g²-4 of valuation exactly one at p. By independence of the compact factors, one can simultaneously specify any finite list of local trace congruences, including split/nonsplit regular residue discriminants at other good primes. Repeatedly choose a fresh good prime not dividing the discriminants of earlier selected elements; a new odd valuation at that prime makes the new eigenvalue squareclass independent of the earlier ones in Q×/Q×². In particular a finitely generated perfect P (whose good bounded primes are cofinite) has infinitely many linearly independent quadratic eigenvalue squareclasses.

This produces genuine rational nonsplit semisimple elements with controlled local behavior, **not** rational split semisimple elements or exact trace-two elements. Local square conditions at a finite set of places do not ensure a rational square, and congruence lifting does not make a trace exactly 2.

## Commensurator index divisibility

Let h∈GL₂(Q) commensurate P. At a good p, write ℓ_p for the tree distance between the unique bounded vertex v_p and h v_p. The intersection P∩hPh^-1 fixes both vertices, hence lies in the stabilizer in P of h v_p. For any finite set J of good primes, the orbit of the tuple (h v_p) under P is exactly the product of the corresponding spheres about v_p, by the compact product density above. SL₂(Z_p) acts transitively on each sphere (the GL₂(Z_p) transitivity can be adjusted by a diagonal unit determinant in the target lattice stabilizer). For ℓ>0 that sphere has cardinality (p+1)p^(ℓ-1), and for ℓ=0 cardinality one.

Consequently

 Π_{p∈J, ℓ_p>0} (p+1)p^(ℓ_p-1)  divides  [P : P∩hPh^-1].

This holds for the finite index in the direction shown, not just as a lower bound. Applying it to the inverse commensuration similarly controls the other index.

For h∈SL₂(Q), type preservation makes every ℓ_p even; hence any moved good vertex costs a factor p(p+1). In particular:
* The rational SL₂ normalizer of P lies in SL₂(Z[1/S]), because uniqueness of the bounded vertices makes all of them fixed. In GL₂ the normalizer lies in Q× GL₂(Z[1/S]) by the corresponding equal local Smith valuations outside S.
* If a subgroup H of SL₂(Q) commensurates finitely generated P and the commensuration indices have prime divisors in a fixed finite set, then H fixes every good vertex outside that set. Such H is bounded at some prime and cannot be a nontrivial group with no finite quotients. The same conclusion holds under uniform boundedness of the indices.
* More generally if H commensurates P and is unbounded at a good p, distances ℓ_p become arbitrarily large, so the p-adic valuations of the commensuration indices become arbitrarily large. In particular any no-finite-quotient H commensurating a finitely generated perfect subgroup must have such index growth at every good bounded prime.

These are actual restrictions on perfect rational subgroups and their commensurators. No implication from these congruence conditions to existence of a global rational split torus or unipotent in P has been proved.


## Density in a restricted product of the good primes for an overgroup

Let P be finitely generated perfect as above, and let H contain P and be unbounded at every good bounded prime of P; in particular this holds if H is nontrivial with no finite quotients. Consider only the restricted product A_good over the good primes, with respect to the standard compact groups K_p=SL₂(Z_p), and omit the finite denominator/exceptional set of P. The diagonal projection of H is dense in A_good.

Indeed the diagonal of P lies in the compact product K=Π_good K_p, and its closure there is the entire K by finite-factor independence. Thus the closure L of H in A_good contains K, including each compact factor separately supported at its own prime. For each good p, H is Zariski dense and unbounded there, so some h∈H has nonintegral trace at p (otherwise the trace-boundedness argument makes H bounded). Its p-component is hyperbolic. Conjugate the p-supported compact factor by powers of the diagonal h. All conjugates remain supported only at p and lie in L. In an eigenbasis of h_p an open compact contains small upper and lower root groups, whose parameters expand under these conjugations to all Q_p. Thus L contains all of SL₂(Q_p) supported at p. Doing this separately for every good p, L contains every finite-support product of local groups, and K; together they form the whole restricted product.

This argument is legitimate specifically because compact P supplies the entire product K in the restricted-product projection. It does not deduce multiple-unbounded product density from dense individual projections. It also does not control simultaneous behavior at the finitely many omitted primes, where the starting P may be unbounded, so no claim of full finite-adelic density follows.


## Finite products: full factors versus a residual discrete subgroup

There is a useful unconditional decomposition for closed subgroups L of a finite product Π_{p∈J}SL₂(Q_p) with distinct primes and dense individual projections. For each factor let K_p be a sufficiently deep torsion-free principal congruence pro-p subgroup. In the compact product K=Π K_p, any closed subgroup C splits as the product of its projections: for an element c=(c_p) and a chosen prime p, use CRT to choose exponents approaching 1 modulo successively large p-powers and approaching 0 modulo large powers of the other primes, so that c to these powers tends to the element supported only at p with component c_p. This is possible because each K_p has only finite p-group quotients forming a neighborhood basis. Closedness puts the supported element in C; repeat for all factors.

If L is nondiscrete, L∩K has a nonidentity element, and the splitting just proved gives a nonidentity element of L supported at a single p. The subgroup N_p=L∩SL₂(Q_p) supported there is closed and normalized by the dense projection of L, hence normal in the full factor. It is noncentral (K_p was torsion-free and the center finite); simplicity modulo center and perfectness of SL₂(Q_p) therefore make it the full factor. Subtracting this factor coordinate from every element shows L=SL₂(Q_p)×L' with L' closed and with dense individual projections in the remaining places. Induction yields a decomposition into some full factors and a residual **discrete** subgroup with dense individual projections (if any residual factors remain). There is no contradiction in the residual discrete case—irreducible lattices illustrate it—and a residual single factor is impossible by density.

As a consequence, let H≤SL₂(Q) have dense individual projections at the primes in J. If H contains an infinite-order element g with tr(g) integral at all primes of J, then its projection to the finite product over J is dense. Otherwise the residual discrete subgroup in the decomposition of its closure would contain the image of g, whose infinite cyclic powers lie in a compact subgroup of the residual finite product by Cayley-Hamilton. The image is infinite because even one rational local embedding is injective. This contradicts compact intersection with a closed discrete subgroup being finite. In particular if H has no finite quotients (so its local projections are dense by the standard local closure argument), the existence of a globally integrally traced infinite-order element would imply density in every finite product of finite-place groups. This criterion still does not produce such an element or imply full restricted-adelic density: the latter also involves integrality at all remaining primes.


## Rational diagonal dichotomy; adelic openness when the integral section is infinite

In the preceding finite-product decomposition, if L is the closure of a rational diagonal subgroup, a mixed case of nonempty full-factor part and nonempty discrete residual part is impossible. The slice with identity residual coordinate is open in L, yet the rational subgroup intersects it only in identity (faithfulness of any single residual local embedding). This contradicts its density if the full-factor part is nontrivial. Thus the closure in any finite product with dense individual projections is either the entire product or discrete.

Apply to a finitely generated perfect P and its finite unbounded set S. In the maximal-order coordinates, P⊂SL₂(Z[1/S]); its intersection with Π_{p∈S}SL₂(Z_p) is exactly Λ=P∩SL₂(Z). Therefore the diagonal in the unbounded product is discrete iff Λ is finite, and dense in the entire product iff Λ is infinite. This establishes a genuine dichotomy, not an unqualified Goursat claim.

The closure of P in the compact bounded-prime product C_B≤Π_{p∉S}SL₂(Z_p) is OPEN. To prove this, let E be the finite set of actual non-full good reductions and include p=5 if bounded. Each local closure at p∈E is open, by the usual nonzero Lie-algebra ideal argument (P infinite and compact-contained, hence nondiscrete). The joint compact projection C_E intersects a product of deep open pro-p subgroups in a closed finite-index subgroup. Its projections are closed finite-index (hence open) in their local closures, and the distinct-prime pro-p splitting above makes this intersection a product. Thus C_E is open in its ambient finite compact product. Its nonabelian finite simple quotients can only be A5: any continuous finite quotient factors through sufficiently deep finite reductions, where the kernel above reduction modulo p is solvable, and the mod-p group is a subgroup of a product of binary icosahedral groups (including full SL₂(F5) if present); their subgroup composition factors are cyclic or A5, by projection induction and Dickson. The other bounded factors are full SL₂(Z_p), p≥7, whose nonabelian finite simple quotients are the distinct PSL₂(F_p), never A5. Both compact projections are topologically perfect since P is dense in them. Compact Goursat (including for the infinite good product, whose finite quotients factor through finitely many coordinates) therefore gives C_B=C_E×Π_{p good outside E}SL₂(Z_p). It is an open compact subgroup of the bounded product.

If Λ is infinite, projection to G_S=Π_{p∈S}SL₂(Q_p) is dense as proved above. In the full finite adele product, the closure of P is contained in G_S×C_B. Its projection onto G_S is closed since C_B compact, hence surjective; if N is its intersection with C_B, the induced continuous map G_S→C_B/N is trivial because G_S has no finite quotients. Density in C_B then gives N=C_B, so the closure is **exactly G_S×C_B, open in the full finite adelic group**.

Consequently, if a no-finite-quotient H contains such a finitely generated perfect P with infinite integral section, H is dense in the **entire** SL₂(A_f), not merely away from a finite set. Its closure contains the supported open compact subgroups at each prime from the open closure of P, and H is unbounded at every p. Conjugating those supported compact groups by powers of hyperbolic local components expands the two root groups to all Q_p, giving every supported full factor. The full standard compact product is already present away from finitely many exceptions, and the other factors fill those exceptions, so the whole restricted product follows. In particular SL₂(Q)=H SL₂(Z): every coset g·Π_p SL₂(Z_p) meets H by density, and rational points of the compact open product are exactly SL₂(Z).

This is an exact finite-adelic consequence **conditional on the infinite integral section of a contained perfect finite stage**, not on GS. It does not establish that such a perfect stage exists, that its integral section is finite-index, or that H contains a nonidentity unipotent. In the finite-section branch the unbounded diagonal remains discrete, so the same openness argument does not apply.
