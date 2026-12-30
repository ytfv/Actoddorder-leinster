# ERH, random character varieties, and a marked-trace version of the random theorem

Status: conditional on Dedekind-zeta ERH and the cited uniform mixing / effective algebraic estimates. No proof of Springer 19.79. The genuine positive statement here concerns **unconditioned random presentations**, not actual finite-stage relation sets of the hypothetical rational H.

Primary reference: E. Breuillard and I. Glazer, [Word maps and random words, arXiv:2502.00417](https://arxiv.org/pdf/2502.00417), especially §§5–7, which reports the Becker–Breuillard–Varjú random character-variety theorem (Theorem 6.5) and sketches its proof.

## 1. Exact random statement already available

Let G=SL₂, F_r the free group on r generators, and w₁,…,w_k independent uniformly chosen non-reduced words of length ℓ in the standard generating alphabet. Put δ=r−k and Γ_w=F_r/⟨⟨w₁,…,w_k⟩⟩. The principal part of the character variety consists of conjugacy classes of Zariski-dense representations Γ_w→G(C).

Theorem 6.5 gives, with exceptional probability exponentially small in ℓ (for fixed r,k,G), the following: this principal part is empty for δ≤0; for δ≥1 it has dimension 3(δ−1); for δ=1 it is finite and a single Galois orbit; for δ≥2 it is geometrically irreducible. Nonemptiness for δ≥1 is unconditional; the remaining assertions are conditional on ERH (Remark 6.6). In particular this is not a deterministic deficiency theorem for arbitrary relation sets.

The proof uses a uniform finite-field mixing theorem (6.16) outside a sparse exceptional set of primes, followed by effective reduction, Lang–Weil and Chebotarev estimates (§7). The only Riemann hypothesis needed there is for number-field Dedekind zeta functions, by the footnote to Theorem 7.7.

## 2. A marked-trace consequence of the same proof

**Conditional proposition.** Fix r,k with δ=r−k≥1, a nonidentity u∈F_r, and a finite set E⊂Q. There exists c>0 such that for independent uniformly sampled non-reduced w₁,…,w_k of length ℓ, with probability ≥1−exp(−cℓ) for sufficiently large ℓ, there is a Zariski-dense complex representation ρ:Γ_w→SL₂(C) with tr(ρ(u))∉E. In fact the dimension of the principal **representation** variety in each fixed trace slice tr(u)=t (t∈E) is strictly less than 3δ.

Here r,k,u,E are fixed while ℓ tends to infinity. This is a direct marked-slice adaptation of the proof of Theorem 6.5(iii), rather than an assertion that Theorem 6.5's dimension conclusion by itself forces a specified trace to vary.

### Proof

Let Z⊂G^r be the fixed Zariski-open set of generating tuples used in the survey (§5), and for t∈Q set W_t={x∈G^r:tr(u(x))=t}. The Borel word-map dominance theorem for nonidentity u implies the trace function is nonconstant, so W_t has dimension at most 3r−1. Its degree and coefficient heights are constants independent of ℓ. Consequently, for all sufficiently large primes p at which t is defined, the point count of W_t(F_p) is O(p^(3r−1)) by the usual finite-field degree bound.

For w=(w₁,…,w_k) write Y_w=Z∩W_t∩{w₁=…=w_k=1}. Its defining equations (with the fixed open conditions expressed by finite principal charts if necessary) have bounded ambient number of variables and complexity polynomial in ℓ; word degree and logarithmic coefficient height are O(ℓ), using adjugates for inverses in G. These are exactly the complexity estimates required in the surveyed effective reduction and point-count method (Lemmas 7.1–7.2, Corollary 7.9, the estimate following (7.3)). A finite number of fixed charts can be treated separately, since the dimensions and point counts of a finite union are controlled by the individual charts.

Choose ε<1/2 and a good-prime interval [T/2,T] with T=exp(aℓ), a>0 sufficiently small in terms of r,k and the mixing constant in Theorem 6.16. At a good prime p, every tuple x∈Z(F_p) generates G(F_p) for p large by Corollary 7.11, and (7.2) bounds the random-word return probability by O(|G(F_p)|^(−1)). Independence of the k words gives
```
E_w |Y_w(F_p)|
 = sum_{x∈Z(F_p)∩W_t(F_p)} Pr_w(w₁(x)=…=w_k(x)=1)
 ≪ p^(3r−1) |SL₂(F_p)|^(−k)
 ≪ p^(3δ−1).
```
All implied constants besides the fixed polynomial complexity bounds are independent of ℓ,p.

On the other hand, if d_w=dim_C Y_w≥3δ, there is at least one Galois orbit of top-dimensional geometric components. Under ERH, the effective Chebotarev estimate for the transitive action on each such orbit uses the field of definition of an individual component (survey Theorem 7.7), whose degree and logarithmic discriminant are polynomially bounded in ℓ by Lemma 7.1. This avoids needing an exponentially large prime window for the entire splitting field. The effective reduction lemma 7.2 allows an integer of bad reduction with logarithm polynomial in ℓ, hence at most polynomially many bad primes in our window. Effective Lang–Weil then gives the same uniform estimate as used in the survey's proof of 6.5(iii): averaging over the good primes in the window,
```
E_p [ |Y_w(F_p)| / p^(d_w) ] ≥ 1 − O(poly(ℓ)(log T)^2 / √T).
```
In this inequality one discards the w-dependent bad-reduction primes for the lower bound (all counts are nonnegative); their omission changes the normalized component-count average by an exponentially small amount, because the number of components and omitted primes are polynomial in ℓ whereas the window contains ≫T/log T primes. The sparse mixing-bad set likewise has negligible effect.

For all sufficiently large ℓ, since d_w≥3δ, it follows that
```
E_p [ p^(−3δ) |Y_w(F_p)| ] ≥ 1/2.
```
Average this inequality over those w with d_w≥3δ and use nonnegativity to drop their indicator on the upper side. Fubini and the preceding random finite-field bound imply
```
Pr_w(dim_C Y_w≥3δ) ≤ 2 E_p [p^(−3δ) E_w|Y_w(F_p)|]
                         ≪ T^(−1),
```
so this probability is exponentially small in ℓ.

The principal representation variety (before conjugacy quotient) has dimension 3δ with exponentially high probability by BBV 6.5(iii), because the stabilizer of a Zariski-dense tuple is the finite center and its orbit has dimension 3. A finite union of subsets of strictly smaller dimension cannot cover it. Apply the marked bound to all t∈E and choose a point in the complement. This proves the proposition.

### Consequence when δ=1

Every Zariski-dense representation of a fixed trace t gives a full 3-dimensional conjugacy orbit in Y_w. The strict inequality above therefore implies that **generically there is no principal representation with that prescribed trace at all** when δ=1. In particular a fixed rational Zariski-dense generating tuple x of a rational group for which the w_i are actual relators cannot occur in the generic δ=1 marked-trace event (take t=tr u(x)). This is consistent with BBV's generic single Galois orbit; it is not a contradiction.

## 3. Why the proposition does not prove a finite-stage H deformation

For an actual Zariski-dense rational generator tuple x of K_m, the relator words must lie in the kernel of evaluation at x. Under unconditioned independent random words this event is exponentially rare, already by the uniform nonamenability/return bound in survey Theorem 6.1. Conditioning on it can completely change an exponentially-small exceptional set. There is no relative probability estimate in the theorem controlling the principal character variety **conditional on the fixed actual kernel**.

Indeed for k≥r, every actual k-tuple of relators of x lies in BBV's exceptional set in the theorem above: the presented group surjects onto K_m with its natural Zariski-dense representation whereas the generic conclusion is emptiness. Padding with redundant relators or randomizing a presentation by Nielsen/Tietze moves does not give independent unconditioned random words.

For δ≥2 it is similarly unjustified to infer deformation from unconditioned genericity, and selecting random relations not in the kernel would change the group. Even if some random words are actual relations, solving them need not solve the remaining character-pinning relation equations.

What would be needed is a new H-specific distribution theorem for actual finite relation sets (or a relative finite presentation construction whose kernel-conditioned sampling avoids the marked exceptional locus and entails all selected pinning equations). The marked estimate above does not establish this. It gives the precise random analogue of the desired changed trace, and shows why the conditioning cannot simply be ignored.

## 4. A deterministic ERH-enabled diagnostic

There is also a limited deterministic use of effective Chebotarev and reduction: for a fixed finite character-pinning equation set over Q, encode the changed-trace inequation by an auxiliary inverse variable. In the resulting affine system, the effective bad-reduction lemma and component-field bounds (§7.1) control the finitely many primes of bad reduction. If there is a complex solution, effective averaging of Frobenius-fixed components plus Lang–Weil ensures a finite-field solution in a sufficiently large explicit bounded prime window under ERH. If there is no complex solution, an integer Nullstellensatz certificate gives absence modulo every prime not dividing its nonzero integer coefficient. This makes sufficiently large finite-field point searches potentially test the finite system; it does not supply any new point. Congruence reductions of the given rational K_m only yield the excluded natural trace. One must first produce a genuinely different modular solution, and that step remains missing.

The current [OpenAI formalization scope for family 384](https://github.com/openai/math/blob/main/lean/docs/384.md) includes the required Dedekind-zeta ERH, with reported independent machine checks at [MIT](https://math.mit.edu/~drew/erh/). Those checks concern the analytic hypothesis, not the required group/character-deformation bridge. I did not independently replay that formalization.

## 5. Uniform selection of a fixed witness from a fixed core (separate conditional reduction)

An adjacent result, independent of ERH, is O. Becker and E. Breuillard, [Uniform spectral gaps, non-abelian Littlewood-Offord and anti-concentration for random walks](https://arxiv.org/pdf/2512.15364), Theorem 1.3, giving uniform exponential anti-concentration on proper algebraic subvarieties of a connected semisimple group. This provides a useful fixed-witness selection lemma if genuinely different finite-stage restrictions can first be constructed.

Fix a finitely generated Zariski-dense **free** subgroup F of the commensurated slice Λ and assume F⊂K_m for all stages in a nested exhaustion. Suppose that for every m there is a representation σ_m:K_m→SL₂(C) whose restriction to F is Zariski dense and is not projectively conjugate to the natural rational representation on F.

The paired image f↦(f,σ_m(f)) of F in SL₂×SL₂ is then Zariski dense in the product: both projections are Zariski dense, and algebraic Goursat for the adjoint simple groups leaves only the product or a graph of a projective automorphism, the latter excluded by the assumption (all algebraic automorphisms of PSL₂(C) are inner). Fix a finite symmetric generating alphabet of F with an identity step added. For the paired random walk using this alphabet, the support includes the identity and generates the product. It cannot lie in a coset of a proper algebraic subgroup, whence the β parameter of Becker–Breuillard Theorem 1.3 is uniformly bounded below by the reciprocal alphabet size. The bad set
```
V = {(g,h): tr(h)=tr(g) or tr(h)=2}
```
is a fixed proper closed algebraic subvariety of the product. Theorem 1.3 gives an upper bound C exp(−cℓ) for a length-ℓ paired random word to lie in V; importantly C,c do not depend on m or σ_m.

Let E_m be the set of length-ℓ words in the fixed alphabet for which **every** SL₂ representation of K_m has the excluded trace (natural trace or 2). Then E_m is increasing with m, and is contained in the bad set just estimated using the chosen σ_m. Hence for each ℓ,
```
Pr(∪_m E_m) = lim_m Pr(E_m) ≤ C exp(−cℓ).
```
For ℓ sufficiently large there are actual words outside this union, and in fact most words do the job. Such a word is nonidentity in the torsion-free F and supplies a fixed infinite-order λ whose trace can be changed at every stage, even though the witnessing stage representations vary.

This is **not** an H-specific existence proof: its hypothesis that every stage admits a Zariski-dense, genuinely different projective restriction to the fixed core is precisely an unsupplied deformation requirement. The lemma only removes the simultaneous marked-witness selection problem once that prerequisite has been met. No such cofinal family has been constructed here, and the actual-kernel obstacle of §3 is unaffected.
