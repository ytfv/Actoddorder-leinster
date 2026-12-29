from math import comb
from itertools import combinations
N=20; p=19
W=lambda m:(comb(20,m)-20*comb(19,m))//19

def c_at1(U):
 c={0:1}
 for m in U:c[m]=-sum(comb(m,j)*v for j,v in c.items())
 return c
def G0(U):return -1+sum(W(m)*v for m,v in c_at1(U).items() if m)
V=[]; counts=0
for U in combinations(range(2,19),4):
 S=set(U)|{19}
 if not (S&{4,16}) or not (10 in S or {5,15}<=S) or not (S&{3,17} or {2,18}<=S):continue
 counts+=1
 if G0(U)%19==0:V.append(U)
assert counts==58
assert V==[(3,4,10,18),(3,10,16,17),(4,5,10,17),(4,10,12,17),(8,10,16,17)]
# The all-witnesses-equal-1 assignment is impossible: f(1)/19 is G0(U),
# and the five exact values below are all nonzero integers.
assert [G0(U) for U in V]==[-178809570,-947078560,-1792106068,-8789611660,-336850240]

def taylor(U,labels):
 d=max(labels); zero=(0,)*d
 def cons(x):return {zero:x} if x else {}
 def add(f,g,k=1):
  h=f.copy()
  for e,v in g.items():h[e]=h.get(e,0)+k*v
  return {e:v for e,v in h.items() if v}
 def mul(f,g):
  h={}
  for e,v in f.items():
   for a,w in g.items():
    b=tuple(x+y for x,y in zip(e,a))
    if sum(b)<=2:h[b]=h.get(b,0)+v*w
  return {e:v for e,v in h.items() if v}
 def pw(f,k):
  h=cons(1)
  for _ in range(k):h=mul(h,f)
  return h
 c={0:cons(1)}; G=cons(-1); H=cons(comb(20,2)//19); J=cons(comb(20,3)//19)
 for m,l in zip(U,labels):
  r=cons(1)
  if l:r[tuple(int(i==l-1) for i in range(d))]=1
  h={}
  for j,v in c.items():h=add(h,mul(v,pw(r,m-j)),-comb(m,j))
  c[m]=h; G=add(G,h,W(m)); H=add(H,h,comb(20,m)*comb(20-m,2)//19); J=add(J,h,comb(20,m)*comb(20-m,3)//19)
 return G,H,J
mods=lambda h:{e:v%19 for e,v in h.items() if v%19}
for U,grad,h2 in zip(V[:3],[(4,0,17,17),(15,9,4,0),(8,0,13,11)],[0,14,16]):
 G,H,J=taylor(U,[1,2,3,4]); assert tuple(G.get(tuple(int(i==j) for i in range(4)),0)%19 for j in range(4))==grad
 assert H.get((0,0,0,0),0)%19==h2
 if U==V[0]:
  assert H.get((0,0,0,0),0)==0 and J.get((0,0,0,0),0)%19==12
  assert mods(H)=={(0,0,0,1):2,(0,0,0,2):1,(1,0,0,1):12,(0,0,1,1):1}
  assert G.get((0,2,0,0),0)%19==5
assert mods(taylor(V[0],[1,2,1,1])[0])=={(2,0):7,(1,1):9,(0,2):5}
assert mods(taylor(V[1],[1,0,1,2])[0])=={(2,0):12,(1,1):14,(0,2):12}
assert mods(taylor(V[2],[1,2,0,1])[0])=={(2,0):2}

def trim(a):
 while a and a[-1]==0:a.pop()
 return a
def rem(a,b,p):
 a=trim([x%p for x in a]);b=trim([x%p for x in b]); inv=pow(b[-1],-1,p)
 while len(a)>=len(b):
  k=len(a)-len(b);t=a[-1]*inv%p
  for i,x in enumerate(b):a[i+k]=(a[i+k]-t*x)%p
  trim(a)
 return a
def gcd(a,b,p):
 a=trim([x%p for x in a]);b=trim([x%p for x in b])
 while b:a,b=b,rem(a,b,p)
 return [x*pow(a[-1],-1,p)%p for x in a] if a else []
F=[-1]+[0]*16+[1]
for a,b,c in [(15,9,4),(8,13,11)]:
 J=[comb(17,k)*a**(17-k)*b**k for k in range(18)];J[0]+=c**17
 assert gcd(F,J,19)==[1]
P=[2,12]+[0]*15+[5];J=[5*comb(17,k)*2**k*(-1)**(17-k) for k in range(18)];J[0]+=-10;J[1]+=24
assert gcd(P,J,19)==[18,1] and gcd(P,[7,9,5],19)==[1]
assert pow(2,16,19)!=1
assert (5*pow(10,17,19)+12*10+2)%19!=0
# Restricted two-value lemma: each selected witness is 1+t and every
# unselected witness is exactly 1. The m=19 witness is forced to be 1 by
# normalization and is deliberately unselected. Thus the two required root
# equations are f(1)=0 and f(1+t)=0 (not f(t)=0). This is a restricted
# lemma, not an exhaustive search over independent witness lifts.
def add1(a,b,k=1,s=0):
 h=a+[0]*max(0,len(b)+s-len(a))
 for i,v in enumerate(b):h[i+s]+=k*v
 return trim(h)
checked=0
certificate_primes={1009:0,101:0}
for U in V:
 S=U+(19,)
 for mask in range(1,16):
  C={0:[1]}
  for i,m in enumerate(S):
   h=[]
   for j,v in C.items():h=add1(h,v,-comb(m,j),m-j if mask>>i&1 else 0)
   C[m]=h
  F=[];J=[]
  for m,v in C.items():
   F=add1(F,v,comb(20,m))
   # Evaluate f(1+t): expand (1+t)^(20-m), not t^(20-m).
   for q in range(21-m):
    J=add1(J,v,comb(20,m)*comb(20-m,q),q)
  certified=False
  for p in (1009,101):
   Fp=trim([x%p for x in F]); Jp=trim([x%p for x in J])
   # Preserve degrees so a coprime modular reduction certifies coprimality
   # over Q. One exceptional mask has a common factor modulo 1009, but
   # is coprime modulo 101.
   if len(Fp)==len(F) and len(Jp)==len(J) and gcd(F,J,p)==[1]:
    certificate_primes[p]+=1
    certified=True
    break
  assert certified, (U,mask)
  checked+=1
assert checked==75 and certificate_primes=={1009:74,101:1}
print('Verified: all five all-1 assignments fail exactly; all 75 nonempty {1,1+t} witness assignments have coprime reductions (74 modulo 1009, 1 modulo 101).')
