# Independent-shell critical entropy obstruction (30 Dec 2026)

This is an application of the NIU quadratic height bound and the genuine lower shell product of quotient 7905a48. It makes the missing omitted-place/archimedean cost precise in two regimes. No simultaneous approximation bound is assumed.

Let H≤SL₂(Q) be NIU. Write D(g)>0 for its least integral denominator and put P(g)=D(g)||g||∞ where ||·||∞ is the real Euclidean operator norm. The determinant-one condition implies ||g||∞≥1; P is uniformly equivalent to the primitive numerator height. Also D(gh)≤D(g)D(h), hence P(gh)≤P(g)P(h). The known quadratic count gives N_H(T)≤C_H T². Partial summation gives
`Σ_{g:P(g)≤T} P(g)^−2 ≤ C'_H(1+log T)`
for T≥1.

Fix a set I of included primes. Let A_i consist of elements of H integral at every other included prime j∈I. For a finite family of distinct i choose finite nonempty sets E_i⊂A_i containing identity, and choose at most one representative for every image of the base vertex o_i of the local tree (so every element other than identity displaces o_i). Define R_i=max_{a∈E_i}P(a)≥1 and M_i=Σ_{a∈E_i\{1}}P(a)^−2.

The ordered products over the E_i are injective. In the first local coordinate all later matrices stabilize its base vertex, so equality determines the first representative by its local orbit vertex. Cancel it and repeat. If a coordinate is unselected (identity representative), its zero displacement distinguishes it from nonidentity representatives too. Every product has height≤∏R_i, and its inverse-square height is at least the product of the inverse-square heights. Therefore

**∏_{i}(1+M_i) ≤ C'_H (1+Σ_i log R_i).**     (1)

This is a special case of the earlier critical product-mass principle, but the independent local shell lower bounds now give two explicit consequences below.

## 1. A finite number of prime shells

At prime i, let E_i(k) contain one representative for each of N_i(k) distinct vertices at even distance 2k, k≥1. All elements have local denominator i^k. Define omitted-place cost L(a)=P(a)/i^k≥1: it consists of the real norm and denominator factors at primes outside I. Assume, for each of the finitely many selected primes and all k≥1, that for constants c_i>0, b_i,a_i≥0,
`N_i(k) ≥ c_i i^{2k}/k^{a_i},   L(a) ≤ C_i k^{b_i}  for a∈E_i(k).`
Take E_i={1}∪⋃_{1≤k≤K}E_i(k). Then log R_i=O_i(K) and
`M_i ≥ c_i C_i^−2 Σ_{k≤K}k^{−(a_i+2b_i)}.`
Consequently the product in (1) is at least a constant times K^γ(log K)^m, with
`γ=Σ_i max(0,1−a_i−2b_i),   m=#{i:a_i+2b_i=1}.`
NIU forces γ≤1; if γ=1 then m must be zero. This conclusion also applies when only fixed positive density sets of k satisfy the inequalities, with the same asymptotic power/log lower bound by summation by parts.

In particular **two distinct included primes cannot both have a uniformly positive fraction of full local shells realized by one-place residual elements with uniformly bounded omitted-place cost**, at all distances (or on fixed positive density sets of distances). Indeed both local masses grow linearly in K, conflicting with the linear-in-K upper bound. Even a single full-growth place with uniformly bounded cost cannot coexist with another place satisfying a_i+2b_i≤1.

## 2. Many primes at radius two

Choose each prime p≤X outside a fixed finite exceptional set, and assume at least c p² distinct vertices of distance two admit representatives in A_p with omitted-place cost at most
`L_p ≤ C sqrt(p)/(log p)^B`
for fixed c,C>0 and B>1/2. Take these representatives and identity as E_p. Then R_p≤p L_p and M_p≥c L_p^−2≥c' (log p)^{2B}/p. Since the latter tends to zero, log(1+M_p)≥c'' (log p)^{2B}/p for large p (even if M_p is larger).

The logarithm of the RHS of (1) is O(log X): Σ_{p≤X}log R_p=O(X log X), using just p≤X and R_p≤Cp^{3/2}. But its LHS logarithm is at least a constant times (log X)^{2B}. To see the latter, the prime number theorem gives for each dyadic block [2^j,2^{j+1}) at least c_0 2^j/j primes for large j, each contributing ≥c_1 j^{2B}/2^j. Summing j^{2B−1} up to floor(log₂ X) proves the bound. Since 2B>1, this contradicts (1).

Thus **NIU cannot realize a positive fraction of the one-place distance-two shells at almost every prime at omitted-place cost O(sqrt(p)/(log p)^B) for any B>1/2**. The same proof extends to a set of primes with a fixed positive lower proportion in every sufficiently large dyadic block.

More generally (1) gives the direct weighted entropy constraint
`Σ_{p∈F} log(1+ c_p/L_p²) ≤ log C'_H + log(1+Σ_{p∈F}log(pL_p))`
for finite F whose selected one-place radius-two shells contain ≥c_p p² representatives of omitted cost ≤L_p. This does not require PNT.

## Limitation

In the quotient mixed-discrete branch the one-place groups A_i can be small and their local orbital critical exponents δ_i need not equal the full local tree exponents. More seriously, density of H in the complementary restricted product controls its actual complementary vertices, not whether their inside component is integral and not the omitted-place or real norm. The upper shadow growth estimate 8c410997 does not give lower counts of cheaply realized vertices. These are quantitative sufficient contradiction tests with exact independent local products, not a proof that the prescribed shell hypotheses occur. They neither furnish a nonidentity unipotent under full Springer assumptions nor a counterexample.
