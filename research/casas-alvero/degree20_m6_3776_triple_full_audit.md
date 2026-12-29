# Degree 20, multiplicity 6: mask 3776, p=17 triple-light r=10 and r=11 audit

Date 2026-12-29. This is a consolidation checkpoint for the finite degree-20 candidate elimination, not a proof of the unrestricted Casas–Alvero conjecture. Earlier projected-label and lift certificates remain part of the proof dependencies. The final mixed k=2 and k=3 lifts below have been independently replayed; the r=10 and r=11 phase-projection computations were performed in exact finite fields, but should be packaged with executable certificates before a publication claim.

## Conventions and coverage

Mask 3776 has exact centroid indices J=(12,13,15,16,17) and free indices F=(6,7,8,9,10,11,14,18). The maximal root is 0 with exact multiplicity 6. In the triple-light p=17 case normalize the centroid to 1. The remaining two p=17 projected patterns from the earlier exterior and low-r eliminations were 00001001 (light free y10,y18, r=10) and 00000101 (light free y11,y18, r=11). The exact projected label census is in degree20_m6_all_p17_projected_labels.md. There are ten triple-light patterns and sixteen centroid-exterior patterns. All sixteen exterior rows and eight low-r triple patterns have now been independently replayed below.

Write f=Σ binom(20,i)b_i X^i, b20=1, b19=-1, and
 b_i=-Σ_{j>i} binom(20-i,j-i)b_j y_i^(j-i).
Subtract normalized H17(f)(1) from f(1) and divide by 17. The resulting necessary equation is
 E17=Σ_i [(binom(20,i)-binom(3,i-17))/17] b_i=0.
All out-of-range binomial coefficients vanish. The p=19 mask forces non-J witnesses to differ from the actual centroid. The p=5 sieve implies actual y10≠0, and the p=2 sieve implies actual y8≠0 because y12=y16 is the centroid in this mask. Exact multiplicity six implies actual y6≠0.

For an outer heavy scale q, put δ=v17(q)=1/(17-r), normalize P(z)=Σ_{i=6}^r c_i z^(i-6), c_r=1. The outer residual root equation is H(z)=P(z)-P(1)z^11. The low Hasse equations use c_i=-Σ_{j>i} binom(j,i)c_j z_i^(j-i). A simple nonzero phase forces actual equality of every marked root with that phase; a zero phase is not automatically exact zero if P(0)=0. A nonzero deeper root in a simple zero phase is the unique deeper nonzero root. Local degree 7 or 8 with sixfold zero and witnesses for all remaining Hasse orders is impossible over F17; local degree 9 has unique nontrivial normalization y8=1,y7=6,y6=2, P=x^3+8x^2+3x+5; degree10 has y9=y8=y6=1,y7=5, P=x^4+7x^3-6x^2+3x-5, apart from deeper degree7 impossibility.

## Independent low-r triple-light replay

The exact ten patterns split as:
 r6: 11000101,10111101,10100011,11100111,10010111,10001111;
 r7: 01111101,01010011;
 r10:00001001; r11:00000101.

For r6, the heavy residual H is constant times (1−z^11). All nonzero phases are simple μ11 and a zero phase is exact0 (P0 unit). With f'(1)/17 a unit, each noncentroid light deviation has valuation1/2 and leading sign ±. All heavy witness phases lift as integral power series in an outer q (depth1/11) and light deviations, by the simple phase equations and pivot q root. Thus a pure q monomial cannot tie valuation1/2; no mixed light monomial contributes at that order besides the linear light gradient. The five unit cases have the following nonzero signed light gradients (all possible ± assignments checked):
 11000101: f1=2, light [0,13,0,0];
 10100011: f1=15, [11,12,0,0];
 11100111: f1=13, [0,0,9,0,0];
 10010111: f1=8, [11,15,0,0];
 10001111: f1=6, [5,0,0,0].
Each is impossible.

