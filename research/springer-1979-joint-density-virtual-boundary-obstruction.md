# Joint-density obstruction to measurable virtual boundary maps

This is a new necessary restriction on the full-H commensurated single-place slice route. It does NOT force a cusp or solve the unipotent gap.

Let H<=SL2(Q) satisfy all-place density and, where specified, Springer unique irreducible representations with the known Sym-power realization. Let L<=H be any H-commensurated subgroup discrete in a local place v (e.g. the actual eligible full-H slice). Projectivize for the boundary actions.

## 1. Joint density at a fixed place with almost every other finite place

There is an infinite-order a in H whose powers are precompact at v: if v is real, choose an infinite-order elliptic there by density; if v finite, choose a rational matrix in H cap SL2(Z_v) whose trace is outside the finite rational torsion trace set {-2,-1,0,1,2}. At every finite q outside the finitely many denominator primes of a, its powers are also precompact.

Thus for all such q distinct from v, the projective diagonal H-image in G_v×G_q, G_s=PSL2(Q_s), is nondiscrete (infinitely many distinct a powers in a compact). Individual projections are dense by hypothesis. This implies joint density: the mixed-place closure argument of BFMvL Proposition 3.4 (arXiv:2308.07785 preprint numbering) applies, or directly in this two-factor case use a compact open of the totally disconnected quotient after removing the connected real factor if present, separate its pro-p factors, and use the nonzero local Lie ideal plus unboundedness to recover each simple factor. In G_v×G_q a nondiscrete closed subdirect with distinct local analytic fields has full closure. The density conclusion is exact, not an independence assumption from strong approximation alone.

Fix one such q. We only need one. If L is a compact-complement slice from H cap SL2(Z[1/S]), choose q also outside finite S if desired, so L's natural q-projection is bounded.

## 2. No measurable H-boundary map between these two places

Write B=P1(Q_v) with its standard smooth invariant-under-maximal-compact probability measure class (real circle Lebesgue class or compact p-adic projective Haar class). Y=P1(Q_q) is compact metrizable. There is NO measurable H-equivariant map

    phi: B -> Prob(Y),

for the natural action at v on the source, the natural action at q on the target, and pushforward on the weak topology of probabilities. More generally the same argument applies to a compact metrizable target on which G_q acts continuously without an invariant probability.

Proof: fix arbitrary k in G_q. Joint density supplies h_n in H with h_n at v -> identity and h_n at q -> k. For arbitrary measurable phi, phi(h_n x) -> phi(x) in measure on B. In the p-adic source, h_n eventually belongs to the standard maximal compact, where it preserves the measure; in the real source, transformations near identity have uniformly bounded Radon–Nikodym derivatives and converge uniformly on the compact circle. In both cases Lusin approximation by continuous maps, or approximation of test functions in L1, gives the assertion.

On the other hand equivariance and target continuity imply phi(h_n x)=(h_n)_*phi(x) -> k_*phi(x) in measure (indeed target action on the compact probability space converges uniformly for a convergent sequence of group elements). Hence phi(x)=k_*phi(x) almost everywhere. Apply this to a countable dense set of k, then use weak continuity to conclude that almost every value is a G_q-invariant probability. There is none: invariance under the diagonal hyperbolic matrix forces support on its two fixed projective points (Poincare recurrence, or direct north-south dynamics), and invariance under upper and lower unipotents makes this impossible.

Exactly the same argument works on finite products B^m of the SAME local source and for finite signed measures on Y with uniformly bounded total variation, in their weak topology. This target is compact metrizable on a bounded ball; any nonzero G_q-invariant signed measure would have G_q-invariant nonzero total variation and hence an invariant probability, impossible.

In particular the H-action on B as an abstract discrete/countable group is not measurably amenable (amenability would supply an equivariant probability-valued map for every continuous action on a compact target). One cannot invoke boundary amenability of the discrete local slice to justify a map on the whole locally dense H. Joint density is precisely the obstruction. Contrast the recent Dey–Hurtado, *Irreducible groups and ergodicity in the boundary*, arXiv:2512.12141, Lemma 2.3 and Theorem 3.1, where discreteness in the relevant real ambient is an actual hypothesis. Those theorems do not directly apply to dense H.

