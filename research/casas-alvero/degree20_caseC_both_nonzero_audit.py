from itertools import product
import random

P=19

class FF:
    def __init__(self,p,mod):
        self.p=p; self.mod=tuple(x%p for x in mod); self.n=len(mod)-1
        assert self.mod[-1]==1
        self.q=p**self.n
        self.zero=(0,)*self.n
        self.one=(1,)+(0,)*(self.n-1)
    def from_int(self,k): return (k%self.p,)+(0,)*(self.n-1)
    def add(self,a,b): return tuple((x+y)%self.p for x,y in zip(a,b))
    def neg(self,a): return tuple((-x)%self.p for x in a)
    def sub(self,a,b): return tuple((x-y)%self.p for x,y in zip(a,b))
    def scale(self,k,a): return tuple((k*x)%self.p for x in a)
    def mul(self,a,b):
        n=self.n; p=self.p
        c=[0]*(2*n-1)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b): c[i+j]=(c[i+j]+x*y)%p
        for k in range(2*n-2,n-1,-1):
            q=c[k]
            if q:
                for j in range(n): c[k-n+j]=(c[k-n+j]-q*self.mod[j])%p
        return tuple(c[:n])
    def pow(self,a,n):
        r=self.one
        while n:
            if n&1: r=self.mul(r,a)
            a=self.mul(a,a); n>>=1
        return r
    def inv(self,a):
        if a==self.zero: raise ZeroDivisionError
        return self.pow(a,self.q-2)

def ptrim(F,a):
    while a and a[-1]==F.zero: a.pop()
    return a
def padd(F,a,b):
    n=max(len(a),len(b))
    return ptrim(F,[F.add(a[i] if i<len(a) else F.zero,
                           b[i] if i<len(b) else F.zero) for i in range(n)])
def psub(F,a,b):
    n=max(len(a),len(b))
    return ptrim(F,[F.sub(a[i] if i<len(a) else F.zero,
                           b[i] if i<len(b) else F.zero) for i in range(n)])
def pmul(F,a,b):
    if not a or not b: return []
    c=[F.zero]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x!=F.zero:
            for j,y in enumerate(b):
                if y!=F.zero: c[i+j]=F.add(c[i+j],F.mul(x,y))
    return ptrim(F,c)
def pdivrem(F,a,b):
    a=a[:]; b=ptrim(F,b[:])
    if not b: raise ZeroDivisionError
    inv=F.inv(b[-1])
    while a and len(a)>=len(b):
        s=len(a)-len(b); q=F.mul(a[-1],inv)
        for i,x in enumerate(b): a[i+s]=F.sub(a[i+s],F.mul(q,x))
        a=ptrim(F,a)
    return a
def pdiv(F,a,b):
    a=a[:]; b=ptrim(F,b[:]); q=[F.zero]*max(0,len(a)-len(b)+1)
    inv=F.inv(b[-1])
    while a and len(a)>=len(b):
        s=len(a)-len(b); v=F.mul(a[-1],inv); q[s]=v
        for i,x in enumerate(b): a[i+s]=F.sub(a[i+s],F.mul(v,x))
        a=ptrim(F,a)
    return ptrim(F,q),a
def pgcd(F,a,b):
    a=ptrim(F,a[:]); b=ptrim(F,b[:])
    while b: a,b=b,pdivrem(F,a,b)
    if not a: return []
    inv=F.inv(a[-1])
    return [F.mul(x,inv) for x in a]
def ppowmod(F,a,n,mod):
    r=[F.one]; a=pdivrem(F,a,mod)
    while n:
        if n&1: r=pdivrem(F,pmul(F,r,a),mod)
        a=pdivrem(F,pmul(F,a,a),mod); n>>=1
    return r
def pderiv(F,a):
    return [F.scale(i,a[i]) for i in range(1,len(a))]
def peval(F,a,x):
    r=F.zero
    for c in reversed(a): r=F.add(F.mul(r,x),c)
    return r
