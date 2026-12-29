"""python agent_sieve_features.py > agent_sieve_features.json"""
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
    if x['id']<=9207 and not x['torsion'] and x['conductor'] and 20<=x['rank_lower_bound']<=32:
        add(x['id'],x['rank_lower_bound'],x['ainvs'],math.log(int(x['conductor'])),x['naive_height'])
for fam in ['4239','8762']:
    archive=json.loads(pathlib.Path('conductor_archive_'+fam+'_20261229.json').read_text())
    for x in archive[:40]:
        add(fam+'@'+x['t'],None,x['a_invariants'],None,None)
M=len(rows)
S=np.zeros((M,3))
result=[list(t[:4]) for t in rows]
for lo,hi in [(5,256),(256,1024),(1024,4096),(4096,8192)]:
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
            S[sl,2]+=good[sl]
    for row,s in zip(result,S):
        row.extend(s.tolist())
print(json.dumps(result,separators=(',',':')))
