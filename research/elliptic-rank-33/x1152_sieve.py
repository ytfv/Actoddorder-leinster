"""Mestre–Nagao heuristic search on X1152. Scores are NOT rank certificates.
Source for coefficients: ICARM curve #3897, commentary, 2026-11-25.
"""
import argparse, json, math
import numpy as np
from fractions import Fraction
from sympy import primerange

def coeffs(t,s=1,family="3897"):
    if family=="4239":
        L=466548*t*t-828066*t*s+32416*s*s
        P=-478380*t*t-1076788*t*s+103008*s*s
        Q=82612*t*t-180205*t*s+81622*s*s
        D=-26666192028*t**4-91335649060*t**3*s+11566653808*t*t*s*s+239872553168*t*s**3-53374213248*s**4
        E=-47423161625*t**4+118525002574*t**3*s-104259187849*t*t*s*s+76235905664*t*s**3-24372268764*s**4
        B=P*E+Q*D+P*Q*(L-P-Q)
        return L,D+E,B,D*E,0
    if family=="3900":
        L=631664*t*t-1912*t*s+47461*s*s
        P=-5236*t*t-37728*t*s+619*s*s
        Q=14707*t*t-401915*t*s+183282*s*s
        D=88722915204*t**4-16183215452*t**3*s-2854972233*t*t*s*s-3294650017*t*s**3+23980968*s**4
        E=249473139503*t**4-85402248749*t**3*s-39176258924*t*t*s*s+6475194416*t*s**3-398483712*s**4
        B=P*E+Q*D+P*Q*(L-P-Q)
        return L,D+E,B,D*E,0
    if family=="848":
        L=13930*t*t-58222*t*s-116429*s*s
        P=22484*t*t+15779*t*s-2958*s*s
        Q=664169*t*t-1950111*t*s+11356*s*s
        D=4*(5453310324*t**4-7247452517*t**3*s-9449920314*t*t*s*s+298734782*t*s**3-241579860*s**4)
        E=104761558671*t**4-17002430008*t**3*s-87813120009*t*t*s*s-9024681002*t*s**3+117178968*s**4
        B=P*E+Q*D+P*Q*(L-P-Q)
        return L,D+E,B,D*E,0
    if family!="3897": raise ValueError(family)
    L=266209*t*t+82936*t*s-341948*s*s
    P=207259*t*t+5429*t*s-17528*s*s
    Q=23*(1200*t*t+4964*t*s+1995*s*s)
    D=-6676507890*t**4+18743234661*t**3*s+86315454132*t*t*s*s+26986412517*t*s**3+998361000*s**4
    E=-345*(1323600*t**4+1949872*t**3*s-87498021*t*t*s*s-249387955*t*s**3+11203920*s**4)
    B=P*E+Q*D+P*Q*(L-P-Q)
    return L,D+E,B,D*E,0

def invariants(a):
    a1,a2,a3,a4,a6=a
    b2=a1*a1+4*a2; b4=a1*a3+2*a4; b6=a3*a3+4*a6
    b8=a1*a1*a6+4*a2*a6-a1*a3*a4+a2*a3*a3-a4*a4
    c4=b2*b2-24*b4
    delta=-b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6
    return c4,delta

def j(a):
    c4,d=invariants(a)
    return Fraction(c4**3,d)

def local_table(p,family):
    # t has p finite values plus infinity.
    table=np.zeros(p+1)
    leg=np.full(p,-1,dtype=np.int64); leg[0]=0
    x=np.arange(p,dtype=np.int64); leg[x*x%p]=1; leg[0]=0
    for t in range(p+1):
        a1,a2,a3,a4,a6=coeffs(t,1,family) if t<p else coeffs(1,0,family)
        a1,a2,a3,a4,a6=[a%p for a in (a1,a2,a3,a4,a6)]
        _,delta=invariants((a1,a2,a3,a4,a6))
        if delta%p==0: continue
        d=((a1*x+a3)**2+4*((x*x%p*x+a2*x*x+a4*x+a6)%p))%p
        ap=-int(leg[d].sum())
        table[t]=-ap*math.log(p)/p
    return table

def score(nums,dens,primes,family):
    sc=np.zeros(len(nums))
    for p in primes:
        table=local_table(p,family)
        inv=np.zeros(p,dtype=np.int64)
        for i in range(1,p): inv[i]=pow(i,-1,p)
        r=np.where(dens%p==0,p,(nums%p)*inv[dens%p]%p)
        sc+=table[r]
    return sc

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--family',choices=['3897','4239','3900','848'],default='3897')
    parser.add_argument('--height',type=int,default=350)
    parser.add_argument('--first',type=int,default=300)
    parser.add_argument('--second',type=int,default=1400)
    parser.add_argument('--keep',type=int,default=400)
    parser.add_argument('--out',default='x1152_candidates.json')
    args=parser.parse_args()
    # Confirm homogeneous model matches published rank-30 control (same j).
    control=(0,1,0,-45875433589310492345560963870813242004955686812860,119260020574067829647229744987894968769054120014581280328759103765251260400)
    assert j(coeffs(208,29933))==j(control), 'control j mismatch'
    control32=(1,0,0,-28623928991398919165500467001947502452240040593445344054331428726899413,1636638097022027963025086119463360482368875730889253334875693440181143871885452358966522018914326964558817)
    assert j(coeffs(-2868768,362209,'4239'))==j(control32), 'rank-32 control j mismatch'
    h=args.height
    n,d=np.meshgrid(np.arange(-h,h+1,dtype=np.int64),np.arange(1,h+1,dtype=np.int64))
    mask=np.gcd(n,d)==1
    nums=n[mask]; dens=d[mask]
    p1=list(primerange(5,args.first+1)); p2=list(primerange(args.first+1,args.second+1))
    sc=score(nums,dens,p1,args.family)
    k=min(args.keep,len(nums))
    idx=np.argpartition(sc,-k)[-k:]
    sn,sd=nums[idx],dens[idx]
    refined=sc[idx]+score(sn,sd,p2,args.family)
    order=np.argsort(-refined)
    known={"3897":[(208,29933)],"4239":[(-2868768,362209)],"3900":[(35013,50879)],"848":[(1156,90195)]}[args.family]
    controls=[{'t':f'{a}/{b}','score':float(score(np.array([a]),np.array([b]),p1+p2,args.family)[0])} for a,b in known]
    result={'status':'heuristic only; no rank lower bounds inferred','family':args.family,'height':h,'number_screened':len(nums),'p1_max':args.first,'p2_max':args.second,'shortlist_count':k,'control_scores':controls,'candidates':[{'t':f'{int(sn[i])}/{int(sd[i])}','score':float(refined[i]),'a_invariants':list(map(str,coeffs(int(sn[i]),int(sd[i]),args.family)))} for i in order[:50]]}
    with open(args.out,'w') as f: json.dump(result,f,indent=2)
    print(json.dumps({k:v for k,v in result.items() if k!='candidates'},indent=2))
    print([(result['candidates'][i]['t'],result['candidates'][i]['score']) for i in range(min(10,len(order)))])
if __name__=='__main__': main()
