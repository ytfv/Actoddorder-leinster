# Degree 20, seven-support S1: exact two-value exclusion

For
\[
S_1=(3,4,10,12,14,15,19),
\]
normalize the derivative-order-one witness to \(1\). The six other support
witnesses are the roots used in the recurrence at indices
\(3,4,10,12,14,15\).

This checker proves that these six witnesses cannot take only two distinct
values. The all-\(1\) assignment is ruled out by the exact centroid
obstruction
\[
-53\,019\,368\,368\ne0.
\]
For each of the 63 nonempty subsets assigned a second common value \(x\),
the triangular coefficient recurrence produces two integer polynomials
\[
F(x)=f(1),\qquad J(x)=f(x).
\]
Any Casas--Alvero solution with that witness assignment would satisfy
\(F(x)=J(x)=0\). For every mask, the checker finds a prime \(p\) for which
both polynomial degrees are preserved and
\[
\gcd_{\mathbb F_p[x]}(\overline F,\overline J)=1.
\]
This proves \(\gcd_{\mathbb Q[x]}(F,J)=1\), hence the assignment is
impossible over characteristic zero.

The 63 certificates are: 62 modulo \(1009\), and one modulo \(1013\).
The code verifies primality of the certificate primes, checks degree
preservation before using each modular gcd, and asserts the exact count.

Run:
\`\`\`bash
python3 research/casas-alvero/degree20_seven_S1_two_value_audit.py
\`\`\`

This is a finite, exact support-specific theorem. It does not by itself
resolve the S1 \(a=0\) Hensel branch: there one still has to show that
zero first-order residues are exact repetitions of the normalized root
before the first correction terms in the centroid equation can be
discarded.
