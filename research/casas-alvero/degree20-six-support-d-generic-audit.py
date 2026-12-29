#!/usr/bin/env python3
"""Exact independent audit of the generic e!=0, c,d!=0 branch for
D=(4,10,16,17,18,19) in the degree-20 six-support frontier.

All arithmetic is exact over F_19. The script verifies the degree-327
elimination polynomial, its squarefree radical, all recorded denominator and
root nonvanishing gcds, and the quotient-ring gcd of P(X) and P(2X-c).
It is a finite-algebra certificate conditional on the p-adic initial-form
reduction in degree20_six_support_checkpoint.md; it does not verify the other
D branches or the full Casas-Alvero conjecture.
"""
P = 19

def trim(a):
    a=[x%P for x in a]
    while a and a[-1]==0:a.pop()
    return a

def add(a,b):
    n=max(len(a),len(b))
    return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)])

def neg(a): return trim([-x for x in a])
def sub(a,b): return add(a,neg(b))
def scale(a,k): return trim([k*x for x in a])

def mul(a,b):
    if not a or not b:return []
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%P
    return trim(c)

def power(a,n):
    r=[1]
    while n:
        if n&1:r=mul(r,a)
        a=mul(a,a);n//=2
    return r

def divmod_poly(a,b):
    a,b=trim(a[:]),trim(b[:])
    if not b:raise ZeroDivisionError
    q=[0]*max(0,len(a)-len(b)+1); inv=pow(b[-1],-1,P)
    while len(a)>=len(b):
        k=len(a)-len(b);t=a[-1]*inv%P;q[k]=t
        for j,x in enumerate(b):a[j+k]=(a[j+k]-t*x)%P
        a=trim(a)
    return trim(q),a

def gcd(a,b):
    a,b=trim(a),trim(b)
    while b:a,b=b,divmod_poly(a,b)[1]
    if not a:return []
    return scale(a,pow(a[-1],-1,P))

def mod(a,m):return divmod_poly(a,m)[1]

def invmod(a,m):
    r0,r1=trim(m[:]),trim(a[:]);s0,s1=[],[1]
    while r1:
        q,r=divmod_poly(r0,r1)
        r0,r1=r1,r;s0,s1=s1,sub(s0,mul(q,s1))
    if len(r0)!=1:raise ValueError("nonunit")
    return mod(scale(s0,pow(r0[0],-1,P)),m)

def degree(a):return len(a)-1

d=[0,1]
A=add(add(scale(power(d,19),4),scale(power(d,17),2)),
      add(scale(power(d,3),17),add(scale(power(d,2),13),[2])))
B=add(add(scale(power(d,18),11),scale(power(d,17),5)),
      add(scale(power(d,2),16),add(scale(d,12),[13])))
N=neg(A)
Lnum=add(mul(add([2],scale(power(d,2),4)),B),mul(add([5],scale(d,11)),N))

# P(c)*B^18, where c=N/B and L=Lnum/B.
R=add(
    add(mul(mul(add([2],scale(power(d,2),4)),power(N,17)),B),
        mul(add([5],scale(d,11)),power(N,18))),
    add(
        add(scale(mul(power(N,3),power(B,15)),16),
            scale(mul(mul(d,power(N,2)),power(B,16)),15)),
        add(mul(mul(add([13],add(scale(d,12),scale(power(d,2),2))),N),power(B,17)),
            mul(add([2],scale(power(d,2),13)),power(B,18)))
    )
)
assert degree(R)==327
Rprime=trim([i*R[i] for i in range(1,len(R))])
repeated=gcd(R,Rprime)
squarefree=divmod_poly(R,repeated)[0]
assert degree(squarefree)==306
common_B=gcd(squarefree,B)
assert common_B==[18,1]  # d-1
M=divmod_poly(squarefree,common_B)[0]
assert degree(M)==305 and gcd(M,trim([i*M[i] for i in range(1,len(M))]))==[1]

# Numerator of P(alpha*c)*B^18 for alpha in F_19.
def Pnum(alpha):
    alpha%=P
    term1=scale(mul(Lnum,power(N,17)),pow(alpha,17,P))
    term2=scale(mul(power(N,3),power(B,15)),15*pow(alpha,3,P))
    term3=scale(mul(power(N,3),power(B,15)),pow(alpha,2,P))
    term4=scale(mul(mul(power(d,2),N),power(B,17)),2*alpha)
    term5=scale(mul(mul(power(N,2),d),power(B,16)),15*alpha)
    const=add(add(scale(B,2),scale(mul(power(d,2),B),13)),
               add(scale(N,13),scale(mul(N,d),12)))
    term6=mul(const,power(B,17))
    return add(add(add(term1,term2),add(term3,term4)),add(term5,term6))

P0num=Pnum(0)
Pcnum=Pnum(1)
Pminusnum=Pnum(-1)
Phalfnum=Pnum(10)  # 1/2 in F_19
Pprime_num=add(
    add(scale(mul(Lnum,power(N,16)),17),scale(mul(power(N,2),power(B,15)),9)),
    add(scale(mul(power(d,2),power(B,17)),2),scale(mul(mul(N,d),power(B,16)),15))
)
assert Pcnum==R and mod(Pcnum,M)==[]
for name,poly in {
    "d":d,"N":N,"L":Lnum,"P(0)":P0num,"P(-c)":Pminusnum,
    "P(c/2)":Phalfnum,"P'(c)":Pprime_num
}.items():
    assert degree(gcd(M,poly))==0, name

