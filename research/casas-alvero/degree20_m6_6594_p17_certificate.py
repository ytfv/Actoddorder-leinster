#!/usr/bin/env python3
"""Exact p17 finite certificate for degree20 maximum root multiplicity six, mask6594.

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
patterns=[''.join(map(str,s)) for s in product((0,1),repeat=len(F))]
patterns=[p for p in patterns if data(p)[1]==0]
assert len(patterns)==10
r6=[];r7=[]
for pat in patterns:
    b,_,g,f1=data(pat)
    assert f1
    if b[6]:
        light=[v for v,s in zip(g,pat) if s=='1']
        assert all(sum(s*v for s,v in zip(sign,light))%17 for sign in product((-1,1),repeat=len(light)))
        r6.append(pat)
        continue
    assert b[7] and pat[0]=='0'
    heavy,L,Q=trunc(pat);n=len(heavy);ix={i:k for k,i in enumerate(heavy)}
    assert heavy[0]==6
    active=[i for i in range(1,n) if L[i]]
    base=[-1]*n;base[0]=3
    sols=[]
    for v in product(range(12),repeat=len(active)):
        x=base.copy();s=sc(ONE,L[0])
        for k,j in zip(active,v):x[k]=j;s=plus(s,sc(R[j],L[k]))
        if s==Z:sols.append(x)
    assert len(sols)==1 and all(sols[0][k]==3 for k in active)
    cnt=0
    for x0 in sols:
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
            assert s!=Z,(pat,x)
    r7.append((pat,cnt))
assert sorted(r6)==['1000110','1100111']
assert sorted(r7)==sorted([('0110000',1452),('0110100',11),('0111100',12),('0010110',1),('0010001',121),('0000101',1440),('0001101',12),('0010011',11)])
print('Mask6594: 10 binary labels; 2 signed-gradient exclusions; 8 exact E1/E2 exclusions.')
print(r7)
