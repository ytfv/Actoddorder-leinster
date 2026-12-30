# Independent eigenfields and torus-power obstruction

Status: new exact arithmetic finiteness and density boundary, not actual split/integral element existence. H faithful rational Springer candidate, NIU, locally dense. Consider hypothetical all noncentral infinite-order elements nonsplit over Q; also finite integral section means their rational traces nonintegral somewhere.

## 1. Actual independent real quadratic eigenfields

A fixed finitely generated Zariski-dense core K⊂H has full congruence closure SL₂(Z_r) at sufficiently large good r, by strong approximation. Given finitely many prior quadratic fields choose r≥5 outside all their ramification and outside exceptional primes. Prescribe trace 2+r mod r² via local companion matrix; then discriminant Δ has v_r=1, so the new squareclass independent of all previous ones. Choose a₀∈K in this congruence open. Its trace nonzero rational, as residue ≡2.

Choose real hyperbolic b∈K (ZD subgroup of SL₂R cannot have all elements elliptic; noncompact nonelementary classical). In b eigenbasis, at least one diagonal coefficient of a₀ nonzero by its trace. Thus tr(a₀b^m) unbounded for one sign of m. Take sufficiently large multiples of order of b mod r², keeping previous discriminant congruence; resulting a is real hyperbolic and quadratic nonsplit. Repeat. This gives infinitely many independent real quadratic eigenfields already within the same fixed finitely generated core. Arbitrary finite good-prime local splitting constraints may also be imposed by full product congruence closure, but trivial global squareclass is not obtained thereby.

## 2. Norm-one torus unit criterion and local-density countermodel

For real quadratic K and T(Q)=norm-one K^×, valuations at split primes (one chosen prime over each) map T(Q) into direct sum of Z, kernel norm-one O_K units (rank1 with finite torsion). Image contains a multiple of every coordinate: a power of a chosen split prime ideal is principal (class number), then ratio of generator and its conjugate is norm-one supported only there. Thus if H∩T has rank greater than number of its possible noncompact split primes, or contains finite-index subgroup of T(Q), it contains an infinite-order global unit. Such element has integral trace, solving the intermediate target. No such rank/index conclusion for actual centralizers known.

Even weak approximation density of a centralizer in all local tori would not suffice. Exact countermodel: construct free abelian infinite-rank L≤T(Q), dense in every finite product of local T places (including real), with no nonidentity global unit.

Enumerate countable basis of nonempty finite-place+real open boxes of T. The torus is rational (norm-one conic with rational point), so weak approximation gives rational x in each box. At stage j choose fresh split prime r outside support of x and all earlier generators and current local constraints. As above choose norm-one u∈K with nonzero valuation at r and only that split-prime support. Let ε be infinite-order global norm-one unit. Replace both u,ε by squares to make positive in real embeddings, and then by multiples of their finite congruence orders to make them arbitrarily near identity at all prescribed finite places (both compact there). The ratio log|u|/log|ε| is irrational: rational ratio would give power equality of positive real algebraic numbers, contradicting nonzero valuation at r versus unit valuation. Thus products u^m ε^n approximate real identity arbitrarily closely with m≠0, while staying in the prescribed finite congruence subgroups. Choose such perturbation and define new generator x u^m ε^n in original box. It has nonzero r-valuation absent from all previous generators.

Latest-index argument: any nontrivial finite product with highest indexed generator nonzero exponent has nonzero pivot valuation; hence generators freely generate abelian L and no nonidentity element has integral trace (nor torsion). Density in each box gives all finite-place joint density and real density in torus. Yet L discrete in finite restricted adeles since its intersection with integral compact factor trivial. This model is abelian, not H (no finite quotients/perfectness fails), but sharply separates local torus density—even if proved for actual centralizer—from existence of global unit. In an imaginary quadratic torus global unit group itself finite, so infinite-order integral trace cannot arise there at all.

## 3. Fixed-pair commutator powers: split and integral finiteness

Fix nonsplit infinite-order a and b not commuting. Shared eigenline would imply both shared by Galois, contradict noncommutation. In a eigenbasis, λ^±1 eigenvalues, b offdiagonal v,w have nonzero product, rational by Galois swap. Put c=−vw∈Q*. Then
    tr[a^m,b]=2+c(λ^m−λ^−m)².
