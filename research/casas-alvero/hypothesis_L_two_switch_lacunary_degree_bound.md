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

## Sharper explicit n<1001 d² proof (06:36 UTC, audited)
First B(α) is actually p-adic unit for every potential repeated root, independent of radius: B(t) modp =(-1)^(m+1)[1−(1−t)^d]/t by Lucas, t=α=1−v. If this vanishes, v̄^d=1; F_d(v̄)=0 yields v̄^(d−1)=1 hence v̄=1, excluded. Therefore B(α)≠0 always; no common factor issue. Previous radius bounds still useful for |B'/B|.

Assume m≥1000d², k<d and write r0=k/(m−k+1)<1/2000. Let v=1−α. Every conjugate of v algebraic integer degree s≤d−2. Repeated-root relation α A'(α)/A(α)=m+1+α B'(α)/B(α) because A(α)=−α^(m+1)B(α)≠0. Suppose house R_α≤2. For any conjugate |v|≥1 with (k−1)log|v|≥100r0, the dominant a_k(v−v^k) term has relative magnitude≥1−exp(−100r0)≥50r0, while inferior terms <3r0, so |A|≥47r0 |a_k||v|^k. Further |A'|≤(k+1)/(1−r0)|a_k||v|^(k−1)<2k |a_k||v|^(k−1). Thus |α A'/A|≤4k/(47r0)<m/10. B coefficient ratios≥(m+2)/(d−1)>6 give |α B'/B|≤2 Σ_{j≥1}j(2/6)^j≤1.5, contradiction. Therefore all v conjugates have log max(1,|v|)<100r0/(k−1)≤210/m. If v noncyclotomic, Dimitrov house≥2^(1/(4s)) gives m≤840s/log2<1212d, impossible m≥1000d². If v cyclotomic, v=1 means α=0 simple endpoint, primitive sixth implies α primitive sixth excluded above; otherwise some |1−v|≥√2. Then Rα≥√2.

If √2≤Rα≤ R_B/3 where R_B=(m+2)/(d−1) lower coefficient ratio, geometric tail |B(α)|≥B0/2. Root equation Rα^(m+1−k)≤2L_A ⇒ m≤k−1+[log2+(2k+d+1)log n]/(.5 log2) < d+2+(6/log2)d log(2m). This contradicts m≥1000d²: ratio RHS/m decreases in m, at threshold its maximum over d≥3 is <0.03 (log(2000d²)/d decreasing). This covers Rα≤2 cyclotomic v and Rα≥2 to R_B/3.
If Rα>R_B/3≥m/(3d), log Rα≥.5 log m and log n≤1.5 log m. Integer norm bound from preceding proof gives m<d²+3(d²−1)<4d², contradiction.
Thus m<1000d² and n<1001d². Equivalently d>sqrt(n/1001), an all-degree restriction within m=L p^a,d<p,k<d two-switch family. In particular sufficiently large exponent a≥3,p≥1001 impossible. Constants and actual characteristic-zero/p-adic assumptions independently audited. Still no general Hypothesis L or CA proof.
