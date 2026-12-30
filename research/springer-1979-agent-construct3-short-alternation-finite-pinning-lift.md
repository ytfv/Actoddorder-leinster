# Finite pinning and short-alternation lifts

This note concerns the selected target liminf ℓ_F(n)/log n=0 for one fixed finitely generated real-dense F≤H. It uses the height criterion and the word-length dichotomy in springer-1979-short-alternation.md. It proves an obstruction to a natural finite-stage pinning strategy, not the selected target.

## 1. Even expressing a fixed missing element requires logarithmic F syllables

Assume H is NIU. Work projectively to suppress the possible scalar −I. Fix a finite symmetric generating set S of F≤H and a fixed k∈H whose projective image is not in the projective image of F. Put K₀=max_{s∈S} M(s) and A=2K₀. Suppose k is expressed projectively by a reduced word

  f₀ u_n^{e₁} f₁ ··· u_n^{e_r} f_r,

with u_n=V(n)U(1)V(−n), r≥1, nonzero e_i, and inner F syllables noncentral. End factors may be identity. Let L=max_i |f_i|_S.

Append k⁻¹ and cyclically rotate, combining the end factors into the single H syllable f_r k⁻¹ f₀. This syllable is noncentral, since otherwise k would be projectively in F. The resulting mixed alternating word evaluates to ±I; square it if necessary. All intervening H matrices have heights ≤A^L except the combined end matrix, whose height is at most 4 M(k) A^{2L} by the elementary product height bound. Consequently the short-alternation criterion implies

  4 M(k) A^{2L} > n−2

for all sufficiently large positive n. Hence every such expression has

  L > [log(n−2)−log(4 M(k))]/[2 log A].

In particular even a fixed missing element of H, not only a relation kernel word, cannot be expressed with o(log n) intervening F word lengths. This is relevant when the enlarged subgroup <F,u_n> is an entire S-arithmetic group containing k. Generation supplies expressions, but the expressions necessarily violate the proposed short-syllable threshold under NIU.

## 2. Finite pinning gives a precise rewritten-relator criterion

Suppose F has an SL₂(C) representation whose trace at a fixed element b differs from the traces permitted by the full Springer hypothesis. Full character uniqueness and finite algebraic compactness yield a finite set of multiplication/relator equations in a finitely generated extension K≤H that already forbids this trace on b. Equivalently choose a finite relative presentation P₀ over F, mapping to K, with no SL₂(C) representation extending the indicated representation of F. This finite presentation may impose only finitely many of the actual extra relations of K; no finite presentability of K is needed.

For a slope n such that K≤<F,u_n> projectively, express each extra generator of the finite presentation by a word w_x in F and an abstract generator t, mapping t to u_n. Substituting the w_x in the finitely many relators gives words in the free product P=projective F * <t>. Each such substituted relator evaluates to identity in the rational projective group.

If every substituted relator were trivial already in P, the substitution would give a homomorphism from the finite relative presentation to P restricting to the identity on the projective F. Projection t↦1 gives a retraction onto projective F, and every projective representation of F would extend across this finite system. For the version with SL₂ representations one may instead work in the free product amalgamated over the scalar center, choosing t to commute with the center and tracking the central signs; the same retraction argument works. To avoid central lifting issues, one may state the criterion directly for a projective finite pinning system forbidding a prescribed projective representation of F.

Thus at least one substituted relator must be a nontrivial free-product kernel word. Cyclically reduce it, then square to remove any central sign in the SL₂ lift. If the largest intervening F word length in all such reduced relators is o(log n) for infinitely many n, the selected short-alternation target follows and contradicts NIU.

This identifies a precise sufficient quantitative input: finite pinning plus a sublogarithmic **rewritten-relator** bound, potentially much weaker than short individual lifts. But §1 shows why simply choosing short lifts of the finite set of generators of K cannot establish the bound when K has a new element outside F. Actual cancellation in the substituted relators would have to be controlled in a new way.

No such control follows merely from <F,u_n> being a fixed finitely presented arithmetic group: the relative presentations obtained by changing t's marking can have relators with increasing F syllable lengths. Nor is there a proof that the pinning extension K must lie in the fixed denominator support of F. Both issues remain unresolved.

## Status

The logarithmic lower bound is compatible with finite-stage pinning. The proposed liminf=0 is still open. No height estimate alone, or mere arithmetic generation of the enlarged group, supplies a positive resolution.
