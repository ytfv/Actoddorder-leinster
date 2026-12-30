# Local amalgam reductions for Springer's 19.79
30 December 2026. Partial unconditional structural consequences of the rational-image and local-density reductions in springer-1979-quotient.md. No unipotent existence claim.

Let H be the hypothetical rational image, Zariski dense in SL2(Q), dense in SL2(Q_p) for all primes p, and with no nontrivial finite quotient.

## 1. Exact amalgam at each prime

The action of SL2(Q_p) on its Bruhat–Tits tree is without inversions, preserves the two vertex types, and is transitive on edges. Vertex and edge stabilizers are open; local density implies H has exactly the same orbits, by meeting the open coset sending an edge/vertex to a specified edge/vertex. Let A=H∩SL2(Z_p), B=H∩D SL2(Z_p)D^{-1} for D=diag(p,1), and C=A∩B. The quotient graph is a single edge with endpoints of the two types. The Bass–Serre theorem yields

    H = A *_C B,       [A:C]=[B:C]=p+1.

The index follows because the p-adic compact group acts transitively on the p+1 neighbors of its fixed vertex; its H-intersection acts transitively as well by density. Both vertex groups and the edge group are dense in the corresponding compact open subgroups (including Iwahori). All three are infinitely generated: if one were finitely generated, finite-index commensurability and Schreier's lemma force both vertex groups finitely generated, hence their amalgam H finitely generated. But a finitely generated rational matrix group is residually finite, by clearing generator denominators and reducing modulo good primes. This contradicts nontrivial H with no finite quotients.

## 2. Finite-dimensional local obstruction

Any homomorphism H→GL_n(C) is equivalent to a pair of abstract homomorphisms A,B→GL_n(C) agreeing on C, by the amalgam universal property. For a nontrivial such homomorphism neither restriction can be continuous in its respective p-adic subspace topology.

Indeed continuity on A implies continuity on C. Since C is open in B and restriction to C is continuous, the homomorphism on B is continuous too. A continuous group homomorphism from a dense subgroup of a compact group into GL_n(C) extends uniquely to the compact closure: a continuous homomorphism is uniformly continuous in the group uniformity, and GL_n(C) is complete in its two-sided group uniformity (if both matrix and inverse sequences are Cauchy, their limits are inverse); compact-domain extension is also seen using finitely many translates of a neighborhood. The two extensions agree on the dense subgroup C of the full Iwahori. The same Bass–Serre decomposition for SL2(Q_p) therefore extends them to a continuous homomorphism SL2(Q_p)→GL_n(C), continuous since each vertex subgroup is open. By no small subgroups in complex Lie groups, its kernel is open. Any open normal subgroup of SL2(Q_p) contains a nonidentity elementary shear U(x) with x≠0, and diagonal conjugates plus addition give all upper shears; conjugation by the Weyl matrix gives lower shears; these generate. Hence the homomorphism is trivial.

In particular bounded-image restrictions do not alone suffice: abstract homomorphisms of dense subgroups of compact groups need not be continuous. A search for additional complex irreducible representations of H should target *discontinuous* compatible pairs on A and B.

## 3. Why congruence reduction at p cannot directly give a nontrivial compatible pair

Take the two residue maps A→SL2(F_p), B→SL2(F_p) (for B conjugate by D^{-1}). Both surjective by density. Their restriction to C has joint image

    ((a,0;c,a^{-1}), (a,b;0,a^{-1})),     a≠0,

in the indicated coordinate convention. Indeed for C matrices, the top right entry is divisible by p, and D^{-1} conjugation divides it by p and multiplies the lower left by p. The two off-diagonal residues may be prescribed independently by choosing a p-adic unit top-left and the two off-diagonal lifts and solving determinant one for the bottom-right entry; density of C gives the joint image. A compatible pair factoring through these residue maps must kill both elementary root subgroups in their corresponding vertex group targets, because each unipotent off-diagonal can vary independently while the other factor is identity. Normality of the kernel and Weyl conjugation then kill both roots, which generate SL2(F_p), even for p=2,3. So the pair is trivial. Section 2 generalizes this to all continuous local finite quotients.

## Scope
No closing result on the global unipotent gap. In particular a naive argument from strong approximation to unconditional finite-adelic density is invalid when H∩SL2(Z) is finite: the projection of a closed graph into a compact congruence product can have only dense, not surjective, image. The compact-quotient open mapping argument then fails. Section 1 nevertheless gives a concrete family of exact amalgam decompositions at every prime, and Section 2 isolates the continuity obstruction for representation-theoretic attacks.

## 4. Exact compatible finite-index kernel obstruction

If N_A ◁ A and N_B ◁ B are finite-index normal subgroups with

    N_A ∩ C = N_B ∩ C = N_C,

then N_A=A and N_B=B. Indeed H surjects onto the amalgam of finite groups

    (A/N_A) *_{C/N_C} (B/N_B),

since the two edge homomorphisms are injective by the intersection condition. An amalgam of finite groups is virtually free and residually finite (Bass–Serre theory; one may realize both finite vertex groups as permutations of a common finite set, freely, and conjugate their restrictions to the common finite subgroup to agree). If either quotient were nontrivial, residual finiteness produces a nontrivial finite quotient of H. Thus even wildly discontinuous compatible finite-image vertex representations are ruled out. The obstruction can be reformulated as: there is no nontrivial pair of finite quotients with exactly the same induced kernel on C; finding such a pair would contradict the counterexample hypotheses. No such pair exists for the full solution SL2(Q), so this is not by itself an exclusion of a proper H.
