# Exact support products and a shifted smooth-cohomology reduction

Status: rigorous structural/cohomological partial results for the finite-adelically discrete branch of Springer 19.79. No proof of unipotent existence.

Assume H≤SL₂(Q) satisfies the hypothetical NIU Springer hypotheses, Γ=H∩SL₂(Z) finite, and choose a minimal finite prime set S for which A=H_S:=H∩SL₂(Z[1/S]) is infinite. The previously proved complementary density theorem (research/springer-1979-agent-arithmetic2-complementary-depth.md) gives density of H in

    G^S = restricted product_{q∉S} SL₂(Q_q),

with respect to K_q=SL₂(Z_q), and A is exactly the preimage of K^S=∏_{q∉S}K_q. This does not assert any joint density involving primes in S. A is Zariski dense and commensurated by H, and is discrete in SL₂(Q_p) for each p∈S by minimality. In particular its action on a p-tree has finite stabilizers, giving complex cohomological dimension at most one. The same holds for groups commensurable with A.

## 1. Exact support product law

For finite T₁,T₂ containing S,

    H_{T₁∪T₂} = H_{T₁} H_{T₂} = H_{T₂} H_{T₁}.

Proof: for h supported in T₁∪T₂, choose x∈H whose complementary right coset coordinates match h on T₁\T₂, and are standard compact everywhere else outside S. Such a coset is open in G^S, hence met by H. Then x∈H_{T₁} (even H_{S∪(T₁\T₂)}), and x⁻¹h is integral outside T₂. The reverse order is analogous. ∎

Consequently for finite Q disjoint from S,

    H_{S∪Q} = ∏_{q∈Q} H_{S∪{q}}

as a set product in any order, one factor per prime; alternating words are not required. The closure of H_{S∪Q} in G^S is the open subgroup

    G_Q × K^{S∪Q},
    G_Q=∏_{q∈Q} SL₂(Q_q),   K^{S∪Q}=∏_{q∉S∪Q}K_q,

because H_{S∪Q} is exactly its preimage and H is dense.

In particular every added q has full local density already in H_{S∪{q}}. A possible lack of density at unbounded primes in a larger stage concerns original primes in S. The set product law alone does not make a product of p-discrete subgroups discrete: that would require an additional properness/closedness argument. Even when both factors are commensurated, no such theorem has been proved here.

## 2. Congruence-smooth virtual cohomology

Fix nontrivial irreducible algebraic coefficient V=Sym^n(C²), n≥1. Let

    W(V)=colim_{D ≤_fi A} H¹(D,V)

be the virtual cohomology module under commensuration, as in research/springer-1979-agent-rank-virtual-cohomology.md. For every subgroup C commensurable with A, W(V)^C≅H¹(C,V) by finite-index restriction/invariant descent in characteristic zero; the map is compatible with restrictions and conjugations.

Define W_c(V) as the union of fixed spaces W(V)^{H∩U}, where U ranges through compact opens of G^S (all preimages here under complementary projection). These preimages are commensurable with A. Equivalently use only U≤K^S: W_c is the direct limit of H¹ of the finite-index congruence-open subgroups of A. This is an H-submodule.

There is a unique smooth action of G^S extending the H-action on W_c. If v is fixed by H∩U and g∈G^S, choose h∈H∩gU by density and define gv=hv. Choices of h differ on the right by H∩U. Refinement to smaller compact opens proves independence of U and the group-action identity. Every vector is fixed by an open subgroup, i.e. the action is smooth with W_c discrete. This is NOT the assertion that all virtual cohomology W is congruence-smooth.

## 3. Shifted smooth cohomology theorem

**Theorem.** For every k≥1,

    H^k(H,V) ≅ H_sm^{k−1}(G^S,W_c(V)),

where H_sm denotes the derived invariants (Ext from the trivial module) in smooth complex representations of the totally disconnected group. For finite Q disjoint from S, similarly

    H^k(H_{S∪Q},V)
       ≅ H_sm^{k−1}(G_Q, W_c(V)^{K^{S∪Q}}).

Proof. Use the restricted product X of Bruhat–Tits trees T_q, q∉S, with base vertex in each. Its cells use only finitely many nonbase coordinates. It is contractible at the augmented cellular chain level: every finite-support cycle lies in a finite product of trees and bounds there. G^S acts on X, and H has the same cell orbits as G^S because the cell stabilizers are open and H is dense. There are no cell inversions (SL₂ preserves types, factors are labeled). Every H-cell stabilizer C is the preimage of a compact open, hence commensurable with A, Zariski dense, of complex cohomological dimension ≤1.

The equivariant cohomology spectral sequence of this cellular resolution has first page

    E₁^{r,s} = ∏_{σ/H, dim σ=r} H^s(H_σ,V),

with edge/face differentials given by restrictions and conjugations. Since V is nontrivial irreducible and stabilizers are Zariski dense, row s=0 vanishes. Rows s≥2 vanish by the tree dimension of A and finite-index inheritance. Thus only row s=1 remains, and the spectral sequence collapses to the cohomology of that row, shifted by one.

