#!/usr/bin/env python3
"""Exact F_19 gcd audit for case D with e=d=0 and c!=0."""
P=19
def trim(f):
 while f and f[-1]%P==0:f.pop()
 return [x%P for x in f]
def add(a,b):
 return trim([((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0))%P for i in range(max(len(a),len(b)))])
def neg(a):return trim([-x for x in a])
def sub(a,b):return add(a,neg(b))
def scale(a,c):return trim([c*x for x in a])
def mul(a,b):
 if not a or not b:return []
 out=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):out[i+j]=(out[i+j]+x*y)%P
 return trim(out)
def divrem(a,b):
 a,b=trim(a[:]),trim(b[:]);iv=pow(b[-1],P-2,P)
 while len(a)>=len(b):
  k=len(a)-len(b);t=a[-1]*iv%P
  for j,x in enumerate(b):a[j+k]=(a[j+k]-t*x)%P
  a=trim(a)
 return a
def gcd(a,b):
 a,b=trim(a),trim(b)
 while b:a,b=b,divrem(a,b)
 if a:a=scale(a,pow(a[-1],P-2,P))
 return a
def compose_affine(f,alpha,beta):
 out=[]
 for c in reversed(f):
  out=add(mul(out,[beta,alpha]),[c])
 return out
def evalp(f,x):
 r=0
 for c in reversed(f):r=(r*x+c)%P
 return r
def main():
 Q=[1,15]+[0]*13+[3]  # 3X^15+15X+1
 Q2=compose_affine(Q,2,-1)
 assert gcd(Q,Q2)==[18,1]
 assert evalp(Q,-1)!=0
 assert evalp(Q,10)!=0  # 1/2 mod 19
 derivative=[i*Q[i]%P for i in range(1,len(Q))]
 assert evalp(derivative,1)!=0
 print("gcd(Q(X),Q(2X-1))=X-1; Q(-1), Q(1/2), Q'(1) are nonzero.")
 print("Thus a=b=c=1, contradicting the size-six two-value witness exclusion.")
if __name__=="__main__":main()