The r6 f1=0 case 10111101 has only heavy free y7,y14. E1=4y7+16y14 forces both exact0 since ratio4 is not μ11. The six other free labels are noncentroid light, and f1=0 implies deviations all strictly deeper than1/2. At binary labels E17/17=2,H1/17²=1,H2/17=1,H3=1 mod17. The E light gradient is only12d6, so E0+12d6 forces d6 depth1 and d6/17=14. The local light root sum from H2 gives other deviation e/17=2. In H1/17², the adjusted linear gradient is only4d6/17; the high b18 variation contributes14(d18/17)². The product of the two deviations is14·2=11 mod17; comparing H1 forces d18/17=2 (the alternative14 does not satisfy). Let A=1+17X=y6 and B=1+17Z=y18, X≡14,Z≡2. Each y8,y9,y10,y11 is either A or B, all sixteen assignments considered. With y7=y14=0, exact integer b descent, the three necessary equations are E17/17 and (f(1+17T)−f(1))/(17³T) for T=X,Z. Evaluate at X=14,Z=2 and take first 17-digit: forcing [14,6,15], Jacobian columns [12,16,4],[0,5,10] in all sixteen assignments. No mod17 solution. This independently closes the last r6 row.

For r7 01111101, only heavy y6,y14. q=y6 depth1/10, H=6z^11+z−7 squarefree; E1=5(y6−y14) forces actual equality. Exact coefficient E2=15q² nonzero (light deviations depth1/2). For r7 01010011, the full binary y_i and all heavy free indices (6,8,10,11) coincide with the previously closed 7040 same pattern. H=2+7z−9z^11 squarefree; E1=2q+12y8+3y11. Exact gcd(H(z),H(5+13z))=z−1 and zero options fail; hence y6=y8=y11=q exactly. E2=12(y10/q)+11(y10/q)² forces y10/q=2 (actual y10≠0), not root of H. All eight low-r triple patterns independently accounted for.

## r=10 pattern 00001001

The heavy scale has δ=1/7. E1=9y9+3y11+5y14. All-low-inner leads to the unique degree10 residual above, and the high pair must have phases (0,5) or (1,1). Both multiscale lifts were excluded by the arithmetic computation: the first family has scale β=1/3 only (quadratic light fields), with first fractional lift residual14; β<1/3 and >1/3 excluded by light-product equations. The second family has its only tie β=1 or β=1/5, excluded by joint first digit residual12/14 or E2 unit8 respectively.

Outer low-phase census: one nonzero phase cases were reduced to subsets {6,8}, {6,7,8}, {6,8,9}, {6,8,9,10} with the appropriate r=10 low indices (the recorded normalized enumeration uses index9 for the last low witness), and the singleton {9}; local degree7/8 or p2 excludes other subsets. The exact phase and lift exclusions were previously recorded. Two distinct phases: 25 patterns, 44 residual assignments; E2/E3/E5 sequential and exceptional linear systems excluded them. Three distinct: 10 patterns, exact resultants projected degree101–138, 61 univariate factors, 40 specialized assignments; generic sequential exclusions and five exceptional first-digit systems excluded all. Four distinct: normalize y9=1,y8=u,y7=v,y6=w. H(u) linear in A6, denominator 1-u^11; special denominator-zero branch excluded in F17^10. The divided root equation H/(z-1)(z-u), then H(z)/(z-v) with remainder T, and the exact Q8 norm via four-by-four pseudoremainder columns projected to degree1481. Factor degree/multiplicity list (1,1),(1,1),(5,1),(6,1),(9,2),(9,1),(10,36),(12,1),(19,1),(21,1),(27,1),(46,1),(68,1),(76,1),(335,1),(477,1), scalar10. Thirteen genuine specialized assignments, eleven excluded by generic E2; the remaining phase vector [15,13,5,1] with high(0,5) or(15,13) failed first root/E2 linear system (determinant3).

