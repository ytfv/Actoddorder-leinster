import json
F=json.load(open('agent_sieve_features.json'))
controls={int(i) for d in json.load(open('agent_sieve_matches.json')).values() for i in d}
def pairs(early,limit):
    c=[r for r in F if r[1] and r[1]>=28 and (r[0]<8000)==early]
    links=sorted((abs(i[2]-j[2]),i[0],j[0]) for i in c if i[1]>=30 for j in c if j[1]<30)
    seen=set()
    for d,i,j in links:
        if d<=limit and i not in seen and j not in seen:
            seen.update([i,j])
            yield i,j
groups=[list(pairs(early,1)) for early in (True,False)]
want=controls.union(i for g in groups for pair in g for i in pair)
import numpy as np, json, subprocess, math, pathlib
from sympy import primerange
C=json.loads(subprocess.check_output(['curl','-fsSL','https://elliptic-rank.icarm.cloud/database.json']))['curves']
rows=[]
def add(name,r,a,n,h):
    l,m,k,d,e=map(int,a)
    b=l*l+4*m
    c=l*k+2*d
    f=k*k+4*e
    c4=b*b-24*c
    c6=-b**3+36*b*c-216*f
    D=(c4**3-c6*c6)//1728
    assert D
    rows.append((name,r,n,h,c4,c6,D))
for x in sorted(C,key=lambda x:x['id']):
    if x['id'] in want and not x['torsion'] and x['conductor'] and 20<=x['rank_lower_bound']<=32:
        add(x['id'],x['rank_lower_bound'],x['ainvs'],math.log(int(x['conductor'])),x['naive_height'])
for fam in ['4239','8762']:
    archive=json.loads(pathlib.Path('conductor_archive_'+fam+'_20261229.json').read_text())
    for x in archive[:40]:
        add(fam+'@'+x['t'],None,x['a_invariants'],None,None)
M=len(rows)
S=np.zeros((M,3))
result=[[t[0]] for t in rows]
for lo,hi in [(5,1024),(1024,8192),(8192,16002),(16002,24000)]:
    for p in primerange(lo,hi):
        x=np.arange(p,dtype=np.int32)
        L=np.full(p,-1,dtype=np.int8)
        L[x*x%p]=1
        L[0]=0
        cube=(x*x%p)*x%p
        a,b,good=np.array([((-27*c4)%p,(-54*c6)%p,int(D%p!=0)) for _,_,_,_,c4,c6,D in rows],dtype=np.int32).T
        # y²=x³−27c4*x−54c6
        for j in range(0,M,64):
            sl=slice(j,j+64)
            q=(a[sl,None]*x+cube+b[sl,None])%p
            z=L[q].sum(axis=1)*good[sl]
            S[sl,0]+=np.log1p((good[sl]+z)/p)
            S[sl,1]+=z*math.log(p)/p
            S[sl,2]+=good[sl]*(2+z)*math.log(p)/(p+1+z)
    for row,s in zip(result,S):
        row.extend(s.tolist())
print(json.dumps(dict(groups=groups,rows=result)))
