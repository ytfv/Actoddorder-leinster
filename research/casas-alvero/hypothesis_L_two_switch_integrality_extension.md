# More all-degree two-switch exclusions from integral normalized residual
Continuation of hypothesis_L_two_switch_arithmetic_families.md. No global Hyp L solution.

With a,b,a two-switch data 2≤k<m≤n−2, d=n−m, f monic integer as derived there, repeated root implies rational η=(n−1)c/K integral. Exact complementary sum:
η=(-1)^(m+1)(n−1) Σ_{j=0}^k (-1)^j C(m,j)/(n−j).
Multiplying by n D, D=lcm(n−2,...,n−k) (D=1 for k≤1), and reducing mod n proves n|D (j1 denominator cancels with n−1). Thus every exact prime power Q|n must divide some j=2..k, so if any Q>k impossible. For k=1 this gives the shorter proof of all one-break words. For k=2 impossible n≥5 (some prime-power factor exceeds2). This derivation assumes established coefficient formula and repeated-root integrality, no general CA assumption.

More generally n=NQ, Q=p^a exact part, p>N, m=M Q+r, 0≤r<Q, s=floor(k/Q)≤M≤N−1. Since η integral and n/(n−1) p-divisible, modulo p:
0= N Σ_{l=0}^s (-1)^l C(M,l)/(N−l).
Indeed if j not multiple Q then n/(n−j) has positive p valuation, while j=lQ gives N/(N−l) and Lucas C(m,lQ)≡C(M,l); signs unchanged since p odd. This rational sum is nonzero: using 1/(N−l)=∫_0^1 t^(N−l−1) dt, truncated polynomial Σ_{l≤s}(-1)^l C(M,l)(1/t)^l has fixed sign (−1)^s for 0<t<1. To see sign, expand at1; for j≤s<M, derivative is (−1)^s M^(fall j) C(M−j−1,s−j), all same nonzero sign; s=M full (1−1/t)^M.
Denominator divides D_N=lcm(1,...,N). Absolute integer numerator of N times the sum after multiplying D_N is at most N D_N 2^(N−1). Therefore if p>N D_N 2^(N−1), contradiction. For each fixed cofactor N this excludes ALL a,b,a words in degrees N p^a at sufficiently large primes, independent of block lengths. More precise factors can improve bound; no uniform cofactor N result.

## Generalizing prime-power middle length to m=LQ, Q exact p-part, k<d<p
For m=LQ, d=n−m, 2≤k<d<p, L coprime p, K=d C(n,m)≡d. In middle coefficients a_j only j=lQ and j=lQ+d survive mod p; latter divide binomial C(m,lQ+d) by m−lQ and cancel product term exactly, yielding signs as in prior proof. Thus
f̄=(X^d−1)(X^Q−1)^L+(-1)^L(1−X).
Repeated integral root v reduces to nonzero v≠1, with λ=(d−1)/d and
(1−v^Q)^L=1−λv, F_d(v)=(d−1)v^d−d v^(d−1)+1=0.
F_d=(X−1)^2 H_d, H_d=Σ_{j=0}^{d−2}(j+1)X^j. Every nontrivial v has degree≤d−2 over Fp. If L is divisible by lcm_{t=1}^{d−2}(p^t−1), the left side equals1, forcing v=0, contradiction. In other cases exact finite-field gcd gives effective exclusion, and each irreducible factor degree t imposes norm(1−v)^L=norm(1−λv). Not universal: for d=3,p=7,v=3, λ=3, L=3 satisfies 1−λv=6=(1−v^Q)^3 modulo7 (Q any 7-power). The integrality restriction k2 already separately excludes characteristic-zero lift in that case; no modular-only universal contradiction.

## Moderate ratio of outer and inner lengths, no prime-power restriction
Rissner–Windisch, [Absolute irreducibility of the binomial polynomials](https://arxiv.org/abs/2009.02322), Theorem 2 says a block of at least two consecutive composite integers with maximum >10 has some prime divisor greater than twice block length. Let K0=min(k,d−1), K0≥3, n−2>10 and 2(K0−1)≥max(k,d). Consider integers n−2,...,n−K0, length K0−1. If any is prime itself, it exceeds both k and d since n−j≥m+1 and d+1. If all composite, cited theorem gives prime p>2(K0−1)≥max(k,d) dividing some n−j, j∈[2,K0]. In η’s complementary sum p divides exactly one denominator n−j (all possible indices differ by at most k<p); n−1 unit. m=n−d, m modp=p+j−d≥j since j<d<p. Lucas therefore makes C(m,j) a p-unit. Unique denominator with negative valuation forces η nonintegral, impossible. Thus all two-switch a,b,a words with k<d≤2k−2 or d≤k≤2d−4 under stated small bounds excluded. General d/k far from1 still open. This is a direct consequence of cited prime-factor theorem and exact η criterion, not full Hyp L.