def poly_split(F,poly,seed=1):
    rng=random.Random(seed)
    poly=[F.mul(c,F.inv(poly[-1])) for c in poly]
    if len(poly)<=1: return []
    if len(poly)==2: return [F.neg(F.mul(poly[0],F.inv(poly[1])))]
    for _ in range(2000):
        h=ptrim(F,[tuple(rng.randrange(F.p) for _ in range(F.n))
                   for _ in range(len(poly)-1)])
        fac=pgcd(F,poly,h)
        if 1<len(fac)<len(poly):
            quo,rem=pdiv(F,poly,fac); assert not rem
            return poly_split(F,fac,rng.randrange(10**9))+poly_split(F,quo,rng.randrange(10**9))
        ch=ppowmod(F,h,(F.q-1)//2,poly)
        fac=pgcd(F,poly,psub(F,ch,[F.one]))
        if 1<len(fac)<len(poly):
            quo,rem=pdiv(F,poly,fac); assert not rem
            return poly_split(F,fac,rng.randrange(10**9))+poly_split(F,quo,rng.randrange(10**9))
        fac=pgcd(F,poly,padd(F,ch,[F.one]))
        if 1<len(fac)<len(poly):
            quo,rem=pdiv(F,poly,fac); assert not rem
            return poly_split(F,fac,rng.randrange(10**9))+poly_split(F,quo,rng.randrange(10**9))
    raise RuntimeError("Cantor-Zassenhaus split failed")

def irreducible_check(p,mod):
    F=FF(p,mod); modpoly=[F.from_int(c) for c in mod]
    n=F.n; X=[F.zero,F.one]
    if ppowmod(F,X,p**n,modpoly)!=X: return False
    for r in (2,3,17):
        if n%r==0:
            g=pgcd(F,psub(F,ppowmod(F,X,p**(n//r),modpoly),X),modpoly)
            if len(g)!=1: return False
    return True

class Tower:
    def __init__(self,base,mod):
        self.base=base; self.mod=tuple(mod); self.n=len(mod)-1
        assert self.mod[-1]==base.one
        self.q=base.q**self.n
        self.zero=(base.zero,)*self.n
        self.one=(base.one,)+(base.zero,)*(self.n-1)
    def add(self,a,b): return tuple(self.base.add(x,y) for x,y in zip(a,b))
    def sub(self,a,b): return tuple(self.base.sub(x,y) for x,y in zip(a,b))
    def scale(self,k,a): return tuple(self.base.scale(k,x) for x in a)
    def mul(self,a,b):
        n=self.n; B=self.base
        c=[B.zero]*(2*n-1)
        for i,x in enumerate(a):
            if x!=B.zero:
                for j,y in enumerate(b):
                    if y!=B.zero: c[i+j]=B.add(c[i+j],B.mul(x,y))
        for k in range(2*n-2,n-1,-1):
            q=c[k]
            if q!=B.zero:
                for j in range(n): c[k-n+j]=B.sub(c[k-n+j],B.mul(q,self.mod[j]))
        return tuple(c[:n])
    def pow(self,a,n):
        r=self.one
        while n:
            if n&1: r=self.mul(r,a)
            a=self.mul(a,a); n>>=1
        return r
    def embed(self,a): return (a,)+(self.base.zero,)*(self.n-1)

def qform(F,a,b,c,d,e):
    terms=[
        F.scale(2,F.mul(a,a)),F.scale(13,F.mul(a,b)),
        F.scale(7,F.mul(a,c)),F.scale(3,F.mul(b,c)),
        F.scale(17,F.mul(d,d)),F.scale(14,F.mul(a,d)),
        F.scale(3,F.mul(b,d)),F.scale(9,F.mul(c,d)),
        F.scale(11,F.mul(e,e)),F.scale(16,F.mul(d,e))]
    out=F.zero
    for term in terms: out=F.add(out,term)
    return out

def mul19(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]=(c[i+j]+x*y)%19
    while c and c[-1]==0: c.pop()
    return c

def main():
    # F(d)=-2(d-1)h(d); h is irreducible of degree 17.
    h=[4,15]+[17]*15+[1]
    assert mul19([18,1],h)
    assert [(-2*x)%19 for x in mul19([18,1],h)]==[8,3,4]+[0]*14+[6,17]

    # Special ratio d/e=1.
    F6=FF(19,[9,6,16,18,7,2,1])
    assert irreducible_check(19,[9,6,16,18,7,2,1])
    z6,o6=F6.zero,F6.one
    R1=[F6.from_int(11),F6.from_int(-1),F6.from_int(5)]+[z6]*14+[F6.from_int(4)]
    repeated=pgcd(F6,R1,pderiv(F6,R1))
    sqf,rem=pdiv(F6,R1,repeated)
    assert not rem and len(repeated)-1==2 and len(sqf)-1==15
    assert len(pgcd(F6,sqf,pderiv(F6,sqf)))==1
    X6=[z6,o6]
    assert ppowmod(F6,X6,19**6,sqf)==pdivrem(F6,X6,sqf)
    roots6=poly_split(F6,sqf,seed=1)
    assert len(roots6)==15 and len(set(roots6))==15
    assert all(peval(F6,R1,r)==z6 for r in roots6)
    sol=[]
    for a,b,c in product([z6]+roots6,repeat=3):
        cent=F6.add(F6.add(F6.add(F6.scale(4,a),F6.scale(17,b)),
                           F6.scale(18,c)),F6.from_int(18))
        if cent==z6: sol.append((a,b,c,qform(F6,a,b,c,o6,o6)))
    assert len(sol)==16
    qzero=[(a,b,c) for a,b,c,qv in sol if qv==z6]
    assert qzero==[(o6,o6,o6)]
    assert peval(F6,pderiv(F6,R1),o6)==F6.from_int(1)

    # Generic ratio d/e!=1: d is a root of h and has degree 17.
    assert irreducible_check(19,h)
    F17=FF(19,h); z17,o17=F17.zero,F17.one; q=F17.q
    d=(0,1)+(0,)*15
    lam=F17.sub(F17.from_int(6),F17.scale(2,d))
    const=F17.add(F17.from_int(8),F17.scale(3,d))
    R=[const,F17.neg(d),F17.from_int(5)]+[z17]*14+[lam]
    X=[z17,o17]
    assert peval(F17,R,o17)==z17 and peval(F17,R,d)==z17
    assert len(pgcd(F17,R,pderiv(F17,R)))==1
    Xq=ppowmod(F17,X,q,R)
    G4=pgcd(F17,R,psub(F17,Xq,X))
    assert len(G4)-1==4
    base_roots=poly_split(F17,G4,seed=42)
    assert len(base_roots)==4 and len(set(base_roots))==4
    assert d in base_roots and o17 in base_roots
    assert all(peval(F17,R,r)==z17 for r in base_roots)

    P13,rem=pdiv(F17,R,G4)
    assert not rem and len(P13)-1==13
    invlead=F17.inv(P13[-1])
    P13=[F17.mul(x,invlead) for x in P13]
    assert P13[-1]==o17
    assert len(pgcd(F17,P13,psub(F17,ppowmod(F17,X,q,P13),X)))==1
    xq13=X
    for _ in range(13): xq13=ppowmod(F17,xq13,q,P13)
    assert xq13==pdivrem(F17,X,P13)

    K=Tower(F17,P13)
    T=(z17,o17)+(z17,)*11
    beta=K.pow(T,q)
    def frobenius_q(x):
        out=K.zero
        for coefficient in reversed(x):
            out=K.add(K.mul(out,beta),K.embed(coefficient))
        return out
    conjugates=[T]; x=T
    for _ in range(12):
        x=frobenius_q(x); conjugates.append(x)
    assert frobenius_q(x)==T and len(set(conjugates))==13
    rootsK=[K.embed(r) for r in base_roots]+conjugates
    assert len(set(rootsK))==17
    dK=K.embed(d)
    solutions=[]
    for a,b,c in product([K.zero]+rootsK,repeat=3):
        cent=K.add(K.add(K.add(K.scale(4,a),K.scale(17,b)),
                         K.scale(18,c)),K.scale(18,dK))
        if cent==K.zero: solutions.append((a,b,c))
    assert solutions==[(dK,dK,dK)]
    qd=F17.add(F17.add(F17.scale(11,F17.mul(d,d)),
                       F17.scale(16,d)),F17.from_int(11))
    assert qd!=z17

    print("d/e=1: 16 centroid triples; Q=0 only for (1,1,1), excluded by size6_two_value.py.")
    print("d/e!=1: 17 roots; unique centroid triple (d,d,d); Q=11d^2+16d+11 != 0.")
    print("Raw residue-fibre diagnostics passed for both d/e subcases.")
    print("Complete second-order exclusions: degree20_caseC_r1_audit.py and degree20_caseC_degree17_audit.py.")

if __name__=="__main__": main()
