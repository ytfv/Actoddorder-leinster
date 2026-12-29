# Independent final-lift audit: degree-20 M=5, mask J=133

**Result.** The remaining \(J=133\) branch in the \(r=5\), \(M=5\), \(p=19\) census is excluded by an independently implemented exact final-lift calculation. This audit begins with the two \(E_3\) phase seeds and the 16 \(E_4\) phase vectors already recorded in the research checkpoint. It does not independently regenerate the preceding global \(p=19/p=17\) mask census, and it does not settle all \(M=5\) cases.

## 1. Mask and normalized recurrence

The mask is \(J=133\), whose set bits are
\[
J=\{5,7,12\}.
\]
The free witness indices are
\[
F=\{6,8,9,10,11,13,14,15,16,17,18\}.
\]
Use
\[
f(X)=\sum_{i=0}^{20}\binom{20}{i}b_iX^i,\qquad
b_{20}=1,\quad b_{19}=-1,
\]
and
\[
b_i=-\sum_{k=1}^{20-i}\binom{20-i}{k}b_{i+k}y_i^k.
\]
For \(i\in J\), the simple \(p=19\) centroid witness has \(y_i=1\). For \(i\notin J\), the witness reduces to the heavy \(0\)-cluster. Put \(A_i=\binom{20}{i}/19\). The necessary centroid equation is
\[
E=-1+\sum_{i=5}^{18}A_ib_i=0.
\]

The cross-prime constraints used in this final stage are the ones already established in the research census: \(y_{10}\ne y_{15}\) (from the \(p=5\) witness labels), and \(y_{16},y_{17}\ne0\) (from the \(p=2,p=17\) restrictions). In the \(p=19\) simple-root phase parameterization, equal nonzero phases have equal Hensel lifts, so the \(p=5\) inequality is enforced as a phase-label inequality too.

## 2. The \(p=19\) local parameter and root equation

For this \(r=5\) branch, \(b_5\) is a unit and the Newton polygon gives the fourteen nonzero roots in the heavy cluster valuation \(1/14\). Choose
\[
q^{14}=\frac{19A_5b_5}{20},\qquad v_{19}(q)=\frac1{14}.
\]
For a nonzero witness write \(y_i=qz_i\). Its exact normalized root equation is
\[
G(z)=1-z^{14}+\frac{qz^{15}}{20}
+\sum_{r=1}^{13}q^r
 \frac{A_{5+r}b_{5+r}}{A_5b_5}z^r=0.
\]
At \(q=0\), \(G_0(z)=1-z^{14}\). All fourteen nonzero phases are simple, since
\[
G_0'(\alpha)=-14\alpha^{13}\ne0.
\]
Thus each nonzero phase has a unique formal Hensel lift. A zero phase is the exact root \(0\), because \(G_0(0)=1\). Equal nonzero phases correspond to the same actual root.

All phases lie in
\[
K=\mathbb F_{19}[t]/(1+t+t^2+\cdots+t^6).
\]
The order of \(19\) modulo \(7\) is \(6\), so \(\Phi_7\) is irreducible over \(\mathbb F_{19}\). With \(t=\zeta\), the phases are exactly
\[
0,\quad \zeta^j,\quad-\zeta^j\qquad(0\le j\le6).
\]
The script performs arithmetic in the basis \(1,\zeta,\ldots,\zeta^5\), using
\(\zeta^6=-(1+\zeta+\cdots+\zeta^5)\).

If \(z_\alpha(q)=\alpha+\sum_{d\ge1}u_{\alpha,d}q^d\), the simple-root equation determines each new digit from the previous ones:
\[
u_{\alpha,d}=\frac{\alpha}{14}
 [q^d]G\!\left(z_\alpha(q)\right),
\]
where the coefficient on the right is computed with \(u_{\alpha,d}=0\). The verifier applies this recurrence directly, then descends the \(b_i(q)\) and evaluates \(E(q)\).

## 3. Exact phase enumeration