If split, discriminant square implies 4+c(u−u⁻¹)² square over K=Q(λ,√c) for u=λ^m (divide by square c(u−u⁻¹)²). Thus after multiply by u², curve
    y²=c u⁴+(4−2c)u²+c
has S-integral point (u,u⁻¹,y, fixed finite S). It is smooth genus one unless c=1 (quadratic in u² discr16(1−c), c≠0). Siegel finiteness gives finitely many m. Degenerate c=1 has output eigenvalues λ^±2m, nonsplit for m≠0 because λ not root unity. Hence only finitely many split power commutators for any fixed pair.

If a has nonintegral trace at p depth k>0, exact valuation of trace−2 above is v_p(c)−2|m|k. Globally integral commutator trace therefore requires |m|≤v_p(c)/(2k). No long-power approximation to global integrality with one fixed conjugator.

## 4. Fixed nonsplit pair product: integral trace finite by local logarithms

Let a,b both infinite-order nonsplit, noncommuting, each trace nonintegral somewhere. Write λ^±,μ^± eigenvalues, P_i,Q_j corresponding rank-one projectors. All
    c_ij=tr(P_i Q_j)≠0
since zero means image of one projector meets kernel of other (shared eigenline), and nonsplit rationality then conjugate eigenline too. Thus
    tr(a^m b^n)=Σ_(i,j=±1)c_ij λ^(im) μ^(jn).
For any fixed n, φ_i(n)=tr(P_i b^n)=Σ_j c_ij μ^(jn) is nonzero. If zero, Galois swap of a eigenlines fixes rational b^n so other coefficient zero, giving tr b^n=0, impossible for infinite-order b (and for n=0 trace2). Analogous in reverse.

If noncompact supports overlap at p, both λ,μ hyperbolic locally. For both |m|,|n| sufficiently large, unique p-leading term (choose expansive sign in each) has strictly smallest negative valuation, cannot cancel. If one exponent bounded, corresponding nonzero coefficient φ fixed and other hyperbolic growth excludes large other exponent. Thus finite integral pairs.

If supports disjoint, choose p in a support. μ is p-unit. For sufficiently large |m|, contracting term in trace integral (its coefficient has uniform lower valuation bound since μ unit). Integral trace forces
    k_p |m| ≤ v_p(φ_i(n))
