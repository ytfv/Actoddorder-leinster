#!/usr/bin/env python3
"""Independent exact F_19^6/F_19^2 audit of case C with r=d/e=1."""
from itertools import product
import random
P=19;D=6;MOD=(9,12,16,5,15,13,1);Q=P**D
Z=(0,)*D;O=(1,)+(0,)*(D-1)
def add(a,b):return tuple((x+y)%P for x,y in zip(a,b))
def neg(a):return tuple((-x)%P for x in a)
def sub(a,b):return add(a,neg(b))
def scale(a,k):return tuple(k*x%P for x in a)
def cst(k):return (k%P,)+(0,)*(D-1)
def cst(value):return (value%P,)+(0,)*(D-1)
def mul(a,b):
 c=[0]*(2*D-1)
 for i,x in enumerate(a):
  if x:
   for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%P
 for k in range(2*D-2,D-1,-1):
  q=c[k]
  if q:
   for j in range(D):c[k-D+j]=(c[k-D+j]-q*MOD[j])%P
 return tuple(c[:D])
def power(a,n):
 r=O
 while n:
  if n&1:r=mul(r,a)
  a=mul(a,a);n>>=1
 return r
def inv(a):assert a!=Z;return power(a,Q-2)
def trim(f):
 while f and f[-1]==Z:f.pop()
 return f
def padd(f,g):return trim([add(f[i] if i<len(f) else Z,g[i] if i<len(g) else Z) for i in range(max(len(f),len(g)))])
def psub(f,g):return padd(f,[neg(x) for x in g])
def pmul(f,g):
 if not f or not g:return []
 h=[Z]*(len(f)+len(g)-1)
 for i,x in enumerate(f):
  for j,y in enumerate(g):h[i+j]=add(h[i+j],mul(x,y))
 return trim(h)
def pscale(f,c):return trim([mul(x,c) for x in f])
def pdivrem(f,g):
 f,g=trim(f[:]),trim(g[:]);q=[Z]*max(0,len(f)-len(g)+1);ig=inv(g[-1])
 while len(f)>=len(g):
  k=len(f)-len(g);t=mul(f[-1],ig);q[k]=t
  for j,x in enumerate(g):f[j+k]=sub(f[j+k],mul(t,x))
  f=trim(f)
 return trim(q),f
def pgcd(f,g):
 f,g=trim(f),trim(g)
 while g:f,g=g,pdivrem(f,g)[1]
 if f:
  iv=inv(f[-1]);f=[mul(x,iv) for x in f]
 return f
def pmod(f,m):return pdivrem(f,m)[1]
def ppowmod(f,n,m):
 r=[O]
 while n:
  if n&1:r=pmod(pmul(r,f),m)
  f=pmod(pmul(f,f),m);n>>=1
 return r
def peval(f,x):
 r=Z
 for c in reversed(f):r=add(mul(r,x),c)
 return r
