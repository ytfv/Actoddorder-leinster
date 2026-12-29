# Stronger conditional prime-power deficiency branches (05:42 UTC)
Exact all-degree partial results; no solution. Not a novelty claim without literature review.

Use n=Lq, q=p^a, p∤L, coefficients a_j=binom(n,j)b_j integral normalized as in prime_power_gap_elementary.md. Translate max-multiplicity root to0. Suppose 2q≤δ<3q.

## Odd p, L≡2 mod p, unit top-degree-q witness
Let e=v_p(L−2)≥1. Scale unit q-witness to1. Then f_q(1)=0 gives b_q≡−1 mod pO, and f(1)=0 gives b2q≡1 mod pO because C(n,q)≡2,C(n,2q)≡1, all other top coefficients divisible by p. Hence reduction f=X^(n−2q)(X^q−1)^2. f2q reduction=(X^q−1)^2, so its selected witness t is also unit and residue1.

Set λ=C(n,q)(1−C(n−q,q)), and E(X)=f(X)−C(n,2q)X^(n−2q) f2q(X)−λ X^(n−q) f_q(X), where f_k is normalized degree-k derivative. Coefficients in E at top indices q,2q vanish exactly by the binomial identity. Leading coefficient
K=1−C(n,q)+C(n,2q)(C(2q,q)−1).
Use products of binomial coefficients with q-step denominators:
C(n,q)≡(L/2)C(2q,q) mod p^(e+1), C(n,2q)≡L(L−1)/2 mod p^(e+1), yielding K≡(L−2)/2*[L C(2q,q)−L−1] mod p^(e+1). Bracket ≡1 modp, so v_p(K)=e.
For 1≤j<q, multiplier of C(n,j)b_j:
1−C(n−j,2q−j)−(1−C(n−q,q))C(n−j,q−j).
First two long binomials C(n−j,2q−j), C(n−q,q) ≡L−1 mod p^(e+1), last C(n−j,q−j)≡1 modp. Hence multiplier divisible p^(e+1).
For q<j<2q bracket 1−C(n−j,2q−j) divisible p^(e+1). Tail j=2q+s, 0<s<q has v_p C(n,j)=a+e−v_p(s)≥e+1.
Thus all non-leading coefficients of E have val≥e+1. Evaluate t=w2q actual unit witness, f(t)=f2q(t)=0. E(t)=−λ t^(n−q)f_q(t). Since v_p λ=e (C(n−q,q)≡L−1 mod p^(e+1)) and f_q(t) vanishes in residue (t and 1 equal residue), RHS valuation>e. LHS has unique leading minimum exactly e. Contradiction. Therefore this branch requires δ≥3q, for every e≥1. The opposite branch w_q nonunit can evade the last valuation comparison.

## Odd p, L≡1 mod p
If δ<3q and reduction has a nonzero residue class of mass q, use w_q=1. Single-subtraction constant has exact val e=v_p(L−1), C(n,2q) val e, scaled ratio modulo p ≡L(L−1)/(2p^e), later tails val≥e+1. Thus b2q≡2 modp, while f2q reduction X^(2q)−2X^q+b2q must have witness residue0 or1, requiring b2q=0 or1. Contradiction. This conclusion compatible with published stronger tables.

## Dyadic branch: audited unit-\(a_q\) case

The unit-coefficient branch is now proved in [dyadic_5q_over_2_lift_audit.md](dyadic_5q_over_2_lift_audit.md): if \(p=2\), \(q=2^a\), \(L=n/q\equiv3\pmod4\), \(2q\le\delta<5q/2\), and \(a_q=\binom nq b_q\) is a unit, the actual witnesses at indices \(q\) and \(2q\), together with the Newton-polygon bound \(v_2(w_{2q})\ge1/q\), force both \(v_2(b_{2q})=1\) and \(v_2(b_{2q})\ge2\), a contradiction. This is an all-degree p-adic argument, independent of the number of distinct roots.

The complementary branch in which \(a_q\) is nonunit and \(a_{2q}\) is the first unit coefficient remains unresolved. The proof also does not cover all \(2q\le\delta<3q\), nor the subsequent ranges \(\delta\ge3q\). No unrestricted solution is claimed.
