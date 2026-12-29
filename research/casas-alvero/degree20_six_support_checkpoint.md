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

If d,e are both nonzero and r=d/e=1, the independent exact verifier [degree20_caseC_r1_audit.py](degree20_caseC_r1_audit.py) now reproduces the entire finite-field correction calculation. In F_(19^6), it verifies the squarefree radical of P0=4Z^17+5Z^2−Z+11 and all 15 distinct roots; the first-order equation has 16 triples, consisting of 13 simple-root triples and the three repeated patterns (0,9,0), (9,13,9), (13,0,13). For the simple triples, the second-order expression 4V_a−2V_b−V_c+G_quad vanishes only at (1,1,1), which is excluded by the independent two-value witness obstruction. The three repeated patterns are each ruled out by their quadratic correction equations over F_(19^2). This verifies the exact finite-field arithmetic for r=1, conditional on the Newton-polygon and Hensel expansions; it does not itself establish that characteristic-zero bridge.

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


## Final D branch checkpoint (candidate size-six exclusion)

Specialist reports all branches of D=[4,10,16,17,18,19] excluded. The coordinator independently reproduced the highest-degree generic ring calculation and its final gcd certificates. Other branch arithmetic and the full applicability proof still require a consolidated independent audit. Do not claim the whole degree-20 case.

Here first five scaled shifts are (a,b,c,d,e) at indices 4,10,16,17,18. G gradient=(18,2,18,0,0), quadratic
\(8a^2+15b^2+7ab+13c^2+15ac+bc+2d^2+15cd\).
A2,A3,A4 exact constants zero; A5≡15. Exact derivative Taylor identities at w16,w17,w18 give v(A4)≥s, v(A3)≥2s, v(A2)≥3s where s is least nonzero shifted near-1 root valuation; Newton forces s=1/14. Scale \(\pi^{14}=19\). Nonzero residues satisfy
\[
P_0=X^{17}+15X^3+cX^2+(2d^2+15cd)X+2e^3+13ce^2+13d^2e+12cde,\qquad -a+2b=c.
\]

### Local small-degree reduction
If c=d=e=0 and any associated actual exceptional shift is nonzero, maximal-norm exceptional shift \(\lambda\) has \(v(\lambda)>1/14\). Taylor identities successively bound v(A4)≥vλ, v(A3)≥2vλ, v(A2)≥3vλ. Reduction of \(f(1+\lambda X)/(19\lambda^5)\) would be degree5 CA in characteristic19 with a unit nonzero witness. If e=d=0,c≠0, use \(f(1+\lambda X)/(H_4(1)\lambda^4)\) with highest exceptional other shift similarly to obtain degree4 CA. Both impossible: exact small-degree characteristic19 certificate reported: d4 centered support {2,3}, singleton binom6,4≠1 and pair gcd constant12. d5 centered support {2,3,4}, singleton binom10,10,5≠1, pair gcd constants9,16,4; full triple witness system from the same sparse-support recurrence yields R(Y)=10Y⁴+10Y³+Y²+8Y+9=(Y−1)(10Y³+Y²+2Y+10), cubic no F19 root, remaining common-root equations gcd constants3 and 13+5Y over the two quotient fields. Independently verify these exact assertions with the three-index support equations before relying on them. Analogous local degree4 reduction simplifies the C case d=e=0 exceptional-shift exclusion.

