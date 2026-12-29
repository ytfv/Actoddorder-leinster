# Degree p+1: support holes, prefix balances and ramification

**Status:** Specialist derivations mathematically audited for the basic hole identity; additional prefix/ramification constraints awaiting exhaustive independent formalization. The established two-hole lower bound itself is known (Castryck–Laterveer–Ounaïes, Theorem 2, arXiv:1208.5404); this is an alternative derivation and stronger structured filters, not a claim to prove the full conjecture.

For odd prime \(p\), \(n=p+1\), center at the centroid root and normalize the first-derivative common root to 1 after maximal-diameter p-adic normalization. Write \(f=\sum_{j=0}^n\binom nj c_j X^{n-j}\), \(c_0=1,c_1=c_n=0\). Hasse witness recurrence gives integral \(c_j\). Reduction is \(X(X^p-1)\), so centroid is singleton and every other root is integral congruent to 1. If \(c_m\ne0\), its degree-\(m\) derivative witness is nonzero and reduces to 1, giving
\[
c_m\equiv-\sum_{j<m}\binom mj c_j\pmod p.
\]
Eliminate \(c_p\) from its normalized Hasse equation evaluated at 1 and \(f(1)=0\) to get
\[
G=-1+\sum_{m=2}^{p-1}(-1)^m c_m/(m-1)=0 \quad\text{in }\mathbb F_p.
\]
Let \(H\subset\{2,\dots,p-1\}\) be exact holes (\(c_h=0\)). Binomial inversion gives
\[
c_m=(-1)^m(1-m+\sum_{h\in H,h\le m}\binom mh d_h),
\quad d_h=h-1-\sum_{j<h,j\in H}\binom hj d_j.
\]
From \(\sum_{m=h}^{p-1}\binom mh/(m-1)=(-1)^{h-1}/[h(h-1)]\),
\[
G=1+\sum_{h\in H}(-1)^{h-1}d_h/[h(h-1)].
\]
Zero holes gives \(G=1\); one hole h gives \(1+(-1)^{h-1}/h\ne0\) (the only possible residues h=1 or p−1 have wrong range or parity). For exactly two holes h<k:
\[
G=1+(-1)^{h-1}/h+(-1)^{k-1}/k-(-1)^{k-1}\binom{k-2}{h-2}/h.
\]
For h=2, this cannot be zero: \(G=(1-\epsilon_k)/2+\epsilon_k/k\), \(\epsilon_k=(-1)^{k-1}\). For h=3,k even, G=0 only k=p−3; for k odd, G=0 requires \(k^2-6k-3=0\), hence 3 a square modulo p (except degenerate p=3). Many other pairs survive first mod-p balance, e.g. p19 [3,16],[4,15],[8,10],[9,10].

If present coefficients form exactly one interval [s,t] within [2,p−1], recurrence gives \(c_m=(-1)^{m+s-1}\binom{m-1}{s-1}\) inside it and \(G=-1+(-1)^{s-1}\binom{t-1}{s-1}/(s-1)\). Neither initial interval s=2 nor terminal interval t=p−1 can pass. Middle intervals need deeper conditions.

## Prefix moments
Write nonzero roots as \(\beta_i=1+\epsilon_i\), including repetitions (p labels counted with multiplicity), \(S_j=\sum\beta_i^j,\ T_j=\sum\epsilon_i^j\). For \(1\le j<p\), \(v(S_j)\ge1,\ v(T_j)\ge1\) by Newton identities; for j≥2,
\(S_j/p\equiv-(-1)^j c_j/(j-1)\), and \(S_1=0\). Therefore for \(1\le k<p\)
\[
T_k/p\equiv(-1)^kL_k,\quad
L_k=1-\sum_{j=2}^k\binom kj c_j/(j-1)
=k\left[1+\sum_{h\in H,h\le k}(-1)^{h-1}d_h/[h(h-1)]\right].
\]
The last equality uses \(\sum_{j=h}^k(-1)^j\binom kj\binom jh/(j-1)=(-1)^h k/[h(h-1)]\). Denote bracket by \(G_{\rm prefix}(k)\). The elementary coefficients \(E_k=e_k(\epsilon)\) all have valuation≥1 for k≤p−1; \(v(E_k)=1\) exactly when this prefix is nonzero by Newton and division by k. Let \(L\) be the largest such index.

