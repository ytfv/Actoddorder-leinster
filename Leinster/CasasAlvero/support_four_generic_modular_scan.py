#!/usr/bin/env python3
"""Finite-field screening of the nonsingular generic support-four branch.

For each support {1,s,t,u}, construct P0,Hs0,Ht0 and their two X-resultants.
A maximum-weight matching in each Sylvester matrix bounds the z-degree.
Interpolate over GF(p) at points where Delta(z) != 0, then inspect the
modular gcd away from z*Delta.

IMPORTANT: a modular gcd supported on z*Delta is only a screen by itself:
a characteristic-zero factor could exceptionally reduce onto the singular
locus modulo this prime.  The scan now also computes an exact lifting test.
For each irreducible q | z*Delta, a minimum-weight Sylvester matching gives
a rigorous lower bound on ord_q of each resultant.  Their common product is
an exact characteristic-zero divisor of both resultants.  If its degree is
preserved modulo p and it equals the complete modular gcd, the row is
upgraded to an exact Q[z] gcd certificate by degree preservation and Gauss'
lemma.  Rows without that flag remain screening data, not exclusions.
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
    # Verify the Hungarian dual inequalities on every allowed edge and
    # tightness on every matched edge.  This supplies a checkable optimality
    # certificate for the maximum-weight Sylvester assignment.
    for i in range(n):
        for j in range(n):
            if weights[i][j] is not None:
                if cost[i][j] - u[i+1] - v[j+1] < 0:
                    raise ArithmeticError(
                        f"maximum-degree Hungarian dual infeasible at {(i,j)}"
                    )

    total = 0
    primal_cost = 0
    for j in range(1,n+1):
        row = p[j] - 1
        col = j - 1
        value = weights[row][col]
        if value is None:
            raise ArithmeticError("matching used a zero Sylvester entry")
        if cost[row][col] - u[row+1] - v[col+1] != 0:
            raise ArithmeticError("maximum-degree matched edge is not tight")
        total += value
        primal_cost += cost[row][col]
    dual_cost = sum(u[1:]) + sum(v[1:])
    if primal_cost != dual_cost:
        raise ArithmeticError("maximum-degree Hungarian primal/dual values disagree")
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


def hungarian_min_cost(cost):
    """Minimum-cost perfect assignment with explicit primal/dual output."""
    n = len(cost)
    if not n or any(len(row) != n for row in cost):
        raise ValueError("assignment matrix must be nonempty and square")
    inf = 10**18
    u = [0] * (n + 1)
    v = [0] * (n + 1)
    p = [0] * (n + 1)
    way = [0] * (n + 1)
    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        minv = [inf] * (n + 1)
        used = [False] * (n + 1)
        while True:
            used[j0] = True
            i0 = p[j0]
            delta = inf
            j1 = 0
            for j in range(1, n + 1):
                if not used[j]:
                    cur = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j] = cur
                        way[j] = j0
                    if minv[j] < delta:
                        delta = minv[j]
                        j1 = j
            if delta >= inf // 2:
                raise ArithmeticError("no perfect matching in valuation matrix")
            for j in range(n + 1):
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
    assignment = [-1] * n
    for j in range(1, n + 1):
        if p[j]:
            assignment[p[j] - 1] = j - 1
    if any(j < 0 for j in assignment):
        raise ArithmeticError("incomplete valuation assignment")
    return assignment, u, v


def sylvester_entry_polynomials(f, g):
    """Return the Sylvester matrix with entries in ZZ[Z]."""
    m, n = f.degree(), g.degree()
    size = m + n
    fcoeff = [
        None if sp.expand(f.nth(k)) == 0
        else sp.Poly(sp.expand(f.nth(k)), Z, domain=sp.ZZ)
        for k in range(m, -1, -1)
    ]
    gcoeff = [
        None if sp.expand(g.nth(k)) == 0
        else sp.Poly(sp.expand(g.nth(k)), Z, domain=sp.Z)
        for k in range(n, -1, -1)
    ]
    rows = []
    for shift in range(n):
        row = [None] * size
        for index, coefficient in enumerate(fcoeff):
            if coefficient is not None:
                row[shift + index] = coefficient
        rows.append(row)
    for shift in range(m):
        row = [None] * size
        for index, coefficient in enumerate(gcoeff):
            if coefficient is not None:
                row[shift + index] = coefficient
        rows.append(row)
    if len(rows) != size or any(len(row) != size for row in rows):
        raise AssertionError("incorrect Sylvester matrix dimensions")
    return rows


def valuation_by_factor(poly, factor):
    """Exact exponent of an irreducible primitive factor in a ZZ[Z] entry."""
    if poly is None or poly.is_zero:
        return None
    quotient = poly
    order = 0
    while not quotient.is_zero and quotient.rem(factor).is_zero:
        quotient = quotient.exquo(factor)
        order += 1
    return order


def min_valuation_matching(matrix, factor):
    """Lower-bound ord_factor(det(Sylvester)) by minimum assignment weight.

    Every nonzero determinant monomial selects a perfect matching of entries.
    Its factor valuation is the sum of the selected entry valuations, so the
    minimum-weight perfect matching is a rigorous lower bound for the
    determinant's valuation. A Hungarian primal/dual check certifies the
    minimum rather than relying only on the returned assignment.
    """
    n = len(matrix)
    weights = [[None] * n for _ in range(n)]
    for i, row in enumerate(matrix):
        for j, entry in enumerate(row):
            if entry is not None and not entry.is_zero:
                weights[i][j] = valuation_by_factor(entry, factor)
    finite = [w for row in weights for w in row if w is not None]
    if not finite:
        raise ArithmeticError("empty Sylvester coefficient support")
    missing = 10**9
    costs = [
        [missing if weight is None else weight for weight in row]
        for row in weights
    ]
    assignment, dual_u, dual_v = hungarian_min_cost(costs)
    for i in range(n):
        for j in range(n):
            if weights[i][j] is not None:
                if costs[i][j] - dual_u[i+1] - dual_v[j+1] < 0:
                    raise ArithmeticError(
                        f"valuation Hungarian dual infeasible at {(i,j)}"
                    )
    for i, j in enumerate(assignment):
        if weights[i][j] is None:
            raise ArithmeticError("valuation matching used a zero entry")
        if costs[i][j] - dual_u[i+1] - dual_v[j+1] != 0:
            raise ArithmeticError("valuation Hungarian matched edge is not tight")
    primal = sum(costs[i][j] for i, j in enumerate(assignment))
    dual = sum(dual_u[1:]) + sum(dual_v[1:])
    if primal != dual:
        raise ArithmeticError("valuation Hungarian primal/dual values disagree")
    return sum(weights[i][j] for i, j in enumerate(assignment))


def guaranteed_singular_common_factor(delta, P0, Hs0, Ht0):
    """Construct a guaranteed common divisor supported on Z*Delta over Q[Z]."""
    base = sp.Poly(sp.expand(Z * delta.as_expr()), Z, domain=sp.ZZ)
    _, factors = sp.factor_list(base.as_expr(), Z)
    matrix_s = sylvester_entry_polynomials(P0, Hs0)
    matrix_t = sylvester_entry_polynomials(P0, Ht0)
    divisor = sp.Integer(1)
    details = []
    for factor_expr, _multiplicity in factors:
        factor = sp.Poly(factor_expr, Z, domain=sp.ZZ)
        vs = min_valuation_matching(matrix_s, factor)
        vt = min_valuation_matching(matrix_t, factor)
        exponent = min(vs, vt)
        if exponent:
            divisor *= factor.as_expr() ** exponent
        details.append((str(factor.as_expr()), vs, vt, exponent))
    return sp.Poly(sp.expand(divisor), Z, domain=sp.ZZ), details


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
    # The radical gcd is supported on z*Delta precisely when it divides its radical.\n    supported=sp.rem(singular,radical).is_zero

    # Lift the modular gcd to characteristic zero whenever its degree matches
    # a common factor forced by exact Sylvester valuation bounds. For each
    # irreducible q | Z*Delta, the minimum assignment weight of ord_q(entry)
    # is a lower bound for ord_q of the determinant. Their common product is
    # therefore an exact characteristic-zero divisor of both resultants.
    guaranteed, valuation_details = guaranteed_singular_common_factor(
        delta, P0, Hs0, Ht0
    )
    guaranteed_mod = sp.Poly(guaranteed.as_expr(), Z, modulus=prime)
    guaranteed_degree_preserved = guaranteed_mod.degree() == guaranteed.degree()
    exact_lift = (
        guaranteed_degree_preserved
        and common.degree() == guaranteed_mod.degree()
        and sp.rem(common, guaranteed_mod).is_zero
    )

    sha_s=hashlib.sha256(b"".join(a.to_bytes(4,"big") for a in cs)).hexdigest()[:16]
    sha_t=hashlib.sha256(b"".join(a.to_bytes(4,"big") for a in ct)).hexdigest()[:16]
    details_text=";".join(f"{q}:{vs}:{vt}:{e}" for q,vs,vt,e in valuation_details)
    return (s,t,u,delta.degree(),bs,ds,bt,dt,common.degree(),
            radical.degree(),int(supported),str(common.as_expr()),sha_s,sha_t,
            guaranteed.degree(),int(exact_lift),str(guaranteed.as_expr()),
            int(guaranteed_degree_preserved),details_text)


def scan_support_with_fallback(s, t, u, primes):
    """Try independent good primes until one gives an exact Q[z] gcd lift.

    A modular gcd that is larger than the Sylvester-forced common divisor can
    be a bad-prime artefact.  Such a row is never promoted to an exclusion:
    retry at another prime.  The returned row records every prime attempt.
    """
    if not primes or len(set(primes)) != len(primes):
        raise ValueError("prime list must be nonempty and contain no duplicates")
    attempts = []
    last_row = None
    for prime in primes:
        row = scan_support(s, t, u, prime)
        attempts.append((prime, row[8], row[15], row[10], row[14]))
        last_row = row
        if row[15] == 1:
            break
    assert last_row is not None
    attempt_text = ";".join(
        f"{prime}:{gcd_degree}:{exact_lift}:{supported}:{factor_degree}"
        for prime, gcd_degree, exact_lift, supported, factor_degree in attempts
    )
    return last_row + (
        attempts[-1][0],
        len(attempts),
        ";".join(str(item[0]) for item in attempts),
        attempt_text,
    )


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime",type=int,default=DEFAULT_PRIME)
    parser.add_argument(
        "--fallback-primes",
        type=int,
        nargs="*",
        default=[65519, 65537],
        help="independent primes tried only if the primary prime does not lift exactly",
    )
    parser.add_argument("--start",type=int,default=0)
    parser.add_argument("--stop",type=int,default=680)
    parser.add_argument(
        "--require-exact-lifts",
        action="store_true",
        help="exit nonzero unless every support has a characteristic-zero gcd certificate",
    )
    args=parser.parse_args()
    supports=[(s,t,u) for s in range(2,18)
              for t in range(s+1,19) for u in range(t+1,19)]
    if len(supports)!=680:
        raise AssertionError(f"expected 680 supports, got {len(supports)}")
    if not (0<=args.start<args.stop<=680):
        parser.error("require 0 <= --start < --stop <= 680")
    primes=[args.prime]+[p for p in args.fallback_primes if p!=args.prime]
    if len(set(primes))!=len(primes):
        parser.error("primary and fallback primes must be distinct")
    for prime in primes:
        if not sp.isprime(prime):
            parser.error(f"not a prime: {prime}")

    started=time.time()
    rows=[]
    unresolved=[]
    fallback_used=[]
    off_singular=[]
    for idx,support in enumerate(supports[args.start:args.stop],start=1):
        row=scan_support_with_fallback(*support,primes)
        rows.append(row)
        if row[15]!=1:
            unresolved.append(row)
            if row[10]!=1:
                off_singular.append(row)
        if row[20]>1:
            fallback_used.append(row)
        if idx%10==0:
            print(
                f"checked {args.start+idx}/{args.stop}; "
                f"exact lifts={idx-len(unresolved)}; "
                f"fallbacks used={len(fallback_used)}; "
                f"unresolved={len(unresolved)}; "
                f"elapsed={time.time()-started:.1f}s",
                file=sys.stderr,flush=True
            )
    writer=csv.writer(sys.stdout,lineterminator="\n")
    writer.writerow([
        "s","t","u","degree_Delta","bound_Rs","degree_Rs_mod",
        "bound_Rt","degree_Rt_mod","degree_gcd_mod","degree_gcd_radical",
        "gcd_radical_supported_on_zDelta","gcd_mod","sha256_Rs","sha256_Rt",
        "degree_guaranteed_common_factor","exact_charzero_gcd_lift",
        "guaranteed_common_factor","guaranteed_factor_degree_preserved",
        "factor_valuation_bounds","lift_prime","primes_attempted_count",
        "primes_attempted","attempts_prime_gcd_exact_supported_factor_degree"
    ])
    writer.writerows(rows)
    print(
        f"SCAN COMPLETE: {len(rows)} supports; exact characteristic-zero lifts="
        f"{len(rows)-len(unresolved)}; fallback-prime rows={len(fallback_used)}; "
        f"unresolved={len(unresolved)}; off-singular final modular gcds="
        f"{len(off_singular)}; elapsed={time.time()-started:.1f}s",
        file=sys.stderr,flush=True
    )
    if args.require_exact_lifts and unresolved:
        raise SystemExit(3)


if __name__=="__main__":
    main()
