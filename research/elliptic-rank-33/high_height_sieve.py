"""Three-stage high-height random specialization sieve, monotone prime blocks.
Rank scores are heuristics only. Reuse the exact X1152 models from x1152_sieve.
The old small-height box produced poor calibration, so this run explicitly
samples high height and compares retained scores with the historical controls.
"""
import argparse,json,math,time
import numpy as np
from sympy import primerange
from x1152_sieve import coeffs,invariants

def local(p, residues, family):
    residues=np.unique(residues)
    scores=np.zeros(p+1,dtype=np.float64)
    leg=np.full(p,-1,dtype=np.int64)
    xx=np.arange(p,dtype=np.int64)
    leg[xx*xx%p]=1
    leg[0]=0
    x2=xx*xx%p
    x3=x2*xx%p
    for t0 in residues:
        t=int(t0)
        a1,a2,a3,a4,a6=coeffs(t,1,family) if t<p else coeffs(1,0,family)
        a1,a2,a3,a4,a6=[a%p for a in (a1,a2,a3,a4,a6)]
        C4,disc=invariants((a1,a2,a3,a4,a6))
        if disc%p==0:
            continue
        d=((a1*xx+a3)**2+4*(x3+a2*x2+a4*xx+a6))%p
        N=p+1+int(leg[d].sum())
        scores[t]=math.log(N/p)
    return scores

def block(a,b,lo,hi,fam):
    scores=np.zeros(len(a))
    for p in primerange(max(5,lo+1),hi+1):
        inv=np.zeros(p,dtype=np.int64)
        inv[1]=1
        for i in range(2,p):
            inv[i]=(-(p//i)*inv[p%i])%p
        r=np.where(b%p==0,p,((a%p)*inv[b%p])%p)
        scores+=local(p,r,fam)[r]
    return scores

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--family',required=True,choices=['4239','3897','3900','848'])
    ap.add_argument('--seed',type=int,required=True)
    ap.add_argument('--height',type=int,required=True)
    ap.add_argument('--sample',type=int,default=2000000)
    ap.add_argument('--b0',type=int,default=997)
    ap.add_argument('--b1',type=int,default=4001)
    ap.add_argument('--b2',type=int,default=12007)
    ap.add_argument('--keep1',type=int,default=2500)
    ap.add_argument('--keep2',type=int,default=100)
    ap.add_argument('--out',required=True)
    args=ap.parse_args()
    started=time.monotonic()
    known={"3897":(208,29933),"4239":(-2868768,362209),"3900":(35013,50879),"848":(1156,90195)}[args.family]
    rng=np.random.default_rng(args.seed)
    n=rng.integers(-args.height,args.height+1,args.sample,dtype=np.int64)
    d=rng.integers(1,args.height+1,args.sample,dtype=np.int64)
    mask=(np.gcd(n,d)==1)&(np.maximum(np.abs(n),d)>750)
    # Search distinct reduced rational values only.
    pairs=np.unique(np.stack((n[mask],d[mask]),axis=1),axis=0)
    a,b=pairs.T
    count=len(a)
    def stage(a,b,lo,hi):
        both=block(np.concatenate([a,[known[0]]]),np.concatenate([b,[known[1]]]),lo,hi,args.family)
        return both[:-1],float(both[-1])
    s0,c0=stage(a,b,0,args.b0)
    i=np.argsort(s0)[-min(args.keep1,len(s0)):]
    a,b,s=a[i],b[i],s0[i]
    print('stage1',count,len(a),'control',c0,'threshold',float(s.min()),'max',float(s.max()),flush=True)
    s1,c1=stage(a,b,args.b0,args.b1); s+=s1
    i=np.argsort(s)[-min(args.keep2,len(s)):]
    a,b,s=a[i],b[i],s[i]
    print('stage2',len(a),'control',c0+c1,'threshold',float(s.min()),'max',float(s.max()),flush=True)
    s2,c2=stage(a,b,args.b1,args.b2);s+=s2
    order=np.argsort(s)[::-1]
    result={"status":"heuristic only; no new rank bounds","config":vars(args),"number_screened":count,"time_seconds":round(time.monotonic()-started,1),"control":{"t":f"{known[0]}/{known[1]}","scores":[c0,c0+c1,c0+c1+c2]},"candidates":[{"t":f"{int(a[i])}/{int(b[i])}","score":float(s[i]),"a_invariants":list(map(str,coeffs(int(a[i]),int(b[i]),args.family)))} for i in order]}
    with open(args.out,'w') as f:json.dump(result,f,indent=2)
    print('FINISHED',count,'control',c0+c1+c2,'top',[(c['t'],c['score']) for c in result['candidates'][:8]],flush=True)
if __name__=="__main__":main()
