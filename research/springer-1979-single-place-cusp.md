# Single-place rational cusp-existence target (30 Dec 2026)

**Unproved proposed lemma.** Let v be any place of Q. Let Λ ≤ SL₂(Q) be Zariski-dense, discrete in SL₂(Q_v), and assume its rational commensurator C = Comm_{SL₂(Q)}(Λ) is dense in SL₂(Q_v). Prove there exists u∈Λ with u≠I and tr(u)=2. At finite v=p this means no such Λ exists: for a nonidentity unipotent u=I+N, N²=0, the distinct powers u^{p^k}=I+p^kN converge p-adically to I. At v=∞ only cusp existence is requested, rather than finite covolume or full arithmeticity.

One may further restrict to the actual case Λ⊂H∩SL₂(Z[1/S]), commensurated by H, with H the Zariski-dense rational image of the 2D Springer irrep, perfect, no nontrivial finite quotients, dense at every place, and unique irreducible Sym^n in dimension n+1. The proof may use all those additional assumptions. This is a proposed target, not a proved theorem.

## Why this target suffices

Let H satisfy the actual hypotheses. Choose finite S with Γ=H∩SL₂(Z[1/S]) Zariski dense (take denominators of a finite Zariski-dense generating subset). For rational g, the groups SL₂(Z[1/S]) and g SL₂(Z[1/S])g^{-1} are commensurable: clear the finitely many denominator primes outside S of conjugation via a principal congruence subgroup. Consequently H commensurates Γ.

The diagonal Γ embeds discretely in the real and all S-adic factors. In fact Z[1/S] is diagonally discrete there: a rational S-integer in all p-adic unit balls is an integer and small real absolute value then forces zero.

Choose a minimal nonempty subset J of {∞}∪S such that the diagonal projection of Γ to J is discrete. Take v=∞ if ∞∈J, otherwise any v∈J. All other places of J are finite. For each q∈J\{v}, choose a compact open subgroup K_q≤SL₂(Q_q), for example SL₂(Z_q), and set
Λ=Γ∩⋂_{q∈J\{v}} K_q
using the rational diagonal embeddings.

* If J is singleton, Λ=Γ is infinite. Otherwise the projection of Γ to J\{v} is nondiscrete by minimality, and the identity neighborhood ∏K_q contains infinitely many projected elements. The projection is injective on Γ, so Λ is infinite. No joint-density assumption is required.
* Λ is discrete at v: if infinitely many distinct elements approached I at v, compactness of the remaining factors would give a convergent subsequence in the full J-product; products of successive distinct elements would approach identity, violating discreteness. 
* H commensurates Λ. H commensurates Γ as above, and in each other place conjugates of compact opens are commensurable. Intersection of finitely many subgroups each commensurated by H is commensurated.
* Λ is Zariski dense: its Zariski closure has positive-dimensional identity component (Λ infinite). Commensurability preserves the connected Zariski closure. Hence this connected component is normalized by H and, since H is Zariski dense, by SL₂. Simplicity of SL₂ modulo center forces it to be full.
* H embeds densely into SL₂(Q_v) and lies in the rational commensurator of Λ.

The proposed lemma therefore forces a nonidentity unipotent in Λ⊂H. Our independently Lean-replayed Wang arithmeticity bridge, with H dense at all finite places, gives H=SL₂(Q); H is the image of the unique 2D representation and hence the desired quotient of G.

The lemma is a rational single-factor cusp-only specialization of the Greenberg–Shalom direction, rather than an appeal to the full unresolved hypothesis. The real case follows conditional on its arithmetic-lattice conclusion, since the invariant trace field and rational matrix algebra are Q and M₂(Q), respectively. In the finite case the corresponding arithmetic classification would prohibit a rational split lattice in the single finite factor alone. These conditional observations are not an unconditional proof. The actual extra Springer assumptions are available to weaken the target further. No claim solved.

Primary source: Brody–Fisher–Mj–Van Limbeek, Greenberg–Shalom’s Commensurator Hypothesis and Applications, arXiv:2308.07785v3, Hypothesis 1.1 and §2; the general conjecture remains explicitly open.
