"""Conductor-aware (radical proxy) calibrated sieve, seven published K3 families.
All local scores and proxy ordering are heuristics; no rank bound.
We explicitly trade off log(Np/p) score against the unresolved discriminant
cofactor size to avoid the high-height relation-sieve barrier.
"""
import argparse,json,math
from pathlib import Path
import numpy as np
from sympy import primerange,isprime
import high_height_sieve as hs
from x1152_sieve import coeffs as old_coeffs, invariants

NEW={x["id"]:x for x in json.loads(Path(__file__).with_name("new_k3_fibrations.json").read_text())["families"]}
OLD_CONTROL={"3897":(208,29933),"4239":(-2868768,362209),"3900":(35013,50879),"848":(1156,90195)}
POLY={k:(list(map(int,v["c4"])),list(map(int,v["c6"]))) for k,v in NEW.items()}
def hom(P,a,b):
    y=P[0];s=b
    for c in P[1:]:y=y*a+c*s;s*=b
    return y
def coeff(t,s,family):
    if family not in POLY:return old_coeffs(t,s,family)
    a,b=POLY[family]
    return (0,0,0,-27*hom(a,t,s),-54*hom(b,t,s))
hs.coeffs=coeff
def inspect(a,b,f,primes,primality=False):
    ai=coeff(int(a),int(b),f);c4,delta=invariants(ai)
    n=abs(delta)
    if not n:return None
    factors=[];rad=1
    for p in primes:
        if n%p==0:
            e=0
            while n%p==0:n//=p;e+=1
            factors.append([str(p),e]);rad*=p
        if n==1:break
    probable=primality and (n==1 or bool(isprime(n)))
    if probable and n!=1:factors.append([str(n),1])
    return {"a_invariants":list(map(str,ai)),"discriminant":str(delta),
            "radical_proxy_log10":math.log10(rad*n),
            "unfactored_digits":len(str(n)) if not probable else 0,
            "probable_complete":bool(probable),"bad_primes":[p for p,e in factors] if probable else [],
            "factors":factors,"cofactor":str(n if not probable else 1)}
def take(v,k):
    return np.argsort(v)[-min(k,len(v)):]
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--family",required=True)
    ap.add_argument("--height",type=int,required=True)
    ap.add_argument("--seed",type=int,required=True)
    ap.add_argument("--sample",type=int,default=2000000)
    ap.add_argument("--out",required=True)
    args=ap.parse_args()
    f=args.family
    ctrl=tuple(map(int,NEW[f]["control"])) if f in NEW else OLD_CONTROL[f]
    if f in NEW:
        c4,d=invariants(coeff(*ctrl,f))
        c42,d2=invariants(list(map(int,NEW[f]["control_a_invariants"])))
        assert c4**3*d2==c42**3*d, "control j mismatch"
    rng=np.random.default_rng(args.seed)
    n=rng.integers(-args.height,args.height+1,args.sample,dtype=np.int64)
    d=rng.integers(1,args.height+1,args.sample,dtype=np.int64)
    mask=np.gcd(n,d)==1
    if f not in NEW:mask&=(np.maximum(np.abs(n),d)>750)
    a,b=np.unique(np.stack((n[mask],d[mask]),axis=1),axis=0).T
    count=len(a)
    def sc(a,b,lo,hi):
        s=hs.block(np.concatenate([a,[ctrl[0]]]),np.concatenate([b,[ctrl[1]]]),lo,hi,f)
        return s[:-1],float(s[-1])
    s,c0=sc(a,b,0,1999)
    # Keep high score leaders AND smaller-height good scorers.
    h=np.log10(np.maximum(np.abs(a),b))
    idx=np.unique(np.concatenate((take(s,4000),take(s-1.5*h,2500))))
    a,b,s=a[idx],b[idx],s[idx]
    t,c1=sc(a,b,1999,6007);s+=t
    small=list(primerange(2,1000))
    data=[inspect(x,y,f,small) for x,y in zip(a,b)]
    proxy=np.array([v["radical_proxy_log10"] if v else 1e6 for v in data])
    idx=np.unique(np.concatenate((take(s,100),take(s-.045*proxy,100))))
    a,b,s=a[idx],b[idx],s[idx]
    v,c2=sc(a,b,6007,16001);s+=v
    print("COUNT",count,"controls",[c0,c0+c1,c0+c1+c2],"kept",len(a),flush=True)
    primes=list(primerange(2,100001))
    results=[]
    for x,y,z in zip(a,b,s):
        c=inspect(x,y,f,primes,True)
        if c is None:continue
        results.append(dict(c,family=f,t=f"{x}/{y}",score=float(z),control_score=c0+c1+c2,excess=float(z)-c0-c1-c2))
    results.sort(key=lambda x:x["score"]-.045*x["radical_proxy_log10"],reverse=True)
    for c in results[:8]:
        print("LEADER",c["t"],c["score"],c["radical_proxy_log10"],c["probable_complete"])
    for c in sorted((x for x in results if x["probable_complete"]),key=lambda x:x["score"]-.045*x["radical_proxy_log10"],reverse=True)[:10]:
        print("READY",json.dumps(c,separators=(",",":")))
    with open(args.out,"w") as out:json.dump({"status":"heuristic scores and radical upper proxies only; probable factors not certified", "config":vars(args),"screened":count,"control_scores":[c0,c0+c1,c0+c1+c2],"results":results},out,indent=2)
    # log each row so coordinating process can preserve files without artifact transfer
    for c in results:print("ARCHIVE_CONDUCTOR_ROW="+json.dumps(c,separators=(",",":")))
if __name__=="__main__":main()