for expansive sign i, with φ_i(n)=c μ^(-n)(μ^(2n)−β) nonzero. By fixed-algebraic-number p-adic linear forms in logarithms (Yu, [P-adic logarithmic forms and group varieties III](https://doi.org/10.1515/FORUM.2007.009)), valuation of this nonzero difference ≤C log(2+|n|), up to fixed additive constant (if β not unit bound easier). Reverse at q in b support gives |n|≤C' log(2+|m|). These inequalities force both bounded. Thus finitely many exponent pairs give integral trace, no long-power route even when disjoint supports.

## 5. Independent torus products: split finiteness via S-units

Let a₁,...,a_r infinite-order nonsplit rational elements with independent quadratic eigenfields, r≥2. Their eigenvalues λ_i are multiplicatively independent (Galois automorphism inverting λ_i alone on any multiplicative relation proves exponent zero). Distinct fields imply no shared eigenline (common projective eigenline would descend to intersection field Q, impossible). For product of one power of each in fixed order,
    T(m)=tr(a₁^{m₁}...a_r^{m_r})
         =Σ_(ε∈{±1}^r) c_ε ∏ λ_i^{ε_i m_i},
where c_ε=tr(P_(1,ε₁)...P_(r,ε_r)). Each c nonzero: cyclic rank-one projector product trace is product of adjacent pairings, none zero absent common eigenlines. Galois independently flips each sign.

If product split rational (including repeated eigenvalue), eigenvalues ν,ν⁻¹ rational S-units: trace is S-integral for a fixed finite prime set and roots of monic determinant-one polynomial, hence both S-integral. Enlarge S in multiquadratic field containing all coefficients. Then
    Σ c_ε ∏ λ_i^{ε_i m_i} −ν−ν⁻¹=0
is S-unit equation with fixed coefficients. Partition terms into minimal vanishing subsums; at least one block mixes trace monomial with ν or ν⁻¹ (their own sum cannot vanish over Q). By [Evertse–Schlickewei–Schmidt, linear equations in multiplicative groups](https://annals.math.princeton.edu/2002/155-3/p04), each nondegenerate block has finitely many projective solutions, so the ratio of that monomial to ν^± lies in fixed finite set. Apply Galois automorphism flipping λ_i alone, fixing rational ν; quotient by original ratio gives λ_i^(2ε_i m_i) times fixed ratio of coefficients in finite set. Each exponent m_i bounded to finitely many possibilities, for all i. Thus only finitely many tuples yield split rational product. This includes unbounded independent variations, not just one exponent.

More generally for fixed cyclically reduced word w in independent torus variables using at least two, trace w(a_i^{m_i}) is Laurent polynomial in λ_i^{m_i}. Its unique maximal exponent-vector term (choose each occurrence's eigenprojector matching letter sign, after combining consecutive powers of same generator) has nonzero coefficient: all cyclic adjacent distinct torus projectors pair nontrivially. Independent Galois sign flips give at least 2^r distinct nonzero monomials for variables actually used. If all |m_i|→∞ and split outputs persisted, minimal vanishing subsums of monomials plus −ν−ν⁻¹ give only finitely many ratios in any block. Two distinct trace monomials in same block force their ratio fixed along subsequence, hence some exponent bounded by multiplicative independence. So every block at most one trace monomial, each must pair with at least one of the two ν terms, impossible ≥4 monomials. Thus for fixed w all sufficiently large absolute exponents in its used variables guarantee nonsplit. This certifies finitely many words simultaneously, not infinitely many; thresholds depend on word and powers may destroy noncompact local approximation conditions.

## 6. Independent products: integral finiteness via Subspace Theorem

Assume independent nonsplit eigenfields as in section 5, each individual trace nonintegral somewhere. Then only finitely many tuples can give **infinite-order globally integral-traced product**.

Otherwise pass to unbounded tuple sequence and subsequence such that each exponent is fixed or its absolute value tends infinity. Absorb bounded exponent factors as fixed rational matrices interleaved with remaining tori, cyclic trace expansion still uses independent remaining fields. Its coefficients are either all nonzero or all zero by Galois transitivity on sign patterns. All zero gives trace0 identically (torsion, excluded). Choose variable with largest absolute exponent M and a denominator prime p of its trace, fixed after subsequence, and a place above p in coefficient field. Because all sign patterns present, max magnitude of monomial terms at this place ≥exp(cM) for c>0 (choose each sign expansive at p). Projective height of tuple of terms ≤exp(CM) (fixed algebraic constants). If their sum is rational integer, absolute value at p≤1. Therefore
    |sum terms|_p / max |term|_p ≤ H(tuple)^(−ε)
for some fixed ε>0 and all sufficiently large M. All terms are S-units (enlarge S for finite coefficients).

Apply multiplicative form of the Subspace Theorem with sum replacing a maximizing coordinate linear form at that one place, and coordinate forms at other places: product formula for S-unit coordinates gives exactly the standard normalized smallness H(tuple)^(−n−ε). With finitely many choices of maximizing coordinate, tuples lie in finite union proper linear subspaces. Any fixed nontrivial linear relation among distinct monomials (constants coefficients) partitions into minimal vanishing subsums; ESS gives finitely many ratios within a block of ≥2 monomials. Ratio involves nonzero difference of sign exponents on some remaining variable, so multiplicative independence bounds that exponent along a subsequence, contradiction. If projective heights bounded, Northcott already bounds ratios and likewise exponents. This proves finiteness. (Standard Subspace theorem over number fields; see e.g. [Corvaja–Zannier, Some New Applications of the Subspace Theorem](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2F6BB76838F610EB90B204764335ABCA/S0010437X02000258a.pdf) for S-unit applications.)

Thus long power-products of a finite independent list cannot be relied on to produce integral trace either. This does not quantify all other words or variable conjugators in H.

## 7. Actual barrier

All-place joint local density of H at finite sets and real gives many independent real quadratic eigenfields, but their centralizer intersections can in principle avoid global units (section2 even with local torus density). Strong approximation produces nontrivial squareclasses rather than forcing trivial squareclass. The S-unit and local logarithm finiteness results show fixed torus powers do not bridge the gap automatically. Full Springer trace pinning has not been converted into a constraint that supplies a split eigenfield or unit in a centralizer.

A simple boundary: any convex-cocompact free hyperbolic subgroup of SL₂Z has all nonidentity traces integral |t|≥3, hence t²−4 strictly between consecutive squares and nonsplit. It is exact ZD NIU nonsplit-only, missing unboundedness at all finite primes and perfectness. No model with all H hypotheses constructed.
