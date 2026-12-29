import json,math
import numpy as np
from cypari2 import Pari
from x1152_sieve import coeffs
P=Pari()
skip=set("-4631/5704 -6972/137 -78/1255 5186/3637 -25826/22775 12972/10585 5941/3138".split())
rows=[]
for f in "848 3897 3900 4239 8762 8766 8838".split():
    rows.extend(c for c in json.load(open(f"conductor_archive_{f}_20261229.json"))
                if c["probable_complete"] and c["t"] not in skip)
assert len(rows)==63
B=300000
primes=list(map(int,P.primes([2,B])))
def evaluate(c):
    e=P.ellinit(list(map(int,c["a_invariants"])))
    D=abs(int(e.disc()))
    N=1
    support=[]
    sign=-1
    for raw in c["bad_primes"]:
        p=int(raw)
        assert P.isprime(p) and D%p==0
        while D%p==0:D//=p
        f=int(P.elllocalred(e,p)[0])
        if f:
            N*=p**f
            support.append([str(p),f])
            sign*=int(P.ellrootno(e,p))
    if c["t"]=="-2868768/362209":
        assert all(D%p for p in primes)
        N*=D
        sign=None
    else:
        assert D==1
    logs=[];terms=[];late=[0.,0.,0.]
    for p in primes:
        t=int(P.ellap(e,p))
        if p>12007 and N%p:
            late[int(p>100000)+int(p>300000)]-=t/p
        q=p;v,w=2,t
        while q<=B:
            logs.append(math.log(q))
            terms.append(-2*w*math.log(p)/q)
            q*=p
            v,w=w,t*w-(p*v if N%p else 0)
    def fit(b,m):
        h=math.log(b)/m
        # Autocorrelation samples R_j. Integrate the linear interpolant
        # of R0-R(u) against 1/(exp(u)-1) using the geometric series.
        from math import pi,log
        I=[pi*pi/6]+[sum(math.exp(-k*j*h)/k**2 for k in range(1,100)) for j in range(1,m+1)]
        a=np.zeros(m+1)
        a[0]=log(N)-2*log(2*pi)-2*np.euler_gamma
        for j in range(m):
            g=2*(I[j]-I[j+1])/h
            a[j]+=g
            a[j+1]-=g
        z=np.minimum(np.array(logs)/h,m)
        j=z.astype(int)
        np.add.at(a,j,(1-z+j)*terms)
        np.add.at(a,np.minimum(j+1,m),(z-j)*terms)
        M=np.diag(np.full(m,a[0]))
        for j in range(1,m):
            M+=a[j]/2*(np.eye(m,k=j)+np.eye(m,k=-j))
        V=np.ones(m)
        assert np.min(np.linalg.eigvalsh(M))>0
        r=np.linalg.solve(M,V)
        return round(1/(h*sum(r)),6)
    return dict(id=c["family"]+" "+c["t"],N=str(N),support=support,root=sign,
                logN=round(math.log10(N),3),late=list(map(lambda x:round(x,6),late)),
                triangle100=fit(100000,1),triangle300=fit(300000,1),optimized300=fit(300000,8),optimized1M=fit(B,8))
for c in rows:
    result=evaluate(c)
    del result["optimized1M"]
    result["late"].pop()
    print(json.dumps(result),flush=True)
B=1000000
primes=list(map(int,P.primes([2,B])))
rows=[c for c in rows if c["t"] in ("24517/9508","1265/2054","-1165/1099","3895/279","-14137/9312")]
rows.append(dict(family="4239",t="-2868768/362209",a_invariants=coeffs(-2868768,362209,"4239"),
                 bad_primes=[2,3,5,11,13,17,23,31,37,41,43,53,89]))
for c in rows:
    result=evaluate(c)
    if result["root"] is None:
        result["N_upper"]=result.pop("N")
        result["logN_upper"]=result.pop("logN")
    print(json.dumps(result),flush=True)
