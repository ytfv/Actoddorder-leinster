"""Run python agent_candidate_explicit.py. Requires numpy, sympy, mpmath.
GRH analytic only. No algebraic exclusion without additional BSD hypothesis.
"""
import json
import numpy as np
from sympy import primerange
from mpmath import iv
from x1152_sieve import coeffs,invariants

iv.dps=25
controls=[("4239",-2868768,362209,32),("848",-234,17,20),
          ("848",-708,395,21),("3900",-5,12,22),("4239",35,169,19),
          ("3897",310,209,23),("3900",237,730,25)]
models=[(f+" "+str(a)+"/"+str(b),coeffs(a,b,f),rank) for f,a,b,rank in controls]
with open("conductor_archive_8762_20261229.json") as fh:
    for c in json.load(fh):
        if c["t"] in ("6944/3057","2115/916","20515/16438"):
            models.append(("8762 "+c["t"],tuple(map(int,c["a_invariants"])),None))

def trace(a,p,x,chi):
    h,j,k,m,n=(v%p for v in a)
    if p==2:
        return p-sum((y*y+h*x*y+k*y-x**3-j*x*x-m*x-n)%p==0
                     for x in range(p) for y in range(p))
    f=(((4*x+(h*h+4*j)%p)*x+(2*h*k+4*m)%p)*x+(k*k+4*n)%p)%p
    return -int(chi[f].sum())

def screen(models,B=100000):
    assert 3<=B<=1000000
    L=iv.ln(B)
    sums=[iv.mpf(0) for _ in models]
    tail=[0.0]*len(models)
    disc=[abs(invariants(a)[1]) for _,a,_ in models]
    assert all(disc)
    N=disc.copy()
    for p in primerange(2,B+1):
        x=np.arange(p,dtype=np.int64)
        chi=np.full(p,-1,dtype=np.int8)
        chi[x*x%p]=1
        chi[0]=0
        lp=iv.ln(p)
        weights=[]
        q=p
        while q<=B:
            weights.append(lp*(1-len(weights)*lp/L-lp/L)/q)
            q*=p
        for i,(_,a,_) in enumerate(models):
            t=trace(a,p,x,chi)
            assert t*t<=4*p
            bad=disc[i]%p==0
            uncertain=disc[i]%p**12==0
            if bad and invariants(a)[0]%p:
                while N[i]%(p*p)==0:N[i]//=p
            if not bad and p>12007:
                tail[i]-=t/p
            prev,cur=2,t
            for j,w in enumerate(weights,1):
                if uncertain:
                    # Worst case for either good or bad minimal reduction.
                    sums[i]+=w*2*iv.sqrt(p**j)
                else:
                    sums[i]-=w*cur
                prev,cur=cur,t*cur-(0 if bad else p*prev)
    rows=[]
    for i,(name,a,r) in enumerate(models):
        # Gamma term bounded using psi(1)=-gamma and zeta(2).
        upper=(iv.ln(N[i])-2*iv.ln(2*iv.pi)-2*iv.euler+
               iv.pi**2/(3*L)+2*sums[i])/L
        ceiling=0
        while not (upper<ceiling+1):ceiling+=1
        rows.append(dict(model=name,reference=r,log10_N_upper=str(iv.log10(N[i])),
                         analytic_expression=str(upper),GRH_analytic_upper=ceiling,
                         fresh_trace_score=round(tail[i],6)))
    return rows

if __name__=="__main__":
    print(json.dumps(screen(models),indent=2))