Let \(\delta=\min_{\epsilon_i\ne0}v(\epsilon_i)\). A nonzero moment \(T_L\) of valuation1 gives \(\delta\le1/L\). Among the roots attaining δ, scale by a root of that depth. For each k with \(k\delta<1\), \(k\le p-1\), their normalized residue power sum vanishes; Vandermonde and nonzero multiplicities mod p force at least \(\lceil1/\delta\rceil\) distinct directions (all multiplicities total <p since the first-derivative witness1 is repeated). Hence if \(M_1\) is multiplicity at 1 and \(r\) total distinct root labels,
\[
L\le p-M_1,\quad r\ge L+2,\quad e_p\ge L,
\]
where \(e_p\) is the ramification index of a splitting field. Every k>p−M1 has zero prefix; holes \(h>p-M_1+1\) must therefore have \(d_h=0\) (no effective jump). If \(L=p-M_1\), the shifted cluster polynomial after removing its zero roots has a single Newton slope 1/L and leading residual binomial of degree L<p; all the remaining p−M1 roots are simple, and their leading normalized directions are a scaled full set of L-th roots of unity. This produces a concrete higher-lift target even for nearly squarefree original profiles.


## A genuinely higher-order exclusion in an infinite degree family

The fixed hole pattern \(\{2,3,6\}\) has \(d_2=1,d_3=-1,d_6=10\), giving exact rational first-order cancellation \(G=1-1/2-1/6-1/3=0\) for every prime \(p\ge7\), with last nonzero prefix \(L=5\). Thus first-order congruences alone cannot rule it out.

The maximal permitted repeated-root multiplicity \(M_1=p-5\) is nevertheless impossible for this hole pattern in every degree \(p+1\), \(p\ge7\). In that branch the shifted cluster quotient is Eisenstein of degree 5, so exactly five other unit roots are all at valuation-distance \(1/5\) from 1. Set \(u=w_4,v=w_5\), the common-root witnesses in normalized derivative degrees 4,5. Recurrence gives \(c_4=-u^4,c_5=5u^4v-v^5\). The holes are exactly 2,3,6, and the multiplicity at 1 implies \(D_m(1)=0\) for all \(m\ge7\). Taylor at 1 and \(f(0)=0\) imply
\[
0=\sum_{m=0}^6(-1)^m\binom{p+1}mD_m(1).
\]
Substitute \(D_m(1)=1+\binom m4 c_4+\binom m5 c_5\) and divide by the nonzero \(\binom{p+1}4(p-5)\). The exact equation is
\[
F(u,v)=\frac{(p-3)(p-4)}{30(p+1)}
-\frac{p-4}{2}u^4+\frac{p-3}{5}(5u^4v-v^5)=0.
\]
At \(u=v=1\), \(F(1,1)=p(p-1)/(3(p+1))\), valuation 1. The \(u\)-partial at (1,1) is \(2p-4\), a p-unit, while the \(v\)-partial vanishes exactly. If \(u\ne1\), its linear term has unique minimum valuation \(1/5\), contradiction, since all remaining terms have valuation at least \(2/5\). Thus \(u=1\). If \(v\ne1\), the quadratic coefficient in \(v-1\) is \(-2(p-3)\), a unit, giving unique minimum valuation \(2/5\), contradiction. So \(u=v=1\), but the exact \(F(1,1)\ne0\). This verifies a nontrivial higher-lift obstruction in the maximal-M1 branch. Other multiplicities below \(p-5\) remain open for this support.



## Exact first-scale structure and deeper residual descent

