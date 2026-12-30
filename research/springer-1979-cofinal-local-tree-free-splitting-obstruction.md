# Cofinal local-tree obstruction to free-product detectors

This is a negative result about deriving bounded-unitary free-product detection from Bruhat–Tits actions. It applies without NIU. It does not prove the missing trace-two element.

## Theorem (simultaneous cofinal local amalgams)

Let H≤SL₂(Q) be dense in SL₂(Q_p) for every p in a finite set S of primes. Given any finite Δ⊂H, there is a finitely generated J₀≤H with Δ⊂J₀ such that for every subgroup J₀≤J≤H and each p∈S, the actual action of J on the Bruhat–Tits tree T_p has quotient a single edge, with decomposition

    J=A_p *_{C_p} B_p,
    [A_p:C_p]=[B_p:C_p]=p+1,

where A_p and B_p are stabilizers in J of two fixed adjacent vertices, and C_p their intersection. Furthermore C_p normally generates both A_p and B_p.

Proof: Fix adjacent vertices x,y in T_p. Their stabilizers in SL₂(Q_p) are conjugate to SL₂(Z_p); the conjugating matrix may lie in GL₂(Q_p), which suffices. Each acts on its p+1 incident edges by the projective action of SL₂(F_p) on P¹(F_p). Density of H and openness of the relevant compact subgroups allows us to choose finitely many members of H∩Stab(x), respectively H∩Stab(y), surjecting onto these finite reduction groups (one lift per element suffices). Include all these choices for all p∈S among the generators of J₀ together with Δ. Every larger J has incident-edge transitivity at x and y. It follows by induction along finite paths starting at the edge xy that every edge is in its J-orbit: once an edge is in the orbit, the stabilizers of either endpoint contain conjugates of the corresponding chosen star-transitive subgroup. SL₂(Q_p) preserves the two vertex types, so there are exactly two vertex orbits and one edge orbit, and no inversions. Bass–Serre's theorem gives the displayed amalgam.

The C_p subgroup is precisely the preimage in A_p of the stabilizer of y in its projective finite action, and analogously in B_p. The projective action is doubly transitive: in the affine chart, the stabilizer of infinity contains all translations, and the full group is transitive on P¹. Thus each point stabilizer is maximal and nonnormal, including p=2. Consequently C_p is maximal and nonnormal in each of A_p,B_p, and its normal closure equals the respective whole group. ∎

## Obstruction for arbitrary free-splitting actions

Fix J as in the theorem, p∈S, and any homomorphism φ:J→K, where K acts on a simplicial tree T without inversions and with trivial edge stabilizers. (In particular K can be an arbitrary free product acting on its Bass–Serre tree.) If φ(C') has bounded orbit for any finite-index subgroup C'≤C_p, then φ(J) fixes a vertex.

Indeed C' has finite index in both A_p,B_p. Each of their images therefore has bounded orbit (for any chosen point, the orbit is a finite union of translates of the bounded C' orbit), hence fixes a vertex because the tree has no inversions. Say these are u,v. If u=v then φ(J) fixes that vertex since A_p,B_p generate J. If u≠v, every member of φ(C_p) fixes both endpoints and therefore an edge of the joining path. Trivial edge stabilizers in K imply φ(C_p)=1. As C_p normally generates each vertex group, φ(A_p)=φ(B_p)=1; φ(J)=1. This too fixes a vertex. ∎

Thus every free-splitting action of φ(J) without a global fixed vertex requires φ(C') to have unbounded orbits for **every** finite-index C'≤C_p, for **every** p∈S. In the free-product action each nonidentity elliptic element fixes a unique vertex; any two nontrivial elliptics with different fixed vertices have hyperbolic product by the tree normal form. Hence the unbounded image of C' contains a hyperbolic element.

This applies in particular to principal congruence intersections C_{p,r}=C_p∩(1+p^rM₂(Z_p)) in a basis where x is standard. These are finite-index subgroups of C_p. No arbitrary tiny p-adic neighborhood of the identity can have bounded image in a mixed free-product quotient, regardless of the number of factors or faithful unitary embedding dimensions. A homomorphism continuous from the induced p-adic topology of even one vertex group to the discrete target K must kill C_{p,r} for some r and hence have a globally elliptic image. This is a negative result even if all tree stabilizers are infinitely generated.

## Application with Springer rigidity

Assume also H satisfies symmetric-power irreducible uniqueness and real density, and fix a finite set E⊂H and degree bound D. The already proved bounded-unitary free-product radical gives a finite witness stage J_E on which every hom to a free product of factors faithfully embeddable U(D) kills E. Even without the full mixed-word deformation argument, the proof above together with finite-stage spectral pinning of the two hyperbolic factors of each e∈E shows no map continuous on one local vertex group can detect E: the image is contained in a conjugate factor (or trivial) and then a faithful unitary representation of degree D, padded, detects any surviving e, contradicting the pin. The new result identifies a cofinal simultaneous obstruction at any prescribed finite prime set: any successful mixed detector constructed using those p-adic actions would have to be discontinuous in the strong sense that arbitrarily deep compact-open intersections have hyperbolic image. Neither a quotient of the actual finite graph (it is a single edge) nor any construction making sufficiently deep local stabilizers bounded in its target free-splitting tree can give such a detector.

The result does not exclude discontinuous maps, does not force the general finitely generated stages to be residually free-products, does not construct unipotents, and does not close Kourovka 19.79.
