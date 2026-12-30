# Deformation obstruction through bounded-index subgroups; tangent rigidity fails
30 Dec 2026. Partial results concerning the final rigidity gap, not a proof of 19.79.

## 1. Relative rigidity excludes uniformly bounded-index virtual free detection

Let H be the rational image in the quotient reduction, with the all-dimensional uniqueness hypothesis inherited by pullback. The finite relative character forcing proposition in springer-1979-finite-character-forcing.md says that for any finitely generated K≤H and any degree d, one can choose finitely generated L_d≥K such that every complex d-dimensional representation of L_d has one of finitely many trace families on K.

**Theorem.** Fix h∈H and integer N≥1. There is a finitely generated overgroup L≤H of h for which, for every subgroup J≤L of finite index r≤N and every homomorphism η:J→a free group, η(h^{N!})=1.

**Proof.** Enlarge K=⟨h⟩ to one finitely generated L containing L_d for every 1≤d≤2N. For each such d, traces on K of all representations L→GL_d(C) still form a finite set. Fix J,η as above and put m=N!. The action of L on its r cosets of J shows h^m belongs to the core of J in L. In particular every conjugate of h^m lies in J.

Suppose η(h^m) is nonidentity. Since J is finitely generated, its free-group image F is finitely generated. Choose a faithful representation of F into SL₂(R) for which every nonidentity image is hyperbolic: for rank one take a diagonal hyperbolic cyclic group, and for higher finite rank use the classical Schottky ping-pong construction. The free basis images can be varied continuously to identity in the connected group SL₂(R); freeness gives a continuous path of representations τ_s of F from the trivial representation to the Schottky representation. Induce the representations τ_s∘η of J to L. These have degree 2r≤2N and vary continuously, after choosing fixed coset representatives.

The trace on h^{2m} of an induced representation is the sum of the traces on its r conjugates by coset representatives in J, because this element lies in the core. At the trivial endpoint every summand is 2. At the Schottky endpoint, each summand is the trace of a square of a matrix that is hyperbolic or identity, hence ≥2, and at least one is >2 since η(h^m) is nonidentity (choose identity coset representative). Therefore this trace function varies continuously between distinct values. But all degree-2r representations of L give only finitely many possible traces on h^{2m}, contradiction.

In particular every homomorphism J→Z kills h^m. By finite generation of J this also holds for arbitrary torsion-free abelian target: the image would be a finitely generated free abelian group and a nonzero image could be detected by a homomorphism to Z. Thus h^m lies in the torsion preimage under abelianization of every J of index≤N.

**Consequence.** If h is infinite order, L cannot have a subgroup of index≤N that is residually free (and contains a nontrivial h^m), even though L is itself residually finite. This rules out a uniform bounded-index virtual residual-freeness principle for the finitely generated approximants of H. It also rules out every finite-stage model in which h remains detectably nontrivial in the torsion-free abelianization of a bounded-index subgroup. The proof does not handle an index bound depending on L; choosing N first is essential because the forcing extension depends on the representation dimension.

## 2. Uniqueness of irreps does not imply cohomological rigidity of the original group

Let S=SL₂(Q) and V=sl₂(Q), regarded additively with S acting by adjoint conjugation. Form G=V⋊S. Every irreducible finite-dimensional complex representation of G factors through S, so G has exactly one irreducible representation in every positive dimension, by the Borel–Tits fact in the problem.

To see the factorization, restrict an irreducible representation to the normal abelian subgroup V. A commuting family of finite-dimensional complex matrices is simultaneously triangularizable; the finite set of joint generalized weights is permuted by S. The group S has no nontrivial finite quotient, so each weight is S-invariant. Since [S,V]=V, every invariant multiplicative weight of V is trivial. Here [S,V]=V follows from irreducibility of the adjoint rational module: the Q-linear span of all (Ad(s)−I)V is a nonzero invariant subspace, and it is a Q-vector subspace because V is rational additive. This subspace is V. The resulting restriction acts unipotently, and simultaneous triangularization gives a nonzero common fixed space. Normality of V makes this space G-invariant, so irreducibility makes it the entire representation.

Let ρ:G→SL₂(Q)⊂SL₂(C) be the projection. Its adjoint module M=sl₂(C) has nonzero H¹(G,M): define c(v,s)=v. The semidirect multiplication gives c(gg')=c(g)+Adρ(g)c(g'). On V this cocycle is nonzero, whereas every coboundary is zero there (ρ(V)=I). Equivalently
ρ_ε(v,s)=(I+ε v)s
is a genuine nontrivial first-order deformation over C[ε]/(ε²), with determinant one because tr(v)=0.

Thus all-dimensional uniqueness can coexist with obstructed nontrivial tangent directions; it does not imply H¹(G,Adρ)=0. This example DOES have the desired quotient, so is not a counterexample to 19.79. Nor does it refute a possible cohomological rigidity statement for the *faithful rational image* H, since its image here is S itself. It warns against using point-set uniqueness to deduce vanishing tangent spaces without a reducedness or integrability argument.

## Remaining bridge

The finite-stage obstruction of §1 would close the problem if one could bound the indices necessary to detect a designated infinite-order h in a free quotient of every finitely generated unipotent-free rational overgroup. No such theorem has been established. Finitely generated subgroups of SL₂(Z[1/S]) can act on Bruhat–Tits trees with nonabelian edge stabilizers, and standard bending along abelian edge groups does not apply uniformly. The broader Greenberg–Shalom/coherence gap remains. Neither statement above constructs a nonidentity unipotent in H.