## r=11 pattern 00000101

Here δ=1/6, E1=15y10+2y14. The binary b11=15 and A11=binom(20,11)/17=3 mod17, so c11 unnormalized=11. In the residual outer equations q^6/17=11 P(1).

### All low witnesses deeper

Outer z^6 root symmetry forces y14 deeper as well. Exact degree11 local Hasse-CA classification over F17 gave the five squarefree tuples (y6,y7,y8,y9,y10):
 (16,16,0,0,1), (1,0,1,0,1), (1,1,0,1,1), (4,0,6,6,1), (1,0,15,15,1).
For normalized y10=0, Gröbner elimination gave only simple-zero cases incompatible with actual y10 nonzero and the local degree7 obstruction. For y10=1, the ≤1-novel projection yielded these five, two-novel 9 patterns gave no additional solutions, and three-novel elimination of the monic quadratic H9 and cubic remainder H8 gave none (norm gcd=1 over all five H6 factor cases).

With y14=t=y10 exact (simple phase), E2=7(y9-t)^2, then E3=4(y8-t)^3. Light-only E mod 17^2 through degree3 is 153+37d²+201e³, where d=y11-1,e=y18-1; d²/17=14, e≈-d for distinct roots. Four cases y9≠t force β=3/4, the fifth y9=t,y8=0 forces β=1/2. Arithmetic joint normalized E/root lifts excluded four β=3/4 projected residuals 4T²,2T²,11T²,7T² in the listed order after omitting the y9=1 tuple; the β=1/2 three cube-root branches failed projected residual12.

### Nonzero outer anchor, simple phase

Normalize y10=q. E1 forces y14=q exactly by simplicity. E2,E3,E4,E5 successively force y9=y8=y7=y6=q using the identities 7(y9-q)^2, 4(y8-q)^3, 8(y7-q)^4, (y6-q)^5, with light terms of greater relevant valuation. Independently replayed weighted symbolic E with w(q)=1,w(d)=w(e)=3, through degree6: E17 mod17 is exactly 3e²+q^6, no mixed terms. E17 at binary labels /17 is 9 mod17, e²/17=14; 9+3·14=0 mod17. The normalized coefficients c11,...,c6 are (1,6,4,5,7,14), P(1)=3, so q^6/17=11·3=16 nonzero. Contradiction.

### Nonzero outer anchor, repeated phase

Use c11=1,c10=6 and H'(1)=0 to solve c6=13c7+B(y9,y8). With ≤1 novel phase among y9,y8,y7, the only surviving P are A=x^5+6x^4+x²+1, or B=x^5+6x^4+6x^3+4x²−6x−5. A y9=y7=0,y8=13, y6,y10,y14 phase1; B y6=y9=13, y7,y8,y10,y14 phase1. E2 forces actual y10=Q and y14=S to be distinct, S/Q=1+qU, U=5(A),6(B). Divided G between Q and S gives nonzero residuals1,10 for A y6=Q/S, and 15 for all four B partitions.

Exactly two novel phases: only C=P=[0,0,1,12,6,1], phases(y6,..,y10,y14)=(0,2,1,8,1,1), and D=P=[15,1,13,0,6,1], phases(1,16,6,0,1,1). C has double zero and double phase1; y6 deeper, y8=Q or S, U=7. Projected root linear columns J_a=[12,16,13]=10J_b, J_b=[8,5,3], force vectors [6,10,16] or [3,10,12], kernel b=-10a; deeper c7 gives ratio ρ=2a, quadratic tangent C2=[10,16,6], determinants8 or5 exclude. D has triple phase1; introduce third actual root T even if unmarked, divided differences at Q,S,T. U=5. For y6=Q/T first q forcing [15,14,0,15], y6=S [10,7,2,8]; columns [3,15,3,13], [4,12,2,12], and [0,0,0,9] or [16,2,14,11] (y6=T). Full rank three, augmented residuals4,10,9.

