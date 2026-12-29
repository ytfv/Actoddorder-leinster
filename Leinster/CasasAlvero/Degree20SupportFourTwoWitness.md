# Degree 20: support size four with exactly two nonzero witnesses

**Status:** exact finite elimination of one degree-20 subcase. All 3,060
four-element supports and all seven two-witness assignments are covered.
This is not a proof of the degree-20 case or of the unrestricted
Casas–Alvero conjecture.

## 1. Centred support form

Work over an algebraically closed field of characteristic zero, and write the
centred monic degree-20 polynomial in reverse-indexed form
\[
f(x)=x^{20}+\sum_{m\in S}a_mx^{20-m},
\qquad
S=\{a,b,c,d\}\subseteq\{2,\ldots,19\},
\quad
a_a a_b a_c a_d\ne0.
\]
Set \(a_0=1\), and \(a_j=0\) for indices outside \(S\cup\{0\}\).

For the Hasse derivative of order \(20-m\),
\[
D^{[20-m]}f(x)
=\sum_{j=0}^{m}\binom{20-j}{m-j}a_jx^{m-j}.
\]
If \(\theta_m\) is a common-root witness for this derivative, then
\[
a_m=-\sum_{j<m}\binom{20-j}{m-j}a_j\theta_m^{m-j}.
\tag{1}
\]
Since \(a_m\ne0\), equation (1) also shows \(\theta_m\ne0\).

## 2. Normalising the two-witness case

Assume exactly two distinct nonzero values occur among
\(\theta_a,\theta_b,\theta_c,\theta_d\). The first witness
\(\theta_a\) is nonzero, so rescale the variable to make
\(\theta_a=1\). Let the other value be \(\lambda\ne1\).

The remaining three witnesses independently equal either \(1\) or
\(\lambda\), and at least one equals \(\lambda\). Thus there are exactly
\[
2^3-1=7
\]
assignments. The script enumerates masks \(1,\ldots,7\), with the first
support index assigned witness \(1\).

For each assignment, recurrence (1) determines
\(a_a,a_b,a_c,a_d\) as explicit integer polynomials in \(\lambda\).
No nonvanishing condition on these computed coefficients is imposed in the
scan. This enlarges the parameter set, so an exclusion remains valid for
the genuine four-term support case.

## 3. Two necessary root equations

Put
\[
G(z)=z^d+a_a z^{d-a}+a_bz^{d-b}
     +a_cz^{d-c}+a_d.
\]
Because \(1\) and \(\lambda\) are common-root witnesses, they are roots of
\(f\). Both are nonzero, and \(f(z)=z^{20-d}G(z)\), so
\[
\Phi_1(\lambda):=G(1)=0,\qquad
\Phi_2(\lambda):=G(\lambda)=0.
\tag{2}
\]
For every fixed support and witness assignment,
\(\Phi_1,\Phi_2\in\mathbb Z[\lambda]\).

A common complex solution of (2) exists if and only if the two polynomials
have a nonconstant gcd over \(\mathbb Q[\lambda]\). This is an exact
algebraic criterion, not a numerical approximation.

## 4. Exhaustive exact computation

The support set has
\[
\binom{18}{4}=3060
\]
members. Each has seven assignments, giving 21,420 cases. The companion
script
Leinster/CasasAlvero/scripts/scan_degree20_support_four_two_witness.py
does the following for every case:

1. constructs the four coefficients using the triangular recurrence (1),
   with integer polynomial arithmetic;
2. constructs both root equations in (2);
3. computes their gcd exactly over \(\mathbb Q[\lambda]\);
4. independently finds a finite-field coprimality certificate.

The exact scan gives **zero positive-degree gcds** in all 21,420 cases.
The independent modular certificates are:

| Prime | Certified cases |
|---:|---:|
| 1009 | 21,354 |
| 1013 | 66 |
| **Total** | **21,420** |

For each certificate prime \(p\), the script checks that neither leading
coefficient vanishes modulo \(p\), and that the gcd of the reductions in
\(\mathbb F_p[\lambda]\) has degree zero.

This certifies coprimality over \(\mathbb Q\): if a nonconstant common factor
existed over \(\mathbb Q\), Gauss's lemma would give a primitive common
factor in \(\mathbb Z[\lambda]\). Since \(p\) divides neither leading
coefficient of \(\Phi_1\) nor that of \(\Phi_2\), the leading coefficient of
that primitive factor cannot vanish modulo \(p\). Its reduction would
therefore remain nonconstant and divide both reduced polynomials, contrary
to the computed modular gcd of degree zero.

Consequently no degree-20 Casas–Alvero polynomial can have support size four
and exactly two distinct nonzero derivative-witness roots.

## 5. Reproduction

Run:
~~~bash
python -m pip install sympy==1.14.0
python Leinster/CasasAlvero/scripts/scan_degree20_support_four_two_witness.py \
  --csv degree20-support-four-two-witness.csv
~~~

Expected summary:
~~~text
degree 20, support size 4, exactly two distinct nonzero witnesses
support quadruples: 3060
witness assignments checked: 21420
positive-degree gcds over QQ: 0
modular certificates: p=1009: 21354, p=1013: 66
~~~

The optional CSV contains one row per support/assignment, its two polynomial
degrees, the rational gcd degree, the certificate prime, and the modular gcd
degree. The CI workflow uploads this table as an artifact.

## 6.1 The one-witness case

The omitted case in which all four nonzero witnesses coincide is also
excluded by a simpler exact scan. Normalize their common value to \(1\).
The same triangular recurrence (1), now with every \(\theta_m=1\), determines
all four coefficients as integers. The polynomial must additionally satisfy
\(f(1)=0\).

For every one of the 3,060 supports, the recurrence gives \(f(1)>0\).
The exact pure-integer scan is in
\`scripts/scan_degree20_support_four_one_witness.py\`; its regression checks
the complete support count and the exact extremal values:
\[
\min_S f_S(1)=3876,\qquad
\max_S f_S(1)=288294050521.
\]
It therefore rules out the one-witness case for all support-four sets.
The scan imposes no nonvanishing conditions on the recursively determined
coefficients, so it tests a superset of the genuine support-four locus.

## 6. Exact scope and next gap

This eliminates support size four with exactly one or two distinct nonzero
witness values. It does **not** eliminate support size four with three or
four distinct witness values, and it says nothing about support sizes five
and above. The new result complements the support-size-three eliminations
recorded in ATTACK-001.md and Degree20ThreeWitnessScan.md.

The next degree-20 target is therefore the support-size-four stratum with
three or four distinct nonzero witnesses. Those cases have more witness
parameters and require a multivariate elimination certificate; they are not
covered by the univariate gcd computation here.
