"""Partial exact leading-residue audit for the S2 no-index-18 size-seven support.

This is deliberately NOT a complete exclusion: it treats L=0 and the
two-/three-nonzero-residue-group cases. Patterns with four or more distinct
nonzero leading residues remain open.
"""
from math import comb
from itertools import product
import sympy as sp

P = 19
E = (11, 8, 0, 5, 1, 13)       # G_1 coefficients, variables a,b,c,d,e,f
F = (9, 15, 0, 4, 5, 12)       # linear part of A_2=H_2(1)/19
x, z, w, h = sp.symbols("x z w h")


def patterns(n=6):
    out = []
    def rec(i, top, labels):
        if i == n:
            if top >= 2:
                out.append((tuple(labels), top))
            return
        for q in range(top + 2):
            rec(i + 1, max(top, q), labels + [q])
    rec(0, 0, [])
    return out


def p_add(a, b, scale=1):
    out = a.copy()
    for e, v in b.items():
        out[e] = (out.get(e, 0) + scale * v) % P
    return {e: v for e, v in out.items() if v % P}


def p_mul(a, b, maxdeg=6):
    out = {}
    for e, v in a.items():
        for q, u in b.items():
            r = tuple(i + j for i, j in zip(e, q))
            if sum(r) <= maxdeg:
                out[r] = (out.get(r, 0) + v * u) % P
    return {e: v for e, v in out.items() if v % P}


def p_pow(a, n, maxdeg=6):
    zero = (0,) * 6
    out = {zero: 1}
    for _ in range(n):
        out = p_mul(out, a, maxdeg)
    return out


def coefficient_data(support=(3, 5, 6, 10, 13, 16), maxdeg=6):
    zero = (0,) * 6
    coeff = {0: {zero: 1}}
    for i, m in enumerate(support):
        q = {zero: 1}
        unit = tuple(int(j == i) for j in range(6))
        q[unit] = 1
        cm = {}
        for j, cj in coeff.items():
            cm = p_add(cm, p_mul(cj, p_pow(q, m - j, maxdeg), maxdeg), -comb(m, j))
        coeff[m] = cm
    G = {zero: -1}
    for m, cm in coeff.items():
        if m:
            weight = (comb(20, m) - 20 * comb(19, m)) // 19
            G = p_add(G, cm, weight)
    def Ak(k):
        ans = {}
        factor = comb(20, k) // 19
        for m, cm in coeff.items():
            if m <= 20 - k:
                ans = p_add(ans, cm, factor * comb(20 - k, m))
        return ans
    return G, Ak(2), Ak(3)


def restrict(poly, pat):
    t = max(pat)
    out = {}
    for ex, c in poly.items():
        new = [0] * t
        vanish = False
        for i, power in enumerate(ex):
            g = pat[i]
            if g == 0 and power:
                vanish = True
                break
            if g:
                new[g - 1] += power
        if not vanish:
            key = tuple(new)
            out[key] = (out.get(key, 0) + c) % P
    return {e: c for e, c in out.items() if c % P}


def group_sums(pat, coeff):
    t = max(pat)
    return [sum(coeff[i] for i, g in enumerate(pat) if g == j) % P
            for j in range(1, t + 1)]


def unit_gb(polys, variables):
    gb = sp.groebner(polys, *variables, order="grevlex",
                     modulus=P, method="f5b")
    return len(gb.polys) == 1 and gb.polys[0].as_expr() == 1


def t2_audit(G):
    nonunit = []
    for pat, t in patterns():
        if t != 2:
            continue
        Eg, Fg = group_sums(pat, E), group_sums(pat, F)
        L = Fg[0] + Fg[1] * z
        root = sp.expand((L + 4) * z**17 - 4*z - L)
        D = z * (z - 1)
        if not unit_gb([Eg[0] + Eg[1]*z, root, h*D - 1], (z, h)):
            nonunit.append((pat, Eg, Fg, root))
    expected = [
        (0, 0, 1, 2, 2, 2),
        (1, 1, 0, 2, 2, 2),
        (1, 1, 1, 2, 2, 2),
        (1, 1, 2, 0, 0, 0),
        (1, 1, 2, 1, 1, 1),
        (1, 1, 2, 2, 2, 2),
    ]
    assert [q[0] for q in nonunit] == expected
    survivors = []
    for pat, Eg, Fg, root in nonunit:
        R = restrict(G, pat)
        d = min(sum(ex) for ex, c in R.items() if c)
        assert d == 2
        G2 = sum(c * z**ex[1] for ex, c in R.items() if sum(ex) == 2)
        gcd = sp.gcd(sp.Poly(root, z, modulus=P),
                     sp.Poly(sp.expand(G2), z, modulus=P))
        if gcd.degree() > 0 and sp.gcd(gcd, sp.Poly(z*(z-1), z, modulus=P)).degree() < gcd.degree():
            survivors.append((pat, sp.factor(gcd.as_expr(), modulus=P)))
    assert survivors == [((1, 1, 2, 2, 2, 2), z - 8)]
    return nonunit, survivors


