# Degree-20 seven-support frontier: exact two-value exclusions

This audit covers the 12 \(H_2\)-degenerate seven-support masks listed in
\`degree20_seven_support_checkpoint.md\). It proves a restricted but exact
statement: for each of these supports, the six witnesses other than the
normalized derivative-order-one witness cannot take only two values
\(\{1,x\}\).

For a fixed support and a fixed nonempty subset assigned \(x\), the
triangular recurrence determines the normalized polynomial coefficients
as integer polynomials in \(x\). A hypothetical Casas--Alvero polynomial
with this witness assignment would satisfy both
\[
F(x)=f(1)=0,\qquad J(x)=f(x)=0.
\]
Each pair \(F,J\) has a prime \(p\) such that:
1. the leading coefficients of \(F\) and \(J\) remain nonzero modulo \(p\);
2. the monic gcd in \(\mathbb F_p[x]\) is \(1\).

These conditions imply \(\gcd_{\mathbb Q[x]}(F,J)=1\), so the assignment
has no characteristic-zero solution. The all-\(1\) assignment is
separately excluded by the exact centroid obstruction.

The reproducible program
\`degree20_seven_h2degenerate_two_value_audit.py\) verifies all 12
all-\(1\) obstructions and all
\[
12\cdot(2^6-1)=756
\]
nonempty \(\{1,x\}\)-assignments. Every one is excluded. The certificate
primes are \(1009\) and \(1013\); the program checks their primality and
degree preservation before accepting each gcd.

This is useful for the next Newton/Hensel stage: any actual solution in
one of these 12 support charts must exhibit at least two distinct
non-normalized witness values among the six free support witnesses. It
does **not** exclude assignments with three or more distinct values, and
it does not touch the 43 \(H_2\)-unit supports. It is not a size-seven
theorem and does not settle degree 20.
