# Polynomial degree bound for a growing two-switch family (06:35 UTC)
Independently audited by coordinator and separate geometry specialist. Restricted family only; no full Hypothesis L solution. Dimitrov house bound primary source https://annals.math.princeton.edu/articles/22975.

Use two-switch a,b,a notation in hypothesis_L_two_switch_arithmetic_families.md and hypothesis_L_two_switch_integrality_extension.md. Assume m=LQ, Q=p^a exact part of m, 2≤k<d=n−m<p, potential repeated nonzero root v of the monic integer candidate f. η integrality forces n|lcm(1,...,k)≤k!. The mod-p equations derive F_d(v̄)=0, where F_d=(X−1)^2 H_d, H_d=Σ_{j=0}^{d−2}(j+1)X^j. Also X R̄=±[(1−X^Q)^L−1+λX], λ=(d−1)/d unit, derivative constant nonzero. Thus R̄ squarefree away from0; every monic irreducible repeated-root factor H of f reduces to a factor of H_d of the same degree (v̄ neither0 nor1). In particular s=deg H≤d−2.

Put t=1−X, α=1−v algebraic integer with minpoly degree s. Write f(1−t)=A(t)+t^(m+1)B(t), degA≤k, degB≤d−1. Coefficients A from complementary a_j (j≤k) where a_j=(-1)^(m−j+1) K C(m,j)/(n−j), K=(m+1) C(n,d−1), and A(t)=Σ a_j[(1−t)−(1−t)^j]. B(−t) coefficients binom(n,m+1+j) up to an overall sign. Let L_A,L_B length norms.
If m≥20d²: A/t has all nonzero coefficient signs alternating after fixing sign overall; apply Eneström to A(−t)/t. With q0=k/(m−k+1)<1/19, for h≥2 the Taylor coefficients at1 satisfy
(1−q0)|a_k|C(k,h)≤|h_h|≤|a_k|C(k,h),
since alternating sequence Σ_{j=h}^k a_j C(j,h) increases in magnitude, ratio previous/current=(j−h)(n−j)/[(m−j+1)(n−j+1)]≤q0. h1=Σ a_j(j−1) shares the sign of leading a_k (earlier alternating terms sum≤q0(k−1)|a_k|, a0 term≤q0^k|a_k|), and |h1|≤(k+1)|a_k|. Ratio bound gives all nonzero A roots |t|≤max(2k,6). B(−t) coefficient ratios≥(m+2)/(d−1), so B roots have modulus≥this, hence A and B disjoint outside0. Since B(0)≠0, disjoint entirely. Height L_A≤n^(2k+d+1), L_B≤n^d by binomial bounds.
Cyclotomic α also impossible in this regime: coefficients of complementary a_j satisfy |a_(j−1)/a_j|≤q0. For α root of unity of order not1,6 choose conjugate with |v|=|1−α|≥√2. Leading term a_k(v−v^k) dominates remainder by >0.18|a_k||v|^k. Since |a_k|≥(1/2)C(m,k) C(n,d−1), m≥20d², k≥2, this exceeds |B(α)|≤d C(n,d−1). For order6, v is again primitive sixth; if k≠1 mod6 then |v−v^k|≥1; if k≡1 mod6 then first term disappears and next has |v−v^(k−1)|=1, enough because k≥7 and coefficients increase geometrically. α=1 would mean v=0 simple, excluded. Thus f(1−α) cannot vanish with α cyclotomic or B(α)=0.

For noncyclotomic α select conjugate max modulus R>1; Dimitrov applied to reciprocal minpoly (constant1) gives R≥2^(1/(4s)). If R≥2, integer norm of B(α) nonzero gives
R^(m+1)≤ L_A L_B^(s−1) R^[k+(d−1)(s−1)],
hence m≤k+(d−1)(s−1)−1+[(2k+d+1)+(s−1)d]log n/log2<3d² log n.
If 1<R<2, B coefficient ratios≥6, geometric tail gives |B(α)|≥|B(0)|/2≥1/2. Then R^(m+1−k)≤2L_A and Dimitrov yields
m≤k−1+(4s/log2)[log2+(2k+d+1)log n]≤20d²log n.
If m<20d² this last bound trivially holds. Therefore every hypothetical configuration in this family has
n≤21d² log n≤21d³ log d.
When m=L p^a,a≥3,d<p and p≥401, n/log n>p³/(3log p)>21p²>21d², impossible. More generally p^(a−2)/(a log p)>21 suffices. This excludes unbounded exponent families but not arbitrary two-switch words or full L. No novelty guarantee beyond independent derivation.
