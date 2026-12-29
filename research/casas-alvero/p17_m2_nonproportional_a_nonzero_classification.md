# Characteristic 17, nonproportional a≠0: exact four-shape classification

We consider centered F=X^17(X³−3X+b)+cX³+dX²+eX, normalized by a nonzero H18 witness 1. F(1)=0 gives e=2−b−c−d. Here nonproportional means NOT (d=0,e=−3c,cb=0). Hasse derivatives H17=X³−3X+b, H3=X^17+c, H2=3X^18+3cX+d, H1=3X^19−3X^17+3cX²+2dX+e. Let α,β be common roots with H17,H3 respectively, so c=−β^17. All required H2 and H1 common roots are tested by exact resultants.

If α=0, b=0 and H3 root condition factors β(dβ+3c+e)=0: β0 gives c0,d free; β1 gives c=−1,d free; otherwise d=2(β−1)^16.
If α=1, b=2,e=−c−d and H3 factors (β−1)(dβ+2c)=0: β0 gives c0,d free; β1 gives c=−1,d free; otherwise d=2β^16.
If α≠0,1 then b=3α−α³, d=2−α−α²−c(α+1), e=−cα²−dα. Indeed F=X(X−α)[X^16(X²+αX+α²−3)+cX+d+cα]. The H3 root condition then factors (β−α)[dβ+c(3−α²)]=0. β0 and β=α are univariate; all other cases d=β^16(3−α²) and
L α²+M α+U=0,
L=1−β^16, M=1−β^17, U=3β^16−β^17−2.

## Exact univariate resultants

The accompanying standalone p17_m2_nonproportional_a_nonzero_verifier.js computes Res(F,H2) and Res(F,H1) over the 960-point multiplicative grid in GF17⁴ (modulus X⁴−7X³−7X²+6). Parameter coefficients have degree≤18; determinant degree≤39·18=702<960. Reconstruction by inverse DFT is therefore exact. Resultant degrees and monic gcds:
- α0 β0: 20,21; d+6.
- α0 β1: 20,21; d^17; d0 proportional.
- α0 generic:322,340; (β−1)^272; excluded.
- α1 β0:20,21; d^17(d²+9d+1); d0 proportional, d11 or14.
- α1 β1:20,21; unit.
- α1 generic:322,340; β^272; excluded.
- α≠0,1 β0:88,108; (α²+α−2)^17; α=−2 proportional.
- α≠0,1 β=α:360,378; unit.

## Exact generic resultant projection

For each β on a 3480-point grid, evaluate resultants R2=Res(F,H2), R1=Res(F,H1) at the two roots α of L α²+M α+U (using either two base-field values or a quadratic extension when discriminant nonsquare). Take product over the two roots and multiply L^120. Since deg_α(R_i)≤39·3=117<120 and deg_β(R_i)≤39·17=663, this is a polynomial of degree≤2·663+17·120=3366<3480. In particular evaluating as zero at L=0 is valid because the padding exponent is strictly larger than deg_α(R_i). Reconstruct by exact inverse DFT. Both outputs have base-field coefficients, degrees2602,2638. Monic joint gcd degree1394; stripping β removes544 degrees and stripping L removes850 degrees, leaving unit. Thus no solution for β≠0 and L≠0.

If L=0, β is nonzero rational in F17. For β≠1, the curve forces α=−1; exact evaluation of both resultants for all15 values gives no solution. β=1 leaves α unrestricted. Univariate 160-point interpolation (degree bound117<160) gives degrees88,108 and joint gcd (α−12)(α²−3)^17. Roots α²=3 proportional. α12 gives b8,c16,d12,e0.

Hence exactly four possible nonproportional residue shapes; polynomial gcds with Hasse derivatives certify witness root sets:
| (b,c,d,e) | gcd H1 | gcd H2 | gcd H3 | gcd H17 | gcd H18 | gcd H19 |
|---|---|---|---|---|---|---|
| (0,0,11,8) | X²+3X+3 | X+11 | X | X | X−1 | X |
| (2,0,11,6) | X+7 | X+11 | X | X−1 | X−1 | X |
| (2,0,14,3) | X+10 | X−1 | X | X−1 | X−1 | X |
| (8,16,12,0) | X | X+5 | X−1 | X+5 | X−1 | X |

All gcd H1 squarefree: the first shape has two double residue clusters; the latter three one. Shape4 has double centroid residue and therefore an actual repeated root of multiplicity2 must equal the actual centroid (its residue cluster has total mass2). This contradicts the separate p19 M2 normalization with maximal root distinct from centroid; hence only first3 remain in that setting. In these first3 shapes centroid is simple, so for p19 exact centroid mask J one needs J3=1,J2=J18=0; shape1 J17=1, shapes2/3 J17=0. The latter two also force actual y17=y18 since common residue1 simple; shape3 further y2=y17=y18. Filtering all3125 existing M2 masks in degree20_m23_p19_first_E2_checkpoint.json gives shape1 198 masks by first r: {3:186,4:5,5:3,6:2,7:2}; shapes2/3 157 masks {3:143,4:4,5:5,6:3,7:2}. These are necessary-condition candidates, not actual characteristic-zero counterexamples or exclusions of the full M2 branch.
