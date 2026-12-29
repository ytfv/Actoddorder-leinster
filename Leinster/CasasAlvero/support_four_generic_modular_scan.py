#!/usr/bin/env python3
"""Finite-field screening of the nonsingular generic support-four branch.

For each support {1,s,t,u}, construct P0,Hs0,Ht0 and their two X-resultants.
A maximum-weight matching in each Sylvester matrix bounds the z-degree.
Interpolate over GF(p) at points where Delta(z) != 0, then inspect the
modular gcd away from z*Delta.

IMPORTANT: this is a screening computation, NOT by itself a
characteristic-zero exclusion. A common characteristic-zero factor could
exceptionally collapse onto a factor of z*Delta modulo this prime. Any
positive conclusion still needs an exact Bezout/lifting argument or a
rigorous bad-prime bound.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import math
import sys
import time

import sympy as sp

X, Z = sp.symbols("X Z")
DEFAULT_PRIME = 65521


def max_weight_matching(weights: list[list[int | None]]) -> int:
    """Maximum weight of a perfect matching (Hungarian algorithm)."""
    n = len(weights)
    finite = [w for row in weights for w in row if w is not None]
    if not finite:
        raise ArithmeticError("empty Sylvester matrix support")
    max_w = max(finite)
    inf = 10**12
    cost = [[max_w-w if w is not None else inf for w in row] for row in weights]
    u, v, p, way = [0]*(n+1), [0]*(n+1), [0]*(n+1), [0]*(n+1)
    for i in range(1,n+1):
        p[0] = i
        j0 = 0
        minv, used = [inf]*(n+1), [False]*(n+1)
        while True:
            used[j0] = True
            i0 = p[j0]
            delta, j1 = inf, 0
            for j in range(1,n+1):
                if not used[j]:
                    cur = cost[i0-1][j-1]-u[i0]-v[j]
                    if cur < minv[j]:
                        minv[j], way[j] = cur, j0
                    if minv[j] < delta:
                        delta, j1 = minv[j], j
            if delta >= inf//2:
                raise ArithmeticError("no perfect matching in Sylvester support graph")
            for j in range(n+1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break
    total = 0
    for j in range(1,n+1):
        value = weights[p[j]-1][j-1]
        if value is None:
            raise ArithmeticError("matching used a zero Sylvester entry")
        total += value
    return total


def coefficient_degrees(poly: sp.Poly) -> list[int | None]:
    """z-degrees of x-coefficients, in descending x-degree order."""
    dx = poly.degree()
    return [
        None if sp.expand(poly.nth(k)) == 0
        else sp.Poly(sp.expand(poly.nth(k)), Z).degree()
        for k in range(dx,-1,-1)
    ]


def resultant_degree_bound(f_degrees, g_degrees, degree_f, degree_g) -> int:
    """Maximum z-degree among determinant monomials of Res_X(f,g)."""
    size = degree_f + degree_g
    weights = [[None]*size for _ in range(size)]
    for shift in range(degree_g):
        for index, deg_z in enumerate(f_degrees):
            if deg_z is not None and shift+index < size:
                weights[shift][shift+index] = deg_z
    for shift in range(degree_f):
        row = degree_g+shift
        for index, deg_z in enumerate(g_degrees):
            if deg_z is not None and shift+index < size:
                weights[row][shift+index] = deg_z
    return max_weight_matching(weights)


def build_polynomials(s, t, u):
    if not (2 <= s < t < u <= 18):
        raise ValueError(f"invalid support {(s,t,u)}")
    D = -math.comb(20,u)*Z**(20-u)
    M = sp.Matrix([[1,1,1],[1,s,t],[Z,Z**s,Z**t]])
    rhs = sp.Matrix([-1-D,-20-u*D,-Z**20-D*Z**u])
    delta = sp.Poly(sp.expand(M.det()),Z,domain=sp.ZZ)
    if delta.is_zero:
        raise ArithmeticError(f"identically singular Cramer matrix {(s,t,u)}")
    numerators=[]
    for col in range(3):
        tmp=M.copy()
        tmp[:,col]=rhs
        numerators.append(sp.expand(tmp.det()))
    A0,B0,C0=numerators
    R=sp.ZZ.poly_ring(Z)
    P0=sp.Poly(sp.expand(
        delta.as_expr()*X**20+A0*X+B0*X**s+C0*X**t
        +D*delta.as_expr()*X**u
    ),X,domain=R)
    Hs0=sp.Poly(sp.expand(
        delta.as_expr()*math.comb(20,s)*X**(20-s)+B0
        +math.comb(t,s)*C0*X**(t-s)
        +math.comb(u,s)*D*delta.as_expr()*X**(u-s)
    ),X,domain=R)
    Ht0=sp.Poly(sp.expand(
        delta.as_expr()*math.comb(20,t)*X**(20-t)+C0
        +math.comb(u,t)*D*delta.as_expr()*X**(u-t)
    ),X,domain=R)
    return delta,P0,Hs0,Ht0


def det3_mod(a, prime):
    return (
        a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
        -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
        +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0])
    ) % prime


def scalar_resultant(s,t,u,zv,order,prime):
    """Fixed-degree resultant at one z-value; called only for Delta(z) != 0."""
    zv %= prime
    Dv=(-math.comb(20,u)*pow(zv,20-u,prime))%prime
    M=[[1,1,1],[1,s,t],[zv,pow(zv,s,prime),pow(zv,t,prime)]]
    rhs=[(-1-Dv)%prime,(-20-u*Dv)%prime,
         (-pow(zv,20,prime)-Dv*pow(zv,u,prime))%prime]
    delta=det3_mod(M,prime)
    if delta==0:
        raise ValueError("interpolation node lies on Delta=0")
    nums=[]
    for col in range(3):
        tmp=[row[:] for row in M]
        for row in range(3):
            tmp[row][col]=rhs[row]
        nums.append(det3_mod(tmp,prime))
    A0,B0,C0=nums
    fdata={20:delta,1:A0,s:B0,t:C0,u:Dv*delta}
    if order==s:
        gdata={
            20-s:delta*math.comb(20,s),0:B0,
            t-s:C0*math.comb(t,s),u-s:Dv*delta*math.comb(u,s)
        }
    elif order==t:
        gdata={
            20-t:delta*math.comb(20,t),0:C0,
            u-t:Dv*delta*math.comb(u,t)
        }
    else:
        raise ValueError("order must be s or t")
    f=sp.Poly.from_dict(
        {(e,):a%prime for e,a in fdata.items() if a%prime},
        (X,),modulus=prime
    )
    g=sp.Poly.from_dict(
        {(e,):a%prime for e,a in gdata.items() if a%prime},
        (X,),modulus=prime
    )
    if f.degree()!=20 or g.degree()!=20-order:
        raise ArithmeticError(f"input X-degree dropped at {(s,t,u,zv)}")
    return int(f.resultant(g))%prime


def interpolate(nodes,values,prime):
    """Newton divided-difference interpolation; return low-first coefficients."""
    if len(nodes)!=len(values) or not nodes:
        raise ValueError("bad interpolation data")
    if len({q%prime for q in nodes})!=len(nodes):
        raise ValueError("duplicate interpolation nodes")
    diff=[v%prime for v in values]
    newton=[]
    for order in range(len(nodes)):
        newton.append(diff[0])
        if order<len(nodes)-1:
            nxt=[]
            for i in range(len(diff)-1):
                den=(nodes[i+order+1]-nodes[i])%prime
                if den==0:
                    raise ArithmeticError("zero divided-difference denominator")
                nxt.append((diff[i+1]-diff[i])*pow(den,-1,prime)%prime)
            diff=nxt
    coeff=[0]*len(nodes)
    basis=[1]
    for order,value in enumerate(newton):
        for i,b in enumerate(basis):
            coeff[i]=(coeff[i]+value*b)%prime
        if order<len(nodes)-1:
            nxt=[0]*(len(basis)+1)
            for i,b in enumerate(basis):
                nxt[i]=(nxt[i]-nodes[order]*b)%prime
                nxt[i+1]=(nxt[i+1]+b)%prime
            basis=nxt
    while len(coeff)>1 and coeff[-1]==0:
        coeff.pop()
    return coeff


def eval_coeffs(coeff,x,prime):
    value=0
    for a in reversed(coeff):
        value=(value*x+a)%prime
    return value


def scan_support(s,t,u,prime):
    delta,P0,Hs0,Ht0=build_polynomials(s,t,u)
    delta_mod=sp.Poly(delta.as_expr(),Z,modulus=prime)
    if delta_mod.degree()!=delta.degree():
        raise ArithmeticError(f"Delta degree dropped modulo p at {(s,t,u)}")

    bs=resultant_degree_bound(coefficient_degrees(P0),coefficient_degrees(Hs0),20,20-s)
    bt=resultant_degree_bound(coefficient_degrees(P0),coefficient_degrees(Ht0),20,20-t)
    if max(bs,bt)>=prime-1:
        raise ValueError("prime too small for interpolation bounds")

    nodes,vs,vt=[],[],[]
    point=0
    while len(nodes)<=max(bs,bt):
        if delta_mod.eval(point)!=0:
            nodes.append(point)
            if len(vs)<=bs:
                vs.append(scalar_resultant(s,t,u,point,s,prime))
            if len(vt)<=bt:
                vt.append(scalar_resultant(s,t,u,point,t,prime))
        point+=1
        if point>=prime:
            raise ArithmeticError("ran out of interpolation nodes")
    cs=interpolate(nodes[:bs+1],vs,prime)
    ct=interpolate(nodes[:bt+1],vt,prime)
    ds,dt=len(cs)-1,len(ct)-1
    if (ds,dt)!=(bs,bt):
        raise ArithmeticError(
            f"resultant degree not attained at {(s,t,u)}: Rs={ds}/{bs}, Rt={dt}/{bt}"
        )

    # Fresh evaluations validate the reconstructed modular resultants.
    checks=[]
    candidate=point+17
    while len(checks)<3:
        candidate%=prime
        if candidate not in nodes and delta_mod.eval(candidate)!=0:
            checks.append(candidate)
        candidate+=1
    for q in checks:
        if scalar_resultant(s,t,u,q,s,prime)!=eval_coeffs(cs,q,prime):
            raise ArithmeticError(f"R_s interpolation check failed at {(s,t,u,q)}")
        if scalar_resultant(s,t,u,q,t,prime)!=eval_coeffs(ct,q,prime):
            raise ArithmeticError(f"R_t interpolation check failed at {(s,t,u,q)}")

    Rs=sp.Poly.from_list(list(reversed(cs)),gens=Z,modulus=prime)
    Rt=sp.Poly.from_list(list(reversed(ct)),gens=Z,modulus=prime)
    common=sp.gcd(Rs,Rt).monic()
    singular=sp.Poly(Z*delta_mod.as_expr(),Z,modulus=prime).sqf_part().monic()
    radical=common.sqf_part().monic()
    supported=sp.rem(radical,singular).is_zero
    sha_s=hashlib.sha256(b"".join(a.to_bytes(4,"big") for a in cs)).hexdigest()[:16]
    sha_t=hashlib.sha256(b"".join(a.to_bytes(4,"big") for a in ct)).hexdigest()[:16]
    return (s,t,u,delta.degree(),bs,ds,bt,dt,common.degree(),
            radical.degree(),int(supported),str(common.as_expr()),sha_s,sha_t)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime",type=int,default=DEFAULT_PRIME)
    parser.add_argument("--start",type=int,default=0)
    parser.add_argument("--stop",type=int,default=680)
    args=parser.parse_args()
    supports=[(s,t,u) for s in range(2,18)
              for t in range(s+1,19) for u in range(t+1,19)]
    if len(supports)!=680:
        raise AssertionError(f"expected 680 supports, got {len(supports)}")
    if not (0<=args.start<args.stop<=680):
        parser.error("require 0 <= --start < --stop <= 680")
    if not sp.isprime(args.prime):
        parser.error(f"not a prime: {args.prime}")

    started=time.time()
    rows=[]
    off_singular=[]
    for idx,support in enumerate(supports[args.start:args.stop],start=1):
        row=scan_support(*support,args.prime)
        rows.append(row)
        if row[10]!=1:
            off_singular.append(row)
        if idx%10==0:
            print(
                f"checked {args.start+idx}/{args.stop}; "
                f"off-singular gcds={len(off_singular)}; "
                f"elapsed={time.time()-started:.1f}s",
                file=sys.stderr,flush=True
            )
    writer=csv.writer(sys.stdout,lineterminator="\n")
    writer.writerow([
        "s","t","u","degree_Delta","bound_Rs","degree_Rs_mod",
        "bound_Rt","degree_Rt_mod","degree_gcd_mod","degree_gcd_radical",
        "gcd_radical_supported_on_zDelta","gcd_mod","sha256_Rs","sha256_Rt"
    ])
    writer.writerows(rows)
    print(
        f"PASS: {len(rows)} supports scanned; off-singular modular gcds="
        f"{len(off_singular)}; elapsed={time.time()-started:.1f}s",
        file=sys.stderr,flush=True
    )
    if off_singular:
        raise SystemExit(2)


if __name__=="__main__":
    main()
