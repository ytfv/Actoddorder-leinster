# Case D: branch \(e=d=0,c\ne0\)

After normalizing \(c=1\), the residue polynomial is
\[
Q(X)=3X^{15}+15X+1,
\]
and the centroid relation is \(a=2b-1\). The checker verifies
\[
\gcd(Q(X),Q(2X-1))=X-1,
\]
as well as \(Q(-1)\ne0\), \(Q(1/2)\ne0\), and \(Q'(1)\ne0\). Hence the only possible pair is \(a=b=1\), so all five deviations lie in \(\{0,1\}\), contrary to the exact two-value witness obstruction.

Run:
```bash
python3 research/casas-alvero/degree20_caseD_ed0_cnonzero_audit.py
```
This is the finite-field part of the branch; the valuation normalization remains conditional on the case-D checkpoint.
