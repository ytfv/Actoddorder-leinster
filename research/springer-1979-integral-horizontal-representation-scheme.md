# Integral horizontal representation scheme in degree two

This is a structural strengthening of quotient notes 68353b59/80b03d57, not a proof of nonidentity unipotent existence.

Let H be the rational faithful Springer image, with Zariski dense natural embedding, perfectness and no finite quotient. Let B be the universal **integral** coordinate ring of the degree-two determinant-one representation functor, defined by formal matrix coordinates X_h, determinant-one equations, X_1=I and X_{gh}=X_g X_h. As H is countable, B is countably generated over Z. Write J for the inverse image in B of the nilradical of B⊗Q. Equivalently J consists exactly of b such that n b^m=0 for some nonzero integer n and positive integer m.

**Theorem.** B/J is canonically isomorphic to Z × Q[PGL₂], where PGL₂ has its conjugation action on the natural rational embedding. In particular B/J is the largest reduced Z-torsion-free quotient of B.

Proof. Define the Z-algebra map F:B→Z × Q[PGL₂] by evaluating universal matrices at the trivial representation and the universal conjugated natural representation. After tensoring with Q, its kernel is the nilradical: under the hypotheses every complex degree-two determinant-one representation is trivial or conjugate to the natural inclusion (reducible implies a solvable image, trivial by perfection). Conversely any element of B⊗Q that vanishes on all complex points is nilpotent, by localizing at a hypothetical nonnilpotent element, choosing a maximal ideal and embedding its countable characteristic-zero residue field in C. Thus ker F=J; the target is reduced and Z-torsion-free.

For integral surjectivity use the established augmentation-span theorem (translation c01fbec4, springer-1979-integral-group-algebra-saturation.md):
 
    span_Z {h−I : h∈H} = M₂(Q).

For each q∈Q, choose an integer linear combination of h−I equal to qI. Under F the same linear combination of X_h−I has trivial coordinate zero and natural coordinate qI, since scalar matrices are fixed by conjugation. Its diagonal entry is precisely (0,q). In particular (0,1) and hence (1,0) lie in the image. Every rational scalar on the natural component is now in the image. Applying augmentation-span also to each rational matrix unit E_ij, the identical argument produces (0, entry of P E_ij P⁻¹). These generate Q[PGL₂] by the closed embedding as the algebra automorphism group of M₂, acting in determinant one on the matrix algebra. Therefore F is onto. Any homomorphism B→A with A reduced Z-torsion-free kills J: from n b^m=0 infer b^m=0 in A and then b=0. This proves the maximality assertion. QED.

**Corollary.** For a connected, nonzero, reduced Z-torsion-free commutative ring A, every representation H→SL₂(A) is either literally trivial, or A is a Q-algebra and the representation is obtained by the PGL₂(A)-point action on the rational inclusion. There need not be a lift of the PGL₂ point to GL₂(A).

Indeed the map from Z × Q[PGL₂] splits via the idempotent (0,1), so on a connected ring it factors through exactly one of the two components. The second requires every nonzero integer to be a unit.

More generally a reduced torsion-free ring decomposes uniquely into the trivial and natural branch by this idempotent, and the natural summand is a Q-algebra. This includes arbitrary non-Noetherian bases. It does not assert the idempotent lifts from B/J to B, nor exclude vertical components of B at positive characteristics. In mixed characteristic a local ring can have integer torsion, so the torsion-free assumption is essential for the stated exact conclusion.

This determines the entire reduced horizontal integral functor, not merely its rational character points. It does not imply existential closure of H in SL₂(Q) or the presence of any particular rational matrix: the bounded-degree local-ring countermodels show why universal representation data alone do not amount to actual membership. The all-degree problem remains open.
