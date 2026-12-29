import json
from scipy.stats import binomtest
d=json.load(open('agent_sieve_strata.json'))
R={r[0]:r[1:] for r in d['rows']}
F=json.load(open('agent_sieve_features.json'))
for i,r,*rest in F:
    if i in R:
        assert abs(R[i][3]-rest[11])<1e-8
def scores(x):
    a=R[x]
    return a[3:6]+a[9:12]+[a[3]-a[0],a[9]-a[3],a[9]-a[6],a[11]-a[8]]
for g in d['groups']:
    print('Pairs',len(g))
    for k,name in enumerate('S8 W8 N8 S24 W24 N24 S1to8 S8to24 S16to24 N16to24'.split()):
        wins=sum(scores(i)[k]>scores(j)[k] for i,j in g)
        ci=binomtest(wins,len(g)).proportion_ci()
        print(name,wins,round(ci.low,3),round(ci.high,3))
for i in [4239,6534,3897,3900,848,8762,8838,8766]:
    print(i,*[round(z,4) for z in scores(i)])
    fam=4239 if i==6534 else i
    arch=[x for x in R if str(x).startswith(str(fam)+'@')]
    if arch:
        print('archive above',*[sum(scores(x)[k]>z for x in arch) for k,z in enumerate(scores(i))])