# Quotient ring F_19[d]/(modulus), with polynomial representatives.
def rmod(a,m):return mod(a,m)
def radd(a,b,m):return rmod(add(a,b),m)
def rneg(a,m):return rmod(neg(a),m)
def rsub(a,b,m):return radd(a,rneg(b,m),m)
def rmul(a,b,m):return rmod(mul(a,b),m)
def rinv(a,m):return invmod(a,m)
def rscale(a,k,m):return rmod(scale(a,k),m)
def xtrim(f,m):
    f=[rmod(c,m) for c in f]
    while f and not f[-1]:f.pop()
    return f
def xadd(f,g,m):
    return xtrim([radd(f[i] if i<len(f) else [],g[i] if i<len(g) else [],m)
                  for i in range(max(len(f),len(g)))],m)
def xmul(f,g,m):
    if not f or not g:return []
    out=[[] for _ in range(len(f)+len(g)-1)]
    for i,a in enumerate(f):
        for j,b in enumerate(g):out[i+j]=radd(out[i+j],rmul(a,b,m),m)
    return xtrim(out,m)
def xscale(f,c,m):return xtrim([rmul(a,c,m) for a in f],m)
def xpow(f,n,m):
    out=[[1]]
    while n:
        if n&1:out=xmul(out,f,m)
        f=xmul(f,f,m);n//=2
    return out
def xdivrem(a,b,m):
    a,b=xtrim(a,m),xtrim(b,m)
    if not b:raise ZeroDivisionError
    q=[[] for _ in range(max(0,len(a)-len(b)+1))]
    il=rinv(b[-1],m)
    while len(a)>=len(b):
        sh=len(a)-len(b);fac=rmul(a[-1],il,m);q[sh]=fac
        for j,bc in enumerate(b):a[j+sh]=rsub(a[j+sh],rmul(fac,bc,m),m)
        a=xtrim(a,m)
    return xtrim(q,m),a
def synthetic_divide(f,c,m):
    f=xtrim(f[:],m);q=[[] for _ in range(len(f)-1)];q[-1]=f[-1]
    for i in range(len(f)-2,0,-1):q[i-1]=radd(f[i],rmul(c,q[i],m),m)
    assert not radd(f[0],rmul(c,q[0],m),m)
    return xtrim(q,m)

def gcd_over_component(F,G,m,split_log):
    F,G=xtrim(F,m),xtrim(G,m);steps=0
    while G:
        lc=G[-1];fac=gcd(lc,m)
        if degree(fac)>0:
            if fac==m:
                G=xtrim(G[:-1],m)
                continue
            other=divmod_poly(m,fac)[0]
            split_log.append((degree(fac),degree(other),fac))
            return (gcd_over_component(F,G,fac,split_log)+
                    gcd_over_component(F,G,other,split_log))
        _,rem=xdivrem(F,G,m)
        F,G=G,rem;steps+=1
    F=xtrim(F,m)
    if not F:return [(m,[],steps)]
    fac=gcd(F[-1],m)
    if degree(fac)>0:
        if fac==m:return gcd_over_component(F[:-1],[],m,split_log)
        other=divmod_poly(m,fac)[0]
        split_log.append((degree(fac),degree(other),fac))
        return (gcd_over_component(F,[],fac,split_log)+
                gcd_over_component(F,[],other,split_log))
    F=xscale(F,rinv(F[-1],m),m)
    return [(m,F,steps)]

c=rmul(N,rinv(B,M),M)
L=rmul(Lnum,rinv(B,M),M)
dR=rmod(d,M)
Acoef=radd(rscale(rmul(rmul(c,dR,M),[15],M),1,M),
              rscale(rmul(dR,dR,M),2,M),M)
Bcoef=radd(radd([2],rscale(c,13,M),M),
           radd(rscale(rmul(dR,dR,M),13,M),rscale(rmul(c,dR,M),12,M),M)
PX=xtrim([Bcoef,Acoef,c,[15]]+[[] for _ in range(13)]+[L],M)
Y=[rneg(c,M),[2]]
QX=xadd(xadd(xadd(xscale(xpow(Y,17,M),L,M),xscale(xpow(Y,3,M),[15],M),M),
                 xscale(xpow(Y,2,M),c,M),M),
        xadd(xscale(Y,Acoef,M),[Bcoef],M),M)
assert len(PX)==18 and len(QX)==18
Pq=synthetic_divide(PX,c,M)
Qq=synthetic_divide(QX,c,M)
splits=[]
components=gcd_over_component(Pq,Qq,M,splits)
assert sorted(degree(modulus) for modulus,_,_ in components)==[2,303]
assert all(g==[[1]] for _,g,_ in components)
assert len(splits)==1 and splits[0][0:2]==(2,303) and splits[0][2]==[3,17,1]

# The quadratic G obstruction after a=b=c.
QGnum=add(add(scale(power(N,2),2),scale(mul(mul(N,d),B),15)),
          scale(mul(power(d,2),power(B,2)),2))
F=gcd(M,QGnum)
assert F==[7,2,17,8,1,4,0,18,13,7,15,17,8,1,4,0,18,1]
assert mod(sub(N,mul(d,B)),F)==[]  # c=d in F_19[d]/(F)
assert degree(gcd(F,Pprime_num))==0
cubic=add([17],add(scale(d,6),add(scale(power(d,2),13),scale(power(d,3),2))))
assert degree(gcd(F,cubic))==0

print("R degree 327; squarefree radical degree 306; M degree 305.")
print("All denominator/root nonvanishing gcd checks passed; P(c)=0 exactly in the quotient.")
print("After dividing by X-c, quotient-ring gcd splits once into degrees 2 and 303; both gcds are 1.")
print("The quadratic obstruction forces c=d; the final cubic gcd is 1.")
print("Generic D branch arithmetic reproduced exactly; p-adic applicability remains a separate proof obligation.")
