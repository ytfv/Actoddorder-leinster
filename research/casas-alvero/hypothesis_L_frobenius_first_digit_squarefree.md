# Frobenius first-digit obstruction to repeated factors

**Proved for integral polynomials of all degrees whose residue is a Frobenius power.** Not unrestricted Hypothesis L; general algebraic witness labels need not be over an unramified base.

Let P in Z_p[X] be monic, Pbar=Fbar^q, q=p^a>=p. Choose a monic integral lift F and set T=(P-F^q)/p. Changing F by pG changes F^q only by a multiple of p^2, so Tbar is independent of the lift. If r is an algebraic root of P of multiplicity t>=2, beta=r mod p, m=mult_beta(Fbar), and d=min(t,q), then mult_beta(Tbar)>=d. In particular gcd(Fbar,Tbar,Tbar')=1 certifies P squarefree, even though Pbar is inseparable.

Proof: r is integral. Let K=Q_p(r), K0 its maximal unramified subfield, e=[K:K0]. The e embeddings of K over K0 give e distinct conjugates of r, all reducing to beta (the residue fields of K and K0 agree), each with multiplicity t in P. Reduction of the corresponding monic product and the remaining integral linear factors gives qm>=et. Choose b in O_K0 lifting beta. Since v(p)=1 and v_K has value group (1/e)Z, v(r-b)>=1/e (also valid when r=b). The Hasse Taylor coefficients H_j F(b) are integral, and those with j<m have valuation >=1, since they lie in the unramified field and reduce to zero. Hence v(F(r))>=min(1,m/e)>=d/q.

For 0<=k<d expand H_k(F^q)(r) using (F(r)+sum_{j>=1}H_jF(r)z^j)^q. The term with l=0 positive-order factors occurs only for k=0 and has valuation >=d>=2. For 1<=l<=k<q group contributions by the choice of l factors; binom(q,l) is divisible by p, and the q-l constant factors give valuation >=(q-l)d/q>=1, because d(q-d+1)>=q. Every contribution has valuation >=2. Since H_kP(r)=0 for k<t, H_kT(r) has valuation >=1, so H_k Tbar(beta)=0 for every k<d. This proves the claim. Same argument works over a finite unramified extension of Q_p.

## Application to arbitrary binary higher-witness words
For witness labels 0,1 at derivative orders 2..n-1, normalize b_0=1, b_j=-sum_{i<j}binom(j,i)b_i for j in support T, zero otherwise, and P=sum binom(n,j)b_j X^(n-j)-B X, B=sum binom(n,j)b_j. Earlier integral-root filter gives n|B if a repeated root exists. For q=p^a exactly dividing n, Lucas makes Pbar a qth power Fbar^q. The above yields a noncircular higher-lift obstruction.

Independent exact SymPy reproduction: at n55,T={22,33,50}, earlier integrality-hostile example, p=5 and11 each give gcd(Fbar,Tbar,Tbar')=1. At n12,T={2,3,8}, p2 gcd=X^3+X, p3 gcd=1. At n20,T={2,4,10}, p2 gcd=X^5+X^4, p5 gcd=X^2. All three P are squarefree over Q. Thus the filter is not universal.

Specialist exact modular p² census (awaiting independent full replay): degree20, 10240 n|B binary words; p2 eliminates none, p5 eliminates6718, leaving3522. Degree24,39936 n|B words; p2 eliminates none, p3 eliminates14212, leaving25724.

Replay:
```python
import sympy as S
from math import comb
x=S.symbols("X")
for n,T in [(55,[22,33,50]),(12,[2,3,8]),(20,[2,4,10])]:
    b={0:1}
    for j in T: b[j]=-sum(comb(j,i)*v for i,v in b.items())
    B=sum(comb(n,j)*v for j,v in b.items())
    P=S.Poly(sum(comb(n,j)*v*x**(n-j) for j,v in b.items())-B*x,x)
    assert B%n==0
    for p,a in S.factorint(n).items():
        q=p**a
        assert all(int(P.nth(i))%p==0 for i in range(n+1) if i%q)
        F=S.Poly(sum((int(P.nth(i))%p)*x**(i//q) for i in range(0,n+1,q)),x)
        Tbar=S.Poly((P-F**q).exquo_ground(p),x,modulus=p)
        print(n,p,S.gcd(S.gcd(S.Poly(F,x,modulus=p),Tbar),Tbar.diff()).as_expr())
```
No claim of novelty relative to all p-adic literature. First-digit obstruction only, not full CA.

## Quantitative Newton-polygon contraction
At a root beta of Fbar of multiplicity m, write Q=qm and s=mult_beta(Tbar). Suppose 0<=s<Q/2. Then the total multiplicity of repeated roots of P in that residue cluster is at most s (so s=0 or 1 excludes repeated roots there).

Indeed in the unramified lift b of beta, every Taylor coefficient of F^q of order j<Q has valuation >=2: at least one factor must use a Taylor index less than m, hence has coefficient divisible by p. Group terms by multiplicity vector of indices. Every nonconstant multiplicity vector in the q-fold multinomial expansion has multinomial coefficient divisible by p, because (sum X_i)^q = sum X_i^q mod p. A constant vector with all q entries equal to the same low index instead gives valuation >=q. Thus P=F^q+pT has coefficient valuations >=2 at j<s, exactly1 at j=s, >=1 at s<j<Q, and 0 at j=Q. The Newton segment (s,1) to (Q,0) lies strictly below all earlier and intermediate points (since Q>2s); later coefficient valuations are nonnegative. It yields Q-s roots with v(r-b)=1/(Q-s). Every such root has ramification index over the unramified field divisible by Q-s, so a repeated root on this segment would account for at least 2(Q-s) conjugate roots on the same face, impossible. Hence every root on this segment is simple. The residue cluster contains Q roots counting multiplicity, and only s deeper roots remain, proving the claim. Equality Q=2s needs a separate argument; the preceding strict-segment proof does not cover it.


## Joint normalized derivative/inertia higher-digit obstruction
Assume additionally P'/n integral, with q=p^a exactly dividing n. This holds for integral binary witness candidates passing n|B. Write Q=P'/n (monic), and for a putative repeated root r of multiplicity t>=2 reducing to beta, let u=mult_beta(Qbar), m=mult_beta(Fbar). The e inertia embeddings supply e roots of P each of multiplicity t and e roots of Q each of multiplicity t-1. Thus
```
e <= E = min(floor(qm/t), floor(u/(t-1))).
```
If E=0 the root is impossible. Choose any integral lift b of beta in the maximal unramified subextension. Then v(r-b)>=1/E and v(F(r))>=min(1,m/E), by the previous Taylor argument. Since P(r)=0, v(T(r))>=q min(1,m/E)-1 for T=(P-F^q)/p.

Moreover T'=(P'-q F^(q-1)F')/p is divisible coefficientwise by p^(a-1). At any unramified b, Hasse coefficient T_j(b) satisfies v(T_j(b))>=max(0,a-1-v_p(j)) for j>=1 (since j T_j is a Taylor coefficient of T'). Thus
```
v(T(r)-T(b)) >= D = min_{0<=i<=a-1}(a-1-i+p^i/E).
```
Indeed for fixed v_p(j)=i the smallest possible j is p^i, and for i>=a-1 the lower bound is minimized at i=a-1. Since T(b) lies in an unramified extension, its finite valuation is integer. Therefore necessary:
```
v(T(b)) >= ceil(min(q min(1,m/E)-1, D)).
```
This holds for every choice of integral monic F lifting Fbar, not a claim that higher coefficients of T are invariant under changing F. It forces multiple digits when normalized derivative residue multiplicity is small; e.g. q=8, a=3,m=u=1,t=2 gives E=1,D=3, so v_2(T(b))>=3. This general joint obstruction complements the first-digit multiplicity and Newton contraction, with no assertion that every arbitrary word is excluded.


## Stronger Hensel factor degree bound (07:07)
Let Q=qm be residue cluster mass at beta, s=mult_beta(Tbar). If H monic integral occurs in P with multiplicity t>=2, use unramified Hensel factorization to isolate the factor H_beta with reduction Y^E, Y=X-b, E=mult_beta(Hbar). Then P=H_beta^t R with Rbar divisible by Y^(Q-Et). Write H_beta=Y^E+p h. Mod p²,
```
P = Y^(Et)R + p t Y^(E(t-1)) h R.
```
The first term has no coefficients below Et; the second divided by p has residue supported in orders >=Q-E, or vanishes if p divides t. From the earlier multinomial argument F^q has all coefficients below Q divisible by p². Therefore
```
s >= min(Et,Q-E), and if p|t then s>=Et.
```
(If Tbar is zero use s=infinity.) This bounds the full multiplicity of the reduction of an irreducible repeated factor, not just one local ramification index. For s<Q/2, E<=Q/t implies E<=s/t; if s>=Q/2 either E<=s/t or E>=Q-s. Same argument applies to any monic S with S² dividing P, taking t=2 and E=mult_beta(Sbar). **In characteristic 2 one always gets Sbar² dividing Tbar**, with no threshold s<Q/2. This yields a stronger total repeated-square-factor bound for dyadic cases. For general primes, use the stated alternatives, and the normalized derivative gives E(t-1)<=mult_beta((P'/n)bar). Factor Fbar over the finite residue field; at each irreducible residue factor the allowed exponents E are bounded integers, giving finite possibilities for the degree of repeated H. Intersect possible degree sets across all p|n. The higher-digit inequality applies with E as above since any local ramification index e<=E. This is an exact further obstruction, not universal elimination.


## All-digit coefficient restrictions
Hensel isolate the entire residue cluster G, monic degree Q with reduction Y^Q over an unramified lift b. If H_beta^t divides G and E=deg H_beta, write H_beta=Y^E+p h, G/H_beta^t=Y^(Q-Et)+p u. Expansion gives
```
G=sum_{l=0}^t binom(t,l)p^l Y^(E(t-l))h^l (Y^(Q-Et)+p u).
```
Thus its Taylor coefficient at i<Q has valuation at least the minimum of the following two finite sets (omit terms whose condition fails):
```
l+v_p binom(t,l),      for i>=Q-E l;
l+1+v_p binom(t,l),    for i>=E(t-l).
```
These bounds are nonincreasing with i, so are also lower bounds on corresponding Taylor coefficients of the full P=G times integral exterior factor. In particular for aggregate square S² with local degree E, at odd p every coefficient with i<min(E,Q-2E) has valuation >=3. At p=2 this improves to i<min(2E,Q-2E). Hence actual val2 low coefficients can reject candidate repeated-factor degrees even when first-digit tests survive. This expansion is exact for every t and every digit; coefficientwise lower bounds alone need not be sufficient for excluding all words. No universal termination proof.


## Simple normalized-derivative residue at a known root
General all-degree fact: let P monic integral, Q=P'/n integral, and beta=0 or1 an exact simple endpoint root of P. If beta is a simple root of Qbar at p, no repeated P-root reduces to beta for p=2 or p>=5 (also p=3 if v_p(r-beta)>1). Proof: simple Hensel root of Qbar has unique lift r in Z_p, so any algebraic Q-root reducing beta is this lift; Q'(r) unit. Since P(r)=P(beta)=0 and P'=nQ, with delta=r-beta nonzero and lambda=v_p(delta)>=1,
```
0=sum_{j>=2} (n/j) H_(j-1)Q(r) (-delta)^j.
```
Leading j2 term has valuation a-v_p(2)+2lambda, a=v_p(n). Higher terms >=a-v_p(j)+j lambda, strictly larger because (j-2)lambda+v_p(2)-v_p(j)>0 for j>=3 except p3,j3,lambda1. Unique least valuation gives contradiction. At that exceptional tie one needs extra Taylor information; the argument does not assert the p3 case. This result applies even if p does not divide n, and strengthens the first-digit residue degree sieve at the known endpoints 0,1.
