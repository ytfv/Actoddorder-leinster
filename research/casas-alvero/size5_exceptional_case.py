from math import comb
P=19
U=(3,4,10,18)
ZERO=(0,0,0,0)

def const(c): return {ZERO:c} if c else {}
def add_poly(a,b,scale=1):
    h=a.copy()
    for e,v in b.items(): h[e]=h.get(e,0)+scale*v
    return {e:v for e,v in h.items() if v}
def mul_poly(a,b):
    h={}
    for e,v in a.items():
        for f,w in b.items():
            g=tuple(x+y for x,y in zip(e,f))
            h[g]=h.get(g,0)+v*w
    return {e:v for e,v in h.items() if v}
def pow_poly(a,n):
    r=const(1)
    for _ in range(n): r=mul_poly(r,a)
    return r
def coeff(a,e): return a.get(e,0)

def build():
    y=[]
    for i in range(4):
        e=tuple(int(i==j) for j in range(4))
        y.append(add_poly(const(1),{e:1}))
    b={0:const(1),1:const(0)}
    for slot,m in enumerate(U):
        h={}
        for j,bj in b.items():
            if j<m: h=add_poly(h,mul_poly(bj,pow_poly(y[slot],m-j)),-comb(m,j))
        b[m]=h
    W=lambda m:(comb(20,m)-20*comb(19,m))//19
    G=const(-1); H=const(comb(20,2)//19); J=const(comb(20,3)//19)
    for m in U:
        G=add_poly(G,b[m],W(m))
        H=add_poly(H,b[m],comb(20,m)*comb(20-m,2)//19)
        J=add_poly(J,b[m],comb(20,m)*comb(20-m,3)//19)
    return b,G,H,J

def trim(a):
    a=[x%P for x in a]
    while a and a[-1]==0:a.pop()
    return a
def add1(a,b):
    n=max(len(a),len(b))
    return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)])
def mul1(a,b):
    if not a or not b:return []
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%P
    return trim(c)
def divrem(a,b):
    a,b=trim(a),trim(b)
    if not b:raise ZeroDivisionError
    inv=pow(b[-1],-1,P)
    while a and len(a)>=len(b):
        s=len(a)-len(b);q=a[-1]*inv%P
        for i,x in enumerate(b):a[i+s]=(a[i+s]-q*x)%P
        a=trim(a)
    return a
def gcd(a,b):
    a,b=trim(a),trim(b)
    while b:a,b=b,divrem(a,b)
    if not a:return []
    inv=pow(a[-1],-1,P)
    return trim([x*inv%P for x in a])
def compose(poly,linear):
    out=[]
    for c in reversed(poly):
        out=mul1(out,linear)
        out=add1(out,[c])
    return out

def main():
    b,G,H,J=build()
    assert all(e[3]>=1 for e in H)
    H1={tuple(e[:3]+(e[3]-1,)):v for e,v in H.items()}
    assert coeff(H1,ZERO)%P==2 and coeff(J,ZERO)%P==12
    g0=coeff(G,ZERO)
    assert g0==-178809570 and g0%P==0 and (g0//P)%P==12
    linear=[coeff(G,tuple(int(i==j) for j in range(4)))%P for i in range(4)]
    assert linear==[4,0,17,17]
    quadratic={e:v%P for e,v in G.items() if sum(e)==2 and v%P}
    assert quadratic=={
      (2,0,0,0):4,(0,2,0,0):5,(1,1,0,0):9,
      (0,0,2,0):3,(1,0,1,0):14,(0,0,0,2):18,
      (1,0,0,1):7,(0,0,1,1):18}
    for j in range(2,17):
        k=j+2
        num=const(comb(20,k))
        for m in U:num=add_poly(num,b[m],comb(20,m)*comb(20-m,k))
        assert all(v%P==0 for v in num.values())

    Ppoly=[2,12]+[0]*15+[5]   # 5X^17+12X+2
    Qpoly=[7,9,5]             # 5X^2+9X+7
    P2m1=compose(Ppoly,[18,2])
    assert gcd(Ppoly,P2m1)==[18,1]
    assert gcd(Ppoly,Qpoly)==[1]
    assert (5*pow(-1,17,P)+12*(-1)+2)%P==4
    assert (5*pow(10,17,P)+12*10+2)%P==18
    assert (5*17+12)%P==2
    assert pow(2,16,P)==5
    print("Exceptional support exact identities and finite-field checks passed.")

if __name__=="__main__":main()