def t3_audit(G):
    valid = []
    for pat, t in patterns():
        if t != 3:
            continue
        Eg, Fg = group_sums(pat, E), group_sums(pat, F)
        candidates = [j for j in (1, 2) if Eg[j] % P]
        if not candidates:
            # The unique all-zero group-sum pattern is checked with G_2 below.
            assert pat == (1, 1, 2, 3, 3, 3)
            L = 5 + 2*w
            Pz = sp.expand((L + 4)*z**17 - 4*z - L)
            Pw = sp.Poly(sp.expand((L + 4)*w**17 - 4*w - L), w, modulus=P)
            R = restrict(G, pat)
            G2 = sum(c*z**ex[1]*w**ex[2] for ex,c in R.items() if sum(ex)==2)
            res = sp.Poly(sp.resultant(Pz, G2, z), w, modulus=P)
            common = sp.gcd(Pw, res)
            assert common.as_expr() == w - 8
            at8 = sp.gcd(
                sp.Poly(6*z**17 - 4*z - 2, z, modulus=P),
                sp.Poly(sp.expand(G2.subs(w, 8)), z, modulus=P))
            assert at8.as_expr() == z - 8
            # The only common point has z=w=8, so the purported two groups merge.
            continue
        j = candidates[-1]
        k = 3 - j
        vals = [sp.Integer(1), None, None]
        vals[k] = x
        vals[j] = sp.cancel(-(Eg[0] + Eg[k]*x) * sp.mod_inverse(Eg[j], P))
        L = sum(Fg[q] * vals[q] for q in range(3))
        R1 = sp.Poly(sp.expand((L+4)*x**17 - 4*x - L), x, modulus=P)
        R2 = sp.Poly(sp.expand((L+4)*vals[j]**17 - 4*vals[j] - L), x, modulus=P)
        common = sp.gcd(R1, R2)
        D = sp.Poly(sp.expand(x*(x-1)*vals[j]*(vals[j]-1)*(x-vals[j])), x, modulus=P)
        if common.degree() > 0 and sp.gcd(common, D).degree() < common.degree():
            valid.append(pat)
    assert valid == []
    return True


def l_zero_field_check():
    # GF(19^4)=F_19[t]/(t^4+6t^2-1); t is a primitive 16th root.
    zero, one = (0,0,0,0), (1,0,0,0)
    def add(a,b): return tuple((x+y)%P for x,y in zip(a,b))
    def neg(a): return tuple((-x)%P for x in a)
    def mul(a,b):
        c=[0]*7
        for i,u in enumerate(a):
            for j,v in enumerate(b):
                c[i+j]=(c[i+j]+u*v)%P
        for k in range(6,3,-1):
            q=c[k]
            c[k-4]=(c[k-4]+q)%P
            c[k-2]=(c[k-2]-6*q)%P
        return tuple(c[:4])
    def scale(q,a): return tuple(q*v%P for v in a)
    t=(0,1,0,0)
    roots=[one]
    for _ in range(15): roots.append(mul(roots[-1],t))
    assert mul(roots[-1],t)==one and len(set(roots))==16
    V=[zero]+roots
    left={}
    for a,b,d in product(V, repeat=3):
        k=(add(add(scale(11,a),scale(8,b)),scale(5,d)),
           add(add(scale(9,a),scale(15,b)),scale(4,d)))
        left.setdefault(k,[]).append((a,b,d))
    solutions=[]
    for e,f in product(V, repeat=2):
        target=(neg(add(scale(1,e),scale(13,f))),
                neg(add(scale(5,e),scale(12,f))))
        for a,b,d in left.get(target,[]):
            solutions.append((a,b,d,e,f))
    assert solutions == [(zero,zero,zero,zero,zero)]
    return True


def first_correction_check(A2, A3):
    # Exceptional t=2 pattern: (a,b) have residue 1; (c,d,e,f) residue 8.
    zvals=(1,1,8,8,8,8)
    def eval_hom(poly, degree):
        total=0
        for ex,c in poly.items():
            if sum(ex)==degree:
                q=c
                for v,power in zip(zvals,ex):
                    q=q*pow(v,power,P)%P
                total=(total+q)%P
        return total
    A2_2=eval_hom(A2,2)
    A3_1=eval_hom(A3,1)
    assert (A2_2,A3_1)==(5,12)
    L=2
    eps=(-20*pow(L+4,-1,P))%P
    assert eps==3
    Fgroups=(5,2)
    zs=(1,8)
    M=[]; bvec=[]
    for g,zg in enumerate(zs):
        row=[]
        for q,Fq in enumerate(Fgroups):
            c=Fq*zg**2
            if q==g:
                c += 2*L*zg + 12*zg**2
            row.append(eps*c%P)
        rhs=(eps*(A2_2*zg**2 + A3_1*zg**3) + pow(zg,20,P))%P
        M.append(row); bvec.append(rhs)
    assert M == [[6,6],[10,10]] and bvec == [14,0]
    # Both equations depend on s=w_1+w_2 but demand s=4 and s=0.
    assert ( (-14*pow(6,-1,P))%P, (-0*pow(10,-1,P))%P ) == (4,0)
    return True


def main():
    G,A2,A3=coefficient_data()
    l_zero_field_check()
    t2, survivors=t2_audit(G)
    t3_audit(G)
    first_correction_check(A2,A3)
    print("PASS: L=0 is incompatible with the two-distinct-non-1-witness condition.")
    print("PASS: all t=2 leading group patterns are classified; only (1,1,2,2,2,2) reaches G2=0.")
    print("PASS: the t=3 pattern is excluded; its only G2/root common point merges two groups.")
    print("PASS: the remaining t=2 candidate has inconsistent first Hensel-correction equations.")
    print("OPEN: patterns with four, five, or six distinct nonzero leading residues are not covered.")


if __name__ == "__main__":
    main()