Via §2 the row is precisely the cellular cochain complex on X with coefficients in the smooth module W_c: the cell entries are W_c^{G_σ}=W(V)^{H_σ}. For G^S, the augmented cellular chain resolution consists of direct sums of compact inductions of the trivial module from compact open G_σ. Each such smooth module is projective, since Hom from it is compact-open invariants, exact by averaging (on a smooth vector each orbit under a compact group is finite). Hence the cochain complex computes smooth derived invariants, proving the first statement. Infinite dimensions/cell sets cause no convergence issue: the equivariant spectral sequence is first-quadrant, with finitely many bidegrees for each total degree, and uses products over cell orbits as indicated.

For H_{S∪Q} use the finite product X_Q=∏_{q∈Q}T_q; its cell stabilizers correspond to G_Q-cell compact opens times K^{S∪Q}. The same one-row argument gives the second statement. ∎

Thus the earlier H² obstruction to integrating a nonzero cocycle is now exactly a first smooth cohomology problem on the complementary restricted product:

    H¹(H,V)=W_c(V)^{G^S},
    H²(H,V)=H_sm¹(G^S,W_c(V)).

This is a structural reduction, not a vanishing theorem. The coefficient module can be infinite-dimensional and need not be admissible, since H¹(A,V) may be infinite-dimensional. Restricted tensor product decompositions or Künneth vanishing for irreducible admissible modules cannot be applied to it without proof.

## 4. Degree-one support dependency is only a one-prime condition

Using §1 and invariants,

    im[H¹(H,V)→H¹(A,V)]
      = ∩_{q∉S} im[H¹(H_{S∪{q}},V)→H¹(A,V)].

Restriction is injective: all classes are identified with fixed vectors in W_c, by §3 for H and the stages (or directly via virtual invariance). A vector fixed by every one-prime open group is fixed by their generated group, hence by G^S. The same formula holds with any finite set Q in place of all complementary primes.

Dualizing the exact intersection (ordinary cohomology is the full vector-space dual of homology with V* coefficients), one gets the precise sum-of-kernels description

    H₁(H,V*) ≅ H₁(A,V*) /
      Σ_{q∉S} ker[ H₁(A,V*) → H₁(H_{S∪{q}},V*) ].

Indeed injectivity of restriction cohomology is equivalent to surjectivity of the corresponding homology map; each restriction image is the annihilator of its homology kernel. The annihilator of a sum equals the intersection of annihilators, and linear dual detects nonzero quotients. Thus a one-prime calculation controls degree-one support compatibility completely, without further multi-prime conditions. Higher-degree obstruction classes can still require interacting factors. No proof is known here that the displayed sum is a proper subspace.

## 5. Removing one factor from the degree-two obstruction if its stage is locally virtually free

Suppose a complementary q has H_{S∪{q}} locally virtually free (e.g. discrete in any local tree). Then

    H_sm¹(SL₂(Q_q), W_c(V)) = 0.

To verify: for any compact open C in the product of the other complementary factors with C≤K^{S∪{q}}, the H-preimage of SL₂(Q_q)×C is a finite-index subgroup of H_{S∪{q}}. Locally virtually free groups have H²(-,V)=0 by filtered-union homology duality (each fg virtually free subgroup has complex cohomological dimension ≤1). Apply §3's one-tree argument to this preimage, replacing the other standard compacts by C; it gives

    H_sm¹(SL₂(Q_q), W_c(V)^C)=0.

As C shrinks, their invariant spaces exhaust W_c by smoothness. The SL₂(Q_q) tree has finitely many cell orbit types; its compact-induced resolution computes smooth cohomology by a finite-length complex of compact-open invariant spaces. These commute with this filtered union, so the same vanishing holds on W_c.

Write G^S=SL₂(Q_q)×G^{S∪{q}}. A smooth 1-cocycle on G^S can now be modified by a coboundary to vanish on the q-factor. Commutativity of the direct product forces its other values into W_c^{SL₂(Q_q)}. Conversely such a cocycle on the complementary factor extends by zero. Coboundaries preserving zero restriction are exactly those of q-fixed vectors. Hence

    H_sm¹(G^S,W_c) ≅ H_sm¹(G^{S∪{q}}, W_c^{SL₂(Q_q)}).

This removes one local factor from the H² problem whenever the actual one-prime stage is locally virtually free. It does not imply the right side vanishes: the invariant coefficient module can be nonzero, and removal of further factors requires cohomology vanishing for these new invariant modules, corresponding to larger support stages.

## Remaining gap

The product law isolates original minimal-support primes for possible density failures, and the shifted smooth-cohomology theorem reformulates all nontrivial symmetric-power cohomology in terms of complementary tree factors. Degree one depends only on one-prime stages; degree two can mix them. A proof of H¹≠0 together with H²=0 in the required Lie obstruction module, or a direct bounded-degree character-variation theorem for the actual stages, is still missing. In particular no unsupported joint density involving S, tensor product decomposition of W_c, or vanishing of arbitrary smooth first cohomology is used.
