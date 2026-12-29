#!/usr/bin/env python3
"""Exact p17 finite certificate for degree20 maximum root multiplicity six, five remaining masks with J17,J18.

The accompanying written argument establishes the valuation branches and
phase interpretation. This script reproduces the binary census, signed
gradient exclusions, field irreducibility/phase roots, linear and quadratic
phase constraints, without external packages.
"""
from itertools import product
from math import comb
P=17
F=[6,8,9,10,11,15,16]
J={7,12,13,14,17,18}
digits='0123456789abcdefg'
def C(n,k): return comb(n,k) if 0<=k<=n else 0
W={i:(C(20,i)-C(3,i-17))//17 for i in range(6,21)}
assert all((C(20,i)-C(3,i-17))%17==0 for i in W)
def data(pat):
    y={i:1 for i in J|{19}}
    y.update({i:int(s) for i,s in zip(F,pat)})
    b={20:1}
    D={20:[0]*len(F)}
    for i in range(19,5,-1):
        b[i]=-sum(C(20-i,j-i)*b[j]*y[i]**(j-i) for j in range(i+1,21))%P
        D[i]=[-sum(C(20-i,j-i)*(D[j][k]*y[i]**(j-i)+(b[j]*(j-i)*y[i]**(j-i-1) if i==l else 0)) for j in range(i+1,21))%P for k,l in enumerate(F)]
    e=sum(W[i]*b[i] for i in W)%P
    grad=[sum(W[i]*D[i][k] for i in W)%P for k in range(len(F))]
    aa=dict(b);aa.update({17:-1,18:1,19:-1,20:1})
    f1=sum(C(20,i)*i*aa[i] for i in W)
    assert f1%17==0
    return b,e,grad,(f1//17)%17
def trunc(pat):
    heavy=[i for i,s in zip(F,pat) if s=='0']
    n=len(heavy);idx={i:k for k,i in enumerate(heavy)}
    B={20:(1,[0]*n,[0]*(n*n))}
    for i in range(19,5,-1):
        cc=0;L=[0]*n;Q=[0]*(n*n)
        for j in range(i+1,21):
            c=-C(20-i,j-i);a,l,h=B[j];d=j-i
            if i in idx:
                k=idx[i]
                if d==1:
                    L[k]+=c*a
                    for t in range(n): Q[k*n+t]+=c*l[t]
                if d==2:Q[k*n+k]+=c*a
            else:
                cc+=c*a
                for t in range(n):L[t]+=c*l[t]
                for t in range(n*n):Q[t]+=c*h[t]
        B[i]=(cc%P,[x%P for x in L],[x%P for x in Q])
    L=[sum(W[i]*B[i][1][k] for i in W)%P for k in range(n)]
    Q=[sum(W[i]*B[i][2][k] for i in W)%P for k in range(n*n)]
    return heavy,L,Q
Z=(0,)*12
ONE=(1,)+(0,)*11
def plus(a,b):return tuple((x+y)%P for x,y in zip(a,b))
def sc(a,k):return tuple(x*k%P for x in a)
def times(a,b):
    c=[0]*23
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    for i in range(22,11,-1):
        d=c[i]%P;c[i-12]-=2*d;c[i-11]-=d
    return tuple(x%P for x in c[:12])
def power(a,k):
    z=ONE
    while k:
        if k&1:z=times(z,a)
        a=times(a,a);k>>=1
    return z
def trim(a):
    a=list(a)
    while a and a[-1]==0:a.pop()
    return a
def rem(a,b):
    a=trim(a);b=trim(b)
    while len(a)>=len(b):
        d=len(a)-len(b);v=a[-1]*pow(b[-1],-1,P)%P
        for j,w in enumerate(b):a[d+j]=(a[d+j]-v*w)%P
        a=trim(a)
    return a
def gcd(a,b):
    a,b=trim(a),trim(b)
    while b:a,b=b,rem(a,b)
    return [(x*pow(a[-1],-1,P))%P for x in a]
T=(0,1)+(0,)*10
modulus=[2,1]+[0]*10+[1]
assert power(T,17**12)==T
for d in (4,6):assert gcd(plus(power(T,17**d),sc(T,-1)),modulus)==[1]
raw=["","547562965582","ea36cd8bf079","1","50272a29757a","a02f65a9f7f9","756b710f62bf","da64938c77gb","2823f9f48308","3ff0306e6g5e","g7d2d42f87a5","99cfc4878g62"]
R=[tuple(digits.index(c) for c in s)+(0,)*(12-len(s)) for s in raw]
assert R[0]==Z and R[3]==ONE and len(set(R))==12
assert all(plus(plus(sc(power(r,11),6),r),sc(ONE,-7))==Z for r in R[1:])
# All eleven nonzero roots, therefore simple.
mul=[ [ times(a,b) for b in R] for a in R]
# Independent projected label counts (all J contain17,18).
maskdata={6400:63,6592:17,6594:10,7040:18,7456:16}
expected={6400:(23,5,24),6592:(7,0,8),6594:(2,0,8),7040:(7,1,7),7456:(7,2,7)}
for mask,count in maskdata.items():
    J={i for i in range(6,19) if (mask>>(i-6))&1}
    F=[i for i in range(6,19) if i not in J]
    patterns=[''.join(map(str,s)) for s in product((0,1),repeat=len(F))]
    patterns=[p for p in patterns if data(p)[1]==0]
    assert len(patterns)==count
    r6=[];r8=[];r7=[];remaining=[]
    for pat in patterns:
        b,_,g,f1=data(pat)
        light=[v for v,s in zip(g,pat) if s=='1']
        signed=all(sum(s*v for s,v in zip(sign,light))%17 for sign in product((-1,1),repeat=len(light)))
        if b[6] and f1 and signed:
            r6.append(pat);continue
        if not b[6] and not b[7] and b[8] and pat[:2]=='00' and F[:2]==[6,7] and f1 and signed:
            r8.append(pat);continue
        if b[6] or not b[7] or pat[0]!='0' or F[0]!=6:
            remaining.append(pat);continue
        heavy,L,Q=trunc(pat);n=len(heavy);ix={i:k for k,i in enumerate(heavy)}
        assert heavy[0]==6
        active=[i for i in range(1,n) if L[i]]
        base=[-1]*n;base[0]=3
        left,right=active[:len(active)//2],active[len(active)//2:]
        lookup={}
        for v in product(range(12),repeat=len(left)):
            s=Z
            for k,j in zip(left,v):s=plus(s,sc(R[j],L[k]))
            lookup.setdefault(s,[]).append(v)
        sols=[]
        for v in product(range(12),repeat=len(right)):
            s=sc(ONE,L[0])
            for k,j in zip(right,v):s=plus(s,sc(R[j],L[k]))
            for a in lookup.get(sc(s,-1),[]):
                x=base.copy()
                for k,j in zip(left,a):x[k]=j
                for k,j in zip(right,v):x[k]=j
                sols.append(x)
        # Every linear nonzero phase group must vanish coefficientwise. Then
        # its actual-root equality makes the linear term vanish modulo17,
        # so phase lift corrections cannot affect the q^2 coefficient.
        bad=False;cnt=0;surv=0
        for x0 in sols:
            sums=[0]*12
            for k,v in enumerate(L):
                if v:sums[x0[k]]=(sums[x0[k]]+v)%17
            if any(sums[1:]):bad=True
            rest=[i for i in range(n) if x0[i]<0]
            for vals in product(range(12),repeat=len(rest)):
                x=x0.copy()
                for i,j in zip(rest,vals):x[i]=j
                if any(i in ix and x[ix[i]]==0 for i in (10,16)):continue
                if 10 in ix and 15 in ix and x[ix[10]]==x[ix[15]]:continue
                cnt+=1;s=Z
                for i in range(n):
                    for j in range(n):
                        if Q[i*n+j]:s=plus(s,sc(mul[x[i]][x[j]],Q[i*n+j]))
                if s==Z:surv+=1
        if bad or surv:remaining.append(pat)
        else:r7.append((pat,cnt))
    actual=(len(r6),len(r8),len(r7))
    assert actual==expected[mask],(mask,actual)
    assert len(r6)+len(r8)+len(r7)+len(remaining)==count
    print(mask, 'labels',count,'r6/r8/r7 excluded',actual,'remaining',remaining)
    if mask in (6594,7456):assert not remaining
print('All five exact triple-shadow censuses and r6/r8/r7 lift certificates passed.')
