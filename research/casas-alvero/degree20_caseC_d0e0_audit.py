from itertools import product
from math import comb

P=19
ZERO2=(0,0)
ONE2=(1,0)


def add2(a,b):
    return ((a[0]+b[0])%P,(a[1]+b[1])%P)


def scale2(k,a):
    return (k*a[0]%P,k*a[1]%P)


def mul2(a,b):
    # F_19[i]/(i^2+1); -1 is nonsquare since 19 == 3 mod 4.
    return ((a[0]*b[0]-a[1]*b[1])%P,
            (a[0]*b[1]+a[1]*b[0])%P)


def pow2(a,n):
    out=ONE2
    while n:
        if n&1:out=mul2(out,a)
        a=mul2(a,a)
        n>>=1
    return out


def const(c):
    return {(0,0,0,0,0):c} if c else {}


def add_poly(a,b,scale=1):
    out=a.copy()
    for e,v in b.items():out[e]=out.get(e,0)+scale*v
    return {e:v for e,v in out.items() if v}


def mul_poly(a,b,degree=2):
    out={}
    for e,v in a.items():
        for f,w in b.items():
            g=tuple(x+y for x,y in zip(e,f))
            if sum(g)<=degree:out[g]=out.get(g,0)+v*w
    return {e:v for e,v in out.items() if v}


def pow_poly(a,n,degree=2):
    out=const(1)
    for _ in range(n):out=mul_poly(out,a,degree)
    return out


def build_case():
    support=(2,4,10,17,18)
    zero=(0,0,0,0,0)
    witnesses=[]
    for i in range(5):
        e=tuple(int(i==j) for j in range(5))
        witnesses.append(add_poly(const(1),{e:1}))
    coeff={0:const(1)}
    for slot,m in enumerate(support):
        value={}
        for j,bj in coeff.items():
            if j<m:
                value=add_poly(value,
                    mul_poly(bj,pow_poly(witnesses[slot],m-j)),
                    -comb(m,j))
        coeff[m]=value

    W=lambda m:(comb(20,m)-20*comb(19,m))//19
    G=const(-1)
    for m in support:G=add_poly(G,coeff[m],W(m))

    A={}
    for k in (2,3,4):
        value=const(comb(20,k)//19)
        for m in support:
            value=add_poly(value,coeff[m],
                           comb(20,m)*comb(20-m,k)//19)
        A[k]=value
    return G,A


def main():
    # Enumerate mu_15 in F_19^2. There are exactly 15 roots of X^15-1.
    mu15=[(a,b) for a in range(P) for b in range(P)
          if pow2((a,b),15)==ONE2]
    assert len(mu15)==15 and len(set(mu15))==15
    choices=[ZERO2]+mu15

    solutions=[]
    for a,b,c in product(choices,repeat=3):
        total=add2(add2(scale2(4,a),scale2(17,b)),scale2(18,c))
        if total==ZERO2:solutions.append((a,b,c))
    assert len(solutions)==16
    assert solutions.count((ZERO2,ZERO2,ZERO2))==1
    nonzero=[triple for triple in solutions if triple!=(ZERO2,ZERO2,ZERO2)]
    assert len(nonzero)==15
    for a,b,c in nonzero:
        assert a==c and b==scale2(11,a) and a!=ZERO2

    G,A=build_case()
    zero=(0,0,0,0,0)
    assert G[zero]==821143520
    assert G[zero]%19==0 and (G[zero]//19)%19==15
    linear=[G.get(tuple(int(i==j) for j in range(5)),0)%19
            for i in range(5)]
    assert linear==[4,17,18,18,0]
    quadratic={e:v%19 for e,v in G.items()
               if sum(e)==2 and v%19}
    assert quadratic=={
        (2,0,0,0,0):2,
        (1,1,0,0,0):13,
        (1,0,1,0,0):7,
        (0,1,1,0,0):3,
        (0,0,0,2,0):17,
        (1,0,0,1,0):14,
        (0,1,0,1,0):3,
        (0,0,1,1,0):9,
        (0,0,0,0,2):11,
        (0,0,0,1,1):16,
    }
    value=sum(v*(1**e[0])*(11**e[1])*(1**e[2])
              for e,v in quadratic.items() if e[3]==0 and e[4]==0)%19
    assert value==14

    # The raw quadratic value is not the full second-order obstruction:
    # simple-root Hensel displacement contributes through the linear part
    # E=(4,17,18) of G. Normalize the common scale so (a,b,c)=(1,11,1).
    # Here B=(6,4,12).(a,b,c)=5 and
    # P1(Z)=B+4Z-(B+18)Z^15+14Z^16.
    B=(6+4*11+12)%19
    assert B==5
    def P1(z):
        return (B+4*z-(B+18)*pow(z,15,19)+14*pow(z,16,19))%19
    def P0prime(z):
        return (210*pow(z,14,19))%19
    assert (P1(1),P1(11))==(0,9)
    assert (P0prime(1),P0prime(11))==(1,7)
    delta_a=(-P1(1)*pow(P0prime(1),-1,19))%19
    delta_b=(-P1(11)*pow(P0prime(11),-1,19))%19
    delta_c=delta_a
    assert (delta_a,delta_b,delta_c)==(0,15,0)
    linear_hensel_correction=(4*delta_a+17*delta_b+18*delta_c)%19
    corrected_second_order=(linear_hensel_correction+value)%19
    assert (linear_hensel_correction,corrected_second_order)==(8,3)
    assert corrected_second_order!=0

    # The low-degree Taylor data defining the higher-scale initial form.
    assert {e:v%19 for e,v in A[2].items() if sum(e)<=2 and v%19}=={
        (0,0,0,0,2):8,(0,0,0,1,1):3}
    assert {e:v%19 for e,v in A[3].items() if sum(e)<=1 and v%19}=={
        (0,0,0,1,0):18}
    assert {e:v%19 for e,v in A[4].items() if sum(e)==0 and v%19}=={
        (0,0,0,0,0):5}

    # Higher-scale polynomial R(r)=5r^2-dr+8e^2+3de.
    # If d=0,e!=0: R(e)=13e^2. If e=0,d!=0: R(d)=4d^2.
    # If d,e!=0: R(e)=0 forces d=3e, then R(d)=15e^2.
    assert 13%19 and 4%19 and 15%19
    assert (13+2*3)%19==0
    assert (4*3**2+8+3*3)%19==15

    print("Case C d=e=0: 15 nonzero first-scale triples, all (x,11x,x).")
    print("Raw quadratic G value is 14*x^2; Hensel linear correction is 8*x^2.")
    print("Corrected second-order coefficient is 3*x^2 != 0; higher-scale branches all fail.")


if __name__=="__main__":
    main()