### D: explicit residual branches
- All deep residues c,d,e zero: local degree5 result forces w16=w17=w18=1; remaining bulk \(\mu_{14}\), a=2b impossible nonzero since 2^14≠1 (mod19). Hence too few witness roots.
- e=d=0,c≠0: local degree4 argument forces w17=w18=1. Normalize c=1. Q=3X^15+15X+1; gcd(Q(X),Q(2X−1))=X−1, Q(−1), Q(1/2) nonzero; root1 simple, hence a=b=c=1 actual coincidence, violates local two-nonzero-witness exclusion.
- e=0,d≠0: normalize d=1, Q=(2+3c)X^16+15X²+cX+2+15c. c≠0 satisfies (2+3c)c^16+16c²+15c+2=0; c=10 fails. Thus A3 leading bulk² unit; w18 cannot be exceptional by H2 Taylor and f evaluation, so w18=1. When c=0 affine gcd(Q(X),Q(2X))=1. Otherwise the c equation factors degrees1,11,5, arrays ascending [18,1],[15,15,8,14,4,15,15,11,16,8,5,1],[10,18,15,12,9,3]. In each factor field Q(−c),Q(c/2),Q'(c) nonzero, gcd(Q(X),Q(2X−c))=X−c. So a=b=c with actual witness equality. Quadratic 2c²+15c+2 either nonzero (degree5,11) or all witnesses coincide (c=1).
- e≠0 normalize e=1. \(L=2+5c+4d^2+11cd,\ P=LX^{17}+15X^3+cX^2+(2d^2+15cd)X+2+13c+13d^2+12cd\).
  - c=0: either d=0 or \(R_d=(2+4d^2)d^{17}+17d^3+13d^2+2=0\), factor degrees3,1,15. All L,P(0) units, gcd(P(X),P(2X))=1 in each factor field. Thus a=b=c=0 actual, G quadratic2d² excludes nonzero d, else too few witnesses.
  - d=0,c≠0: \(R_c=(2+5c)c^{17}+16c^3+13c+2\) factors degrees1,17. All L,P(0),P(−c),P(c/2),P'(c) units, gcd(P(X),P(2X−c))=X−c. So a=b=c actual, G quadratic2c² nonzero.
  - c,d≠0: \(P(d)=A(d)+B(d)c\), \(A=4d^{19}+2d^{17}+17d^3+13d^2+2,\ B=11d^{18}+5d^{17}+16d^2+12d+13\), gcd(A,B)=d−1.
  - B=0 implies d=1. c equation \(R_c=(6+16c)c^{17}+16c^3+15c^2+8c+15\) squarefree factor degrees3,1,1,12. Same affine gcd and nonzero tests also P'(1) unit, hence a=b=c and w17=w18 actual. G quadratic2c²+15c+2 nonzero except c=1 violates witness-type condition.