Three novel y9=u,y8=v,y7=w: H(u) linear in c7 with denominator D=13+u−14u^11. For D≠0, T=H(v) cleared has v degree11, S=cleared Q6 norm via four-by-four pseudoremainders has v degree39; projection resultant degree1133. Strip u0,1,D leaves degree836, exact irreducible factor degrees 1,2,29,33,33,353,384. Specialized gcd_v(T,S) has degree2 for u=4 ((v−4)^2 violates novelty), degree1 in six extension fields. For each, c7 from H(u) and exact gcd(H,H7), gcd(H,H6) give no genuine w,y6 pair. D=0 roots u5,6 and degree3/4 (u1 excluded): H(u) cubic in v, v factor degrees 3,3,3,1+2. Solve c7 from H(v), or H7(w) and H(w) when D(v)=0; no survivors. This concludes repeated outer anchor coverage.

### Mixed: y10,y14 deeper, at least one low outer

Because actual y10≠0, H(0)=P(0)=0. Normalize first nonzero of y9,y8,y7 to 1; if all three deeper, sole y6 outer impossible from H6. Set c11=1,c10=c6=0. Hasse descent determines c9,c8,c7. Let k=ord_0(P), the number of deeper nonzero roots with multiplicity. Census of at most two distinct nonzero phases among y9,y8,y7 by exact univariate root and H6 norm gcd:
 (0,1,0) k2, y6 deeper only;
 (1,0,0) k3, y6 deeper;
 (1,0,1),(1,0,-1),(1,0,e) with e²=5, k1 P=[0,1,0,13,0,1], y6=±e;
 (1,1,0 or3) k2 P=[0,0,7,13,0,1], y6=0 or3;
 (1,13,0) k2 P=[0,0,12,13,0,1], y6 deeper;
 (1,a,0) k2 with a degree8 modulus [14,7,8,9,1,6,4,10,1] ascending, P=[0,0,2a+5a³,13,0,1], y6 deeper.
Three distinct phases y9=1,y8=a,y7=b: D=a−a^11≠0 solves c7, scaled H7 and H6 norm resultants each degree183, gcd after removing D degree21; specialize all factors. D=0 directly via H(a),H(b) equations. Sole survivor (1,6,7), y6=7, P=[0,4,4,13,0,1], k1, all nonzero H phases simple.

#### k=1 exact lifts

The unique deeper nonzero root τ=y10. E1 and E2 force y14=0 and τ=12q² at leading order (if y14=y10 exact, E2=7y9²≠0). For squarefree candidate P=[0,4,4,13,0,1], y6=y7=q(7+aq), y8=q(6+bq). First normalized G root rows y6,y8,τ from full b recurrence: 8a−5b−8, −2a+5b+2, 3a−8b−8. First two force a=1,b=0, third−5. Rank2 excludes fractional earlier corrections.

For P=[0,1,0,13,0,1], y8=τ (actual y8≠0), y6 phase e by conjugacy, e²=5, y7 phase J∈{1,−1,e,−e}. Normalize c11=1,c12=8q; G=(−1+3q)P+P(1)z^11(1−3qz) mod q². Pack F17² as a+17b representing a+b e. J=e exact same: forcing B=[284,52], Jacobian [44,12], projected residual248. J=e split: rows root6,τ,DD(6,7), B=[284,52,6], columns [0,0,187],[44,12,192], rank2 residual269. J=1,−1,−e: y6 alone rank0, project quadratic tangent C and forcing B modulo transverse J correction L. J1 B=[129,37], C=[67,153], residual138; J−1 B=[238,242,122], C=[67,17,153], L=[36,256,272], residual195; J−e B=[191,215,56], C=[67,154,153], L=[262,37,5], residual58. B and C independent modulo L excludes every possible fractional scale by leading valuation.

#### k=2 independent final audit

