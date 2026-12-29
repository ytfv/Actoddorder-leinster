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


## Specialist-reported case C exclusion

All branches for C=[2,4,10,17,18,19] now reportedly excluded; independent reproduction of this detailed arithmetic is pending.

In the notation Case I above, when both d,e are zero, exact derivative Taylor expansions at w17,w18 were used to show no exceptional nonzero shifts can occur: writing W17=w17−1 and W18=w18−1, \(H_3/19\sim-4g_4 W_{17}\), \(H_2/19\sim-3(H_3/19)W_{18}-6g_4W_{18}^2\), \(g_4=A_4(1)\equiv5\). If just one shift exceptional, direct root equations exclude; if both exceptional, root equations force equal valuation and ratio 3, then another leading polynomial gives \(8+3\cdot3+4\cdot3^2=15\ne0\bmod19\). Hence both witnesses 1. Use \(\mu_{15}\) residues and gradient (4,17,18), G quadratic \(2X_1^2+13X_1X_2+7X_1X_3+3X_2X_3\), H4/19=5+gradient(6,4,12), H5/19 constant4. Normalize one bulk t, P0=5+14X^15, P1=B+4X−(B+4+14)X^15+14X^16, where B is H4 gradient dot residues. One triple with ≥2 distinct nonzero residues survived linear checks; implicit second-order G test rejected it. Field GF19², modulus X²+6X+14, primitive μ15 root [18,15].

If e=0,d≠0, exceptional W18 is excluded by evaluating f at W18 with H3/19 ~ −4g4 W17, H2/19 ~ −3(H3/19)W18. Then w18=1. Normalize t=W17; residual P0=15X^16+5X−1, reported factor arrays ascending [18,1], [2,11,18,18,6,1], [5,2,11,18,16,8,1], [2,3,14,14,15], degrees1,5,6,4. For a,b,c ratios, require 4a−2b−c=1. If nonrational entries from more than one factor degree occur, some type occurs singly and its degree exceeds that of its field intersection with the compositum of the others. Enumerate in each factor field with allowable 0,1: no nonrational triple; rational-only a=b=c=1 violates local witness-type exclusion.

If e≠0,d=0, normalize t=W18; P0=6X^17+5X²+8 and its nonzero constant rules out exceptional W17, so w17=1. Factor arrays ascending [3,11,14,3,11,1], [2,8,1], [15,11,2,15,1], [18,1], [13,14,17,12,11,6]. Factor degrees 5,2,4,1,5. If degree5 and degree2/4 types occur in 3 entries, one singly occurring type must lie in their field intersection GF19, contradiction. Enumeration 4a−2b−c=0 in GF19^5 and GF19^4 with 0,1 gave no nonrational triple; only rational a=b=c=0, violating witness-type exclusion.