For holes \(\{2,3,6\}\), let \(Q(y)=\prod_{p\text{ unit roots}}\bigl(y-(\beta_i-1)\bigr)\), so \(f(1+y)=(1+y)Q(y)\). Write \(a_k=(-1)^k E_k\) for Q coefficients, \(b_m=\binom nm D_m(1)=a_m+a_{m-1}\) for f coefficients, with outside indices set to zero. Root 1 is repeated, so \(a_p=a_{p-1}=0\). For \(m\ge7\), integral recurrence around the witness at \(w_m\) gives
\[
v(D_m(1))\ge(m-6)\delta,\quad
a_k=\sum_{m=k+1}^{p-1}(-1)^{m-k-1}b_m,\quad
v(a_k)\ge1+(k-5)\delta\quad(6\le k\le p-2).
\]
For \(k\le5\), \(v(a_k)\ge1\), and \(v(a_5)=1\) by the prefix identity. If \(\delta<1/5\), all \(a_k\) have valuation strictly greater than \(k\delta\), contradicting the existence of a root at that minimum valuation by rescaling. Hence \(\delta=1/5\). The Newton face has horizontal length exactly 5 (coefficients beyond 5 have valuation above their first-face comparison: the strict version follows because \(v(a_k)>k/5\), see terminal-witness argument and Newton residual); five minimal roots are simple and have scaled \(\mu_5\) directions. This step requires the prefix coefficients beyond 5 to have \(v(a_k)>1\), and the exact maximal face must be checked: the prior nonstrict lower bound alone allows equality \(v(a_k)=k/5\) for \(k>5\). Retain this caution until the full strict-face argument is independently reconstructed.

If exactly five minimal roots are established, then \(v(D_m(1))>(m-6)/5\) for m≥7. In the Taylor identity for \(D_m(w_m)=0\), if \(w_m-1\) attained \(1/5\), the \(j=6\) term \(\binom m6D_6(1)(w_m-1)^{m-6}\) is the sole minimum, contradiction. Therefore every terminal witness is deeper.

In that case write \(Q=P_5 R\), five minimal factors and degree \(d=p-5\) deeper factors. If \(R\ne y^d\), choose \(\alpha\) the minimum finite valuation of deeper roots and a scale \(\pi\) of valuation \(\alpha\). Then
\[
S(z)=f(1+\pi z)/(P_5(0)\pi^d)
=(1+\pi z)\frac{P_5(\pi z)}{P_5(0)}\frac{R(\pi z)}{\pi^d}
\]
is integral and reduces to the monic degree-d deeper factor. The first two factors reduce to 1. For each derivative order \(j=1,\ldots,d-1\), its original common witness \(w_{n-j}\) is deeper, so affine scaling and reduction preserve the Hasse incidence. The reduction is nonmonomial (root0 from the repeated witness1, and a nonzero unit root from the minimal deeper distance). Thus \(p\) is a bad characteristic for degree \(p-5\). This does not give a contradiction on its own: e.g. in characteristic 19, degree14 \(X^{14}-X^8\) is Hasse-CA since \(\binom{14}{6}=1\) mod19, and similarly other bad primes exist.

Conditional on the strict-face step, this argument generalizes to largest hole h<p with \(L=h-1\), nonzero prefix at h−1 and zero prefix at h. The terminal run gives the same backward valuation estimate; the small cluster degree becomes p−L. If no deeper distinct root remains, the total root-label count is bounded by L+2, and effective bounded-root finiteness excludes all sufficiently large p with fixed L. Otherwise the deeper reduction supplies a nonmonomial degree p−L model in characteristic p. These are structural reductions, not an unrestricted proof.



## Hostile audit: strict first-face inference is false without further conditions

At \(\delta=1/L\) the first residual polynomial may be \(\bar Q=Z^p+A R\) with \(\deg R=p-L=d\), not necessarily the binomial with only L minimal roots. Terminal witnesses require \(\bar Q\) and \(H_jR\) to share a root for \(1\le j<d\); the missing derivative \(j=d\) corresponds to the hole. These conditions alone do not force \(R\) monomial. For \(1\le k<d\) with \(\binom dk\ne1\bmod p\), choose \(z\ne0\) satisfying \(z^L=A(\binom dk-1)\), and \(B=-A\binom dk z^{d-k}\). Then \(\bar Q=Z^p+AZ^d+BZ^k\) passes the terminal face tests: zero for \(j\ne k\), z for \(j=k\). In particular p=19,L=5,d=14,k=2 gives \(A=1/3,\ z^5=14A,\ B=-15Az^{12}\), extra nonzero face coefficient at index17. The low witness directions can be zero in the first-order relation. This is an exact counterexample to using the first-face constraints to infer strictness, not a characteristic-zero CA counterexample. Withdraw any unconditional claim of exactly L minimal roots and deeper descent except in the independently established maximal-M1 binomial branch. Further higher-order and low-witness equations are required.
