# Degree-20 multiplicity-six lifting attack: checkpoint

**Status:** Specialist-reported exact computations; not independently reproduced in the coordinating research pass yet. Resume and verify the following deterministic procedure before using output as a theorem. These are necessary-mask exclusions only, not a degree-20 or general CA proof.

In the degree-20 normalization of the December 2026 Jandhyala preprint [2612.04894](https://hexagonmath.org/pdf/2612.04894v1), m=6 is the next multiplicity case. Use indexed normalized coefficients \(b_i\) at exponent i, with \(A_i=\binom{20}{i}/19\) for \(6\le i\le18\). See source for normalizations, assumptions on witnesses, residue labels, and full derivation. Recurrence:
\[
b_i=-\sum_{j>i}\binom{20-i}{j-i}b_j y_i^{j-i}.
\]



**Scope clarification (29 December 2026):** the exactly-six-distinct-root profile \((1,1,2,5,5,6)\) is now separately excluded by the cross-prime witness-label and compact Groebner checkers (see degree20_six_root_crossprime_groebner_exclusion.md). This checkpoint remains relevant to maximum-root-multiplicity six with **seven or more distinct roots**; it does not inherit the six-root exclusion.

## Exact finite algorithm
1. Label generator mod 5: enumerate \(c\in\{0,1\}\), \(s_i\in\{0,\pm1\}\) for i=18 down to 6, with \(s_{15}=0,s_{10}=\pm1\). Set \(b_{20}=1,b_{19}=-c\); use recurrence with \(y_i=s_i\). Require \(b_{10}=-1,b_{15}=0\), some \(s_6,\ldots,s_9\ne0\), and
\[
1+3b_{16}+s_{10}b_{17}+b_{18}-3cs_{10}
-\sum_{i=6}^9(\binom{20}{i}/5)b_i s_{10}^{10-i}=0\bmod5.
\]
Reported count: 135254 labels.
2. For each subset J of {6,...,18}, compute mod19 \(B_{20}=1,B_{19}=-1\); descending \(B_i=0\) outside J, recurrence with \(y_i=1\) inside. Keep \(E_0=-1+\sum A_i B_i=0\) mod19 (494 masks). Require some p5 label with \(s_i=c\) for every i in J (340). By first unit index r: 6:175, 7:80, 8:49, 9:16, 10:11, 11:4, 12:3, 13:1, 14:1.
3. For r=6 the 13 other nonzero roots have valuation 1/13 and pairwise distinct scaled residues \(\mu_{13}\). Define \(w_i=A_i-\sum_{j<i,j\in J}w_j\binom{20-j}{i-j}\) ascending and \(L_i=0\) inside J, otherwise \(-(20-i)w_i B_{i+1}\), mod19. Require both weighted sums for labels +1 and -1 zero; reported survivors 101.
4. Compute formal \(b_i(Y)\) with \(y_i=1\) on J and independent \(Y_i\) outside J. Set \(E(Y)=-1+\sum A_i b_i(Y)\); extract quadratic and cubic homogeneous parts Q,R. Put
\[
K=(A_6B_6+20 A_7B_7)/(20\cdot13 A_6B_6),\quad
C_3=R+K\sum_{ab}Q_{ab}(Y_a^2Y_b+Y_aY_b^2).
\]
For each assignment of free slots to 0 or \(\zeta^e\), primitive 13th root of unity in \(\mathbb F_{19^{12}}\), require compatibility with at least one p5 label (actual zero implies label zero; same exponent implies same p5 label). Choose first used exponent 0 and first distinct exponent 1 by scaling and Frobenius. Require aggregated L coefficients zero at all 13 exponents; Q and C3 aggregated cyclic coefficient vectors constant. Projecting to variables appearing in L,Q or L,Q,C3 is conservative and leaves 45 then 27 masks respectively.
5. Full Hensel recurrence for surviving complete assignments: discard those using <2 distinct nonzero residues by Massri's three-recycled-root theorem for degree 20 ([arXiv:1806.09561](https://arxiv.org/abs/1806.09561)); verify exact terminology. Initialize \(z_e(0)=\zeta^e\). Work in the field of residues and truncated series modulo \(q^{13}\), where \(v(q)=1/13\); \(y_i(q)=qz_e(q)\), 0, or 1 according to assignment. At order k compute the recurrence using current z through order k−1 and demand all coefficients of E through k vanish. For k≥1 set \(A(z)=\sum A_i b_i q^{i-6} z^{i-6}\) and \(G(z)=(20-q)A(z)-(20-qz)z^{13}A(1)\). Correct
\[
[z_e]_{q^k}=[G(z_e)]_{q^k}/(20\cdot13 A_6 B_6(\zeta^e)^{12}).
\]
The diagonal root derivative is a unit, and unknown \(z_e[k]\) affects \(b_i\) only at order k+1. In the cyclic group algebra represent field elements by 13-vectors; a vector represents zero if all entries are equal, as \(\Phi_{13}\) is irreducible over \(\mathbb F_{19}\). Check and audit precision and possible ramification before treating as a certificate.

## Reported results and outstanding work
With bit i−6 encoding J, eight masks with ≤6 free slots excluded: 3551,439,5151,6463,5243,7417,5235,6489 (last two using Massri). Nine further masks excluded: 417,1029,1039,1137,1729,2103,2433,2753,3155. Thus ≤10 of the previous 27 lifted masks survive, including two truncated searches at masks 3585,4225. Full exact verifier source must be reconstructed and independently run. For r=7 with 6 not in J, two further exclusions were reported: J={7,8,9,11,16,17} and J={7,9,10,11,13,17,18}; details need separate reproduction. Other r≥7 cases and m≤5 remain open.

Do not confuse an admissible residue assignment with a characteristic-zero witness system. Every elimination must be supported by conservative conditions, complete enumeration, and independent exact recurrence checking.


## New exact subcase exclusion: case C with d=0 and e≠0

The branch (d=0,e\ne0) in case (S_C=(2,4,10,17,18,19)) is now excluded by [degree20_caseC_d0e1_audit.py](degree20_caseC_d0e1_audit.py). After normalizing (e=1), the initial-form equation becomes
[
R(z)=6z^{17}+5z^2+8=0
]
for each nonzero scaled witness residue, while the first-order centroid equation is (4a+17b+18c=0). Exact enumeration in (mathbb F_{19^{20}}) shows that the only assignment ((a,b,c)\in(\{0\}\cup\operatorname{Roots}(R))^3) satisfying the centroid equation is ((0,0,0)). Together with (d=0,e=1), this leaves only one distinct nonzero scaled deviation, contradicting the size-six two-value exclusion in [size6_two_value.py](size6_two_value.py).

This closes only the (d=0,e\ne0) branch. The (d\ne0,e\ne0), (e=0,d\ne0), and (d=e=0) branches of case C, as well as case D, remain open. The initial-form reduction itself also remains a separate proof obligation.


## Additional specialist result: complete r=6 subclass exclusion (provisional)

The computation specialist reports full elimination of 175/175 initial r=6 masks, after resolving capped masks 3585 and 4225 and remaining mask 1121. Combined with two r=7 exclusions leaves 163 of the initial 340 m6 masks. The coordinator has not independently run the entire enumeration; reproduce before accepting the complete subclass theorem.

For each listed mask, \(E(Y)\) denotes the exact integer centroid polynomial defined above. Under r=6, each nonzero shifted witness has valuation 1/13; after normalizing one nonzero witness, leading ratios lie in \(\mu_{13}\), simple residual roots. Equality of scaled residues implies equality of actual roots. The leading homogeneous terms below are exact recurrence computations modulo19.

**3585 (J={6,15,16,17}):**
- L=17y18 → y18=0. Q=6y13²+7y13y14 → y13=0 (otherwise y14/y13=10∉μ13∩F19).
- Cubic y12²(7y14+4y12) and quartic y11³(11y14+2y11) force y12=y11=0.
- Degree6 \(y_9(4y_{10}^4 y_{14}+3y_{10}^5+3y_9^4y_{14}+9y_9^5)\). If y9≠0 normalize y9=1; exact 14² test over {0,μ13} permits only y10=y14=y9. Substitute the actual equality. Next degree7 \(17y_8^2y_9^5+16y_8^6y_9+14y_8^7+y_9^7\), normalized y9=1 has no root y8 from {0,μ13}. Hence y9=0.
- Next degree7 \(y_8^2(7y_{10}^4y_{14}+10y_{10}^5+16y_8^4y_{14}+14y_8^5)\). Normalize y8=1; exact 14² test no pairs → y8=0. Degree8 \(y_7^3(14y_{10}^4y_{14}+y_{10}^5+11y_7^4y_{14}+y_7^5)\) similarly forces y7=0.
- Remaining y10,y14: E mod19 identically zero, but exact E(0)=−27998932 has v19=1; all nonconstant terms divisible by19 and of higher valuation. Contradiction.

**4225 (J={6,13,18}):**
- L=9y12 forces y12=0. Q=9y11²+10y16²+18y16y17. If y16≠0 normalize to1; 14² tests only (y11,y17)=(1,0). Substitute y11=y16, y17=0 actual; cubic 2y15y16²+12y15³+6y16³ (normalized y16=1) no y15∈{0,μ13}. Thus y16=y11=0.
- Cubic y15²(2y17+12y15) forces y15=0. Quartic 13y9y10³+11y9⁴+7y14³y17+3y14⁴. With y9 normalized to1, 14³ tests no solutions in y10,y14,y17; hence y9=0 and y14³(7y17+3y14) forces y14=0.
- Degree5 y8²(18y10³+2y8³) forces y8=0. Degree6 y7³(17y10³+2y7³) forces y10=y7 if y7≠0 (gcd(3,13)=1). Substitute actual equality; degree11 y7^10(6y17+17y7) forces y7=0.
- Remaining y10,y17: E mod19 identically zero, exact E(0)=104798889 has valuation1. Contradiction.

**1121 (J={6,11,12,16}):** full finite-label enumeration yielded only three assignments: y10 only nonzero; y7=y10 nonzero; y7 and y10 distinct nonzero, all other free witnesses zero. First two contradict local ≤3 recycled-root restriction. Third yields leading degree4 y7³(5y10+13y7), forcing ratio5∉μ13∩F19. Contradiction.

Verify each homogeneous term and exact constant via coefficient recurrence in the first section, each μ13 test by constant-vector representation, and all other mask enumeration counts with independent source. The r≥7 and m≤5 classes remain open.


## r7 quadratic lift (specialist report, independent execution pending)

Among 80 p5-compatible r=7 masks, 76 have 6 outside J and satisfy q=y6 with v(q)=1/12. Four with 6 in J remain untreated. Residual polynomial \(H(z)=6z^{13}+z-7\) has rational roots 1,9,14 and ten Frobenius conjugates of an irreducible degree-10 factor. For the quadratic lift let \(A_i=\binom{20}i/19\bmod19\), B7 unit,
\[
A_0(z)=B_7(-14A_6+A_7 z),\quad
G_0(z)=20(A_0(z)-z^{13}A_0(1)).
\]
At roots of H, root correction \(u(z)=-G_1(z)/G_0'(z)\) with
\[
G_1(z)=(z-1)A_0(z)+20B_8[-91A_6+A_8z^2-z^{13}(-91A_6+A_8)].
\]
The b7' term cancels; actual zero has u(0)=0. The E coefficient at q² is \(Q(\xi)+\sum L_i u(\xi_i)\). Enumerate projected support of L,Q, with pivot y6=1, roots among zero,1,9,14,ten conjugates. First conjugate fixed by Frobenius. Work in GF19[z]/h from r7 residue polynomial. Enforce p5 compatibility, zero linear sums per conjugate and rational weighted sum (at most nine conjugate labels occur); then demand the quadratic term zero. Reported 1980 DFS nodes and 31 exclusions, leaving 45/76 in this subclass.

Excluded masks: 26,126,134,442,510,1506,2090,2138,3022,3118,3194,3286,3318,3542,3574,3582,3694,3758,4110,4158,4542,5774,6030,6178,6222,6330,6362,6422,7022,7318,7590.

Updated specialist mask total: 134 of 340 remain (175 r6 plus 31 r7 exclusions). Multiplicity six and degree20 remain unresolved; no claim of independent reproduction of this latest lift yet.

## Independent audit update: branch C with e=0, d nonzero

The branch (e=0,d\ne0) has now been independently reproduced in [degree20_caseC_e0d1_audit.py](degree20_caseC_e0d1_audit.py). With (d=1), the nonzero residue equation is
\[
Q(z)=15z^{16}+5z-1=0,
\]
and the centroid equation is (4a-2b-c=1). The factorization over (mathbb F_{19}) has irreducible degrees (1,4,5,6). The checker verifies the factorization and Rabin irreducibility, exhausts the assignments in each single factor field, and uses field-intersection degrees to exclude mixed factor types. The only global solution is ((a,b,c)=(1,1,1)), so all five deviations lie in ({0,1}), contrary to the exact size-six two-value exclusion.

This closes that branch conditional on the exceptional-shift reduction and the displayed initial polynomial. The (d=e=0) and (d,e\ne0) branches of case C remain to be audited.


## Reported complete r7 small-pivot subclass, subsequent lift

Full lift for every uncapped mask among 45 quadratic survivors: 43 masks excluded, 5,226 complete assignments (already excluding ≤3 recycled roots), all fail: 5,038 at q³, 180 at q⁴, 8 at q⁵. Exact specialist-reported masks: 190,1318,1546,1578,1862,1930,2246,2338,2378,2410,2470,2594,2958,3126,3142,3146,3178,3250,3394,3534,4190,4206,4306,4370,4498,4526,4674,4682,4714,5146,5342,5462,5466,5494,5582,6246,6334,6454,6470,6474,6506,7350,8066.
For q=y6 of valuation1/12, use \(A(z)=\sum_{i=6}^{18}A_i b_i q^{i-7} z^{i-6}\) with b6/q interpreted exactly. For the kth root correction compute b_i through q^(k+1), G=(20−q)A(z)−(20−qz)z^13 A(1) through q^k. Unknown z_e[k] affects b7 at ≥k+1 and b6/q likewise since y6 fixed; solve diagonal via G0'(ξ). Check E to q^11 only; orders ≥12 can mix with 19. All reported candidates passed q⁰ through q² by construction, confirming agreement with earlier filters.

Remaining formerly capped masks 2058 and 7170 were reportedly completely excluded via support-projected q³ lifts. For target k expand b_i(Y),E(Y) mod19 truncated at total degree k. Keep union of variables in E monomials of degree≤k, and in b_i monomials with degree+i−7≤k−1 for correction terms; include pivot6. Omitted witnesses provably do not affect E coefficients through q^k according to recurrence. For k=3 projected support 2058=[6,8,14,15,16,18], 7170=[6,13,14,15]. Enumerate only projected labels with compatible p5 pattern, q¹ and q² constraints. Exactly five each remain, all ten fail q³; 210 and 41 DFS nodes.

**Updated provisional total:** all 76 r7 masks with 6 outside J excluded, plus all 175 r6 masks; 89 of initial 340 m6 masks remain, four r7 with 6 in J and r≥8 classes. Entire verification is specialist-reported pending independent code reconstruction. This is still a partial search within degree20.


## Independent reconstruction of the r=7 mask front end

Added `degree20_m6_r7_mask_audit.py` and wired it into CI. The standard-library implementation independently regenerates the finite-field front end rather than importing the earlier scripts:

- It enumerates exactly 135,254 admissible p=5 labels.
- The p=19 first-order equation leaves 494 masks before p=5 compatibility; the compatibility filter leaves exactly 340.
- The first-unit-index histogram is `6:175, 7:80, 8:49, 9:16, 10:11, 11:4, 12:3, 13:1, 14:1`.
- The 80 masks with first unit index 7 split into 4 with `6 in J` and 76 with `6 outside J`. There is no contradiction: J is the p=5 label-equality mask, whereas the first-unit index is the first nonzero coefficient B_i; B_6 can vanish even when 6 belongs to J.
- Independently, `H(z)=6z^13+z-7` factors as `6(z-1)(z-9)(z-14)h_10(z)`, where h_10 is irreducible over F_19 by the degree-10 Rabin test.

Scope: this verifies the mask census and the residual-field factorization only. It does not yet reproduce the q^2 root correction or the later reported 31/43/76-mask exclusions. Those remain separate proof obligations.

## Independent case-C branch audits — 29 December 2026

All four case-C valuation branches now have independent exact finite-field audits, conditional on the Newton-polygon/exceptional-shift reductions recorded above:

1. (d=0,e\ne0): [degree20_caseC_d0e1_audit.py](degree20_caseC_d0e1_audit.py).
2. (e=0,d\ne0): [degree20_caseC_e0d1_audit.py](degree20_caseC_e0d1_audit.py).
3. (d=e=0): [degree20_caseC_d0e0_audit.py](degree20_caseC_d0e0_audit.py). The only nontrivial first-order family is ((x,11x,x)), (x\in\mu_{15}), and its second-order residual is (3x^2\ne0).
4. (d,e\ne0): the ratio (r=d/e) splits into:
   - (r=1): [degree20_caseC_r1_audit.py](degree20_caseC_r1_audit.py), which checks all 12 nontrivial simple-root tuples and all three repeated-root correction patterns;
   - ([\mathbb F_{19}(r):\mathbb F_{19}]=17): [degree20_caseC_degree17_audit.py](degree20_caseC_degree17_audit.py), which verifies the degree-17 parameter factor, the degree-13 residual factor, the Frobenius sparse-relation obstruction, and the final quadratic obstruction.

These scripts independently reproduce the finite-field root, tuple, and correction arithmetic. They do not replace a consolidated proof of the preceding valuation/Newton-polygon reductions or of the Taylor/Hensel expansions that feed the residue systems.


### Blocking normalization detail for the q^2 lift

The front-end audit does not reproduce the subsequent correction formula. In the current checkpoint, the symbols `B_7`, `B_8`, `L_i`, and `Q` are used in the formulas for `A_0`, `G_0`, `G_1`, and `u(z)`, but their normalization relative to the mask recurrence is not specified, nor is the exact DFS assignment encoding given.

There is a concrete warning against identifying `B_7,B_8` naively with the first-order mask coefficients `B_i`: the formula `u(0)=0` would then require `B_8/B_7=6` in F_19, whereas among the 76 masks with 6 outside J this ratio equals 6 for only 3 masks (the observed ratio distribution is recorded by the audit computation). Thus that identification cannot be the universal intended one. This is not a counterexample to the lift; it shows that the coefficient normalization must be made explicit before the reported 31/43/76 exclusions can be independently checked.

Next required input for a complete reproduction: define `B_7,B_8,L_i,Q) directly from the p-adic coefficient/witness recurrence, specify the scaling of q and the embedding of the residual field, and give the exact finite assignment/compatibility predicates used by the DFS.


## Final exceptional r7 masks (specialist-reported full exclusion)

The four masks with 6 inside J are 511,2595,5495,7351. With pivot q an outer root of valuation 1/12 and potential inner root, residual H(z)=(c+1)z^13−z−c. For c≠0 all residual roots nonzero; if c=0, there is exactly one possible nonzero inner root beyond bulk. Constant/linear b6 forms and exact centroid polynomial obtained from recurrence above. The specialist reports complete exclusion:

- 511: J={6,…,14}, free y15..18, B7=17, b6 linear9y18. If x18 nonzero choose it pivot, c=12, H=13z^13−z−12; E2=x17(x17−2) forces x17=0 as H(2)=6. E3 then y16²(y16+16y18), y16 nonzero from p2, would give x16=3, H(3)=15. If x18=0, c=0, E2 also x17=0. Inner z has β≥2t for t=1/12: if β<2t b6 linear9 y18 and inner equation A6 b6+A7B7 z=0 contradict coefficient9+34=5 (or y18=0). Then cubic E forces x16=0, y16=z. y15 must be outer by local recycled-root constraint. Write q=y15, y17=a z, y18=b z. Lowest weighted E=16q⁴+a(1−2b)z²; forces a=1, β=2t. Inner equation again impossible.
- 5495: J={6,7,8,10,11,12,14,16,18}; B7=10, c=4x9−x13+9x15; E1=6x9+3x13+9x15+x17=0. p5 s15=0,s17=−1 means y17 nonzero, distinct from y15. If c≠0 use y17 pivot, x=x9,y=x13,z=−(6x+3y+1)/9, H=(c+1)T^13−T−c. Exact GF19 Groebner [xH(x),yH(y),zH(z)] basis x−1,y²+8y−9. Tuples (1,1,1),(1,10,17) c=12,14; first actual equality contradicts p5 labels, second first-order correction system matrix [[10,0,0],[6,17,4],[17,10,7],[6,3,9]], RHS [0,3,1,4], no solution among 19³. If c=0 enumerate normalized μ12∪{0} in F19[ω]/(ω²−2), primitive root 2ω, satisfying c=E1=0 and p5 equality; no tuple.
- 7351: free9,12,14,15; B7=1, c=3x9+9x15, E1=9x9+12x12+17x15. p5 s9≠0,s15=0. If c≠0 choose y9 pivot and z=x15,y=−(9+17z)/12; exact gcd(zH(z),yH(y))=z−1, same actual roots contradiction p5. If c=0 unique surviving normalized tuple (0,0,1,0), y9=z_inner nonzero, y15=0, y12=a z_inner and q=y14 outer. E1=(9+12a)z_inner and E2=3q² force β=2t. b6 leading6z_inner+8q²; inner equation 8z_inner/q²+8=0 ⇒ ratio−1, E leading (9+12a)(−1)+3≠0.
- 2595: free8,9,10,12,13,14,16,18, p5 y10 nonzero. c≠0 choose y10 pivot. Let y=x14,z=−(5+12y)/2,w=x18,c=(6+3y+w)/4. Exact GF19 Groebner [yH(y),zH(z),wH(w)] basis y−1,w^15−6w^14−5w²−9w. Then z=1, c=(9+w)/4, H'(1) nonzero (exception w=18 fails root condition), so actual y10=y14=y16=q. E quadratic=18q²+4q y18+15q y13+2y13², v=x13 gives w=9v²+v+5. gcd(wH(w),vH(v)) after substitution 1, impossible. c=0 core x10,x14,x16,x18=0 from exhaustive normalized μ12∪0 test, p5 compatibility. Set y10=Z_inner≠0, y14=a y10,y16=b y10,y18=c0 y10, bits. Let β/t=d>1, t=1/12, q first outer of slots8,9,12,13. E linear coefficient λ=5+12a+2b, inner equation \(I=\sum_i A_i b_i Z_\mathrm{inner}^{i-6}\) linear A6κ, κ=7+11a+14b+c0. d<2 forces λ=0, then κ nonzero. If d>2 E2 forces x13=0, b6 weight2 forces x9=0, pure outer E3=x8³+10x12³ excludes d>3 and 2<d<3. Thus d=2 or3. With \(Z=Z_\mathrm{inner}/q^d\) nonzero, d2 initial equations λZ+2x13²=0, κZ+4x9²+11x13²=0; d3 λZ+x8³+10x12³=0, κZ+2x8³=0, x9=x13=0. Enumerate bits and four slots from 0,inner,12 outer labels in F19², normalize first outer to1, enforce p5 equalities/zeros. 1253 candidates (1246 d2,7 d3). Lift q-adically in F19²: outer roots y=qζ(q), inner y=q^d Z(q); outer G formula from small-pivot section with residual derivative −12*20A7B7. At stage k compute b_i through q^(k+1), correct outer ζ[k]; then E and I to degree d+k, correct Z[k] by inner derivative A6κ unless zero, then E derivative λ ≠0. Verify unused equation. Higher unknown outer coefficients cannot enter d+k because pure outer terms start at degree≥d after constraints. Inner top term g/19 weight13d−12≥14 is irrelevant through q^11. Reported all candidates fail (1235 at q³,15 at q⁴,2 at q⁵,1 at q⁶).

**New reported total:** all 175 r=6, all 80 r=7 masks eliminated; 85 m6 candidates remain, with r≥8. This is a specialist computation requiring independent reproduction and audit of valuations, basis computations, mask enumeration and lifting. No full degree20 solution.


## r8 next wave: two entire low-u branches reported eliminated

Of 49 r8 masks, 45 have 6,7 both free. For these use q=y6, t=1/11 and u=x7. If pivot7 instead, leading a7 coefficient −13 and the inner y6 equation force (A7−14 A6)a7=0, contradiction. At pivot6 the scaled residual polynomial is
\[
H(z)=11u+4+12uz+8z^2-(4u+12)z^{13},\qquad
u=0\ \text{or}\ u^2+11u+4-(4u+12)u^{13}=0.
\]
If pivot valuation >1/11, 4u+12=0 would give u=16, failing the u equation; thus valuation t. Nonzero u factors over GF19: linear roots1,6, irreducible quartic \(u^4+5u^3+8u^2+8u+2\), irreducible degree8 \(u^8+5u^7-7u^6-5u^5-4u^4+4u^3+9u^2+7u-8\). u=0 is another branch.

**Quartic-u:** over K=GF19[u]/quartic, H squarefree with three base roots 1,u, \(v=9+14u+6u^2+2u^3\) and degree10 irreducible factor. Frobenius conjugates of latter form K basis (determinant \(4+3u^2+8u^3\ne0\), trace \(9+4u+13u^2+17u^3\)). At most4 conjugates occur in L; groupwise L coefficients must vanish for each, and three base roots F19-independent. Reported 7 masks excluded via L, 34 via Q over degree40 field and projected assignments, leaving 676,1236,6300,7812. For q³ projected counts 5,1,5,4, all fail. In r8 use \(A(z)=\sum A_i b_i q^{i-8} z^{i-6}\), interpret b6/q²,b7/q; \(G_0=20A_6B_8 H(z;u)\). Correct u first via total derivative \(H_z(u;u)+H_u(u;u)\); other roots via H_z and H_u times u correction. \(H_z=12u+16z-13(4u+12)z^{12},H_u=11+12z-4z^{13}\). Reported full quartic-u branch exclusion.

**u=0:** squarefree H roots embedded in \(F_{19}[\theta]/(\theta^6-7\theta^4+4\theta^3-5\theta^2+8\theta+6)\): rational roots1,2,5, two conjugate pairs \(z^2+2z+7,z^2+6z-3\), six other conjugates. Since H(0)=4, y7 exact0. First-order field test, Q+ΣL_i U_i with first root corrections, and p5 compatibility exclude 27; projected q³ eliminates13 more. Last 5 masks 972,1172,1340,1412,3620 have q⁴ assignments 1,2,1,7,1, all fail. Thus u=0 entire branch eliminated per specialist.

**Next u=1:** H factors \(z-1,\ z^3+7z^2+8z-2,\ z^4+9z^3-9z^2+8z-2,\ z^5+4z^4+8z^3+9z^2+2z-6\). Each nontrivial factor conjugates form normal basis (det7,11,17; traces12,10,15). Degrees3,4,5 coprime; tensor field dimension60. y7=y6=q exact since H'(1) nonzero. Residual first corrections use \(A(z)=B_8(91A_6-13A_7z+A_8z^2)+q B_9(728A_6-78A_7z+A_9z^3)+q b'_8(91A_6-13A_7z+A_8z^2)\), latter term cancels at roots. Proceed via field-group and quadratic tests. u=6 has repeated root1; degree8 factor case also outstanding.

Two of five low-u branches provisionally eliminated. Whole r8 masks not yet excluded, total m6 survivors still 85. Need independent exact verifier for these calculations.


## Case C closure addendum (29 December 2026)

All four case-C valuation branches have exact residue/lift audits, conditional on the shared Newton-polygon and exceptional-shift reductions:
- d=e=0: degree20_caseC_d0e0_audit.py includes the raw quadratic value 14, the simple-root Hensel correction 8, the complete second-order residual 3, and the higher-valuation A2/A3/A4 argument.
- d=0,e≠0 and e=0,d≠0: degree20_caseC_d0e1_audit.py and degree20_caseC_e0d1_audit.py.
- d,e≠0: degree20_caseC_r1_audit.py gives the corrected r=1 simple/repeated-root lift; degree20_caseC_degree17_audit.py gives the generic degree-17 ratio exclusion. degree20_caseC_both_nonzero_audit.py is an independent raw residue-fibre cross-check, not the complete lift proof.

The support (2,4,10,17,18,19) is removed from the five-support-size-six list, conditional on those common reductions and exact Taylor/Hensel expansions. Four support candidates remain; this does not settle degree 20.


## 04:28 UTC specialist report: all 45 low-free r8 masks eliminated (audit pending)

The specialist reports the u=1, u=6, and degree-8 residue parameter branches are all excluded. The earlier u=0 and quartic-u branches were already closed. Therefore 45 of 49 r8 masks are provisionally eliminated, leaving 40 masks in the m6 census: r8 exceptions 4; r9 16; r10 11; r11 4; r12 3; r13 1; r14 1. **Independent reconstruction is underway; this is not yet an audited claim.**

u=1: simple factors degrees 1,3,4,5, field tensor degree 60; first used conjugate per factor canonically fixed by CRT Frobenius rotations. Exact pivot y7=q at simple root1. Quadratic corrected E leaves 20 mask counts:
180:1,404:1,676:1,716:1,932:4,972:1,1116:1,1340:1,1460:21,1956:4,2892:29,3092:1,3852:1,3916:8,4148:1,5796:3,6156:1,6300:1,6988:4,7812:4.
All fail cubic projected Hensel lift. Formula \(G=(20-q)A(z)-(20-qz)z^{13}A(1)\), \(A=\sum A_{6+i}b_{6+i}q^{i-2}z^i\). At each order \(q^j\) correct by \(-[q^j]G/(20A_6B_8H_z(\mathrm{residue}))\); 0 and 1 fixed; simple residues identify actual root. Cubic p5-compatible assignment counts respectively 3,4,4,4,4,4,5,1,21,4,29,3,3,50,5,3,5,5,4,25.

u=6: simple root6 and double root1, plus quintics coeff ascending [14,5,13,16,10,1] and [17,5,7,17,17,1]. Over first quintic field second root [4,6,5,10,17]; both Frobenius orbits. Divide exact \(G(z)/(z-1)\) to get simple alternate branch at residue1, with \(H_{zz}(1)/2=12\); label exact pivot separately. y7/q residue6, total derivative \(H_z(6)+H_u(6)=18\). Lift y7 first, all residue6 labels updated, then other labels by G or quotient. Quadratic masks:
676:13,972:2,1172:9,1236:20,1412:4,1460:6,2764:2,3212:2,5796:1,6300:4,6956:2,7812:2.
Cubic leaves 676:2,1172:2,1412:2,1460:2; quartic only1172:1; quintic excludes it.

Degree8 u: \(K=\mathbb F_{19}[u]/[11,7,9,4,15,14,12,5,1]\) (ascending). H simple roots 1,u,v=[3,2,1,3,2,3,6,10]. First and second cubics (ascending lists):
[[3,2,11,10,16,10,0,7],[11,16,5,5,17,14,4,8],[1,3,16,1,7,4,9,8],[1,0,0,0,0,0,0,0]]
[[5,6,1,18,8,12,17,17],[13,3,5,17,4,6,11,4],[11,13,0,5,15,10,8,14],[1,0,0,0,0,0,0,0]].
In first cubic field \(K[\theta]\), second cubic root coefficients [[13,2,6,10,11,8,8,11],[17,2,0,2,3,13,6,16],[15,7,9,10,11,9,18,6]].
Quartic [[15,3,15,7,3,2,17,7],[0,7,12,18,18,2,14,5],[1,1,6,7,12,4,6,16],[11,6,4,16,18,8,8,7],[1,0,0,0,0,0,0,0]].
Tensor field degree96 over F19. Enumerate conjugates under Frob19^8; simultaneous cubic orbits, independent quartic via CRT. Quadratic corrected E leaves exactly one each at masks676,1236,6300,7812. Cubic projected counts 6,1,7,6 all fail.


## Independent re-audit complete (04:38 UTC)

All 45 low-free r8 masks independently excluded. Independent census: 135254 p5 labels, 5877 compatible masks; p19 Econstant=0 leaves 494 masks, and compatible counts by r are 6=175,7=80,8=49,9=16,10=11,11=4,12=3,13=1,14=1. Low-free r8 gives 67 p19 masks, 45 after p5. The Newton bridge checked: \(\delta\ge1/11\); y6 cannot have v>v(y7) by coefficient dominance; \(\delta_0>1/11\) forces D=0⇒u16 and H(u)≠0, so actual bulk scale has v=1/11.

- u0: irreducible sextic, two quadratic orbits with simultaneous Frobenius stabilizer. Strict y10,y16 nonzero drops earlier relaxed Q survivors6300/6956 and cubic972, indeed those used y16=0. Remaining cubic1172:2,1340:1,1412:1,3620:1; quartic projections2,1,7,1, all fail.
- u1: tensor degree60 from irreducible cubic, quartic, quintic; all twenty reported Q counts reproduced; cubic projection counts as stated above, no survivors.
- u4: irreducible quartic base, degree10 relative extension; Rabin \(X^{q^{10}}=X\) and gcd tests for exponents \(q^2,q^5\), all13 roots distinct. Q survivors676,1236,6300,7812; cubic projections4,1,5,4 with strict nonzero, all fail.
- u6: quintic irreducibility and second orbit verified. Exact pivot and alternate label at residue1; divide exact G by z−1 giving residual derivative12 and ordinary simple correction. Coupled u6 derivative18. All thirteen Q counts above exactly reproduced; cubic four masks, quartic one, quintic none. Earlier coefficients checked zero per projected assignment.
- degree8 u: irreducible nested degree8/3/4 fields; second cubic root and all14 labels verified distinct (0 plus 13 roots). Linear/p5 counts for 676=596/591,1236=6512/6469,6300=60/60,7812=60/60; one Q survivor each. Full cubic series solved y7 first via Jacobian unit then remaining roots via simple derivative; projections6,1,7,6 all fail.
- p5 bridge: Jandhyala §5.2 label congruences apply at m=6, not only m≥7. p5 reduction \(x^{10}(x-1)^5(x+1)^5\), b10=−1,b15=0; y10 nonzero. Nonzero roots near0 have v≥1/4, N15 recurrence gives v(b15)>1. Not all y6..9 reduce0 by unit-index10 dominance. y16 nonzero by mod2 support. Each audited H(0) unit makes zero scaled label actual center. p5 equality projections only require equal actual roots to have equal residue, never the converse, which is a safe relaxation. Orders tested ≤5<11, so p-multiples do not contaminate truncations.

No unsupported indexing/implicit corrections found. Forty masks left at this checkpoint, of which 6301,7285,6957 have since been specialist-eliminated but not independently audited, leaving 37 provisionally; 3094 sole r8 exception now has 27 provisional assignments at \(\tau=5\delta\).



## 04:43 UTC provisional specialist exception closures
All four r8 exceptional masks 6301,7285,6957,3094 reportedly excluded. Thus all49 r8 masks eliminated by specialist (45 independently audited), remaining36 at r9…14. Detailed exception audit pending. The 3094 last branch had τ=5δ and 27 assignments; q=y11,T=y6=q⁵t, pattern p=(y9,y15,y18)/T one of (0,0,0),(1,1,1),(13,13,13). At order q15, b7−b8 T=6p0 T³+O(q16), other inner root S=13T+4p0 T³+O(q16). Substitute labels 0,T,S in recurrence over Z/361 through q15; solve R=b7−b8T−6p0T³ normalized q5…15 for t series (initial t=−10/A, A=5,13,14 respectively). Compute p-adic carry from p/q11=(20−q)/(Σ A_i b_i q^{i−8}) through order4. Normalize integer coefficients c_j modulo19 and add ((c_j−res)/19) times reciprocal coefficient to degree j+11+k. All27 reportedly fail at q15; requires exact independent code and carry validation.

r9 outer-y6 initial reduction (q=y6, x=y7/q,y=y8/q):
\(P/B9=-9x²z+6x²-xyz+7xy-7yz²+6y+5z³-2,\quad H=P-P(1)z^{13}.\)
Necessary xH(x)=yH(y)=0 gives zero-dimensional GF19 grevlex basis length5 max degree27. Exact resultant in y degree229, y and y−1 multiplicity16 each; other simple factor degrees 1 (−8,6,4,3,2), 2×3,3×2,5,6×2,8,9,146. Degree146 component dominates; use sparse group constraints or irreducible-field methods. Inner-y6 and lower pivot cases also unresolved. 


## 3094 full independent audit with corrected carry
A missing b10 constant contributes to the alternate inner root: correct \(S=13T+(4a+8)T^3\), not \(13T+4aT^3\). Recomputed k3 R q9 residues 13,12,15 and k5 final normalized E q15 residues unchanged [18,7,15],[10,2,10],[3,3,6]. Independent pre-sieve k5 enumerated all108 assignments, exactly81 fail q10, 27 input to final carry all fail q15. Independent k3/k4 generic series over each of 54 assignments: k3 51 fail q6, remaining3 fail corrected q9; k4 45 fail q8, remaining9 fail q11=9 using p/q11=4. k2 separately checked exact q3–q5, all fail. Outer τ=δ branch verified via independent Buchberger and finite-field gcds. All four r8 exceptional δ≥1/11 bridges verified by exhaustive nonempty E/b6 linear subset sums and μ13 independence. Thus 3094 is fully independently audited after the correction; 46/49 r8 exclusions audited. 6301,6957,7285 remain specialist exclusions pending audit. Overall 36 provisional m6 masks remain.
