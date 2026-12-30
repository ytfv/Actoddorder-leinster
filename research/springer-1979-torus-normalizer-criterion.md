# Finite-index rational tori in the commensurator suffice

This strengthens the finite-index arbitrary rational torus criterion (springer-1979-arbitrary-torus-overgroup.md), without assuming torus elements belong to H. It is still a conditional sufficient criterion, not an existence proof.

Let S=SL₂(Q), let H be the locally dense rational image with no finite quotients, and assume the already established noncyclic-root criterion: H containing a noncyclic rational root subgroup implies H=S. Suppose a finite-index subgroup W of T(Q), for some rational maximal torus T (split or nonsplit), is contained in Comm_S(H). Then H=S unconditionally.

Indeed, commensuration here equals normalization. If g∈Comm_S(H), the subgroup H∩gHg⁻¹ has finite index in both H and gHg⁻¹. A subgroup of finite index gives a permutation action on its finite coset set, and thus must be the entire group if there are no nontrivial finite quotients. Hence gHg⁻¹=H. Put N=N_S(H); H is normal in N and W≤N.

Choose A∈H such that T'=ATA⁻¹ has disjoint eigenline pairs over C. Put W'=AWA⁻¹. In N/H the images of W and W' are equal because A∈H, and that common image is abelian. 

Use the genus-one construction proved in the arbitrary-torus overgroup note, with invariant norm forms q,q' defining T,T'. It supplies infinitely many distinct rational lines y_j, with a_j∈W, a'_j∈W' taking a common rational base line y_0 to y_j, and b_j=a_j⁻¹ a'_j∈N fixing y_0. Their eigenvalues on y_0 satisfy

  λ_j² = (q'(y_0) q(y_j))/(q(y_0) q'(y_j)).

The forms are nonproportional, so λ_j²≠1 for all but at most two distinct y_j. Fix b=b_j having λ∈Q× not ±1. It has a distinct rational second eigenline Z. If all the b_j commute with b, then they all fix Z. Equality a_j(Z)=a'_j(Z) for infinitely many y_j forces a common eigenline for T,T' if Z is a torus eigenline; otherwise the two unique projective torus transformations sending y_0 to Z agree at infinitely many y_j, hence coincide. The tori have disjoint eigenline pairs, so this is impossible. (These are exactly the projective argument of the referenced arbitrary-torus note.)

Thus some d=b_k does not commute with b. Both fix y_0 and hence are upper triangular in a rational basis with first vector spanning y_0. Their commutator u=[b,d] is nonidentity upper unipotent, since upper triangular determinant-one matrices have abelian diagonal quotient. Crucially u∈H: all b_j have images in the same abelian subgroup of N/H. Write u=U(c) with c≠0 in the chosen rational basis. Since b normalizes H, bⁿ u b⁻ⁿ=U(λ^(2n)c) belongs to H for every n∈Z. For a rational prime p with v_p(λ)≠0, these rational parameters have unbounded negative p-adic valuation as n varies. They cannot be contained in a cyclic additive subgroup of Q. Hence H contains a noncyclic root subgroup, and the earlier arithmetic criterion concludes H=S.

No use of Wang's conditional classification occurs. The distinction is that finite-index containment of a rational torus in the normalizer/commensurator, rather than in H, already suffices. The proof does not derive such a commensurating torus from representation uniqueness or density; that remains missing.
