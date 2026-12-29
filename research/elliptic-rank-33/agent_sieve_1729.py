"""Run python agent_sieve_1729.py > agent_sieve_1729.json with numpy, sympy and branch certify_points.py."""
import numpy as np, json
from math import gcd,isqrt,log
from sympy import primerange
from fractions import Fraction
from certify_points import certificate

def model(u,v):
    N=1729*(u*u+u*v+v*v)
    roots=[]
    a=b=c=d=0
    for i,j in [(25,23),(32,15),(37,8),(40,3)]:
        x,y=i*u-j*v,j*u+(i+j)*v
        roots.extend([x,y,-x-y])
        z=-x*y*(x+y)
        a,b,c,d=a-z,b-a*z,c-b*z,d-c*z
    h=4*b-a*a
    D,E=8*a*h-64*c,h*h-64*d
    return -N*D**2,E*D**2,D,roots

H=600
U,V=np.meshgrid(np.arange(-H,H+1),np.arange(1,H+1))
ok=np.gcd(U,V)==1
U,V=U[ok],V[ok]
S=np.zeros(len(U))
def sieve(lo,hi):
    for p in primerange(lo,hi):
        X=np.arange(p)
        L=np.full(p,-1)
        L[X*X%p]=1
        L[0]=0
        inv=np.array([pow(i,p-2,p) for i in range(p)])
        t=np.where(V%p==0,p,U*inv[V%p]%p)
        table=np.zeros(p+1)
        C=X**3
        cache={}
        for k in np.unique(t).tolist():
            A,B,*_=model(k,1) if k<p else model(1,0)
            A,B=A%p,B%p
            if (4*A**3+27*B**2)%p:
                if (A,B) not in cache:
                    cache[A,B]=log((p+1+int(L[(C+A*X+B)%p].sum()))/p)
                table[k]=cache[A,B]
        S[:]+=table[t]
sieve(5,1024)
# collapse identical rational j, using the highest initial score
seen=set()
keep=[]
for i in np.argsort(-S):
    A,B,D,R=model(int(U[i]),int(V[i]))
    if not D or not 4*A**3+27*B**2: continue
    key=Fraction(B**2,A**3)
    if key in seen: continue
    seen.add(key)
    keep.append(i)
    if len(keep)==200: break
U,V,S=U[keep],V[keep],S[keep]
first=S.copy()
sieve(1024,8192)
out=[]
for i in np.argsort(-S)[:12]:
    u,v=int(U[i]),int(V[i])
    A,B,D,R=model(u,v)
    a=[0,0,0,A,B]
    xs=list(dict.fromkeys(Fraction(x*D) for x in R))
    for x in range(-150000,150001):
        q=(x**3-1729*(u*u+u*v+v*v)*x)*D+B//D**2
        if q>=0 and isqrt(q)**2==q and x*D not in xs:
            xs.append(Fraction(x*D))
    cert=certificate(a,xs,1500)
    out.append(dict(u=u,v=v,score1024=first[i],score8192=S[i],a_invariants=list(map(str,a)),x_coordinates=list(map(str,xs)),certificate=cert))
# Published ICARM #4239 from x1152_sieve.py, comparison only
control32=(1,0,0,-28623928991398919165500467001947502452240040593445344054331428726899413,1636638097022027963025086119463360482368875730889253334875693440181143871885452358966522018914326964558817)
_,_,_,a,b=control32
control=0.
for p in primerange(5,8192):
    if (-b+36*a*b-64*a**3-432*b*b+a*a)%p:
        X=np.arange(p)
        L=np.full(p,-1)
        L[X*X%p]=1
        L[0]=0
        control+=log((1+p+int(L[(4*X**3+X**2+4*(a%p)*X+4*(b%p))%p].sum()))/p)
print(json.dumps(dict(control4239=control,models=out),separators=(',',':')))
