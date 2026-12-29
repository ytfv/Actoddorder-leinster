# Latest independent re-audit — 29 December 2026

**Current conditional result:** the corrected H2-unit sieve now executes successfully from the current branch. It reproduces the 31,824 → 1,381 → 68 support census, the split into 43 H2-unit and 25 H2-degenerate masks, 12,376 six-column independence checks over the degree-eight root field, 599 first-order-compatible group patterns, 85,760 injective residue assignments, and zero vanishing first homogeneous centroid terms. A separate exact audit excludes all 2,709 nonempty {1,x} witness assignments over those 43 masks (2,685 degree-preserving certificates modulo 1009 and 24 modulo 1013). The local group-diagonal Hensel argument and these two finite checks are documented in [degree20_seven_H2_unit_sieve.md](degree20_seven_H2_unit_sieve.md). Together they give a conditional exclusion of the 43 H2-unit masks, subject to the algebraic-realization/normalization bridge and local Hensel hypotheses stated there. The current GitHub Actions run is pending; CI is not yet green.

The earlier off-by-one calculation is retained only as an audit-history record. It accessed `vals[t]` outside the array and silently introduced NaN; its apparent zero values were not mathematical evidence. The current implementation uses `vals[i]`, checks integer exponent indices, certifies the degree-eight field by Rabin's criterion, and asserts the corrected census.

A support-specific exclusion of S1=(3,4,10,12,14,15,19) is now proposed in [PR #134](https://github.com/ytfv/Actoddorder-leinster/pull/134); it remains open and unmerged, with review/CI pending. The terminal-zero calculations for the two H3-unit size-six supports are proposed separately in [PR #160](https://github.com/ytfv/Actoddorder-leinster/pull/160), also open and unmerged. The 25 H2-degenerate seven-support masks and the full degree-20 problem remain open.

# Degree-20 seven-index support attack

The remaining discussion of the \(H_3\)-unit branches among the 25 \(H_2\)-degenerate supports records specialist-reported calculations and remains provisional pending independent reconstruction. In particular, the listed twelve \(H_2\)-degenerate masks describe only a reported subfrontier; the separate corrected H2-unit analysis is in degree20_seven_H2_unit_sieve.md, while other H2-degenerate branches require independent proof.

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

The exclusion of these thirteen \\(H_3\\)-unit, index-18-present branches is specialist-reported and has not been independently audited here. The twelve listed masks below are reported remaining \\(H_2\\)-degenerate cases only. They do not constitute a complete enumeration of the unresolved H2-degenerate frontier; specialist exclusions in this list remain provisional until independently checked. The separate corrected H2-unit result is described at the top of this checkpoint and in degree20_seven_H2_unit_sieve.md. Do not assert a size-seven theorem.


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

The finite-field enumeration and the 272 evaluations only verify the conditional calculation after those unsupported restrictions. They do not establish that every characteristic-zero candidate is represented by one of those 272 pairs. This audit still invalidates the old quadratic script; it does not invalidate the separate, newer common-root-factor argument developed on PR #134. That PR supplies a new normalization, root-cluster, and residual-constant analysis for S1, but remains open and unmerged pending independent review and CI. The old 272-case quadratic script remains exploratory and must not be cited as the proof.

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


## Independent reproduction of the four final H3-unit residuals

The new standard-library verifier [degree20_seven_h3unit_third_order_audit.py](degree20_seven_h3unit_third_order_audit.py) independently reconstructs \(G,H_3,H_4,H_5\) from the normalized coefficient recurrence for the three supports listed in the specialist update. It computes \(B=\nabla H_3\cdot r\), \(C_1=\nabla H_4\cdot r\), the first and second simple-root corrections \(v,w\), and the corrected third-order \(G\)-residual.

It reproduces the four reported residues exactly:
- \((2,5,8,10,16,18)\), pattern \((0,0,1,9,1,0)\): \(4\).
- \((2,8,10,12,16,18)\), patterns \((1,0,9,1,1,0)\) and \((1,9,9,9,9,0)\): \(8\) and \(10\).
- \((2,5,10,14,16,18)\), pattern \((1,1,9,9,0,0)\): \(3\).

All four are nonzero modulo 19, so these four specific leading-residue tuples cannot lift. The verifier is now in CI. This independently checks the final four tuple calculations, but it does **not** independently reproduce the earlier specialist reductions of the other branches among the thirteen \(H_3\)-unit supports; those remain conditional on their separate proofs.


## Exact support-specific restrictions added on the current research base — 29 December 2026

The current integration branch contains three reproducible finite checks:

- For \(S_1=(3,4,10,12,14,15,19)\), the finite first-residue calculation
  gives \(a=c=d=u\ne0\) by the full centroid fibre. The recurrence-derived
  quadratic centroid residual is nonzero on all \(17\cdot18^3=99\,144\)
  assignments for \(b,e,f\). Promoting this to a characteristic-zero
  exclusion requires the three actual witness roots to lie in one common
  integral local root polynomial reducing to \(Z^{17}+Z-2\). That
  root-cluster/Hensel bridge has not been proved by the script; see
  degree20_seven_no18_S1_hensel_bridge.md. The nonzero-\(a\) case
  therefore remains conditional, not excluded.
- For S1, the all-one witness assignment has exact centroid obstruction
  \(-53\,019\,368\,368\), and each of the 63 nonempty assignments of the
  six free witnesses to \(\{1,x\}\) has a degree-preserving coprime
  reduction modulo 1009 or 1013.
- For all twelve listed \(H_2\)-degenerate masks, the same two-value
  restriction is checked exactly: all twelve all-one constants are
  nonzero, and all 756 nonempty \(\{1,x\}\) assignments have
  degree-preserving coprime modular gcd certificates.

A new S1 support-specific exclusion is proposed in PR #134, including a common degree-17 root factor and separate residual-constant branches. It remains open and unmerged, with review/CI pending, so treat it as a proposed support-specific result rather than an accepted theorem. The older 99,144-value and 5,712-value exploratory calculations remain conditional and are not substitutes for the shared-root/Hensel argument in that PR. The two-value restrictions do
not eliminate configurations with three or more distinct free witness
values, nor do they address the 43 \(H_2\)-unit supports. No size-seven,
degree-20, or full-conjecture theorem is claimed.

The three new Python audits are wired into this branch's full workflow,
after the existing S1 Taylor-data checker. The branch also includes the
latest marked-witness cross-prime constraint note from the base research
line.
