# Cofactor residue three: sixfold deficiency bound
Independently reproduced 192 symbolic resultants with integer coefficients; specialist used separate Bareiss determinant. Uses exact necessary equations (3),(4), Lemma3.1, at https://hexagonmath.org/pdf/2612.04894v1. No literature novelty assertion.

Let n=mQ, Q=p^a exact, p≥7, m≡3 modp,m>3. Any CA counterexample has δ≥6Q provided p outside
{7,11,13,17,19,29,31,37,41,43,47,67,83,103,107,109,137,157,179,227,241,251,307,313,349,479,499,661,719,823,1031,1753,2113,2341,2677,8543,8867,9859,13043,39199,60661}.
In particular p>60661 suffices.
Assume δ<6Q, hence L≤5<p. Reduced H=(X−1)(X−x)(X−y), nonzero x,y allowed to repeat. A=[1,B,C,D], B=−(1+x+y)/3,C=(x+y+xy)/3,D=−xy, normalized top3 witness1. A3≠0 by existing lower-support classification for r=3. Top1 witness is 0,1,x,y, so after swapping x,y, y=−1−x,2−x,2x−1. For each branch top2 witness u and top4,5 witnesses v,w each from {0,1,x,y}. Set Q2=u²+2Bu+C. A4=−(v⁴+4Bv³+6Cv²+4Dv); A5=−(w⁵+5Bw⁴+10Cw³+10Dw²+5A4w). Extra digit S=B+(5/2)C+(11/6)D+(1/4)A4−(1/20)A5=0. Pad missing indices with zero witnesses.
192 combinations. Clear denominators (only2,3,5), take primitive parts while recording content prime factors; strip x and y factors from Q2, permitted because x,y nonzero. Every resultant_X(Q2,S) nonzero over Q, max absolute value1776034; union of prime factors of contents+resultants is exactly list above outside 2,3,5. For p outside it no common solution. This is stronger than the published residue-three bound but no entire degree or unrestricted solution.

Independent reproduction:
```python
from sympy import *
X=symbols('x')
bad=set(); maximum=0; zero=[]; count=0
def prim(poly):
 p=Poly(poly,X,domain=QQ).clear_denoms()[1]
 c,q=p.primitive()
 if c: bad.update(factorint(abs(int(c))).keys())
 return q
for Y in [-1-X,2-X,2*X-1]:
 B=-(1+X+Y)/3; C=(X+Y+X*Y)/3; D=-X*Y
 for u in [0,1,X,Y]:
  Q=prim(expand(u*u+2*B*u+C))
  for f in [Poly(X,X),Poly(Y,X)]:
   while Q.degree()>0 and Q.rem(f).is_zero: Q=Q.exquo(f)
  for v in [0,1,X,Y]:
   A4=expand(-(v**4+4*B*v**3+6*C*v**2+4*D*v))
   for w in [0,1,X,Y]:
    A5=expand(-(w**5+5*B*w**4+10*C*w**3+10*D*w**2+5*A4*w))
    P=prim(expand(B+Rational(5,2)*C+Rational(11,6)*D+A4/4-A5/20))
    res=resultant(Q,P,X)
    count+=1
    if not res: zero.append((Y,u,v,w))
    else:
     maximum=max(maximum,abs(int(res)));bad.update(factorint(abs(int(res))).keys())
print(count,'zero',zero,'max',maximum,'bad',sorted(p for p in bad if p>=7))
```
