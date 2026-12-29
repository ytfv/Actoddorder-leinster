# Degree-20 support-size-six continuation checkpoint

**Status:** Specialist-reported partial calculation, not yet independently reconstructed end to end. No support-size-six or degree-20 resolution claimed. All support sizes at most five were independently checked in the earlier proof.

Using the previously documented binomial pruning, mod19 first-order centroid witness equations and triple reductions at p13, the algebra track reported reducing size six to 13 support candidates. Nine with unit H2/19 were reportedly excluded via an exact linear/quadratic/cubic Hensel sieve; audit before citing this exclusion. Four harder support configurations remain:
- [2,4,10,12,18,19] and [3,4,10,13,18,19] (H2 all-one constant exactly zero; H3/19 unit).
- [2,4,10,17,18,19] and [4,10,16,17,18,19] (H2 and H3 all-one constants exactly zero).

Throughout, normalize the derivative-one witness \(r_{19}=1\). All present nonzero witnesses reduce to 1 modulo 19. Write witness deviations \(X_m=r_m-1\), normalized coefficients \(c_m=a_m/\binom{20}{m}\), recurrence \(c_0=1,\ c_m=-\sum_{j<m}\binom mj c_j(1+X_m)^{m-j}\). Fix \(c_{19}\) using \(H_1(1)=0\). Put \(G=f(1)/19\) and \(A_k=H_k(f)(1)/19\) for \(2\le k\le18\). These are integral coefficient polynomials in the deviations; e.g.
\[
G=-1+\sum_{m<19,m\in S}\frac{\binom{20}m-20\binom{19}m}{19}c_m,\qquad
A_k=\frac{\binom{20}k}{19}\sum_m\binom{20-k}m c_m.
\]

## Two H3-unit cases
Indices \(X_1,\dots,X_5\) correspond to the first five indices of each support. Coefficients below mod19.

For A=[2,4,10,12,18,19]:
- G gradient E=(9,11,17,17,3).
- A2 exact constant 0, linear 16X5, quadratic \(15X_5^2+17X_1X_5+12X_2X_5+7X_3X_5+16X_4X_5\).
- A3 constant 1, gradient (7,15,4,1,0); A4 constant 7.
- G quadratic \(14X_1^2+14X_1X_2+14X_1X_3+6X_2X_3+18X_1X_4+11X_2X_4+6X_3X_4+4X_5^2+2X_1X_5+7X_2X_5+12X_3X_5+3X_4X_5\).

For B=[3,4,10,13,18,19]:
- E=(9,0,3,9,17).
- A2 exact constant 0, linear 2X5, quadratic \(X_5^2+15X_1X_5+4X_3X_5+13X_4X_5\).
- A3 constant 12, gradient (14,0,5,2,0); A4 constant 3.
- G quadratic \(9X_1^2+14X_2^2+10X_1X_2+5X_3^2+17X_1X_3+14X_4^2+8X_1X_4+15X_3X_4+18X_5^2+4X_1X_5+15X_3X_5+6X_4X_5\).

If the terminal witness \(X_5\) has nonzero bulk residue, normalize \(t=X_5\) so \(v(t)=1/16\) and relative residues \(R_5=1\). Initial polynomial \(P_0=k+gz+Lz^{17}\), \((k,g,L)=(16,1,2)\) or (2,12,5); common root set of \(5z^{17}+12z+2\). In GF(19^10) (factor degrees of squarefree part 1,1,2,2,5,5), enumerate four arbitrary entries from {0} union distinct roots, plus terminal1, with E·r=0. Reported 49 and 289 tuples.

For each tuple compute \(A=A_{2,\mathrm{quad}}(r),B=\nabla A_3\cdot r\), set \(L_1=-(A+B+h_4+L)\) and
\[
P_1=A+Bz+h_4z^2+L_1 z^{17}+Lz^{18}.
\]
For a simple nonzero residue use correction \(-P_1(r)/P'_0(r)\); zero residue is actual witness 1 since P0(0) nonzero. Require second-order G coefficient \(\sum E_i[-P_1(r_i)/P'_0(r_i)]+G_{\mathrm{quad}}(r)=0\). For the sole double root 2, P1(2) was nonzero in every tuple: split corrections ± at relative valuation 1/2, require a sign assignment with sum of signed E_i zero on indices with residue 2. A had no such assignment. B reportedly had 15 sign-surviving tuples, all using root2 only at index2 where E2=0; omit that index correction in the second-order test, which rejected all. No simple tuple survived either. These computations require independent reproduction; a splitting field construction was GF(19^5)[v]/(v²+6v+14), modulus [14,3,18,8,7,1] for the degree-5 base (ascending coefficients).