## 3. Virtual maps: no finite-dimensional H ambiguity

Call a virtual map any measurable phi:B->Prob(Y) equivariant for SOME finite-index subgroup of L. H acts on virtual maps by

    (h·phi)(x) = (h at q)_* phi((h at v)^(-1) x).

Indeed if phi is equivariant for L' finite index in L, then h·phi is equivariant for hL'h^(-1), and intersecting with L gives a finite-index subgroup because L is commensurated by H. The set of virtual maps is therefore H-invariant. If L is bounded at q (as for q outside the slice's denominator support), virtual maps exist at least as constant maps given by averaging over the compact q-closure of L. No assertion that these constant examples are nonconstant.

If H has no finite quotients, EVERY virtual map has infinite H orbit: a finite orbit would give a finite permutation homomorphism, hence a fixed map, contradicting section 2.

There is a stronger consequence of Springer representation rigidity. Regard maps as elements of the real normed vector space of essentially bounded weakly measurable signed-measure-valued functions on B, with norm the essential supremum of total variation. This norm is measurable as a supremum over a countable dense family of continuous test functions on compact metrizable Y. Equality is modulo a.e. equality. The same H action is isometric: pushforward preserves total variation, and source transformations preserve null sets. (No separability or completeness assertion in total variation topology is needed.)

If the real linear span of the H-orbit of phi were finite-dimensional, H would act through its linear isometries, a compact group in finite dimension. Complexify and average a Hermitian form over the compact closure: the complex representation is completely reducible and unitary. By Springer, every irreducible is a Sym^n of the natural rational representation. All with n>0 are unbounded on powers of a fixed real hyperbolic element of H, contrary to unitarity. Hence that finite-dimensional representation is trivial. The map phi would be H-equivariant, impossible by section 2.

Thus for every N a virtual map has N real-linearly independent H translates. Intersect their N finite-index domains inside L; the intersection still has finite index in L, and the N maps are all equivariant there. The multiplicity of equivariant signed-measure-valued maps on the finite-index intersections is necessarily unbounded. Even the weaker finite-orbit conclusion excludes a nonempty finite set of virtual probability maps.

## 4. Nonconstant maps: unbounded ambiguity even modulo constants

Constant maps make section 3 insufficient to measure genuine boundary dependence. Quotient the same normed vector space by its closed H-invariant subspace of essentially constant functions, with quotient norm. The induced action remains isometric.

If phi is NONCONSTANT and the span of its H orbit modulo constants were finite-dimensional, the same compact representation argument makes the quotient span trivial. Thus for every h in H,

    h·phi - phi = c_h

as functions, where c_h is a constant signed measure depending on h. Take the difference field

    psi(x,y) = phi(x) - phi(y)

on B×B. All c_h cancel, giving an actual H-equivariant measurable signed-measure field of total variation bounded by 2. The signed-measure and product version of section 2 implies psi=0 almost everywhere. Fubini and separation by countably many continuous tests then make phi essentially constant, contradiction.

Consequently any nonconstant virtual map has arbitrarily many H translates linearly independent MODULO constants on a common finite-index overlap. If a geometric boundary theorem supplied a virtual map together with finite-dimensional ambiguity modulo constant shifts (uniform over all finite-index overlaps), this would contradict the actual Springer hypotheses. There is currently no such finite-dimensional ambiguity theorem for the infinite-rank infinite-covolume slices, nor a proof that a nonconstant virtual map exists in the useful target place.

These conclusions identify a precise obstruction to attempts to extend slice boundary maps using uniqueness or finite multiplicity. They do not prove discreteness, finite covolume, or a cusp for L. In particular neither full limit set nor all-place density alone supplies the missing uniqueness/isometric-ergodicity properties.
