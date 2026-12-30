# Static arithmetic lower bound 63 for any additional rational relator

Dec 30 2026. This proves a stronger finite-length guarantee than the prior radius21 exact orbit enumeration (which excluded new relators through42). It is an all-word necessary inequality, not a bounded search; it does not prove faithfulness at arbitrary length.

Use the odd candidate s=6, D=<d,B>, E=<A,t=d³>, Γ=D *_{<t>} E. Projective generators A,B,C are involutions, d=BC up to sign. All notation from the prior tree and generic faithfulness notes.

## 1. Local tree relation obstruction holds in full Γ, not only its index-six kernel

A cyclically reduced mixed amalgam form can be written e1 d1 ... e_j d_j, with all e_i in E\<t> and d_i in D\<t>. In the p31/43 local tree every d_i sends the E leaf w to one of the other five distinct leaves of the six-leaf subtree, because its D/<t> coset is nontrivial. In particular the segment [w,d_i w] is nonzero and starts along the inward edge.

For a would-be actual identity w*=e1 d1 ... e_j d_j=1, concatenate translates of these segments: for prefix P_i=e1 d1 ... e_(i−1) d_(i−1), use P_i e_i [w,d_i w]. The start is P_i w since e_i fixes w; endpoint is P_(i+1) w. Thus the total path is closed. At junction before e_(i+1), applying P_(i+1)^-1 identifies the incoming direction with the edge toward d_i^-1 w, the inward edge; outgoing is e_(i+1) of its inward edge. A p-good e_(i+1) never reverses. Same argument holds cyclically because final product is identity. Every nonempty closed tree path has at least two cyclic reversals (visit both leaves of its finite traversed subtree), and each reversal occurs at a factor junction. Thus at EACH p=31,43 at least two distinct e_i are p-bad. The p-good criterion was proved to be nonvanishing modulo p of the integer continuant K for the t-gap exponents of the syllable. Therefore
    ∏_i |K_i| ≥ (31·43)^2 = 1,776,889.
No individual exponent nondivisibility assumption is needed. This holds for actual identity even if the abstract element is outside N.

## 2. Weight does not rise during A-shortening

Let L be the freely cyclically reduced length of an alleged extra projective relation in A,B,C (cyclically conjugate and freely reduce first; if abstractly trivial then not extra). If no A occurs, D injectivity excludes it. If m copies of A occur, split the cyclic word into A's alternating with nonempty D blocks, each an alternating B,C word. Write D block as d^n B^ε. Its exponent satisfies |n|≤(block length+1)/2. Since there are exactly m blocks, m≤L/2 and Σ|n|≤L/2.

Define cyclic weight W=3m+Σ|n|. Initially W≤2L. When an internal D block is identity, reduce A² and merge adjacent D factors; d exponent absolute value obeys triangle inequality, hence weight falls. For unflipped n=±3, cubic relators give A d^±3 A=d^∓3 A d^∓3. This reduces m by1 while increasing total absolute exponents by at most3 (merge external D blocks and use triangle inequality). Thus W does not increase. Perform these moves until no such gaps remain, rotating cyclically as needed. They terminate because A-count decreases each time. All moves are known abstract relations. If resulting word is all in D or (after cyclic conjugation) E, its abstract nontriviality and vertex faithfulness make actual identity impossible. Otherwise group adjacent A's across unflipped multiples-three gaps into E syllables; separating D factors lie outside <t>. We obtain cyclically reduced mixed form from section1. Number m_A of remaining A factors equals k+j, where k is number of internal E gaps, and j is number of E syllables; j≥2 by the closed path condition.

## 3. Bound the integer continuants

For each internal E gap exponent n=3t_i, A-shortening ensured |t_i|≥2. The continuants have K0=1, K1=t1, Kj=tj K_(j−1)−K_(j−2). Absolute values strictly increase, so
    |K_j| ≤ (|t_j|+1)|K_(j−1)|,
and hence for the whole family ∏|K_i| ≤ ∏ over all internal gaps (|t_i|+1).

For every integer u≥2, u+1≤3^((u+1)/3), since log(x)/x decreases for x≥3 (or induction in u using 3^(1/3)>4/3 and ratios (u+2)/(u+1)≤4/3). Set T=Σ_internal |t_i|, k=number internal gaps. Then ∏|K_i|≤3^((T+k)/3). Combining with the exact lower divisibility bound gives T+k≥40: if ≤39 the bound is 3^13=1,594,323 <1,776,889.

Final W≥3 m_A+3T=3(T+k+j)≥3(40+2)=126, since external D exponents contribute nonnegative cost. Initial W≤2L and W never increased, so L≥63. QED.