If d,e both nonzero, let r=d/e. Necessary R(r)=−2r^18+6r^17+4r²+3r+8=0. Factor is (r−1) times degree17 irreducible polynomial h with ascending coefficients [11,8,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,17].
- For r=1, P0=4Z^17+5Z²−Z+11, factors of squarefree part [10,1],[6,1],[18,1],[9,12,16,5,15,13,1],[8,3,16,1],[4,12,7,4], repeated roots 9,13. GF19^6 enumeration yielded 16 triples with 4a−2b−c=1; rational (1,1,1) violates witness-type; simple-root tuples reportedly all fail second order. Three repeated patterns (0,9,0),(9,13,9),(13,0,13). Here w17=w18 because residue1 is simple. Set h4=5,h5=4,h6=11, B4=(6,4,12)·r, B5=(16,13,3)·r, A=6−4Z+Z², B=20−10Z+Z³, C=45−20Z+Z⁴. Computed \(P_1=B_4(A-3Z^{17})+h_5(B-11Z^{17})-3h_4Z^{17}(Z-1)\), \(P_2=B_5(B-11Z^{17})+h_6(C-26Z^{17})+(-3B_4-11h_5+3h_4)Z^{17}(Z-1)\) at repeated roots. Corrections V solve \(P_0''(r)/2 V^2+P_1'(r)V+P_2(r)=0\). For (0,9,0), Q9=[6,13,4], Gquadratic=14; for (9,13,9), Q9=[15,13,4], Q13=[2,9,6], Gquadratic=3; for (13,0,13), Q13=[12,9,6], Gquadratic=2. Enumeration over GF19² reportedly gives no solution of \(4V_a-2V_b-V_c+G_\mathrm{quad}=0\).
- For degree-17 r, K=GF19[r]. Pnorm=(6−2r)Z^17+5Z²−rZ+8+3r is squarefree, DDF gives four K roots and one degree13 irreducible factor. Degree13 roots cannot participate in a ≤3-term nontrivial K-linear relation: K-Frobenius σ has order13, and \(\Phi_{13}\) irreducible over K (ord_13(19^17)=12); apply σ−1 to a sparse relation among conjugates of the irreducible-factor root to obtain a degree≤12 polynomial divisible by Φ13, impossible unless zero. No nonempty subset of [4,−2,−1] sums to zero mod19. Thus enumerate K roots 1,r,u,v (plus zero), with u=[10,10,13,18,12,14,3,17,7,11,5,1,8,2,9,14,4], v=[7,13,13,0,12,5,5,0,4,14,5,13,13,9,10,7,16] in ascending powers of r. Only (r,r,r) satisfies 4a−2b−c=r. By simple residue uniqueness w2=w4=w10=w17, common shift W. Quadratic G becomes 11W²+16Wt+11t² mod19, t=w18−1; because W/t reduces to r of degree17, this cannot vanish.

The specialist reports all C branches excluded. Continue independent proof audit, especially exceptional-root valuations, repeated-residue correction and sparse Frobenius argument, and reimplement finite-field factorizations and tuple checks. Case D remains genuinely unresolved; do not assert the six-support theorem yet.


### Reproducible degree-17 factor certificate and double-root precision

For K=F19[r]/h above, verify h irreducible by \(r^{19^{17}}=r\) and gcd(h,X^19−X)=1. Let Pmon=Pnorm/(6−2r), f4=product(X−α) for α=1,r,u,v. Directly check f4 divides Pmon and gcd(Pmon,Pmon')=1. For Q=Pmon/f4 of degree13 and q=19^17, test \(X^{q^{13}}\equiv X\bmod Q\) and gcd(Q,X^q−X)=1; alternatively DDF checks k=1,…,6 suffice to prove the residual degree-13 factor is irreducible. Enumerate (0,1,r,u,v)^3 and check the unique triple.

For rational double residues 9,13 in r=1 case, choose integer lifts; differences due to residue arithmetic have valuation≥1, greater than 2s. In normalized P_t, if a relative shift η from a double residue has valuation τ<s, the unit quadratic contribution η² dominates all tP1 changes (P1 vanishes at the residue) and all t² terms, contradiction. Therefore corrections have relative order at least t. First H4/19 variation is t·linear(r), multiplying A−3X^17 which vanishes to order2 at a repeated root; second H5 term uses residue alone. These facts justify omitting unknown higher H4 variation in the displayed P2 evaluation. Independent recheck remains required.


## Independent coordinator verification of the two H3-unit cases

The finite-field residue enumeration and second-order Hensel test for the first two hard supports have now been independently reconstructed in [degree20_six_support_residue_audit.py](degree20_six_support_residue_audit.py), using only the Python standard library. The verifier checks irreducibility of its degree-10 field modulus by Rabin's criterion, factors the squarefree initial polynomial over \(\mathbb F_{19^{10}}\) with deterministic-seed Cantor–Zassenhaus, and enumerates every compatible residue tuple.

It reproduces 49 and 289 total tuples for the two cases. After excluding the one-value patterns, there are 42 and 238 simple-root tuples, all rejected by the second-order compatibility equation. The double-root counts are 6 and 49: no signed first-order branch exists in the first case; in the second, exactly 15 survive first order, all with the double root only at the zero-weight second coordinate, and all 15 fail the second-order test. The verifier is now included in GitHub Actions.

This independently checks the finite-field and Taylor arithmetic only. The Newton-polygon hypotheses, residue initial forms, and full characteristic-zero lifting argument remain separate proof obligations. The two higher-degeneracy supports \([2,4,10,17,18,19]\) and \([4,10,16,17,18,19]\) remain open.

## Independent audit update — 29 December 2026

The two H3-unit cases A and B above have now been independently reproduced in [degree20-six-support-hensel-audit.py](degree20-six-support-hensel-audit.py). The script constructs the splitting field explicitly, verifies all 17 roots of the initial polynomial, reproduces the 49 and 289 compatible residue tuples, checks the double-root sign condition, and finds no second-order survivors. The exact Taylor coefficients used in these tests are independently checked in [degree20-six-support-taylor-audit.py](degree20-six-support-taylor-audit.py).

This closes the finite-arithmetic reproduction gap for A and B, conditional on the stated Newton-polygon/Hensel expansions. It does not independently establish those expansions from the original characteristic-zero witness equations. Cases C and D remain the active mathematical frontier; their higher-degeneracy residue branches and lifting conditions are not yet independently verified.