### Generic D ring calculation (independently executed)
For B≠0 put N=−A, c=N/B. Clear P(c)=0 to obtain
\[
R=(2+4d^2)N^{17}B+(5+11d)N^{18}+16N^3B^{15}+15dN^2B^{16}+(13+12d+2d^2)NB^{17}+(2+13d^2)B^{18}.
\]
Coordinate computation using ordinary exact JS integer modular arithmetic verified:
- degree(R)=327, squarefree radical degree306. Remove gcd(radical,B)=d−1, giving squarefree modulus M of degree305.
- gcd(M,d), gcd(M,N), gcd(M,L), gcd(M,P(0)), gcd(M,P(−c)), gcd(M,P(c/2)), gcd(M,P'(c)) all degree0, P(c)=0 exactly in the quotient.
- In \(\mathbb F_{19}[d]/M\), construct c by extended Euclid for B. Synthetic divide P(X) and P(2X−c) by X−c (zero remainders). Apply Euclidean algorithm in X, checking gcd of each leading coefficient with M. For nonunit, split squarefree M and restart on each factor, reducing the original divided polynomials. Independently reproduced single split on factor [3,17,1] (ascending), with degree2 and degree303 children; terminal gcd degree0 in both (7 and 8 loop iterations). Thus gcd(P,P(2X−c)) has exactly the root c across M, and nonzero tests exclude a or b=0. Simplicity forces a=b=c to correspond to an actual common witness.
- gcd(M, Gquadratic after identifying a=b=c = \(2c^2+15cd+2d^2\)) is the degree17 polynomial F=[7,2,17,8,1,4,0,18,13,7,15,17,8,1,4,0,18,1] ascending. Reducing c modulo F gives exactly [0,1], i.e. c=d. Since P'(c) unit, w17 also equals the same actual witness. Substituting first four shifts W and last t in G gives vanishing linear and quadratic modulo19 and cubic \(2W^3+13W^2t+6Wt^2+17t^3\). Exact gcd(F,17+6d+13d²+2d³)=1 verified independently. This excludes the latest generic branch, conditional on earlier root-lifting and coefficient identities (which must be audited).

Specialist reports all six-index supports excluded, candidate bound ≥7 nonleading coefficients (≥8 total terms) in centered degree20. No general degree20 conclusion. The generic degree305 quotient-ring calculation was independently reproduced by the coordinator; full Lean certificate and earlier-branch reproduction outstanding.


## Independent D-branch audit

The independent reviewer rederived the local degree4/5 characteristic19 reductions: choose maximal-norm exceptional deep shift λ, all other deep shifts lie in its disk, and Taylor identities give the required lower coefficient bounds. Only marked Hasse witnesses for low derivative orders need to lie in that disk, not every original witness. Higher terms vanish after local normalization since \(14v(\lambda)>1\) (or the analogous unit H4 normalization). Direct exact checks found no centered degree4/5 Hasse-CA counterexample modulo19: singleton binoms never 1, pair compatibility fails; direct three-support d5 test gave \(F=1+5y+4y^2+5y^3+10y^4+13y^5\), radical \(3+2y+13y^2+y^3\), quotient Euclid gcd1.

Independent finite-field Euclid and Rabin checks reproduced the prior D affine branches:
- e=d=0,c≠0: affine gcd X−1, Q(−1)=2, Q(1/2)=4, Q'(1)=3.
- e=0,d≠0: c=0 affine scaling gcd1; for nonzero c, factor degrees1,5,11 as [18,1], [16,6,5,4,3,1], [15,15,8,14,4,15,15,11,16,8,5,1]; all irreducible. Each LC and Q(0),Q(−c),Q(c/2),Q'(c) nonzero; affine gcd X−c; Gquad [2,15,2] nonzero except c=1.
- e≠0,c=0: R_d monic factors [18,1], [12,18,2,1], [15,2,12,13,3,17,15,7,15,14,18,2,8,14,18,1]; irreducible by Rabin, L,P(0) nonzero and scaling gcd1 each. c=d=0 also gcd1.
- e≠0,d=0,c≠0: R_c factors [18,1], [11,16,16,9,9,9,9,9,9,9,9,9,9,9,9,9,9,1]; both irreducible; all unit tests and affine gcd X−c hold.
- B=0,d=1: R_c factors [14,1], [18,1], [4,4,5,1], [1,6,9,2,9,10,17,13,6,4,2,4,1]; all irreducible, LC,P0,P(−c),P(c/2),P'(c),P'(1) nonzero and affine gcd X−c; quadratic condition holds only c=1 (violates witness-type).
- For D, local two-nonzero-witness exclusion (independent of Massri) verified by exact integer recurrence: all 31 nonempty masks assigning first five \(w_m\in\{1,t\},w_{19}=1\) have leading coefficient of f(1) a unit modulo1009 and gcd(f(1),f(t))=1 over F1009. All witnesses1 gives f(1)=4858754955≠0.

No hidden lifting gap found in these D checks. P(0) nonzero rules out exceptional zero-residue roots when e≠0; for e=0,d≠0 the actual H2=0 gives the same conclusion. Simple roots force equality of actual witnesses upon equal residues; the identified coincidence patterns have vanishing G-linear terms modulo19 exactly so unknown higher corrections cannot cancel quadratic/cubic leading terms. Generic D degree305 computation was independently reproduced as above. This confirms D's arithmetic and valuation argument internally; a complete independent six-index audit must still check all earlier classes and maintain distinction from the unrestricted problem.


## Independent standard-library audit of the local degree-4/5 reductions

Added `degree20_six_support_small_degree_audit.py` and wired it into the Casas–Alvero CI workflow. This is a separate, dependency-free reconstruction of the two small-characteristic exclusions used in the exceptional-shift branches:

- Degree 4, support {2,3}: normalizing the order-one witness to 1 gives (f=X^4-3X^2+2X) and (f^{[2]}=6X^2-3); their gcd over (mathbb F_{19}) is 1.
- Degree 5, support {2,3,4}: the eliminated (y)-polynomial is (F_y=1+5y+4y^2+5y^3+10y^4+13y^5). Its squarefree radical is (3+2y+13y^2+y^3=(y-1)(y^2-5y-3)). The quadratic factor is irreducible over (mathbb F_{19}), since its discriminant is (-1), a nonsquare. The remaining (x)-gcd is 1 over both (mathbb F_{19}) and (mathbb F_{19}[y]/(y^2-5y-3)).

This independently verifies the finite-field algebra in those local reductions. It does not by itself prove that the characteristic-zero exceptional-shift hypotheses reduce to these degree-4/5 systems, nor does it establish the unrestricted degree-20 conjecture.


## Reproducible independent audit of the generic D branch

Added `degree20-six-support-d-generic-audit.py`, a standard-library-only implementation using coefficient arrays over \\(\\mathbb F_{19}\\) and the quotient ring \\(\\mathbb F_{19}[d]/(M)\\). It independently reproduces the generic \\(e\\ne0, c,d\\ne0, B\\ne0\\) branch:

- elimination polynomial degree 327; squarefree radical degree 306; removal of the \\(d-1\\) factor leaves squarefree \\(M\\) of degree 305;
- all recorded denominator and root nonvanishing gcds are constant, while \\(P(c)\\) is zero in the quotient;
- after synthetic division by \\(X-c\\), the quotient-ring Euclidean algorithm makes one split, by \\(3+17d+d^2\\), into components of degrees 2 and 303; the gcd is 1 in both components;
- the quadratic obstruction has the recorded degree-17 factor \\(F\\), forces \\(c=d\\), and the final cubic gcd with \\(F\\) is 1.

The script is wired into `.github/workflows/casas-alvero-lean.yml`. This is an independent check of the finite-algebra portion of the generic branch, not a replacement for the p-adic initial-form derivation and not a verification of the other exceptional branches.


## Independent audit of the degree-17 C residue branch

Added `degree20_six_support_C_degree17_audit.py` and its accompanying note
`degree20_six_support_C_degree17_audit.md`, and wired the script into the
Casas–Alvero CI workflow. The dependency-free finite-field verifier checks
the irreducibility of the degree-17 base polynomial, the squarefreeness and
four explicit roots of (P_{\rm norm}), the irreducibility of the degree-13
residual factor over (\mathbb F_{19^{17}}), the Frobenius-order argument
excluding that factor from the sparse relation, the exact 125-triple
enumeration (only ((r,r,r))), and the final quadratic nonvanishing.

This is an independent reproduction of the degree-17 (r=d/e) residue
branch only. It is conditional on the preceding p-adic initial-form
reduction and does not audit the separate (r=1) repeated-root branch or
all other C-branch exceptional cases. Do not treat it as a complete
independent proof of the six-support exclusion.

## Independent audit status update — case C closed at the finite-field level

The case-C support \((2,4,10,17,18,19)\) now has independent exact arithmetic checks for every valuation branch:
- (d=0,e\ne0): [degree20_caseC_d0e1_audit.py](degree20_caseC_d0e1_audit.py);
- (e=0,d\ne0): [degree20_caseC_e0d1_audit.py](degree20_caseC_e0d1_audit.py);
- (d=e=0): [degree20_caseC_d0e0_audit.py](degree20_caseC_d0e0_audit.py);
- (d,e\ne0,r=1): [degree20_caseC_r1_audit.py](degree20_caseC_r1_audit.py);
- (d,e\ne0,[\mathbb F_{19}(r):\mathbb F_{19}]=17): [degree20_caseC_degree17_audit.py](degree20_caseC_degree17_audit.py).

The last two scripts independently reproduce the (r=1) simple/repeated-root second-order tests and the degree-17 quotient-field/Frobenius argument. Case C is therefore closed at the finite-field lifting stage, conditional on the valuation, exceptional-shift, and Taylor-expansion lemmas stated in the lifting checkpoint. Those lemmas still need a single consolidated formal proof.


### Independent audit: Case C with \(d,e\ne0\) and \([d:e]\) of degree 17

The degree-17 ratio branch now has a standard-library exact verifier: [degree20_caseC_de_both_nonzero_audit.py](degree20_caseC_de_both_nonzero_audit.py). It independently checks the degree-17 defining polynomial by Rabin's criterion, verifies the Case-C residue polynomial and the four displayed \(K=\mathbb F_{19^{17}}\)-roots \(1,r,u,v\), checks squarefreeness, constructs the residual degree-13 factor, and proves it irreducible using \(X^{q^{13}}-X\) together with \(\gcd(Q_{13},X^q-X)=1\), \(q=19^{17}\).

The verifier exhausts all \(5^3=125\) triples from \(\{0,1,r,u,v\}^3\); only \((r,r,r)\) satisfies \(4a-2b-c=r\). The degree-13 roots are excluded from a sparse relation by the Frobenius argument: \(\operatorname{ord}_{13}(q)=12\), so \(\Phi_{13}\) is irreducible over \(K\); applying \(\sigma-1\) to a putative relation forces a polynomial with at most three nonzero terms to be divisible by \(\Phi_{13}\), impossible because no nonempty subset of \((4,-2,-1)\) sums to zero. Finally, \(11r^2+16r+11\ne0\) in \(K\), giving the quadratic contradiction after the four simple residues coalesce.

This audits the finite-field and sparse-relation part of the reported branch. Its use in the conjecture proof remains conditional on the documented Newton-polygon/initial-form reduction and the simple-residue Hensel uniqueness step.


### Independent reproduction: Case C with both \(d,e\ne0\)

The two remaining ratio branches have now been independently encoded:

- **Ratio \(r=d/e=1\):** [degree20_caseC_ratio_one_audit.py](degree20_caseC_ratio_one_audit.py) constructs \(\mathbb F_{19^6}\), factors the squarefree part of \(P_0=4Z^{17}+5Z^2-Z+11\), exhausts the 16 centroid-compatible triples, checks all 12 non-rational simple-root tuples using the second-order correction, and checks the three repeated-root patterns using their explicit \(\mathbb F_{19^2}\) correction polynomials.
- **Ratio \(r\) of degree 17:** [degree20_caseC_de_both_nonzero_audit.py](degree20_caseC_de_both_nonzero_audit.py) verifies the degree-17 field, the squarefree normalized root polynomial, the residual irreducible degree-13 factor, the sparse Frobenius relation obstruction, the unique triple \((r,r,r)\), and the final quadratic \(G\)-obstruction.

Both scripts are standard-library exact arithmetic and are now included in CI. Together they independently reproduce the finite-field and second-order calculations for the \(d,e\ne0\) branch. The overall Case-C exclusion still depends on the earlier Newton-polygon/initial-form reduction and the simple-root Hensel uniqueness argument; those valuation bridges remain part of the proof audit, not consequences of the finite-field scripts alone.


## Independent resolution of the H2-unit correction issue

The nine supports with \(H_2(1)/19\ne0\) are now justified by the group-diagonal Hensel argument in [size6_group_diagonal_hensel_lemma.md](size6_group_diagonal_hensel_lemma.md), with exhaustive finite-field checks in [size6_h2_unit_exclusion.py](size6_h2_unit_exclusion.py).

The key point is that the omitted corrections do not move the witness vector out of the residue-group subspace. The common root polynomial has reduction \(20Z^2(Z^{17}-1)\): its nonzero \(\mu_{17}\)-roots are simple, so equal leading residues have identical full Hensel lifts. The zero leading residue is an exact zero by valuation dominance from the unit \(H_2(1)/19\). Hence the restricted Taylor polynomial's first nonzero homogeneous component is the actual leading obstruction, including the two cases where that component is cubic.

This restores the nine H2-unit exclusions, conditional on the p-adic transfer and the two-distinct-non-1-witness restriction. Together with the direct p=13 exclusion and the case-specific Hensel audits, the active size-six frontier is the four supports listed at the top of this checkpoint. The CI step has been restored and must pass before treating the finite arithmetic verifier as machine-checked.