Consequently every projective matrix relation of original word length ≤62 in A,B,C already holds in Γ: there is NO additional relation that short. The numerical lower bound is certified by the arithmetic constraint and exact tree normal form, not enumerative search.

For longer relations, the same proof imposes the precise weighted lower bound and two distinct bad syllables at each prime. It does not rule out mixed bad continuants of large size. The candidate still lacks a full rational specialization faithfulness proof or full Springer assumptions.


## Sharpening: length at least 66, by combining open real bands

The real disjoint-band theorem applies to the full mixed Γ form too, even if the product is not abstractly in its index-six kernel. Indeed write e1 d1 ... e_j d_j as product of conjugates of the E syllables by successive D-prefixes, followed by total D product. Consecutive conjugate-copy labels are distinct, since each intervening D factor is outside <t>. The final D product preserves the coordinate-axis pair. No requirement of distinct FIRST/LAST copy labels is needed for the open-word band argument.

If all E syllables have minimal A-count≥2 except at most one single-A syllable, cyclically rotate the original mixed form to put that possible sole singleton as the rightmost E syllable. In the conjugate-copy expression, start with an axis: the trailing D product preserves it, the rightmost nonedge E-copy factor sends it into its own band, and every subsequent high factor sends the previous different band's point into its own. So an axis escapes and the word is not identity. Hence any actual mixed extra relation in the full Γ needs at least TWO single-A syllables, not just those in N. The local bad-continuant criterion requires independently at least TWO high syllables, since single-A continuants equal1. Therefore j≥4, sharpening final weight to W≥3(40+4)=132 and original length L≥66. In particular every new projective relation of length≤65 is excluded by the combined real and arithmetic arguments, without finite enumeration.


## Operator-norm sharpening: length at least 78

The continuant growth bound can be improved without any search. For u=|n|≥2, the Euclidean operator norm of [[n,−1],[1,0]] is λ(u)=(u+sqrt(u²+4))/2 (singular values are λ and λ^-1 by trace/determinant of MᵀM). Thus |K(n1,...,nk)|≤∏ λ(|n_i|) by the (1,1) entry of the corresponding product and submultiplicativity. For every integer u≥2,
    λ(u) < (27/20)^(u+1).
For u=2 this is 1+sqrt2 < (27/20)^3; for u=3, (3+sqrt13)/2 < (27/20)^4; direct squaring verifies both. For u≥3, λ(u+1)<λ(u)+1 (difference of square roots <1), hence λ(u+1)/λ(u)<1+1/λ(u)<4/3<27/20. Induction gives the asserted inequality.

Consequently product |K_i|≤(27/20)^(T+k). Exact integer arithmetic gives 27^47 < 1,776,889·20^47, so the required product divisibility by (31·43)^2 forces T+k≥48. (No floating-point logarithms used; the inequality can be checked simply by integer power.) Combining with j≥4 as above yields final W≥3(48+4)=156. Hence original projective extra relation length L≥78. Every new relation of length≤77 is therefore excluded by the proven inequalities. The result concerns actual scalar relations; no conclusion that all arbitrary-length words are nonparabolic or that K has full Springer properties.


## Endpoint norm and separate prime charges: length at least 81

For a high syllable with k≥1 internal gaps, improve the bound by estimating the first row of the first companion matrix separately. Its Euclidean norm is sqrt(n²+1). Put q=27/20. For all integers u≥2,
  sqrt(u²+1) < (24/25) q^(u+1).
At u=2 and3 verify by exact squaring; for u≥3 the ratio of successive square roots is <(u+1)/u≤4/3<q, so induction. The other factors still have operator norm ≤q^(u+1). Thus |K|<(24/25)q^c for each high syllable of cost c=Σ_internal (|n_i|+1) within that syllable.

Charge EACH bad prime occurrence separately. A syllable bad at31 alone has cost c≥12 because 24·27^11 <31·25·20^11. One bad at43 alone has c≥13 since 24·27^12 <43·25·20^12. One bad at BOTH has cost at least25, because 24·27^24 <1333·25·20^24. All are exact integer power inequalities. Hence a bad syllable costs at least 12 times its 31-indicator PLUS 13 times its 43-indicator, whether or not the prime failures are on the same syllables. At least two occurrences of each were proved by the local closed-path criterion. Summing gives T+k≥2·12+2·13=50. With j≥4 the final W≥3(50+4)=162, so original L≥81. Thus all additional projective relations through length80 are excluded by exact general inequalities. This replaces the weaker length78 bound; all previous criteria remain useful separately.
