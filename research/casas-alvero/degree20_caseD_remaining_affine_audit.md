# Case D: independent audit of the remaining affine branches

**Status:** exact finite-field checks conditional on the case-D initial-form reduction in [degree20_six_support_checkpoint.md](degree20_six_support_checkpoint.md).

This checker independently reproduces three branches not covered by the dedicated \(e=0,d\ne0\) and \(e=d=0,c\ne0\) scripts.

1. **\(e\ne0,c=0\).** The parameter polynomial
\[
R_d=(2+4d^2)d^{17}+17d^3+13d^2+2
\]
factors into irreducibles of degrees 1, 3, and 15. In each field component, \(L\) and \(P(0)\) are nonzero and
\[
\gcd_X(P(X),P(2X))=1.
\]
Thus the centroid relation cannot be met by two witness roots.

2. **\(e\ne0,d=0,c\ne0\).** The parameter polynomial
\[
R_c=(2+5c)c^{17}+16c^3+13c+2
\]
has irreducible factors of degrees 1 and 17. In each component, \(L,P(0),P(-c),P(c/2),P'(c)\) are nonzero and
\[
\gcd_X(P(X),P(2X-c))=X-c.
\]
The centroid relation forces \(a=b=c\), contradicting the quadratic obstruction \(2c^2\ne0\).

3. **\(B=0\).** The exact gcd \(\gcd(A(d),B(d))=d-1\) forces \(d=1\). The resulting parameter polynomial
\[
R_c=(6+16c)c^{17}+16c^3+15c^2+8c+15
\]
has squarefree factor degrees 1, 1, 3, and 12, with the root \(c=5\) repeated in the full polynomial. The factor fields all satisfy the affine gcd and nonvanishing checks, forcing \(a=b=c\). The quadratic obstruction \(2c^2+15c+2\) vanishes only at \(c=1\), where the two-value witness exclusion applies.

Run:
```bash
python3 research/casas-alvero/degree20_caseD_remaining_affine_audit.py
```

The script checks the factorizations, Rabin irreducibility of the non-linear factors, all stated unit conditions, and the affine gcds over the corresponding finite fields. It does not prove the preceding p-adic valuation reduction or the unrestricted conjecture.
