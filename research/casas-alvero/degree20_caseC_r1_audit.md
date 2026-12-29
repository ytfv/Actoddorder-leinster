# Case C: independent audit of the \(r=d/e=1\) branch

**Status:** exact finite-field and second-order calculations reproduced, conditional on the local Newton-polygon/initial-form reduction in [degree20_m6_lifting_checkpoint.md](degree20_m6_lifting_checkpoint.md).

The normalized initial polynomial is
\[
P_0(Z)=4Z^{17}+5Z^2-Z+11.
\]
Its factorization over \(\mathbb F_{19}\) is
\[
4(Z-1)(Z-9)^2(Z-13)^2
q_3(Z)\widetilde q_3(Z)q_6(Z),
\]
where
\[
\begin{aligned}
q_3&=Z^3-3Z^2+3Z+1,\\
\widetilde q_3&=Z^3-3Z^2+3Z+8,\\
q_6&=Z^6-6Z^5-4Z^4+5Z^3-3Z^2-7Z+9.
\end{aligned}
\]
The checker verifies the degree-six defining polynomial is irreducible and factors the squarefree radical completely over \(\mathbb F_{19^6}\). It recovers 15 distinct roots; only 9 and 13 are double roots of \(P_0\).

The first-order equation is
\[
4a-2b-c=1.
\]
There are 16 assignments. Three contain double-root residues:
\[
(0,9,0),\quad(9,13,9),\quad(13,0,13).
\]
The all-one assignment \((1,1,1)\) is excluded by the independent two-value witness obstruction. The other twelve simple-root assignments are checked using
\[
\delta(r)=-P_1(r)/P_0'(r)
\]
and the exact quadratic part of the centroid equation; all twelve have nonzero second-order residual.

For the three repeated-root patterns, the checker independently derives the correction quadratics from
\[
\frac{P_0''(r)}2V^2+P_1'(r)V+P_2(r)=0.
\]
The coefficient triples (constant, linear, quadratic) are:
- \((0,9,0)\): \(Q_9=(6,13,4)\);
- \((9,13,9)\): \(Q_9=(15,13,4)\) and \(Q_{13}=(2,9,6)\);
- \((13,0,13)\): \(Q_{13}=(12,9,6)\).

The correction roots are enumerated in \(\mathbb F_{19^2}=\mathbb F_{19}[v]/(v^2+6v+14)\). None of the three repeated-root patterns satisfies its second-order centroid equation. In particular, the two different \(Q_{13}\) quadratics in the last two patterns are kept distinct; they are not interchangeable.

Run:
```bash
python3 research/casas-alvero/degree20_caseC_r1_audit.py
```

This closes the \(r=1\) finite-field lifting branch conditional on the displayed \(P_1,P_2\) expansions and the preceding valuation reduction.
