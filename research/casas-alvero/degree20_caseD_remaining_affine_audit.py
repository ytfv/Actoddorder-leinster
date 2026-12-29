#!/usr/bin/env python3
"""Exact finite-field audit of the remaining affine branches in case D."""
P=19
RD_FACTORS={1:(18,1),3:(12,18,2,1),15:(15,2,12,13,3,17,15,7,15,14,18,2,8,14,18,1)}
RC_FACTORS={1:(18,1),17:(11,16,16,9,9,9,9,9,9,9,9,9,9,9,9,9,9,1)}
RB_FACTORS=[(1,(14,1),5),(1,(18,1),1),(3,(4,4,5,1),None),(12,(1,6,9,2,9,10,17,13,6,4,2,4,1),None)]
def btrim(a):
 while a and a[-1]%P==0:a.pop()
 return [x%P for x in a]
def bmul(a,b):
 if not a or not b:return []
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%P
 return btrim(c)
def bdiv(a,b):
 a,b=btrim(a[:]),btrim(b[:]);q=[0]*max(0,len(a)-len(b)+1);iv=pow(b[-1],P-2,P)
 while len(a)>=len(b):
  k=len(a)-len(b);t=a[-1]*iv%P;q[k]=t
  for j,x in enumerate(b):a[j+k]=(a[j+k]-t*x)%P
  a=btrim(a)
 return btrim(q),a
def bgcd(a,b):
 a,b=btrim(a),btrim(b)
 while b:a,b=b,bdiv(a,b)[1]
 if a:
  iv=pow(a[-1],P-2,P);a=[x*iv%P for x in a]
 return a
def bpow(a,n,m):
 r=[1]
 while n:
  if n&1:r=bdiv(bmul(r,a),m)[1]
  a=bdiv(bmul(a,a),m)[1];n>>=1
 return r
