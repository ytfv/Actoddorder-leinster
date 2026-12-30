# Finite-stage spectral escape for all bounded-degree characteristic-zero representations
30 December 2026. A further unconditional obstruction from all-dimensional relative trace forcing. This is not a solution of 19.79.

Let H≤SL₂(Q) be the faithful rational image, with all-dimensional irreducible uniqueness, no finite quotients and dense local projections as in springer-1979-quotient.md. Fix a finite set E⊂H, a positive degree bound N, and a finite set S of places of Q. For each v∈S choose h_v∈H with |tr(h_v)|_v>1 at a finite place, or |tr(h_v)|>2 at the real place, using the local density.

**Theorem.** There exists a finitely generated L≤H containing E and all h_v such that the following holds. For every d≤N, every homomorphism σ:L→GL_d(k) over an algebraically closed characteristic-zero field k equipped with an absolute value extending the chosen absolute value at v∈S, if every eigenvalue of σ(h_v) has absolute value one, then σ(e)=1 for all e∈E.

In particular all bounded-image representations of these degrees in any listed local completion, after extending scalars to algebraic closure, kill E. The hypothesis on a single chosen element is stronger than assuming boundedness of the entire representation.

## Proof

The group H is perfect (it is a quotient of the perfect group G). For every e∈E and integer N, it belongs to the Nth term of the derived series of H, which is H itself. Unfold a finite expression for e as a product of commutators in the preceding derived subgroup, recursively expanding every factor down to elements of H. Taking the union of these finite expressions and the h_v's gives a finitely generated K'≤H such that E⊂(K')^{(N)}, the Nth derived subgroup of K'.

Apply the finite character forcing theorem of springer-1979-finite-character-forcing.md to K' for each d≤N and take L containing all the resulting finite overgroups. The restriction of any σ as above to K' has semisimplification isomorphic over k to a direct sum of the rational symmetric powers of the natural 2-dimensional representation. This assertion holds over characteristic-zero fields by the finite trace certificates and Brauer-Nesbitt argument in that note; it is not necessary to choose an embedding of the full valued field into C.

For a listed v, the rational matrix h_v has two inverse eigenvalues λ,λ^{-1} in k, one of absolute value >1. At a finite place this follows by the ultrametric inequality from |λ+λ^{-1}|_v>1; at the real place the actual roots are real and |tr|>2. Any positive symmetric power contains an eigenvalue of absolute value >1. Since characteristic polynomials agree under semisimplification, the assumption on σ(h_v) therefore excludes every positive symmetric power among the simple factors of σ|_{K'}. All simple factors are trivial.

Consequently σ(K') admits a full invariant filtration with trivial one-dimensional successive quotients and is conjugate into the upper unitriangular group UT_d(k). This is solvable, with Nth derived subgroup trivial for d≤N (for example its lower central series has length at most d−1, and derived series lies in it). Thus σ(E)=1 as E⊂(K')^{(N)}. QED.

If the absolute value is real/complex, a bounded-image representation is conjugate unitary by averaging over compact closure. Over p-adic fields a bounded group can contain nonidentity unipotents, so the derived-series enlargement in the proof is essential to the asserted *actual* triviality on E rather than only trivial semisimplification.

## Bounded-index extension

For any fixed bound B on subgroup index and bound D on representation degree, take N=BD and apply the theorem to E and the powers h_v^{B!} (these powers still satisfy the required spectral escape). More precisely include the original h_v and choose E to contain e^{B!} for the original finite e-list, or simply apply the theorem with that E. If J≤L has index r≤B and θ:J→GL_d(k) has bounded image with d≤D, the induced representation Ind_J^L θ has degree rd≤N and bounded image: in a fixed coset basis its matrices permute the r blocks and act in each block by a θ(J)-matrix. Thus it kills every element e in the chosen E. For every e, its B!-th power lies in the core of J by the coset action; the restriction of the induced action of that power to the block for the identity coset is θ(e^{B!}), hence this is identity. In fact taking E to be the original list suffices, because the induced image of e then is identity and so is its power; including powers only weakens the conclusion. This recovers a version of the finite-index obstruction for all uniformly bounded-dimensional compact representations, not just free targets.

## Remaining mathematical issue

If a fixed-dimensional bounded representation detecting a designated finite test element could always be produced for finitely generated unipotent-free overgroups of that element, or if a bounded-index version of that detection were known, this theorem would give a contradiction. Neither such result is currently supplied by the literature on rational thin groups. Every finitely generated rational subgroup has bounded representation in its natural inclusion at all but finitely many primes, but here the finite list S is fixed before enlarging to L. Such bounded primes outside S do not contradict the theorem. Likewise finite quotient representations need not have bounded degree. This dependence on order of quantifiers is why this is a new restriction and not the requested unipotent witness.
