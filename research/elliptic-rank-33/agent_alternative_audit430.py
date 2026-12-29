from fractions import Fraction
import json,subprocess
def j(ai):
    l,m,k,d,e=map(int,ai)
    b=l*l+4*m
    c=l*k+2*d
    x=(b*b-24*c)**3
    y=(-b**3+36*b*c-216*(k*k+4*e))**2
    return Fraction(1728*x,x-y)
target=j(["0","0","0","-2194995617306308299313639523383732328112","38832314013951821948012757203958410882948186488548300921216"])
curves=json.loads(subprocess.check_output(['curl','-fsSL','https://elliptic-rank.icarm.cloud/database.json']))['curves']
print(target,len(curves),max(c['id'] for c in curves))
print([c['id'] for c in curves if j(c['ainvs'])==target])

from math import gcd
from pathlib import Path
known={j(c['ainvs']):c['id'] for c in curves}
c=next(c for c in curves if c['id']==430)
print(c['commentary'])
assert known[target]==430
def invariants(ai):
    l,m,k,d,e=map(int,ai)
    b=l*l+4*m
    c=l*k+2*d
    return b*b-24*c,-b**3+36*b*c-216*(k*k+4*e)
assert invariants(["0","0","0","-2194995617306308299313639523383732328112","38832314013951821948012757203958410882948186488548300921216"])==tuple(x*12**i for i,x in zip((4,6),invariants(c['ainvs'])))
def visit(o):
    if isinstance(o,list):
        for r in o:yield from visit(r)
    if isinstance(o,dict):
        ai=o.get('a_invariants') or o.get('ainvs') or o.get('ai')
        if not ai and o.get('A') and o.get('B'):ai=[0,0,0,o['A'],o['B']]
        if ai and len(ai)==5:yield j(ai)
        for r in o.values():yield from visit(r)
for f in sorted(Path('.').glob('*.json*')):
    if f.suffix not in ('.json','.jsonl'):continue
    s=f.read_text()
    rows=[json.loads(line) for line in s.splitlines()] if f.suffix=='.jsonl' else json.loads(s)
    for val in visit(rows):
        if val==target:print('archive match',f)
        known.setdefault(val,f.name)
exec(Path('agent_alternative_sections.py').read_text().split('L=list(map(line,V))')[0])
def hom(r,a,b):
    return sum(x*a**(len(r)-i-1)*b**i for i,x in enumerate(r))
skip=[]
for a in range(-45,46):
    for b in range(1,46):
        if gcd(a,b)==1 and j([0,0,0,hom(A,a,b),hom(B,a,b)]) in known:skip.append(f'{a},{b}')
print(json.dumps(skip))