def pderiv(f):return trim([scale(f[i],i) for i in range(1,len(f))])
def split_linear(f,rng):
 f=trim(f[:])
 if len(f)==2:return [neg(mul(f[0],inv(f[1])))]
 n=len(f)-1
 for _ in range(200):
  h=trim([tuple(rng.randrange(P) for _ in range(D)) for _ in range(n)])
  g=pgcd(f,h)
  if 1<len(g)<len(f):
   q,_=pdivrem(f,g);return split_linear(g,rng)+split_linear(q,rng)
  hp=ppowmod(h,(Q-1)//2,f)
  g=pgcd(f,psub(hp,[O]))
  if 1<len(g)<len(f):
   q,_=pdivrem(f,g);return split_linear(g,rng)+split_linear(q,rng)
 raise RuntimeError("Cantor-Zassenhaus split failed")
def base_mul(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%P
 while c and c[-1]==0:c.pop()
 return c

def main():
 # Rabin irreducibility of the degree-six field modulus.
 def bt(a):
  while a and a[-1]%P==0:a.pop()
  return [x%P for x in a]
 def bm(a,b):
  c=[0]*(len(a)+len(b)-1)
  for i,x in enumerate(a):
   for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%P
  return bt(c)
 def br(a,b):
  a,b=bt(a[:]),bt(b[:]);iv=pow(b[-1],P-2,P)
  while len(a)>=len(b):
   k=len(a)-len(b);t=a[-1]*iv%P
   for j,y in enumerate(b):a[j+k]=(a[j+k]-t*y)%P
   a=bt(a)
  return a
 def bg(a,b):
  while b:a,b=b,br(a,b)
  if a:
   iv=pow(a[-1],P-2,P);a=[x*iv%P for x in a]
  return a
 def bp(a,n,m):
  r=[1]
  while n:
   if n&1:r=br(bm(r,a),m)
   a=br(bm(a,a),m);n>>=1
  return r
 xpoly=[0,1]
 assert bp(xpoly,P**6,list(MOD))==xpoly
 def bsub(a,b):
  return bt([(a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0)
             for i in range(max(len(a),len(b)))])
 for k in (3,2):
  diff=br(bsub(bp(xpoly,P**k,list(MOD)),xpoly),list(MOD))
  assert len(bg(diff,list(MOD)))==1

 # P0=4Z^17+5Z^2-Z+11; squarefree radical has degree 15.
 facs=[[18,1],[10,1],[6,1],[1,3,16,1],[8,3,16,1],[9,12,16,5,15,13,1]]
 sf=[1]
 for f in facs:sf=bm(sf,f)
 assert len(sf)==16
 P0=[(11,)+(0,)*(D-1),(18,)+(0,)*(D-1),(5,)+(0,)*(D-1)]+[Z]*14+[(4,)+(0,)*(D-1)]
 mult=[18,1]
 for f in [[10,1],[6,1]]:mult=bm(mult,bm(f,f))
 for f in facs[3:]:mult=bm(mult,f)
 assert [4*x%P for x in mult]==[11,18,5]+[0]*14+[4]

 roots=split_linear([(x,)+(0,)*(D-1) for x in sf],random.Random(0xC45A5))
 assert len(roots)==15 and len(set(roots))==15
 assert all(peval(P0,r)==Z for r in roots)
 r1=(1,)+(0,)*(D-1);r9=(9,)+(0,)*(D-1);r13=(13,)+(0,)*(D-1)
 assert {r1,r9,r13}.issubset(set(roots))
 der=pderiv(P0);der2=pderiv(der)
 assert peval(der,r9)==Z and peval(der,r13)==Z
 assert peval(der2,r9)!=Z and peval(der2,r13)!=Z

 choices=[Z]+roots;tuples=[]
 for a,b,c in product(choices,repeat=3):
  if sub(sub(scale(a,4),scale(b,2)),c)==r1:tuples.append((a,b,c))
 assert len(tuples)==16
 repeated=[(Z,r9,Z),(r9,r13,r9),(r13,Z,r13)]
 assert all(t in tuples for t in repeated)
 simple=[t for t in tuples if t not in repeated]
 assert len(simple)==13

 def p1poly(a,b,c):
  B4=add(add(scale(a,6),scale(b,4)),scale(c,12))
  A=[(6,)+(0,)*(D-1),(15,)+(0,)*(D-1),O]
  B=[O,(9,)+(0,)*(D-1),Z,O]
  z17=[Z]*17+[O]
  return padd(padd(pscale(psub(A,pscale(z17,cst(3))),B4),
                   pscale(psub(B,pscale(z17,cst(11))),cst(4))),
               pscale(pmul(z17,[(18,)+(0,)*(D-1),O]),cst(4)))
 def p2poly(a,b,c):
  B4=add(add(scale(a,6),scale(b,4)),scale(c,12))
  B5=add(add(scale(a,16),scale(b,13)),scale(c,3))
  B=[O,(9,)+(0,)*(D-1),Z,O]
  C=[(7,)+(0,)*(D-1),(18,)+(0,)*(D-1),Z,Z,O]
  z17=[Z]*17+[O]
  coeff=add(add(scale(B4,-3),cst(-44)),cst(15))
  return padd(padd(pscale(psub(B,pscale(z17,cst(11))),B5),
                   pscale(psub(C,pscale(z17,cst(7))),cst(11))),
               pscale(pmul(z17,[(18,)+(0,)*(D-1),O]),coeff))
 def G2(a,b,c):
  out=add(scale(mul(a,a),2),scale(mul(a,b),13))
  out=add(out,scale(mul(a,c),7));out=add(out,scale(mul(b,c),3))
  out=add(out,scale(a,14));out=add(out,scale(b,3));out=add(out,scale(c,9))
  return add(out,cst(6))
 # The all-one simple tuple is excluded by the independent two-value obstruction.
 simple_nontrivial=[t for t in simple if t!=(O,O,O)]
 assert len(simple_nontrivial)==12
 for a,b,c in simple_nontrivial:
  p1=p1poly(a,b,c);res=Z
  for x,E in zip((a,b,c),(4,17,18)):
   if x==Z:continue
   dp=peval(der,x);assert dp!=Z
   delta=neg(mul(peval(p1,x),inv(dp)))
   res=add(res,scale(delta,E))
  assert add(res,G2(a,b,c))!=Z,(a,b,c)

 # Repeated-root correction quadratics, recomputed from P0,P1,P2.
 def baseval(x):return x[0] if all(v==0 for v in x[1:]) else None
 expected={(Z,r9,Z):{9:(6,13,4)},(r9,r13,r9):{9:(15,13,4),13:(2,9,6)},
           (r13,Z,r13):{13:(12,9,6)}}
 for pat,root_coeffs in expected.items():
  a,b,c=pat;p1=p1poly(a,b,c);p2=p2poly(a,b,c)
  for x in pat:
   if x not in (r9,r13):continue
   coeffs=(baseval(peval(p2,x)),baseval(peval(pderiv(p1),x)),baseval(scale(peval(der2,x),10)))
   assert coeffs==root_coeffs[9 if x==r9 else 13],(pat,x,coeffs)
 # G_quad values at the repeated patterns are 14,3,2.
 assert [baseval(G2(*t)) for t in repeated]==[14,3,2]

 # Corrections lie in F_19^2=F_19[w]/(w^2+6w+14).
 Z2=(0,0)
 def add2(x,y):return ((x[0]+y[0])%P,(x[1]+y[1])%P)
 def mul2(x,y):return ((x[0]*y[0]-14*x[1]*y[1])%P,(x[0]*y[1]+x[1]*y[0]-6*x[1]*y[1])%P)
 def qroots(co):
  ans=[]
  for i in range(P):
   for j in range(P):
    x=(i,j);v=Z2
    for k in reversed(co):v=add2(mul2(v,x),(k,0))
    if v==Z2:ans.append(x)
  return ans
 roots9=qroots((6,13,4));roots13a=qroots((2,9,6));roots13b=qroots((12,9,6))
 assert len(roots9)==len(roots13a)==len(roots13b)==2
 # Pattern (0,9,0): -2 V_b+14=0.
 assert not any(((-2*x[0]+14)%P,(-2*x[1])%P)==Z2 for x in roots9)
 # Pattern (9,13,9): 4 V_a-2 V_b-V_c+3=0.
 assert not any(((4*x[0]-2*y[0]-z[0]+3)%P,(4*x[1]-2*y[1]-z[1])%P)==Z2
                for x in roots9 for y in roots13a for z in roots9)
 # Pattern (13,0,13): 4 V_a-V_c+2=0.
 assert not any(((4*x[0]-z[0]+2)%P,(4*x[1]-z[1])%P)==Z2
                for x in roots13b for z in roots13b)
 print("Case C r=1: 15 simple-radical roots; 16 first-order tuples.")
 print("12 nontrivial simple-root tuples fail second order; (1,1,1) is two-value excluded.")
 print("All three repeated-root patterns fail their exact F_19^2 correction equations.")
if __name__=="__main__":main()
