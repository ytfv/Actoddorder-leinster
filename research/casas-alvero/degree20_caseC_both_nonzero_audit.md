# Degree-20 case C: exclusion of d,e both nonzero

**Date:** 2026-12-29  
**Status:** Exact residue-fibre diagnostic. The complete second-order exclusions are supplied by degree20_caseC_r1_audit.py and degree20_caseC_degree17_audit.py. This file independently cross-checks the residue root sets and centroid fibres; its raw quadratic values are not, by themselves, a complete Hensel-lift obstruction.

## Reduction

For S_C=(2,4,10,17,18,19), let (a,b,c,d,e) be the five scaled witness deviations. In the case-C first-scale equation, every nonzero witness residue r satisfies
\[
\lambda r^{17}+5r^2-dr+8e^2+3de=0,
\]
and the centroid equation is
\[
4a+17b+18c+18d=0.
\]
Assume d,e are both nonzero and scale all deviations so e=1. Substituting the witness r=e=1 into the root equation gives
\[
\lambda=6-2d.
\]
Thus the residue polynomial for every nonzero witness is
\[
R_d(r)=(6-2d)r^{17}+5r^2-dr+8+3d.
\]
Since d is itself a nonzero witness, R_d(d)=0, so
\[
F(d):=(6-2d)d^{17}+4d^2+3d+8=0.
\]
Over F19 the exact factorization is
\[
F(d)=-2(d-1)h(d),\qquad
h(X)=X^{17}-2(X^{16}+X^{15}+\cdots+X^2)-4X+4.
\]
The degree-17 factor h is irreducible over F19 (Rabin check in the script). Hence there are exactly two cases: d=1, or d has degree 17 over F19.

The raw quadratic homogeneous part of the parent equation G=f(1)/19, computed in degree20-six-support-taylor-audit.py, is
\[
Q(a,b,c,d,e)=
2a^2+13ab+7ac+3bc+17d^2+14ad+3bd+9cd+11e^2+16de.
\]
The linear part is exactly the centroid equation. At scale v(q)=1/15, a nonzero Q is decisive: its term has valuation 2/15, while the constant term has valuation 1 and terms of degree at least three have valuation at least 3/15.

## Case d=1

Here
\[
R_1(r)=4r^{17}+5r^2-r+11.
\]
Its squarefree part has degree 15 and splits over F_(19^6). The exact enumeration in degree20_caseC_both_nonzero_audit.py checks every triple
\[
(a,b,c)\in(\{0\}\cup\operatorname{Roots}(R_1))^3
\]
against 4a+17b+18c+18=0. There are exactly 16 centroid-compatible triples. This is a raw quadratic diagnostic only: Q vanishes on exactly one, (a,b,c)=(1,1,1), but nonvanishing of Q alone is not the full second-order parent equation when simple residue roots move. The complete d=1 exclusion is checked in [degree20_caseC_r1_audit.py](degree20_caseC_r1_audit.py): it computes the Hensel corrections for all 12 nontrivial simple-root tuples and the correction equations for the three repeated-root patterns. The all-one tuple has a unique Hensel lift with all five support-index witnesses equal; together with the normalized index-19 witness this is a two-value configuration, excluded by the modular gcd certificate in size6_two_value.py.

## Case d has degree 17

Let K_0=F_(19^17)=F19[d]/(h). The script verifies:
- h is irreducible of degree 17;
- R_d is squarefree;
- gcd(R_d,X^q−X) has degree 4, so R_d has four roots in K_0;
- the remaining degree-13 factor P_13 is irreducible over K_0, since it has no K_0-root and divides X^(q^13)−X, with 13 prime.

Consequently all 17 roots of R_d lie in K=F_(q^13): four in K_0 and the 13 Frobenius conjugates of a root of P_13. The script constructs this tower field, enumerates all 18^3 choices for a,b,c (zero or one of the 17 roots), and checks the centroid equation. There is exactly one solution:
\[
(a,b,c)=(d,d,d).
\]
At this tuple,
\[
Q(d,d,d,d,1)=11d^2+16d+11\ne0,
\]
because d has minimal polynomial degree 17 and the displayed polynomial has degree 2. The raw fibre computation identifies the only candidate; the complete simple-root uniqueness and final quadratic obstruction are recorded in [degree20_caseC_degree17_audit.md](degree20_caseC_degree17_audit.md). The present script is an independent full-splitting-field cross-check of the centroid fibre, not a replacement for that corrected lift argument.

## Conclusion and scope

The complete r=1 and degree-17 audits exclude both d,e≠0 cases. The present script is a residue-fibre cross-check. Combined with:
- degree20_caseC_d0e0_audit.md (d=e=0, including higher-valuation exceptional roots);
- degree20_caseC_d0e1_audit.md (d=0,e≠0);
- degree20_caseC_e0d1_audit.md (e=0,d≠0);

all four case-C branches are now closed, subject to the common initial-form/valuation bridge. The other active six-support cases still require their own audit. This is not a degree-20 solution.
