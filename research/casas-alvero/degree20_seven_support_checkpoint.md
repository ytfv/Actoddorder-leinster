# Degree-20 seven-index support attack

**Audit correction (29 December 2026): the 43-support \(H_2\)-unit elimination is not established.** No seven-index support theorem or full degree-20 proof is claimed.

The exact support and first-order filters leave 68 candidates: 43 with \(H_2(1)/19\ne0\), and 25 with \(H_2(1)/19=0\). The 17th-root field calculation independently checks that all 12,376 six-column selections from \(\mu_{17}\subset\mathbb F_{19^8}\) are linearly independent. That rank calculation remains valid.

However, the previous version of [size7_h2_unit_independent.js](size7_h2_unit_independent.js) evaluated the first homogeneous Taylor term with an off-by-one group/residue index. The corrected evaluation pairs exponent slot \(i\) with the residue assigned to group \(i+1\). It finds 599 linearly admissible group patterns, and for each of the 599 patterns at least one distinct-root assignment makes the first homogeneous Taylor term vanish. Thus this first-term test does **not** eliminate the 43 \(H_2\)-unit supports. These assignments are only leading-residue data, not lifts to characteristic-zero Casas–Alvero polynomials; higher-order Taylor/Hensel conditions are still required.

The remaining discussion of the \(H_3\)-unit branches among the 25 \(H_2\)-degenerate supports records specialist-reported calculations and remains provisional pending independent reconstruction. In particular, the listed twelve \(H_2\)-degenerate masks are not the full size-seven frontier: before any further independently verified exclusions, all 43 \(H_2\)-unit supports must also be retained.

Of these 25, thirteen have index18 present and H3/19 unit. Exact derivative relation
\[
H_2/19=-3(H_3/19)X_{18}-6(H_4/19)X_{18}^2+\cdots
\]
implies scaled root polynomial universal P=2X^17+X−3 on nonzero terminal-bulk branch e≠0. Branch e=0 forces w18=1 and simple \(\mu_{16}\) residues. Meet-in-middle linear tuple enumeration and implicit correction through G quadratic reportedly exclude ten of thirteen branches separately and seven complete supports. For repeated residual root, a local double-root Hensel argument gives the sum of the two nearby relative corrections, to first order, as \(t(BC/A^2-D/A)\) when \(P_0=A y^2+B y^3+\cdots,\ P_1=C+D y\) about the repeated root; use only after reproducing the exact local expansion. Leading signs require matching sums of G-linear weights.

Six surviving supports within these thirteen:
- [2,4,6,10,15,18,19], e≠0: one tuple.
- [2,3,8,10,16,18,19], e≠0: one.
- [2,5,8,10,16,18,19], e=0: one.
- [2,8,10,12,16,18,19], e=0: two.
- [2,5,10,14,16,18,19], e=0: one.
- [3,10,11,15,16,18,19], e≠0: three.

Therefore 18 size-seven support masks provisionally remain (six above plus twelve other H2-zero masks). To continue, reconstruct exact coefficient gradients and higher homogeneous terms from normalized recurrence already in size5_taylor.py, independently execute all filters and group enumerations, and eliminate the higher-order conditions without accepting a finite-field assignment for an actual CA polynomial. Keep hypotheses and exact outputs separate from unresolved proof steps.


## Latest specialist update (independent reproduction pending)

The remaining four μ16 tuples, spanning three supports, were reportedly eliminated by third-order implicit expansion. Normalize first nonzero residue1. Set \(B=\nabla H_3\cdot r,\ C_1=\nabla H_4\cdot r,\ h=H_4(1)/19,\ h_5=H_5(1)/19,\ g=H_3(1)/19\).
\[
P_0=g(1-X^{16}),\quad P_1=B(1-X^{16})+h(X-X^{16})-gX^{16}(X-1).
\]
At μ16 roots \(P_2=C_1(X-1)+h_5(X^2-1)+(g-B-h)(X-1)\); unknown second variation of H3 multiplies \(1-X^{16}\) and vanishes. Corrections \(v=-P_1/P_0'\), \(w=-[(P_0''/2)v^2+P_1'v+P_2]/P_0'\). Evaluate \(E\cdot w+\nabla G_2(r)\cdot v+G_3(r)\). Tuple residuals modulo19 reported: support [2,5,8,10,16,18,19] pattern [0,0,1,9,1,0] gives4; [2,8,10,12,16,18,19] patterns [1,0,9,1,1,0] and [1,9,9,9,9,0] give8,10; [2,5,10,14,16,18,19] [1,1,9,9,0,0] gives3 (indices j+1 encode powers of μ16, 0 denotes zero).

