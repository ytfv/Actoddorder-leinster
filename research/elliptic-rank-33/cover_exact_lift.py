"""Exact lifts of shortlisted modular X948 split-bisection traces.
Run with shard and shard count from this directory; requires public ICARM JSON.
No further point work on matching j-invariants. A false positive or lifting
failure is not a rank upper bound.
"""
from pathlib import Path
import json,sys,time
from fractions import Fraction as F
from math import isqrt,lcm
from sympy import Matrix
from certify_points import certificate
src=Path('agent_alternative_sections.py').read_text()
exec(src.split('L=list(map(line,V))')[0]+src[src.index('def split('):src.index('for i in range(2):')])
def ji(a):
    a1,a2,a3,a4,a6=map(int,a)
    b2=a1*a1+4*a2;b4=a1*a3+2*a4;b6=a3*a3+4*a6
    c4=b2*b2-24*b4;c6=-b2**3+36*b2*b4-216*b6
    return F(1728*c4**3,c4**3-c6*c6)
def model(t):
    n=t.denominator
    return [0,0,0,int(ev(A,t)*n**8),int(ev(B,t)*n**12)]
db=json.load(open('/tmp/icarm.json'))['curves']
known={ji(c['ainvs']):c['id'] for c in db if c.get('ainvs')}
rows=[r for i in range(4) for r in json.load(open(f'cover_survivors_20261230_{i}.json'))]
novel=[];skips=[]
for r in rows:
    t=F(r['t'])
    j=ji(model(t))
    if j in known:skips.append([r['t'],known[j],len(r['hits'])])
    else:novel.append(r)
print('COVER_NOVELTY='+json.dumps({'total':len(rows),'known':len(skips),'novel':len(novel),'skips':skips}),flush=True)
# Use exactly the same sorted ordering in all shards.
shard,shards=map(int,sys.argv[1:3])
selected=novel[:35][shard::shards]
print('COVER_SELECTED='+json.dumps([{'t':r['t'],'hits':len(r['hits'])} for r in selected]),flush=True)
def robust_line(v):
    rows=[]
    for t in range(-4,35):
        P=trace(v,t)
        if not P: continue
        x,y=P
        row=[t**i for i in range(10)]+[x*t**i for i in range(6)]+[-y*t**i for i in range(4)]
        d=lcm(*(F(z).denominator for z in row))
        rows.append([int(z*d) for z in row])
        if len(rows)==19: break
    if len(rows)<19:raise ValueError('too few trace evaluations')
    w=Matrix(rows).nullspace()
    if len(w)!=1:raise ValueError('underdetermined trace line')
    w=list(map(F,w[0]))
    return [w[:10][::-1],w[10:16][::-1],w[16:][::-1]]
for r in selected:
    started=time.time()
    t=F(r['t']);n=t.denominator;ai=model(t)
    xs=[ev(s,t)*n**4 for s in X];exact_hits=[];fail=0;non_square=0
    for h in r['hits']:
        try:
            v=h['v'];V=[v];L=[robust_line(v)]
            s,d,_=split(0,t)
            if d<0:non_square+=1;continue
            q=F(isqrt(d.numerator),isqrt(d.denominator))
            if q*q!=d:non_square+=1;continue
            x=(s+q)*n**4/2
            if x not in xs:xs.append(x)
            exact_hits.append({'v':v,'x':str(x)})
        except (ValueError,ZeroDivisionError,AssertionError,TypeError) as e:
            fail+=1
    cert=certificate(ai,xs,5000)
    out={'t':r['t'],'a_invariants':list(map(str,ai)),'modular_hits':len(r['hits']),'exact_hits':exact_hits,'non_square':non_square,'lift_failures':fail,'certificate':cert,'seconds':time.time()-started}
    print('COVER_EXACT_ROW='+json.dumps(out,separators=(',',':')),flush=True)