Any candidate with both y6,y7 deeper gives degree8 local CA, impossible. Only P=[0,0,7,13,0,1] remains with (y6,y7) phases (3,0),(3,3),(0,3), cases A,B,C respectively. Phase3 and phase1 are simple; hence y8=y9=q exactly and in B y6=y7 exact.

Put x=y10/q, y=y14/q, v=outer phase3 correction, w=deeper y7/q in A or y6/q in C. E gives x−y=12q leading, actual distinct. Normalize c11=1,c12=8q, H=P−P1 z11 R(qz)/R(q), Rratio=1−3q(z−1)+O(q²). Independently replayed Hasse dual-number recurrence gave rows (c6,c7,H(3+v)) with columns (x,v,w):
 A [14,0,6],[0,0,4],[3,12,2], q forcing [14,0,13].
 B [9,14,14],[13,1,7],0, q forcing [15,4,8].
 C [0,14,0],[0,1,0],0, q forcing [0,4,13].

Let σ be largest magnitude scale of the two deeper nonzero roots in z. If v(σ)<v(q) then x,y have equal leading phase despite being distinct actual roots. If their common phase is nonzero, both deeper roots have that phase; if zero, one deeper root must have larger scale and one smaller (or else x=y=0 exactly).
 A: c7=12w at σ, local root sum −c7/7=8w. If both roots same nonzero phase, w is zero or that phase, impossible sum2phase; if one larger root, w zero or its phase, impossible sumphase.
 B: H3 leading forces v=−2x, then c7=12x and sum8x, same contradiction.
 C: y6 actual nonzero deeper. If y6 is largest phase, normalize it to1. Local quadratic Q=z²+Bz+C satisfies Q(1)=0 and H6(x^6Q)(1)=28+7B+C=0, hence B=4,C=12, other root12 distinct nonzero; not the required equal-phase/small-root possibility. If y6 smaller phase0, its inner degree7 cluster contradicts H6. Thus no σ≫q.
 Since x−y has order q, σ has exactly order q.

At q order c6=O(q²). In B, equations 9x+13v+15=0 and 14x+7v+8=0 (ratios now divided by q) imply residual5 nonzero. C H3 forcing13 nonzero. In A c6=0 gives w=x+1, c7=12w, deeper sum8w. If w≠0, the two phases are w,7w; x,y∈{0,w,7w} and y=x−12. x=0 gives w=1,y=5 not allowed; x=w impossible; x=7w gives x=13,w=14,y=1 not allowed. If w=0, x=16,y=4 both nonzero and sum3 contradicts sum0. This independently closes every k2 branch.

#### k=3 independent final audit

All y6,y7,y8 deeper; inside degree9 CA yields unique normalized roots, scale s=y6, y7/s=3,y8/s=9. As E forces y10−y14 leading 12q² and the inner nonzero roots have distinct phases, s has order q². Normalize c9=1; first perturb coefficients c10=−11aη,c11=η with a=y10/s∈{0,1,3,9}, η=(s/q)²/13. Higher terms have larger valuation. Independently replayed dual Hasse descent gives root rows at1,3,9 Jacobian columns [9,11,14],[1,4,3], left null [11,4,8]. Perturb vectors a0 [3,4,11], a1 [9,10,13], a3 [4,5,0], a9 [6,7,12], projections1,5,13,3 respectively, all nonzero. Full column rank excludes lower fractional deviations; first perturb incompatible. Thus k3 closed.

All r=11 subbranches now covered. This completes the two last triple-light r=10/r=11 patterns for mask 3776, conditional on the exact projection computations being preserved and reproducibly audited. It is a provisional candidate-family closure, not yet a stand-alone published proof of degree20 or the conjecture.

## Independent centroid-exterior replay: all sixteen rows

