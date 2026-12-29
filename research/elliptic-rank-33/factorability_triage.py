"""Factorability triage for exact sieve artifacts, not rank estimates.
A probable-prime residual is ONLY a queueing signal, not a certificate.
Trial divide raw discriminants, preserving every factor; rankbound must
verify the complete prime list and its hypotheses itself.
"""
import argparse,glob,json,math
from pathlib import Path
from sympy import primerange,isprime
from x1152_sieve import invariants,coeffs

def triage(files,limit):
    primes=list(primerange(2,limit+1))
    output=[]
    seen=set()
    for f in files:
        data=json.loads(Path(f).read_text())
        fam=data['config']['family']
        ctrl=data['control']['scores'][-1]
        for c in data['candidates']:
            t=c['t']; key=(fam,t)
            if key in seen:continue
            seen.add(key)
            a,b=map(int,t.split('/'))
            ainvs=list(map(int,c['a_invariants']))
            if math.gcd(a,b)!=1 or tuple(ainvs)!=coeffs(a,b,fam):
                raise ValueError(f'inconsistent model: {key}')
            c4,delta=invariants(ainvs)
            if not delta:continue
            n=abs(delta);factors=[]
            for p in primes:
                if n%p==0:
                    e=0
                    while n%p==0:n//=p;e+=1
                    factors.append([str(p),e])
                if n==1: break
            complete=n==1 or bool(isprime(n))
            if n!=1 and complete:factors.append([str(n),1])
            product=math.prod(int(p)**e for p,e in factors)
            assert product*(1 if complete else n)==abs(delta)
            output.append({"family":fam,"t":t,"score":c["score"],"control":ctrl,
                           "score_excess":c["score"]-ctrl,"a_invariants":c["a_invariants"],
                           "discriminant":str(delta),"factorization":factors,
                           "unfactored_cofactor":str(1 if complete else n),
                           "unfactored_digits":0 if complete else len(str(n)),
                           "probable_complete":complete,
                           "bad_primes_for_checker":[p for p,e in factors] if complete else []})
    output.sort(key=lambda c:(not c['probable_complete'],c['unfactored_digits'],-c['score_excess']))
    return output
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('glob')
    ap.add_argument('--limit',type=int,default=100000)
    ap.add_argument('--out',required=True)
    args=ap.parse_args()
    rows=triage(glob.glob(args.glob,recursive=True),args.limit)
    if not rows:raise ValueError('no candidate files')
    full=[r for r in rows if r['probable_complete']]
    print('RESULT',len(rows),'probable complete',len(full),'best unresolved digits',min((r['unfactored_digits'] for r in rows if not r['probable_complete']),default=0))
    for r in full[:25]:
        print('READY',r['family'],r['t'],r['score'],r['bad_primes_for_checker'],r['a_invariants'])
    for r in [c for c in rows if not c['probable_complete']][:7]:
        print('PARTIAL',r['family'],r['t'],r['score'],r['unfactored_digits'],r['unfactored_cofactor'])
    Path(args.out).write_text(json.dumps({"status":"factorability only; large primality tests are probable; never infer rank","candidates":rows},indent=2))
