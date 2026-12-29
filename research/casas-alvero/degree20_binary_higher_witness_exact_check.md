# Degree20 binary higher-witness word verification (06:21 UTC)
All 131072 words independently verified excluded by exact integer recurrence and modular gcd. This is an independent restricted verification, **not a novelty claim**: [arXiv:1806.09561](https://arxiv.org/abs/1806.09561) already reports degree20 exclusion with three recycled roots.

Suppose all derivative orders2..19 of monic degree20 f are witnessed at two distinct roots. Normalize centroid0, other witness1. (Centroid is one of these witnesses since order19). Then a0=1,a1=0 (top coefficients); for each h=2..18 the witness of degree h (Hasse index20−h) is either0 or1. If 0, a_h=0, if1, a_h=−Σ_{j<h} C(20−j,h−j)a_j. Last a19=B=−Σ_{j≤18}a_j from f(1)=0; a20=0. Hence f monic integer. Inductively b_h=a_h/C(20,h) integral for h≤18 using binomial identity C(20,j)C(20−j,h−j)=C(20,h)C(h,j). Accordingly f'/20 has integral nonconstant coefficients and constant B/20. Any repeated root α of f is algebraic integer; evaluating f'/20(α)=0 implies B/20 is an algebraic integer, so 20|B. This necessity works across all degrees for binary high-witness words.

Exact independent implementations (Number modular arithmetic with values well under safe integer bound; separate independent BigInt arithmetic) enumerated all 2^17=131072 words. Among these 10240 satisfy 20|B, no B=0. At p=23, gcd(f mod p,f' mod p)=1 in 9018 cases; of remaining p29 certifies1127, p31 certifies85, p37 certifies10. No survivor. A monic integer polynomial squarefree modulo any prime is squarefree over Qbar, so no repeated root. Thus no degree20 candidate under this witness restriction.

Reproduce using exact integer Python pseudocode:
```python
from math import comb
def coefficients(mask,n,p):
 a=[1]+[0]*n
 for h in range(2,n-1):
  if mask>>(h-2)&1:
   a[h]=-sum(comb(n-j,h-j)*a[j] for j in range(h))%p
 a[n-1]=-sum(a[:n-1])%p
 return a
def degree_gcd(a,b,p):
 def trim(a):
  while a and a[-1]%p==0: a.pop()
  return a
 a,b=trim(a),trim(b)
 while b:
  r=a[:]; inv=pow(b[-1],-1,p)
  while len(r)>=len(b):
   q=r[-1]*inv%p; j=len(r)-len(b)
   for i,x in enumerate(b):r[i+j]=(r[i+j]-q*x)%p
   trim(r)
  a,b=b,r
 return len(a)-1
n=20; counts=[0]*4; survivors=[]; active=0
for mask in range(1<<(n-3)):
 if coefficients(mask,n,n)[n-1]:continue
 active+=1
 for j,p in enumerate([23,29,31,37]):
  a=coefficients(mask,n,p)[::-1]
  b=[(i+1)*a[i+1]%p for i in range(n)]
  if degree_gcd(a,b,p)==0: counts[j]+=1;break
 else: survivors.append(mask)
assert active==10240 and counts==[9018,1127,85,10] and not survivors
```
This is not an all-degree proof. To close Hypothesis L generally, need uniform squarefreeness or general witness exclusions beyond finite masks.
