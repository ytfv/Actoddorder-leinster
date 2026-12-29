# Degree 20: first-order initial forms for two unresolved seven-support masks

This audit independently reconstructs the weighted initial forms from the normalized coefficient recurrence for
\[
S_1=(3,4,10,12,14,15,19),\qquad
S_2=(3,5,6,10,13,16,19).
\]
Both have \(H_2(1)/19\) constant term zero and \(H_3(1)/19\) a unit. The root scale is \(v(t)=1/16\), obtained by balancing the \(H_3(1)t^3\) term against the unit \(H_{19}(1)t^{19}\) term.

Writing the six scaled witness residues in increasing support order as \((a,b,c,d,e,f)\), the initial polynomial for the normalized root equation is
\[
Z^{19}+gZ^3+L_2(a,b,c,d,e,f)Z^2,
\]
where \(g=1\) for \(S_1\), \(g=4\) for \(S_2\), and evaluating at the normalized root \(Z=1\) gives \(L_2=-(1+g)\).

For \(S_1\), the support-index derivative equations give
\[
b(18a+10b)=0,\qquad f(9e+5f)=0,
\]
while the other four derivative initial forms are identities after substituting their own witness residue. The linear centroid equation is
\[
14a+12c+12d=0.
\]
Thus \(b\in\{0,2a\}\) and \(f\in\{0,2e\}\).

For \(S_2\), the only nontrivial support-index derivative initial equation is
\[
c(3b+8c)=0,
\]
and the linear centroid equation is
\[
11a+8b+5d+e+13f=0.
\]
Thus \(c\in\{0,2b\}\).

The checker derives and asserts every displayed initial form directly from the recurrence, including the binomial coefficients and the \(H_{19},H_{20}\) contributions. This is only the first residue layer: it does not assert that zero residues are exact zero shifts, and it does not eliminate either support. Higher-order Hensel lifts remain necessary.

Run:
```bash
python3 research/casas-alvero/degree20_seven_no18_initial_audit.py
```
