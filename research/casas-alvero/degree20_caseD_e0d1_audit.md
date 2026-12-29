# Case D: independent audit of the branch \(e=0,d\ne0\)

**Status:** exact finite-field exclusion conditional on the case-D exceptional-shift reduction in [degree20_six_support_checkpoint.md](degree20_six_support_checkpoint.md).

Normalize \(d=1\). The nonzero residue \(c\) satisfies
\[
R(c)=(2+3c)c^{16}+16c^2+15c+2=0,
\]
and the witness-root polynomial is
\[
Q(X)=(2+3c)X^{16}+15X^2+cX+2+15c.
\]
The checker verifies
\[
R(c)=3(c-1)q_5(c)q_{11}(c),
\]
where the degree-5 and degree-11 factors are irreducible over \(\mathbb F_{19}\), and verifies \(\gcd(R,2c^2+15c+2)=c-1\). It also checks \(c=10\) is not a root.

In each factor field of degrees 1, 5, and 11, the checker verifies
\[
Q(-c)\ne0,\quad Q(c/2)\ne0,\quad Q'(c)\ne0,
\]
and computes
\[
\gcd_X(Q(X),Q(2X-c))=X-c.
\]
Using the centroid relation \(a=2b-c\), this forces \(a=b=c\); simple-root uniqueness identifies the corresponding actual witness shifts.

For degree 5 and 11, \(2c^2+15c+2\ne0\), contradicting the quadratic centroid obstruction. In the degree-one component, \(c=1\), so all five deviations lie in \(\{0,1\}\), excluded by the exact two-value witness obstruction.

Run:
```bash
python3 research/casas-alvero/degree20_caseD_e0d1_audit.py
```

This closes only the displayed D branch, conditional on its initial-form and exceptional-shift reductions.