All five remaining repeated-root e≠0 patterns were reportedly eliminated by half-order G. They have nonzero residues only 1 (simple actual t) and 2 (double). Roots at residue2 split at relative order \(t^{1/2}\), since P1(2) unit. Total E sum over entries with residue2 is zero; signed leading cancellation forces each actual root group's E sum zero. Gquadratic at initial residues zero; order \(t^{5/2}\) then gives \(u\sum_{j:r_j=2}\mathrm{sign}_j\partial_j G_2(r)\). Enumerate balanced signs (fix first plus), and all five are reportedly nonzero: [2,4,6,10,15,18,19]/[1,1,2,1,2,1], [2,3,8,10,16,18,19]/[1,2,1,1,1,1], [3,10,11,15,16,18,19] with patterns [2,1,0,2,2,1], [0,1,2,0,0,1], [2,1,2,2,2,1].

The exclusion of these thirteen \(H_3\)-unit, index-18-present branches is specialist-reported and has not been independently audited here. The twelve listed masks below are the reported remaining \(H_2\)-degenerate cases only. They are not the complete frontier because the corrected \(H_2\)-unit first-term computation leaves all 43 unit-\(H_2\) masks unexcluded by that argument. Do not assert a size-seven theorem.


### Twelve reported unresolved size-seven H2-degenerate support candidates
Specialist list, subject to full independent sieve reproduction:
- [3,4,10,12,14,15,19], [3,5,6,10,13,16,19], [2,8,9,10,16,17,19] (no index18);
- [3,4,7,10,15,18,19] (A3 constant mod19 zero but not exactly zero);
- [2,4,8,10,17,18,19], [4,5,10,11,17,18,19], [4,6,10,14,17,18,19], [4,5,8,15,17,18,19] (A4 unit);
- [2,3,10,16,17,18,19], [6,9,10,16,17,18,19], [4,10,12,16,17,18,19] (A5 unit);
- [7,10,15,16,17,18,19] (A6 unit).

Use each Newton polygon class separately. In exceptional scales, preserve genuine Hasse-zero identities and avoid treating residue equality as actual equality unless the scaled root is simple. The support-size-seven theorem is unresolved.


## Audit correction: S1 is not yet excluded

The proposed second-order exclusion of
\[
S_1=(3,4,10,12,14,15,19)
\]
in `degree20_seven_no18_S1_quadratic_audit.py` is **not a valid proof certificate in its current form**. Its reduction to
\[
b(18a+10b)=0,\qquad f(9e+5f)=0
\]
is not justified: the revised Taylor-data audit explicitly warns that the support-index derivative-root equations are already encoded by the normalized recurrence and that truncated versions cannot be added as independent residue constraints. The asserted implications (b=f=0), and hence the later enumeration over (a=c=d), therefore have not been derived from the actual full Hasse equations.

The finite-field enumeration and the 272 evaluations only verify the conditional calculation after those unsupported restrictions. They do not establish that every characteristic-zero candidate is represented by one of those 272 pairs. S1 must remain on the unresolved list until a correct Newton/Hensel derivation imposes the needed restrictions from the full equations. The quadratic script is retained as an exploratory calculation, but is removed from CI and must not be cited as an exclusion.

## Independent Taylor-data audit for the first two no-index-18 masks — 29 December 2026

The normalized recurrence has now been independently recomputed through total degree three for
\[
S_1=(3,4,10,12,14,15,19),\qquad
S_2=(3,5,6,10,13,16,19).
\]
See [degree20_seven_no18_initial_audit.py](degree20_seven_no18_initial_audit.py) and its note.

With variables ordered increasingly in each support, the exact verified data are:
- (S_1): (G_1=14a+12c+12d), ((H_2(1)/19)_1=10a+17c+9d+18e), (H_3(1)/19) constant (1), (H_4(1)/19) constant (11).
- (S_2): (G_1=11a+8b+5d+e+13f), ((H_2(1)/19)_1=9a+15b+4d+5e+12f), (H_3(1)/19) constant (4), (H_4(1)/19) constant (0).