The input checkpoint gives 16 \(E_4\) phase vectors, in the order
\[
(6,11,10,17,18,9,16,8,15).
\]
For each of these, the verifier enumerates all 15 phases of the remaining index \(14\), holding phase \(13\) at zero for the \(E_5\) test. The sparse recurrence makes \(E_{\le5}\) and the normalized root coefficients needed for this stage independent of phase \(13\); the deferred phase is then fully enumerated at the next step.

The 240 completions leave exactly one \(E_5\) survivor. Its phase assignment, in the order
\[
(6,11,10,17,18,9,16,8,15,14),
\]
is
\[
(0,0,1,8,0,8,1,0,0,1).
\]
The indices \(16\) and \(17\) are nonzero, and the phases at \(10\) and \(15\) differ, as required.

For this unique assignment, all 15 possible phases of \(y_{13}\) are checked. In every case the coefficients of \(q^0,\ldots,q^5\) in \(E(q)\) vanish modulo \(19\), while the \(q^6\) coefficient is the following nonzero element of \(K\). The vectors below are coordinates in the basis \(1,\zeta,\ldots,\zeta^5\).

| Phase label for \(y_{13}\) | \([q^6]E\) in \(K\) |
|---:|---|
| 0 | \((1,0,0,0,0,0)\) |
| 1 | \((7,0,0,0,0,0)\) |
| 2 | \((4,11,3,16,10,3)\) |
| 3 | \((7,13,14,6,6,3)\) |
| 4 | \((1,0,13,8,16,7)\) |
| 5 | \((1,0,7,16,8,13)\) |
| 6 | \((13,6,9,12,12,1)\) |
| 7 | \((12,8,11,18,5,11)\) |
| 8 | \((3,0,0,0,0,0)\) |
| 9 | \((4,14,3,9,10,3)\) |
| 10 | \((14,1,5,13,13,10)\) |
| 11 | \((1,0,6,11,16,7)\) |
| 12 | \((1,0,7,16,11,6)\) |
| 13 | \((13,18,9,12,12,4)\) |
| 14 | \((9,5,8,15,14,8)\) |

Every coefficient is nonzero (in fact its first coordinate is nonzero).

## 4. Valuation conclusion

The all-free-witnesses-zero constant term is independently checked exactly:
\[
B_5=899654,\quad B_7=-8997,\quad B_{12}=7,\qquad
E_0=697456313=19\cdot36708227.
\]
In particular the constant term is divisible by \(19\), as required by the mask's initial \(E_0\) filter.

For every one of the 15 final phase assignments, the residue coefficients through \(q^5\) vanish and \([q^6]E\) is a unit. Since \(v_{19}(q)=1/14\), the terms with coefficients divisible by \(19\) at degrees \(k\le5\) have valuation at least
\[
1+\frac{k}{14}>\frac6{14},
\]
and all terms of degree at least \(7\) have valuation at least \(7/14\). Therefore the nonzero \(q^6\) term has strictly smaller valuation than every other term and cannot cancel. Hence \(E(q)\ne0\), contradicting the necessary centroid equation \(E=0\).

This excludes mask \(J=133\) under the stated \(r=5\) Newton-polygon and cross-prime hypotheses.

## 5. Reproduction and scope

Run the following command from the directory:
node degree20_m5_mask133_independent_q6_lift_audit_20261229.js degree20_m5_r5_full_lift_checkpoint.json

The verifier uses only Node's standard library, integer arithmetic modulo \(19\), and truncated formal series. It checks the 240 \(E_5\) completions, matches the unique survivor in the checkpoint, and computes the 15 final \(q^6\) residues.

**Remaining degree-20 gap.** This is one mask, not a proof of the full \(M=5\) stratum. The preceding \(E_3\) projection and the global mask census remain inputs to this audit. The branch's five \(r=6\), \(y_5=1\) special masks \(467,1043,1555,10375,10907\) are separately recorded as open, and the higher \(r\ge6\) \(M=5\) frontier is not closed. The \(M=4,3,2\) strata also remain open.
