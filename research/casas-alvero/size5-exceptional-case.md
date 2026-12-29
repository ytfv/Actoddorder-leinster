# Complete p-adic exclusion of the exceptional degree-20 five-support case

**Date:** 2026-12-29  
**Status:** The last of the five all-active support candidates is excluded by an explicit valuation case split. Together with the other four exclusions and the established support-size-four result, this proves that a nontrivial degree-20 Casas–Alvero polynomial must have at least six nonleading nonzero binomial coefficients. It does not exclude support size six or larger, so degree 20 and the unrestricted conjecture remain open.

## Setup

The only candidate not covered by the first-order/second-order argument in size5-four-candidate-audit.md is U=(3,4,10,18), with S=U∪{19}. Normalize the index-19 witness to 1 and write y3=1+u, y4=1+v, y10=1+w, y18=1+t. Generate b_m by b0=1, b1=0 and
\[
b_m=-\sum_{j<m}\binom mj b_jy_m^{m-j}.
\]
Set
\[
G=-1+\sum_{m\in U}W(m)b_m,\quad
W(m)=\frac{\binom{20}{m}-20\binom{19}{m}}{19},
\quad H=\frac{f''(1)}{2\cdot19},\quad J=\frac{f'''(1)}{6\cdot19}.
\]
The exact identities checked in size5_exceptional_case.py are:
- H=tH1 exactly, with H1≡2 mod the maximal ideal.
- J≡12.
- G has constant term −178809570, of 19-adic valuation exactly 1.
- The linear part of G is 4u+17w+17t.
- The quadratic part of G modulo 19 is
\[
4u^2+9uv+5v^2+3w^2+14uw+18t^2+7ut+18wt.
\]
- Every coefficient K_j of z^j in f(1+z)/(19z²), for 2≤j≤16 after H and J, is integral. The last two terms are (20/19)z^17+(1/19)z^18.

Since f(1)=f'(1)=0, every nonzero root difference z=y−1 satisfies
\[
0=H+Jz+\sum_{j=2}^{16}K_jz^j
  +\frac{20}{19}z^{17}+\frac1{19}z^{18}.
\tag{*}
\]
All u,v,w,t lie in the maximal ideal because every support-index witness reduces to 1.

## Case 1: t=0

Then H=0 exactly. For any nonzero root difference z, divide (*) by 19z:
\[
0=J+\sum_{j=2}^{16}K_jz^{j-1}
  +\frac{20}{19}z^{16}+\frac1{19}z^{17}.
\]
J is a unit. Valuation comparison forces v(z)=1/16: below 1/16 the z^16/19 term is uniquely smallest; above 1/16 the J term is uniquely smallest. The leading equation fixes z^16/19 to the same nonzero residue for every such root. Ratios of distinct nonzero root differences therefore lie in μ16.

The leading part of G is 4u+17w. If exactly one of u,w is nonzero it cannot vanish. If both are nonzero, w/u=−4/17=2 mod 19, but 2^16≡5 mod 19, so 2 is not in μ16. Hence u=w=0.

With t=u=w=0, the first possible nonconstant term of G is 5v². If v were nonzero, it would have valuation 1/8, below the degree-at-least-three terms (at least 3/16) and the constant term (valuation 1). Thus v=0, leaving G equal to its nonzero constant term. Contradiction.

## Case 2: t≠0

Use (*) with z=t and H=tH1. Since H1+J≡2+12=14 is a unit, valuation comparison between t(H1+J) and (20/19)t^17 forces v(t)=1/16. Applying (*) to any other nonzero root difference z similarly forces v(z)=1/16.

Put ξ=z/t. Divide (*) by t and reduce. Using the equation for z=t to eliminate the common scale gives
\[
P(\xi)=5\xi^{17}+12\xi+2=0.
\tag{P}
\]
This holds for ξ_u=u/t and ξ_w=w/t when u,w are nonzero.

The linear initial equation from G is 4ξ_u+17ξ_w+17=0. If ξ_u=0, then ξ_w=−1, but P(−1)=4. If ξ_w=0, then ξ_u=10, but P(10)=18. Thus both are nonzero and ξ_w=2ξ_u−1. The exact finite-field calculation
\[
\gcd(P(X),P(2X-1))=X-1
\quad\text{in }\mathbb F_{19}[X]
\]
forces both residues to be 1. Since P'(1)≡2 is nonzero, Hensel uniqueness for the root-ratio equation gives u=w=t exactly.

After substituting u=w=t, the quadratic initial form of G becomes
\[
t^2(7+9\xi_v+5\xi_v^2),\qquad \xi_v=v/t.
\]
The remaining linear term has valuation 17/16, the constant term valuation 1, and terms of degree at least three valuation at least 3/16; all are higher than 2/16. Hence Q(ξ_v)=7+9ξ_v+5ξ_v²=0. If v=0 this is impossible. If v≠0, (P) also gives P(ξ_v)=0, whereas gcd(P,Q)=1 in F19[X]. Contradiction.

Both cases are impossible. Thus U=(3,4,10,18) is excluded.

## Consequence

The other four five-support candidates are excluded in size5-four-candidate-audit.md using the exact μ17 leading-residue enumeration and second-order Taylor equations. Therefore all five-support cases are excluded. Combined with sparse_four_support.md, every nontrivial degree-20 CA polynomial must have at least six nonleading nonzero coefficients.

This is a support lower bound, not a degree-20 solution. The 14 supports in size6_frontier.md remain the next finite frontier. The algebraic-realization/valuation bridge and finite p-adic certificates should still be formalized in Lean and subjected to independent review before being advertised as a completed theorem.
