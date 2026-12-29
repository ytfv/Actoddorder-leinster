#!/usr/bin/env python3
"""Exact F_(19^10) reproduction of the two H3-unit degree-20 cases."""
from itertools import product

P=19
H=(14,3,18,8,7,1)  # h=t^5+7t^4+8t^3+18t^2+3t+14
Z5=(0,0,0,0,0); O5=(1,0,0,0,0)

def fadd(a,b): return tuple((x+y)%P for x,y in zip(a,b))
def fneg(a): return tuple((-x)%P for x in a)
def fsub(a,b): return fadd(a,fneg(b))
def fscale(c,a): return tuple(c*x%P for x in a)
def fmul(a,b):
    c=[0]*9
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]=(c[i+j]+x*y)%P
    for k in range(8,4,-1):
        q=c[k]
        if q:
            for j,hj in enumerate(H[:5]): c[k-5+j]=(c[k-5+j]-q*hj)%P
    return tuple(c[:5])
def fpow(a,n):
    out=O5
    while n:
        if n&1: out=fmul(out,a)
        a=fmul(a,a); n>>=1
    return out

def poly_trim(a):
    while a and a[-1]%P==0: a.pop()
    return [x%P for x in a]
def poly_sub(a,b):
    n=max(len(a),len(b))
    return poly_trim([((a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0))%P for i in range(n)])
def poly_mul_mod(a,b,m):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]=(c[i+j]+x*y)%P
    while len(c)>=len(m):
        q=c[-1]
        if q:
            shift=len(c)-len(m)
            for j,v in enumerate(m): c[shift+j]=(c[shift+j]-q*v)%P
        c.pop()
    return poly_trim(c)
def poly_pow_mod(a,n,m):
    out=[1]
    while n:
        if n&1: out=poly_mul_mod(out,a,m)
        a=poly_mul_mod(a,a,m); n>>=1
    return out
def poly_divrem(a,b):
    a=poly_trim(a[:]); b=poly_trim(b[:]); inv=pow(b[-1],P-2,P)
    while a and len(a)>=len(b):
        shift=len(a)-len(b); q=a[-1]*inv%P
        for j,v in enumerate(b): a[shift+j]=(a[shift+j]-q*v)%P
        a=poly_trim(a)
    return a
def poly_gcd(a,b):
    a=poly_trim(a); b=poly_trim(b)
    while b: a,b=b,poly_divrem(a,b)
    if not a: return []
    inv=pow(a[-1],P-2,P)
    return [x*inv%P for x in a]

