# Degree-20 case C: exclusion of the branch d=e=0

**Date:** 2026-12-29  
**Status:** Exact residue and Taylor elimination, including the higher-valuation subcase. This closes one of the two remaining case-C branches, conditional on the case-C Newton-polygon reduction in degree20_m6_lifting_checkpoint.md. It does not close case C with d,e both nonzero, nor case D.

For support
\[
S_C=(2,4,10,17,18,19),
\]
write the five scaled witness deviations in increasing support-index order as (a,b,c,d,e). The case-C initial equation at the first scale v(q)=1/15 is
\[
\lambda r^{17}+5r^2-dr+8e^2+3de=0
\]
for every nonzero scaled witness residue r, and the first-order centroid equation is
\[
4a+17b+18c+18d=0.
\]
In the branch d=e=0, this becomes \(\lambda r^{17}+5r^2=0\). Hence every nonzero a,b,c has the same 15th power, and ratios of nonzero entries lie in μ15. The common scalar λ is immaterial to the ratios.

## First-scale residue enumeration

Divide a,b,c by any one nonzero entry. The centroid equation becomes
\[
4a+17b+18c=0,\qquad a,b,c\in\{0\}\cup\mu_{15}.
\]
The field \(\mathbb F_{19^2}=\mathbb F_{19}[i]/(i^2+1)\) contains μ15. The exact enumeration in degree20_caseC_d0e0_audit.py checks all 16^3 assignments and finds exactly:
- (a,b,c)=(0,0,0);
- (a,b,c)=(x,11x,x) for each x∈μ15.

The all-zero tuple is the higher-valuation subcase, treated below. In the nonzero case the raw quadratic homogeneous part of G=f(1)/19, computed from the exact binomial recurrence, evaluates at (1,11,1,0,0) to 14 modulo 19. It is not by itself the full second-order coefficient: the first-order cancellation must be lifted through the simple-root equation. Normalize the common scale so (a,b,c)=(1,11,1). The H4/19 gradient is (6,4,12), so B=6+44+12=5. The first correction polynomial is
\[
P_1(Z)=B+4Z-(B+18)Z^{15}+14Z^{16},
\]
while P0(Z)=5+14Z^15 and P0'(Z)=210Z^14. At the simple residues 1 and 11, the Hensel corrections are respectively 0 and 15 (mod 19). Thus the correction contributed by the linear part E=(4,17,18) of G is 17·15=8 (mod 19). The complete second-order coefficient is therefore 14+8=3 (mod 19), and for a general common scale x it is 3x²≠0. Terms of degree at least three have valuation at least 3/15, and the constant term has valuation 1, so this nonzero second-order coefficient contradicts G=0. Therefore no nonzero first-scale assignment exists.

## Higher-valuation subcase

If (a,b,c,d,e)=(0,0,0,0,0) at the 1/15 scale, either all five actual deviations are exactly zero or their minimum valuation is some m>1/15. If all are exactly zero, the exact constant G(0)=821143520 is nonzero. Otherwise rescale by an element of valuation m. The r^17 term now has strictly higher valuation than the quadratic terms, so the initial equation for every nonzero scaled witness residue r becomes
\[
R(r)=5r^2-dr+8e^2+3de=0.
\]
At least one of a,b,c,d,e is nonzero by the choice of m.

Now use the fact that d and e are themselves witness residues whenever nonzero:
- If d=e=0, then R(r)=5r², so no nonzero r exists, contradiction.
- If d=0 and e≠0, then R(e)=13e²≠0.
- If e=0 and d≠0, then R(d)=4d²≠0.
- If d,e≠0, then R(e)=e(13e+2d)=0 gives d=3e. But R(d)=4d²+8e²+3de=53e²=15e²≠0.

Every possibility is impossible. Hence the d=e=0 branch, including all higher-valuation exceptional roots, is excluded.

## Exact checks and scope

The script degree20_caseC_d0e0_audit.py:
1. constructs F19² and enumerates μ15 and all centroid-compatible triples;
2. independently reconstructs G and its quadratic homogeneous part from the exact binomial recurrence, then includes the simple-root P1/P0' Hensel correction in the linear part;
3. checks the Taylor data A2=8e²+3de+O(3), A3=−d+O(2), A4=5+O(1);
4. verifies the raw quadratic value 14, the Hensel linear correction 8, the corrected nonzero coefficient 3, and the higher-scale substitutions.

This result is conditional on the initial-form/valuation reduction in the multiplicity-six checkpoint. It closes only d=e=0. Case C with d,e both nonzero and case D remain to be audited; degree 20 is not solved.