Both are in the (H_2)-degenerate, (H_3)-unit class. The checker also records the quadratic parts of (G) and (H_2(1)/19), and the linear part of (H_3(1)/19), for the next lift.

This is coefficient-data verification only, not an exclusion. In particular, the support-index derivative-root equations are already built into the normalized recurrence; truncated versions must not be treated as additional independent constraints. The unresolved task is to carry the (m=19) root/normalization condition and the centroid value through the correct higher-order Newton/Hensel lift.


### Follow-up audit of the full S1 residue fibre

A later exploratory script, degree20_seven_no18_S1_full_audit.py, correctly avoids the unsupported derivative-root constraints and exhausts the full leading-residue fibre. However, it still evaluates only the raw \(G_2\) term. It omits the first Hensel corrections to the simple roots, whose contribution through \(G_1\) occurs at the same order and can cancel \(G_2\). It has therefore also been removed from proof CI and is **not** an exclusion certificate. S1 remains unresolved until the next root-polynomial coefficient and its simple-root corrections are computed.


## Independently checked S1 nonzero-residue branch — 29 December 2026

For \(S_1=(3,4,10,12,14,15,19)\), a new exact certificate excludes the
entire branch in which the first support witness has nonzero residue at
the \(1/16\) scale. The full first-order centroid fibre forces \(a=c=d\);
when \(a\ne0\), the corresponding residue is simple, so Hensel uniqueness
identifies those three actual witness roots. This controls the linear
correction to \(G=f(1)/19\): its combined coefficient is divisible by 19.
The recurrence-derived quadratic term is then
\[
G_2=6u^2+3ub+8b^2+17ef+f^2,
\]
and exact enumeration in \(\mathbb F_{19^{14}}\) checks all 99,144
assignments for \(b,e,f\in\{0\}\cup\operatorname{Roots}(Z^{17}+Z-2)\);
none has \(G_2=0\). See
[degree20_seven_no18_S1_nonzero_audit.md](degree20_seven_no18_S1_nonzero_audit.md)
and its Python checker.

**S1 is not yet excluded:** the branch \(a=0\) remains open. There the
initial root polynomial has a double zero residue, so the simple-root
Hensel uniqueness argument does not apply and first corrections may
contribute to \(G\) at the same order. Do not remove S1 from the unresolved
support list.


## Additional exact S1 two-value exclusion

The six support witnesses for \(S_1=(3,4,10,12,14,15,19)\) cannot take
only two distinct values. This is now checked independently in
\`degree20_seven_S1_two_value_audit.py\): the all-\(1\) assignment has
exact centroid obstruction \(-53\,019\,368\,368\), and all 63 nonempty
\(\{1,x\}\)-assignments have degree-preserving coprime reductions, 62
modulo \(1009\) and one modulo \(1013\). The polynomial gcd argument is
over characteristic zero, since each modular certificate preserves both
degrees.

This supplies an exact S1-specific version of the “at least two distinct
non-1 witness values” premise. It does not close the \(a=0\) lifting
problem: the current residue calculation for that branch still needs an
exact proof that a zero first-order residue is the exact normalized root,
rather than a different root with a higher-order displacement.


## Exact two-value exclusion across all 12 reported H2-degenerate masks

A single exact checker, \`degree20_seven_h2degenerate_two_value_audit.py\),
now covers every one of the 12 H2-degenerate seven-support masks listed
above. For each support it checks the all-\(1\) centroid obstruction and
all 63 nonempty assignments of the six free witnesses to \(\{1,x\}\).
Each assignment has a degree-preserving coprime reduction modulo 1009 or
1013. Thus none of the 12 listed support systems has a characteristic-zero
solution in which all six free witness roots lie in a two-value set
\(\{1,x\}\).

This is an exact finite support-pattern exclusion, not a proof of any
of the 12 support cases: configurations with three or more distinct
free witness values remain. It also does not address the 43 H2-unit
supports. The detailed statement and checker are in
\`degree20_seven_h2degenerate_two_value_audit.md\` and
\`degree20_seven_h2degenerate_two_value_audit.py\`.