def verify_defining_fields():
    x=[0,1]
    assert poly_gcd(poly_sub(poly_pow_mod(x,P,list(H)),x),list(H))==[1]
    assert poly_pow_mod(x,P**5,list(H))==x
    # Disc(v^2+6v+14)=-20=-1; -1 is nonsquare in F_(19^5), q=3 mod 4.
    assert P**5%4==3 and pow(P-1,(P**5-1)//2,P)==P-1

# Tower element A+Bv, v^2=-6v-14.
ZERO=(Z5,Z5); ONE=(O5,Z5)
def tadd(x,y): return fadd(x[0],y[0]),fadd(x[1],y[1])
def tneg(x): return fneg(x[0]),fneg(x[1])
def tscale(c,x): return fscale(c,x[0]),fscale(c,x[1])
def tmul(x,y):
    A,B=x; C,D=y
    AC=fmul(A,C); BD=fmul(B,D); AD=fmul(A,D); BC=fmul(B,C)
    return fsub(AC,fscale(14,BD)),fsub(fadd(AD,BC),fscale(6,BD))
def tpow(x,n):
    out=ONE
    while n:
        if n&1: out=tmul(out,x)
        x=tmul(x,x); n>>=1
    return out
def tinv(x):
    assert x!=ZERO
    return tpow(x,P**10-2)

def eval_monomial(r,e):
    out=ONE
    for x,k in zip(r,e):
        if k: out=tmul(out,tpow(x,k))
    return out
def eval_form(r,terms):
    out=ZERO
    for e,c in terms: out=tadd(out,tscale(c,eval_monomial(r,e)))
    return out

def make_roots():
    alpha=(0,1,0,0,0); beta=(2,18,0,0,0)  # beta=2-alpha
    roots=[ONE,((2,0,0,0,0),Z5)]
    roots += [(Z5,O5),((13,0,0,0,0),(18,0,0,0,0))]
    roots += [((2,0,0,0,0),(18,0,0,0,0)),((8,0,0,0,0),O5)]
    for base in (alpha,beta):
        x=base
        for _ in range(5):
            roots.append((x,Z5)); x=fpow(x,P)
    assert len(roots)==16 and len(set(roots))==16
    for r in roots:
        val=tadd(tadd(tscale(5,tpow(r,17)),tscale(12,r)),((2,0,0,0,0),Z5))
        assert val==ZERO
        der=tadd(tscale(9,tpow(r,16)),((12,0,0,0,0),Z5))
        if r==((2,0,0,0,0),Z5): assert der==ZERO
        else: assert der!=ZERO
    return roots

ROOTS=make_roots()
ROOT2=((2,0,0,0,0),Z5)
CHOICES=[ZERO]+ROOTS
CASES=(
 {"name":"A","E":(9,11,17,17,3),"g":1,"L":2,"h4":7,
  "A2":[((0,0,0,0,2),15),((1,0,0,0,1),17),((0,1,0,0,1),12),((0,0,1,0,1),7),((0,0,0,1,1),16)],
  "A3grad":(7,15,4,1,0),
  "G2":[((2,0,0,0,0),14),((1,1,0,0,0),14),((1,0,1,0,0),14),((0,1,1,0,0),6),((1,0,0,1,0),18),((0,1,0,1,0),11),((0,0,1,1,0),6),((0,0,0,0,2),4),((1,0,0,0,1),2),((0,1,0,0,1),7),((0,0,1,0,1),12),((0,0,0,1,1),3)],
  "expected":(49,43,42,6,0,0)},
 {"name":"B","E":(9,0,3,9,17),"g":12,"L":5,"h4":3,
  "A2":[((0,0,0,0,2),1),((1,0,0,0,1),15),((0,0,1,0,1),4),((0,0,0,1,1),13)],
  "A3grad":(14,0,5,2,0),
  "G2":[((2,0,0,0,0),9),((0,2,0,0,0),14),((1,1,0,0,0),10),((0,0,2,0,0),5),((1,0,1,0,0),17),((0,0,0,2,0),14),((1,0,0,1,0),8),((0,0,1,1,0),15),((0,0,0,0,2),18),((1,0,0,0,1),4),((0,0,1,0,1),15),((0,0,0,1,1),6)],
  "expected":(289,240,238,49,15,0)}
)

def run_case(case):
    E=case["E"]; g=case["g"]; L=case["L"]; h4=case["h4"]
    total=no_double=no_double_distinct=double=sign_ok=second_ok=0
    inv_derivative={}
    for r in ROOTS:
        if r==ROOT2: continue
        der=tadd(((g,0,0,0,0),Z5),tscale(17*L,tpow(r,16)))
        assert der!=ZERO
        inv_derivative[r]=tinv(der)
    for first4 in product(CHOICES,repeat=4):
        r=list(first4)+[ONE]
        dot=ZERO
        for i,ri in enumerate(r): dot=tadd(dot,tscale(E[i],ri))
        if dot!=ZERO: continue
        total+=1
        Aval=eval_form(r,case["A2"])
        Bval=ZERO
        for i,ri in enumerate(r): Bval=tadd(Bval,tscale(case["A3grad"][i],ri))
        L1=tscale(-1,tadd(tadd(Aval,Bval),((h4+L,0,0,0,0),Z5)))
        def P1(z):
            return tadd(tadd(tadd(Aval,tmul(Bval,z)),tscale(h4,tmul(z,z))),
                        tadd(tmul(L1,tpow(z,17)),tscale(L,tpow(z,18))))
        assert P1(ROOT2)!=ZERO
        double_ids=[i for i,ri in enumerate(r) if ri==ROOT2]
        if double_ids:
            double+=1
            signed=any(sum(E[i]*sgn for i,sgn in zip(double_ids,signs))%P==0
                       for signs in product((-1,1),repeat=len(double_ids)))
            if not signed: continue
            sign_ok+=1
            assert case["name"]=="B" and double_ids==[1] and E[1]==0
        else:
            no_double+=1
            if len({x for x in r if x!=ZERO})>=2:
                no_double_distinct+=1
        second=eval_form(r,case["G2"])
        for i,ri in enumerate(r):
            if ri==ZERO or ri==ROOT2: continue
            delta=tscale(-1,tmul(P1(ri),inv_derivative[ri]))
            second=tadd(second,tscale(E[i],delta))
        if second==ZERO: second_ok+=1
    result=(total,no_double,no_double_distinct,double,sign_ok,second_ok)
    assert result==case["expected"],(case["name"],result,case["expected"])
    print(case["name"],result)

def main():
    verify_defining_fields()
    for case in CASES: run_case(case)
    print("Both exact Hensel residue audits passed.")

if __name__=="__main__": main()