Here p=17 reduction has heavy mass17 at 0, three distinct simple light roots 1,A,B. Let e=y18 (heavy), u²=3 in the unramified quadratic residue field. The high cubic is R(X)=(X−1)[(X−1)²−3(1−e)²], since b19=−1, b18=2e−e², b17=2−3b18. Hence actual A,B=1±u(1−e) modulo O(17); all light witness labels lift uniquely because roots simple, and all light variation through depth below1 is the affine expression. E17 is as above.

For the twelve r6 patterns, heavy nonzero phases are μ11 (simple), zero phase exact0. Embed F17² into F17^10=F17[θ]/(1+θ+⋯+θ^10), irreducible since ord11(17)=10. Put η=θ+θ³+θ⁴+θ⁵+θ⁹, u=3(2η+1), verify u²=3. Enumerate heavy phase assignments from {0,1,θ,...,θ^10}, normalize first nonzero to1; all twelve E1 linear forms have no nonzero solution. Thus every heavy witness exact0. With all heavy frozen0, lift light A,B from 1±u in Z/17²[u]/(u²−3). The partial derivative of f(A) in A is 6−6u mod17 and f'(B)=6+6u, unit; dependence of low b coefficients on light labels is multiplied17. The first p digit is therefore uniquely fixed independently for A,B. Direct exact b recurrence and evaluation of f(A),f(B) then E17/17 gives the table below. Packed E1 coefficients a+17b represent a+b u; correction pairs are coordinates of (A−(1+u))/17,(B−(1−u))/17. Every E1 nonzero candidate count is0, every E17/17 residual is nonzero.

| pattern | heavy free indices | E1 coefficients packed | A correction | B correction | E17/17 coordinates |
|---|---|---|---|---|---|
| 30232200 | 7,14,18 | 109,234,118 | 8,3 | 8,12 | 6,9 |
| 23332200 | 14,18 | 30,7 | 16,16 | 2,9 | 13,10 |
| 32223300 | 14,18 | 285,7 | 2,8 | 16,1 | 13,7 |
| 20323300 | 7,14,18 | 194,81,203 | 8,5 | 8,14 | 6,8 |
| 33022020 | 8,11,18 | 205,25,69 | 2,2 | 4,13 | 12,15 |
| 23032020 | 8,11,18 | 104,5,113 | 16,6 | 11,1 | 4,8 |
| 32023020 | 8,11,18 | 189,5,198 | 11,16 | 16,11 | 2,0 |
| 22033020 | 8,11,18 | 86,280,222 | 4,4 | 2,15 | 1,0 |
| 33022030 | 8,11,18 | 205,25,69 | 2,2 | 4,13 | 1,0 |
| 23032030 | 8,11,18 | 104,5,113 | 16,6 | 11,1 | 2,0 |
| 32023030 | 8,11,18 | 189,5,198 | 11,16 | 16,11 | 4,9 |
| 22033030 | 8,11,18 | 86,280,222 | 4,4 | 2,15 | 12,2 |

The remaining four exterior patterns 02202220/30 and 03303320/30 have r7, heavy y6,y9,y18. Actual y6≠0 and b6=−14b7 y6+O(y6²), so f(y6)/y6^6=0 forces its scale q=y6 of depth1/10. Normalize H=z+10−11z^11=6z^11+z−7, squarefree with H(0) nonzero. E1 using affine light expression has coefficients (12+15u),(10+11u),(12+8u) in heavy phases (1,x9,x18), and conjugate coefficients for033. Thus x18=L(x9)=4+6u+(14+11u)x9. Exact F17² gcd(zH(z),L(z)H(L(z)))=z−1; independently replayed. All heavy phases same simple root, so actual y6=y9=y18=q. E2 via affine b recurrence=2+11u (or conjugate), nonzero. Light approximation errors valuation≥1 do not enter at q². All four excluded.

This gives whole-mask 3776 provisional closure: sixteen exterior + ten triple rows. The exterior columns and lift residues above were recomputed independently of the original computation, with exact finite field enumeration and exact quadratic-ring integer arithmetic.
