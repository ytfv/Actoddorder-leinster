# Degree 20, multiplicity five: all remaining r=5 masks excluded

This checkpoint extends the 68 signed-gradient exclusions of `degree20_m5_r5_signed_gradient_checkpoint.json`. It eliminates the other 119 r=5 masks by exact finite-field calculations, pending external independent audit. It does NOT establish the unrestricted conjecture or all degree-20 multiplicity-five masks.

## Valuation bridge
Write f(x)=Σ C(20,i)b_i x^i, with b20=1,b19=−1 (centroid root 1), b0..4=0, b5≠0; each derivative witness y_i obeys b_i=−Σ_{j>i} C(20−i,j−i)b_j y_i^{j−i}. For the p19 centroid equality mask J, y_i=1 exactly if bit i−5 is set (the centroid residue root is simple). Otherwise y_i reduces to 0. Put A_i=C(20,i)/19 for 5≤i≤18, and B_i=b_i evaluated with every free y_i=0. r=5 means B5 is a unit. The Newton polygon gives exactly fourteen nonzero roots in the heavy cluster, depth 1/14, plus the origin of multiplicity exactly five; no other nonzero roots are deeper. At the centroid there is exactly one simple root. Choose an algebraic q with q^14=19 A5 b5/20; it also has depth 1/14. Normalize a free root by y=q z. The exact normalized root equation is

G(z)=1−z^14+q z^15/20+Σ_{j=1}^{13}q^j (A_{5+j}b_{5+j}/(A5 b5)) z^j=0.

Thus each nonzero phase ζ is one of the fourteen simple μ14 roots over F19^6; a zero phase means the actual witness is exactly zero. Equal nonzero phases mean equal actual roots. The free indices 16 and 17 must be nonzero by the preceding p2 and p17 reductions (if they are in J, already nonzero). The free pair 10 and 15 is unequal by p5. In the subset where every compatible p17 reduction makes y18 light, y18 is also required nonzero. No other cross-prime restrictions are used. Rotating q by μ14 permits the first nonzero active phase to be set to 1, even if all active phases vanish and a later variable is the first nonzero.

## Finite calculation
Use F19[t]/Φ7(t) (irreducible since ord_7(19)=6), phases indexed 0,1..7=ζ^j,8..14=−ζ^j. The identity Σ_{i=0}^6 t^i=0 makes a seven-bin coefficient vector zero iff all entries equal mod19.
Centroid condition E=−1+Σ_{i=5}^{18}A_i b_i=0 exactly. Its constant E0 is computed over integers using y_i=1 or 0.

For the early homogeneous sieve, write b_i with free witnesses as independent variables. Let L,E2,E3,E4 be homogeneous parts of E. Let c0=A6 B6/(A5 B5),d0=A7 B7/(A5 B5),k=(1+c0)/14. The simple-root first correction is z=ζ+kζ²q+O(q²). Hence [q²]E=E2(ζ)+kΣL_i ζ_i². The next correction is z=ζ+kζ²q+(hζ³+c1ζ²/14)q²+O(q³), where h=(−91k²+(c0+15)k+d0)/14 and c1 is the first q coefficient of A6b6/(A5b5). Substitution gives the E3 and E4 stages in executable code.

For all later stages evaluate the full witness recurrence as truncated formal q-series. At each j=1,...,d−1, compute coefficient [q^j]G(z) with the previous digits; since G'_0(ζ)=−14ζ^13, the unique next digit is ζ*[q^j]G(z)/14. Compute b_i to order d using y_i=q z_i or 1. Mod19 ordinary q coefficients through q13 suffice. At q14 add E0/19 * 20/(A5 B5) to the formal mod19 coefficient, because q^14=19 A5 b5/20. All lower coefficients divisible19 contribute only at strictly greater q-degree, except constant E0. We require exact valuation contradiction at or below q14. If every free witness is literally zero, an exact nonzero integer E0 excludes it directly.

The partial phase census only defers variables absent from the current homogeneous expressions. Before the final stage all free variables are assigned. One mask, 133, uses an E5 check with free y13 held zero because E5 and relevant normalized root coefficients are independent of that phase; every possible y13 is then explicitly enumerated at the last stage. This independence can be verified directly from the sparse recurrence (every degree≤5 E monomial and every b_{5+j} monomial of degree≤4−j lacks y13).

## Results
- E2 eliminates 64 masks; 55 masks / 125 partial assignments survive.
- E3 eliminates 30; 25 masks / 45 partial assignments survive.
- E4 eliminates 11; 14 masks survive.
- E5–E13 and exact frozen E0 eliminate seven; seven remain for final carry stage.
- Mask 133: all fifteen completions fail q6. Other final masks 3869, 11591, 12103, 15435, 15687, 15757 fail q14 (1,15,1,1,1,1 phase assignments respectively). Carries are 16,17,17,4,12,10 respectively.
This totals 119 masks, plus 68 previous r5 excludes = 187/187 r5 masks, subject to independent audit. No further r5 masks remain in this census.

## Reproduce
Run `node degree20_m5_r5_full_lift.js degree20_m5_r5_signed_gradient_checkpoint.json`. The exact output is stored as `degree20_m5_r5_full_lift_checkpoint.json`. The script uses only modular integer arithmetic, sparse homogeneous polynomials and BigInt for frozen integer checks; no floating-point approximation or numerical root finding.
