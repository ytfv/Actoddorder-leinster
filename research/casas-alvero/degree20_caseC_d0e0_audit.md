# Case C: independent exclusion of the branch \(d=e=0\)

**Status:** exact finite-field and second-order calculation reproduced, conditional on the local exceptional-shift and Hensel expansion in [degree20_m6_lifting_checkpoint.md](degree20_m6_lifting_checkpoint.md).

For support \(S_C=(2,4,10,17,18,19)\), after the exceptional shifts at indices 17 and 18 are shown to vanish, the three remaining scaled deviations \((a,b,c)\) lie in
\[
\{0\}\cup\mu_{15},\qquad P_0(X)=5+14X^{15}.
\]
The centroid equation is
\[
4a+17b+18c=0.
\]
The field \(\mathbb F_{19^2}=\mathbb F_{19}[v]/(v^2+6v+14)\) contains all fifteen roots of unity of order 15. The checker verifies that \(\zeta=18+15v\) has exact order 15 and enumerates all \(16^3\) assignments.

The only first-order assignments are
\[
(a,b,c)=(0,0,0)
\quad\text{or}\quad
(a,b,c)=(x,11x,x),\quad x\in\mu_{15}.
\]
The zero assignment is ruled out by the local witness-type condition. The nontrivial assignments all have at least two distinct nonzero residues, so they pass that first-order condition.

For \(r\in\mu_{15}\),
\[
P_0'(r)=210r^{14}=r^{-1}.
\]
Using the recorded first correction polynomial
\[
P_1(Z)=B+4Z-(B+18)Z^{15}+14Z^{16},
\]
one gets \(P_1(r)=1-r\), hence the simple-root correction is
\[
\delta(r)=-P_1(r)/P_0'(r)=r(r-1).
\]
The second-order compatibility expression is
\[
4\delta(a)+17\delta(b)+18\delta(c)
+2a^2+13ab+7ac+3bc.
\]
Substituting \((a,b,c)=(x,11x,x)\) simplifies exactly to
\[
3x^2\ne0.
\]
Thus no nontrivial first-order assignment satisfies the second-order equation.

Run:
```bash
python3 research/casas-alvero/degree20_caseC_d0e0_audit.py
```

This closes the \(d=e=0\) branch conditional on the preceding valuation argument, the exceptional-shift vanishing, and the stated \(P_1\) expansion. It does not address the remaining case-C branch \(d,e\ne0\).
