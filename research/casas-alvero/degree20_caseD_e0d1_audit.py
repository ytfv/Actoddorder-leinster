#!/usr/bin/env python3
"""Exact factor-field audit of the degree-20 case-D branch e=0,d!=0."""
P=19
FACTORS={1:(18,1),5:(16,6,5,4,3,1),11:(15,15,8,14,4,15,15,11,16,8,5,1)}
def btrim(a):
 while a and a[-1]%P==0:a.pop()
 return [x%P for x in a]
def bmul(a,b):
 if not a or not b:return []
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%P
 return btrim(c)
def brem(a,b):
 a,b=btrim(a[:]),btrim(b[:]);iv=pow(b[-1],P-2,P)
 while len(a)>=len(b):
  k=len(a)-len(b);t=a[-1]*iv%P
  for j,x in enumerate(b):a[j+k]=(a[j+k]-t*x)%P
  a=btrim(a)
 return a
def bgcd(a,b):
 a,b=btrim(a),btrim(b)
 while b:a,b=b,brem(a,b)
 if a:
  iv=pow(a[-1],P-2,P);a=[x*iv%P for x in a]
 return a
def bpow(a,n,m):
 r=[1]
 while n:
  if n&1:r=brem(bmul(r,a),m)
  a=brem(bmul(a,a),m);n>>=1
 return r
def verify_irred(f,d):
 x=[0,1]
 assert bpow(x,P**d,list(f))==x
 primes=[q for q in range(2,d+1) if d%q==0 and all(q%r for r in range(2,q))]
 for q in primes:
  frob=bpow(x,P**(d//q),list(f))
  diff=btrim([(frob[i] if i<len(frob) else 0)-(x[i] if i<len(x) else 0) for i in range(max(len(frob),len(x)))])
  assert len(bgcd(diff,list(f)))==1
def field(d,mod):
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
 return Z,O,add,neg,sub,scale,mul,power,inv
def poly_ops(K):
 Z,O,add,neg,sub,scale,mul,power,inv=K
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
 # R(c)=(2+3c)c^16+16c^2+15c+2=3(c-1)q5(c)q11(c).
 prod=[1]
 for f in FACTORS.values():prod=bmul(prod,list(f))
 prod=[3*x%P for x in prod]
 R=[2,15,16]+[0]*13+[2,3]
 assert btrim(prod)==btrim(R)
 assert bgcd(R,[2,15,2])==[18,1]  # gcd(R,2c^2+15c+2)=c-1
 assert sum(R[i]*pow(10,i,P) for i in range(len(R)))%P!=0
 for d,f in FACTORS.items():
  if d>1:verify_irred(f,d)
  K=field(d,f);Z,O,add,neg,sub,scale,mul,power,inv=K
  trim,padd,psub,pmul,pdivrem,pgcd,evalp,deriv,compose=poly_ops(K)
  c=(0,1)+(0,)*(d-2) if d>1 else O
  A=add((2,)+(0,)*(d-1),scale(c,3))
  B=add((2,)+(0,)*(d-1),scale(c,15))
  assert c!=Z and A!=Z and B!=Z
  Qpoly=[B,c,(15,)+(0,)*(d-1)]+[Z]*13+[A]  # (2+3c)X^16+15X^2+cX+2+15c
  assert len(Qpoly)==17 and evalp(Qpoly,c)==Z
  assert evalp(Qpoly,neg(c))!=Z
  assert evalp(Qpoly,scale(c,10))!=Z  # c/2
  assert evalp(deriv(Qpoly),c)!=Z
  Y=[neg(c),(2,)+(0,)*(d-1)]
  assert pgcd(Qpoly,compose(Qpoly,Y))==[neg(c),O]
  G=add(add(scale(power(c,2),2),scale(c,15)),(2,)+(0,)*(d-1))
  if d==1:assert G==Z
  else:assert G!=Z
  print(f"factor degree {d}: Q(-c), Q(c/2), Q'(c) nonzero; gcd(Q(X),Q(2X-c))=X-c")
 print("Only c=1 makes the quadratic G obstruction vanish; then all five deviations lie in {0,1}.")

if __name__=="__main__":main()