If terminal residue zero, A2 is exactly divisible by X5 and leading quotient a unit (prove using last coefficient recurrence). If X5 nonzero at exceptional valuation >1/16, evaluate f(1+X5)/(19X5³): residue k+g=17 or14 nonzero, contradiction. Thus X5=0, A2 exactly zero, root1 multiplicity3, all others near1 bulk v=1/16. Remaining \(\mu_{16}\) tuples are open as of checkpoint.

## Two higher-degeneracy cases
Write deviations (a,b,c,d,e) in listed order, then use the same letters for residues when scaled. Coefficient algebra independently verified by specialist; systems are necessary, not yet contradictory.

Case I=[2,4,10,17,18,19]: A2=A3=0 at all ones exactly; A4≡5. A2 begins quadratic \(8e^2+3de\); A3 linear −d. Minimal shifted valuation s=1/15 by Newton slope. Choose \(\pi^{15}=19\); G linear yields \(4a-2b-c-d=0\); each nonzero residue r satisfies
\[
r^{17}+5r^2-dr+8e^2+3de=0.
\]
If e≠0 normalize to1; then \(\lambda=e^{15}=6-2d\) before normalization. If d also nonzero its ratio satisfies \((6-2d)d^{17}+4d^2+3d+8=0\), reported factors (d−1) and degree17. If d=e=0, bulk roots satisfy \(r^{15}=14\); exact finite-field enumeration reportedly yields only nontrivial (a,b,c) proportional to (1,11,1), suggesting r2=r10 by simplicity. At most two higher-valuation exceptional roots need separate treatment.

Case II=[4,10,16,17,18,19]: A2=A3=A4=0 at all ones exactly, A5≡15. A2 starts cubic \(2e^3+13ce^2+13d^2e+12cde\); A3 quadratic \(2d^2+15cd\); A4 linear c. Minimal s=1/14. G gives \(-a+2b-c=0\). Nonzero r satisfies
\[
r^{17}+15r^3+cr^2+(2d^2+15cd)r+2e^3+13ce^2+13d^2e+12cde=0.
\]
For c≠0 normalize c=1, set \(A=2d^2+15d,\ B=2e^3+13e^2+13d^2e+12de\), then \(P=\lambda r^{17}+15r^3+r^2+Ar+B,\ \lambda=-16-A-B\). Use a=2b−1 and multiply equations by r², then Frobenius additivity on r^19 yields the necessary condition
\[
(b-1)^2[15(10b+18b^2+11b^3)+(2+15b+14b^2)+6Ab+2B]=0.
\]
If c=d=e=0, all bulk witness residues zero (a=2b, \(2^{14}\ne1\) mod19).

**Next steps:** reconstruct all exact Taylor expansions with the existing size5_taylor.py recurrence generalized to larger support; independently execute finite-field tuple tests, handle exceptional roots with full Newton polygon/Hensel expansions, and consider other-prime restrictions on forced witness coincidences. Do not count a surviving residue pattern as a true solution. No full resolution obtained.


## Latest specialist follow-up: \(\mu_{16}\) branches

The algebra track subsequently reported exact exclusion of both H3-unit cases' remaining terminal-zero branches. Preserve as provisional pending independent reproduction. Since X5=0, A2 exactly zero, and A3 is a unit mod19, root1 has multiplicity3, all other near1 roots have valuation1/16. Choose t as one nonzero shifted witness, set \(r_i=(w_i-1)/t\bmod\mathfrak p\), so the first nonzero residue can be fixed to 1 and nonzero residues lie in \(\mu_{16}\), all simple. Initial polynomial \(P_0=g+Lz^{16},L=-g\); let \(B=\nabla A_3\cdot r\),
\[
P_1=B+h_4z-(B+h_4+L)z^{16}+Lz^{17}.
\]
Over GF(19^4) use modulus \(X^4+13X^2+18\), a degree-four irreducible factor of \(\Phi_{16}\) with primitive residue root. Enumerate the first four entries of r from {0} union \(\mu_{16}\), terminal zero, first nonzero fixed to1, at least two distinct nonzero values (local two-witness exclusion / Massri), and require E·r=0. Reported counts 3 for support A and 51 for B. Each nonzero entry's correction is \(-P_1(r_i)/(16 Lr_i^{15})\); for actual zero take correction zero. All tuples reportedly fail \(\sum E_i v_i+G_{\mathrm{quad}}(r)=0\). This would leave only the two higher-degeneracy supports, still open. Verify full code and witness-type assumption independently before relying on it.
