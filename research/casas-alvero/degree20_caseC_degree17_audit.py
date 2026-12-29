#!/usr/bin/env python3
"""Exact K=F_19^17 audit of the degree-17 r=d/e branch in case C."""
P=19;D=17
H=(4,15,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,1)
Z=(0,)*D;O=(1,)+(0,)*(D-1)
def add(a,b):return tuple((x+y)%P for x,y in zip(a,b))
def neg(a):return tuple((-x)%P for x in a)
def sub(a,b):return add(a,neg(b))
def scale(a,c):return tuple(c*x%P for x in a)
def mul(a,b):
 c=[0]*(2*D-1)
 for i,x in enumerate(a):
  if x:
   for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%P
 for k in range(2*D-2,D-1,-1):
  q=c[k]
  if q:
   for j in range(D):c[k-D+j]=(c[k-D+j]-q*H[j])%P
 return tuple(c[:D])
def power(a,n):
 r=O
 while n:
  if n&1:r=mul(r,a)
  a=mul(a,a);n>>=1
 return r
def inv(a):assert a!=Z;return power(a,P**D-2)
def trim(a):
 while a and a[-1]==Z:a.pop()
 return a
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
  ia=inv(a[-1]);a=[mul(x,ia) for x in a]
 return a
def pmod(a,m):return pdivrem(a,m)[1]
def ppowmod(a,n,m):
 r=[O]
 while n:
  if n&1:r=pmod(pmul(r,a),m)
  a=pmod(pmul(a,a),m);n>>=1
 return r
def evalp(f,x):
 r=Z
 for c in reversed(f):r=add(mul(r,x),c)
 return r
def synthetic(f,x):
 f=trim(f[:]);q=[Z]*(len(f)-1);q[-1]=f[-1]
 for i in range(len(f)-2,0,-1):q[i-1]=add(f[i],mul(x,q[i]))
 assert add(f[0],mul(x,q[0]))==Z
 return trim(q)
def base_mul(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%P
 while c and c[-1]==0:c.pop()
 return c
def verify_R_factor():
 fac=base_mul([P-1,1],list(H))
 assert [(-2*x)%P for x in fac]==[8,3,4]+[0]*14+[6,P-2]
def verify_irreducible_H():
 x=[Z,O];Hpoly=[(h,)+(0,)*(D-1) for h in H]
 assert ppowmod(x,P**D,Hpoly)==x
 assert len(pgcd(psub(ppowmod(x,P,Hpoly),x),Hpoly))==1
def main():
 verify_R_factor();verify_irreducible_H()
 r=(0,1)+(0,)*(D-2)
 u=(10,10,13,18,12,14,3,17,7,11,5,1,8,2,9,14,4)
 v=(7,13,13,0,12,5,5,0,4,14,5,13,13,9,10,7,16)
 u=tuple(u);v=tuple(v)
 lead=sub((6,)+(0,)*(D-1),scale(r,2))
 Pnorm=[add((8,)+(0,)*(D-1),scale(r,3)),neg(r),(5,)+(0,)*(D-1)]+[Z]*14+[lead]
 roots=[O,r,u,v]
 assert len(set(roots))==4
 for x in roots:assert evalp(Pnorm,x)==Z
 deriv=[scale(Pnorm[i],i) for i in range(1,len(Pnorm))]
 assert len(pgcd(Pnorm,deriv))==1
 q13=Pnorm
 for x in roots:q13=synthetic(q13,x)
 assert len(q13)==14
 X=[Z,O];frob=X
 for k in range(1,7):
  frob=ppowmod(frob,P**D,q13)
  assert len(pgcd(q13,psub(frob,X)))==1,k
 choices=[Z,O,r,u,v];sols=[]
 for a in choices:
  for b in choices:
   for c in choices:
    if sub(sub(scale(a,4),scale(b,2)),c)==r:sols.append((a,b,c))
 assert sols==[(r,r,r)],sols
 final_quad=add(add(scale(power(r,2),11),scale(r,16)),(11,)+(0,)*(D-1))
 assert final_quad!=Z
 q=pow(19,17,13);order=1;vpow=q%13
 while vpow!=1:vpow=vpow*q%13;order+=1
 assert order==12
 coeffs=(4,-2,-1)
 assert all(sum(coeffs[i] for i in range(3) if mask>>i&1)%19 for mask in range(1,8))
 print("degree-17 parameter factor irreducible; Pnorm has four K-roots and one irreducible degree-13 factor.")
 print("Only K-rational tuple is (r,r,r); the degree-13 Frobenius orbit cannot occur in a 3-term relation.")
 print("Final quadratic 11r^2+16r+11 is nonzero.")
if __name__=="__main__":main()