def verify_irred(f,d):
 x=[0,1]
 assert bpow(x,P**d,list(f))==x
 primes=[q for q in range(2,d+1) if d%q==0 and all(q%r for r in range(2,q))]
 for q in primes:
  frob=bpow(x,P**(d//q),list(f))
  diff=btrim([(frob[i] if i<len(frob) else 0)-(x[i] if i<len(x) else 0) for i in range(max(len(frob),len(x)))])
  assert len(bgcd(diff,list(f)))==1
def field(d,mod,root=None):
 Z=(0,)*d;O=(1,)+(0,)*(d-1)
 def add(a,b):return tuple((x+y)%P for x,y in zip(a,b))
 def neg(a):return tuple((-x)%P for x in a)
 def sub(a,b):return add(a,neg(b))
 def scale(a,k):return tuple(k*x%P for x in a)
 def mul(a,b):
  c=[0]*(2*d-1)
  for i,x in enumerate(a):
   if x:
    for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%P
  for k in range(2*d-2,d-1,-1):
   q=c[k]
   if q:
    for j in range(d):c[k-d+j]=(c[k-d+j]-q*mod[j])%P
  return tuple(c[:d])
 def power(a,n):
  r=O
  while n:
   if n&1:r=mul(r,a)
   a=mul(a,a);n>>=1
  return r
 def inv(a):assert a!=Z;return power(a,P**d-2)
 alpha=((root%P),) if d==1 else (0,1)+(0,)*(d-2)
 return Z,O,add,neg,sub,scale,mul,power,inv,alpha
def poly_ops(K):
 Z,O,add,neg,sub,scale,mul,power,inv,alpha=K
 def trim(f):
  while f and f[-1]==Z:f.pop()
  return f
 def padd(a,b):return trim([add(a[i] if i<len(a) else Z,b[i] if i<len(b) else Z) for i in range(max(len(a),len(b)))])
 def psub(a,b):return padd(a,[neg(x) for x in b])
 def pmul(a,b):
  if not a or not b:return []
  c=[Z]*(len(a)+len(b)-1)
  for i,x in enumerate(a):
   for j,y in enumerate(b):c[i+j]=add(c[i+j],mul(x,y))
  return trim(c)
 def pdivrem(a,b):
  a,b=trim(a[:]),trim(b[:]);q=[Z]*max(0,len(a)-len(b)+1);ib=inv(b[-1])
  while len(a)>=len(b):
   k=len(a)-len(b);t=mul(a[-1],ib);q[k]=t
   for j,x in enumerate(b):a[j+k]=sub(a[j+k],mul(t,x))
   a=trim(a)
  return trim(q),a
 def pgcd(a,b):
  a,b=trim(a),trim(b)
  while b:a,b=b,pdivrem(a,b)[1]
  if a:
   iv=inv(a[-1]);a=[mul(x,iv) for x in a]
  return a
 def evalp(f,x):
  r=Z
  for c in reversed(f):r=add(mul(r,x),c)
  return r
 def deriv(f):return trim([scale(f[i],i) for i in range(1,len(f))])
 def compose(f,g):
  out=[]
  for c in reversed(f):out=padd(pmul(out,g),[c])
  return out
 return trim,padd,psub,pmul,pdivrem,pgcd,evalp,deriv,compose
def main():
 RD=[2,0,13,17]+[0]*13+[2,0,4]
 prod=[1]
 for f in RD_FACTORS.values():prod=bmul(prod,list(f))
 assert [4*x%P for x in prod]==btrim(RD)
 RC=[2,13,0,16]+[0]*13+[2,5]
 prod=[1]
 for f in RC_FACTORS.values():prod=bmul(prod,list(f))
 assert [5*x%P for x in prod]==btrim(RC)
 RB=[15,8,15,16]+[0]*13+[6,16]
 prod=[1]
 for _,f,_ in RB_FACTORS:prod=bmul(prod,list(f))
 prod=bmul(prod,list(RB_FACTORS[0][1]))  # (c-5) has multiplicity two
 assert [16*x%P for x in prod]==btrim(RB)
 A=[2,0,13,17]+[0]*13+[2,0,4]
 B=[13,12,16]+[0]*14+[5,11]
 assert bgcd(A,B)==[18,1]  # d-1

 # e!=0,c=0: R_d has irreducible factors of degrees 1,3,15.
 for deg,f in RD_FACTORS.items():
  if deg>1:verify_irred(f,deg)
  K=field(deg,f,1);Z,O,add,neg,sub,scale,mul,power,inv,d=K
  trim,padd,psub,pmul,pdivrem,pgcd,evalp,deriv,compose=poly_ops(K)
  L=add((2,)+(0,)*(deg-1),scale(power(d,2),4))
  p0=add((2,)+(0,)*(deg-1),scale(power(d,2),13))
  assert L!=Z and p0!=Z and d!=Z
  Ppoly=[p0,scale(power(d,2),2),Z,(15,)+(0,)*(deg-1)]+[Z]*13+[L]
  assert evalp(Ppoly,d)==Z
  Y=[Z,(2,)+(0,)*(deg-1)]
  assert pgcd(Ppoly,compose(Ppoly,Y))==[O]

 # e!=0,d=0,c!=0: R_c has irreducible factors of degrees 1,17.
 for deg,f in RC_FACTORS.items():
  if deg>1:verify_irred(f,deg)
  K=field(deg,f,1);Z,O,add,neg,sub,scale,mul,power,inv,c=K
  trim,padd,psub,pmul,pdivrem,pgcd,evalp,deriv,compose=poly_ops(K)
  L=add((2,)+(0,)*(deg-1),scale(c,5))
  p0=add((2,)+(0,)*(deg-1),scale(c,13))
  assert L!=Z and p0!=Z and c!=Z
  Ppoly=[p0,Z,c,(15,)+(0,)*(deg-1)]+[Z]*13+[L]
  assert evalp(Ppoly,c)==Z and evalp(Ppoly,neg(c))!=Z and evalp(Ppoly,scale(c,10))!=Z
  assert evalp(deriv(Ppoly),c)!=Z
  Y=[neg(c),(2,)+(0,)*(deg-1)]
  assert pgcd(Ppoly,compose(Ppoly,Y))==[neg(c),O]
  assert scale(power(c,2),2)!=Z

 # B=0: gcd(A,B)=d-1 forces d=1; then audit the c equation.
 for deg,f,root in RB_FACTORS:
  if deg>1:verify_irred(f,deg)
  K=field(deg,f,root);Z,O,add,neg,sub,scale,mul,power,inv,c=K
  trim,padd,psub,pmul,pdivrem,pgcd,evalp,deriv,compose=poly_ops(K)
  L=add((6,)+(0,)*(deg-1),scale(c,16))
  p0=add((15,)+(0,)*(deg-1),scale(c,6))
  assert L!=Z and p0!=Z and c!=Z
  Ppoly=[p0,add((2,)+(0,)*(deg-1),scale(c,15)),c,(15,)+(0,)*(deg-1)]+[Z]*13+[L]
  assert evalp(Ppoly,c)==Z and evalp(Ppoly,neg(c))!=Z and evalp(Ppoly,scale(c,10))!=Z
  assert evalp(deriv(Ppoly),c)!=Z
  Y=[neg(c),(2,)+(0,)*(deg-1)]
  assert pgcd(Ppoly,compose(Ppoly,Y))==[neg(c),O]
  G=add(add(scale(power(c,2),2),scale(c,15)),(2,)+(0,)*(deg-1))
  if root==1:assert G==Z
  else:assert G!=Z
 print("e!=0,c=0: degree-1/3/15 components have L,P(0) units and gcd(P(X),P(2X))=1.")
 print("e!=0,d=0,c!=0: degree-1/17 components force a=b=c and 2c^2!=0.")
 print("B=0,d=1: degree-1/3/12 components force a=b=c; G vanishes only at c=1.")

if __name__=="__main__":main()
