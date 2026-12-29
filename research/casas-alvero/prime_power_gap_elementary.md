# Elementary proof of δ≥2q (05:39 UTC)

Independently rediscovered known lower bound from Jandhyala's December 2026 Theorem A; no novelty claim.

Let n=Lq, q=p^a, p∤L, L>1. Translate maximum-multiplicity root to zero; f=X^(n−δ)Q and Q monic degree δ with nonzero constant. Algebraize and normalize p-adically so all roots integral and one nonzero root unit. Write a_j=binom(n,j)b_j. Normalized derivatives sum_{i=0}^j binom(j,i)b_i X^(j−i), b0=1. Integral chosen witnesses imply b_j integral by triangular induction. Suppose q≤δ<2q. Lucas gives reduced Q=X^δ+a_q X^(δ−q); a_q unit. Top-degree-q reduced derivative X^q+b_q has unit witness w_q; scale w_q=1.
Subtract binom(n,q)f_q(1) from f(1)=0 using normalized f_q:
0=1−binom(n,q)+sum_{1≤j<q} binom(n,j)[1−binom(n−j,q−j)]b_j+sum_{q<j≤δ}binom(n,j)b_j.
Set e=v_p(L−1). binom(n,q)=L prod_{h=1}^{q−1}(1+(L−1)q/h)≡L mod p^(e+1), so constant valuation e. For j<q, binom(n−j,q−j)=prod_{h=1}^{q−j}(1+(L−1)q/h)≡1 mod p^(e+1), coefficient valuation≥e+1. For j=q+s, 0<s<q, binom(n,q+s)/binom(n,q)=prod_{h=0}^{s−1}((L−1)q−h)/prod_{h=1}^s(q+h), valuation a+e+v_p((s−1)!)-v_p(s!)=a+e−v_p(s)≥e+1. Each other term valuation≥e+1, contradiction. δ<q was already excluded by triangular Lucas induction; prime-power degree impossible. Thus δ≥2q for every exact prime power q of non-prime-power n.

The proof no longer works directly for δ≥2q because a_(2q) can compete with the constant. Need universal upper bound δ<2q or new cancellation extending all the way to δ≥n. Full CA unresolved.
