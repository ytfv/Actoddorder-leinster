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


## 3. Removing the denominator-support issue while preserving free flexibility

Under the full Springer reduction H is real-dense and dense in every SL₂(Q_p). One can arrange the hypothesis K≤<F,u_n> for **all** integer slopes for a single fixed real-dense free F≤H which still admits the forbidden trace variation on b. This does not supply the rewritten-relator bound.

First, construct a real-dense rank-two free subgroup F₀ that is Schottky at a reserved prime p. Take e∈H with rational trace in (0,1). It is a real elliptic element of infinite order, and p-hyperbolic for some prime p dividing its trace denominator. Choose a real-hyperbolic element a of H. If a is p-hyperbolic, there is nothing to adjust. Otherwise a has compact cyclic closure at p. The powers of e have compact closure at the real place. Choose simultaneously a large m such that e^m is close to identity over R and a large l with a^l close to identity over Q_p. Then e^m a^l is hyperbolic at both places. In the p-eigenbasis of e, the trace is dominated by its expanding eigenvalue to the mth power times a diagonal entry of a^l close to 1. In the real eigenbasis of a, cyclic invariance of trace gives the analogous dominance by its lth power times a diagonal entry of e^m close to 1. Infinite-order compact cyclic closures admit arbitrarily large positive powers near identity, so both requirements can be met independently.

Using density of H in SL₂(Q_p), conjugate this simultaneously hyperbolic element to put its two p-eigenlines in small disjoint open balls away from the eigenlines of e. This is possible because SL₂(Q_p) is transitive on ordered pairs of distinct projective points. Choose four pairwise disjoint compact open attracting/repelling balls leaving a nonempty open complement. Taking sufficiently high powers yields a p-adic Schottky pair. They freely generate F₀. Its real closure contains a compact circle from the infinite-order elliptic generator and its conjugate by a real hyperbolic generator, so F₀ is real-dense as in the main note.

Choose b to be a nontrivial free basis element of F₀, and choose an SL₂(C) representation of F₀ with transcendental trace on b. The full Springer hypothesis forbids extending this trace to all H, so a finite set of equations in a finitely generated K≥F₀ pins it, by compactness. Let T₀ contain the denominator support of F₀ and the finitely many exceptional primes of strong approximation for F₀. Let Q be the union of T₀ and the prime denominator support of K.

For each q∈Q, adjoin a new generator that is hyperbolic both at p and q, preserving the p-adic Schottky ping-pong. To construct one without assuming simultaneous two-place density, start with a p-hyperbolic and a q-hyperbolic element of H. If either is already hyperbolic at both places, use it. Otherwise their respective other-place cyclic closures are compact, and the same independent large-power near-identity argument just given makes their product hyperbolic at both places. Conjugate by H to put the p-eigenlines in fresh disjoint compact open balls in the unused region, and take sufficiently high powers. Since there are only finitely many additions, one can choose all these balls leaving a nonempty complement. The resulting F is free on the enlarged basis, F₀ is a free factor, and the prescribed representation of F₀ extends arbitrarily to F. In particular b still has its forbidden trace variation on F.

Let T be the union of denominator primes of the enlarged F together with T₀ and the denominator primes of K. By construction F is unbounded at every prime of T₀ and every denominator prime of K. At each new denominator prime r outside T₀ the closure of F₀ already contains SL₂(Z_r), and the new generator outside that compact subgroup forces unboundedness (Cartan decomposition). Thus F is unbounded at precisely T; an unbounded prime must occur in the denominator support, so including T₀ and the K denominators introduces no extraneous primes.

The strong-approximation and Wang argument of §2 in the main short-alternation note now gives

  <F,u_n> = SL₂(Z[1/T])

for every integer n: Wang yields a congruence subgroup up to rational conjugation and clearing denominators, and F₀ surjects onto all needed congruence quotients outside T because T contains T₀. In particular K≤<F,u_n> for *every* n.

Hence the finite pinning equations can be rewritten as alternating kernel relations over this one fixed free F at all slopes, with the free representation variation on b still available. The remaining gap is precisely the quantitative one from §2: there is no established o(log n) bound on the maximum reduced F syllable lengths among these finitely many rewritten relators. The construction removes a denominator-support obstacle but does not overcome the logarithmic obstruction of §1.
