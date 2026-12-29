import json,math
import numpy as np
from cypari2 import Pari
P=Pari()
rows=json.load(open("agent_literature_x1092_fibers.json"))["candidates"]
B=1000000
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
    if D>1:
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
    c.update(family="X1092",t=f"{c['m']}/{c['n']}",bad_primes=list(c["fac"]))
    rest=abs(int(c["rest"]))
    assert math.prod(int(p)**k for p,k in c["fac"].items())*rest==abs(int(c["delta"]))
    for p in primes:
        if rest%p==0:
            c["bad_primes"].append(str(p))
            while rest%p==0:rest//=p
    if P.isprime(rest):c["bad_primes"].append(str(rest))
    if c["t"]=="1/1018":
        c["bad_primes"]=list(c["fac"])+list(map(str,P.factor(abs(int(c['rest'])))[0]))
    result=evaluate(c)
    if result["root"] is None:
        result["N_upper"]=result.pop("N")
        result["logN_upper"]=result.pop("logN")
    print(json.dumps(result),flush=True)
