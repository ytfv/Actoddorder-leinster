# Degree 20: complete support-size-three, three-witness exclusion

**Status:** exact finite-field elimination certificate, all 816 supports covered. This is the three-distinct-nonzero-witness case: together with the translated root zero, it has four recycled roots and is beyond Massri's three-recycled-root theorem.

This note completes the support-size-three analysis in degree 20 for the scenario with three distinct nonzero derivative witnesses. It complements [ATTACK-001.md](ATTACK-001.md), which handles two distinct nonzero witnesses by an exact rational-polynomial gcd scan. The one-nonzero-witness scenario and support sizes one and two are excluded by the published reductions cited below.

The conclusion is deliberately limited: a degree-20 counterexample, if one exists, must have support size at least four in the centred normal form. This is not a proof of the degree-20 case, much less the unrestricted conjecture.

## 1. Normal form and witness parametrisation

Use the reverse-indexed centred normal form
\[
f(x)=x^{20}+\sum_{m\in S}a_mx^{20-m},
\qquad S=\{a,b,c\},\quad 2\le a<b<c\le19.
\]
Set \(a_0=1\), and all other coefficients outside \(S\cup\{0\}\) equal to zero.

For the Hasse derivative of order \(20-m\),
\[
D^{[20-m]}f(x)=\sum_{j=0}^{m}\binom{20-j}{m-j}a_jx^{m-j}.
\]
A nonzero common-root witness \(\theta_m\) must satisfy
\[
a_m=-\sum_{j<m}\binom{20-j}{m-j}a_j\theta_m^{m-j}.
\]
In the three-distinct-witness scenario, scale the variable so that
\[
\theta_a=1,\qquad \theta_b=u,\qquad \theta_c=v.
\]
Allowing all \(u,v\in\overline{\mathbb Q}\), including values that might coincide or be zero, only enlarges the algebraic solution set; excluding this enlarged set is therefore sufficient.

The triangular recurrence gives
\[
A=-\binom{20}{a},
\]
\[
B(u)=-\binom{20}{b}u^b
      -\binom{20-a}{b-a}A u^{b-a},
\]
and
\[
C(u,v)=-\binom{20}{c}v^c
       -\binom{20-a}{c-a}A v^{c-a}
       -\binom{20-b}{c-b}B(u)v^{c-b}.
\]
Thus any candidate polynomial in this witness pattern must be
\[
f(x)=x^{20}+Ax^{20-a}+B(u)x^{20-b}+C(u,v)x^{20-c}.
\]

## 2. Three root equations and elimination

Since \(1,u,v\) are all roots of \(f\), divide each root equation by the nonzero monomial \(z^{20-c}\), where appropriate. Put
\[
G(z)=z^c+A z^{c-a}+B(u)z^{c-b}+C(u,v).
\]
The root equation at \(z=1\) is
\[
H(u,v):=1+A+B(u)+C(u,v)=0.
\]
Subtracting this equation from the root equations at \(u\) and \(v\) eliminates \(C(u,v)\):
\[
\Psi(u):=u^c-1+A(u^{c-a}-1)+B(u)(u^{c-b}-1)=0,
\tag{1}
\]
\[
\Omega(u,v):=v^c-1+A(v^{c-a}-1)+B(u)(v^{c-b}-1)=0.
\tag{2}
\]
Here \(H,\Omega\in\mathbb Z[u,v]\), while \(\Psi\in\mathbb Z[u]\). Its leading coefficient in \(u\) is
\[
\operatorname{lc}_u(\Psi)=1-\binom{20}{b}.
\tag{3}
\]

Let
\[
R(u)=\operatorname{Res}_v(H(u,v),\Omega(u,v))\in\mathbb Z[u].
\]
A common solution \((u,v)\) of \(H=\Psi=\Omega=0\) forces
\(\Psi(u)=R(u)=0\). Therefore \(\Psi\) and \(R\) would have a nonconstant common factor in \(\mathbb Q[u]\).

## 3. Finite-field certificate criterion

Fix a prime \(p\) not dividing the leading coefficient of \(\Psi\) in (3) or the leading coefficient \(-\binom{20}{c}\) of \(H\) as a polynomial in \(v\). The polynomial \(\Omega\) is monic of degree \(c\). These conditions preserve the declared degrees of both polynomials in the resultant after reduction modulo \(p\). Factor
\[
\overline{\Psi}(u)=\gamma\prod_i q_i(u)^{e_i}
\quad\text{in }\mathbb F_p[u],
\]
where each \(q_i\) is monic irreducible. For each \(q_i\), form the finite field
\[
K_i=\mathbb F_p[u]/(q_i(u)).
\]
Reduce \(H\) and \(\Omega\) to polynomials in \(v\) over \(K_i\).

If
\[
\gcd_{K_i[v]}(\overline H,\overline\Omega)=1
\quad\text{for every irreducible factor }q_i,
\tag{4}
\]
then \(\overline R\) is nonzero modulo every \(q_i\). Hence
\[
\gcd_{\mathbb F_p[u]}(\overline\Psi,\overline R)=1.
\tag{5}
\]

This proves characteristic-zero coprimality. Indeed, suppose instead that \(\Psi\) and \(R\) had a nonconstant common factor over \(\mathbb Q\). By Gauss's lemma there would be a primitive common factor \(g\in\mathbb Z[u]\). Since \(p\nmid\operatorname{lc}(\Psi)\), reduction modulo \(p\) cannot lower the degree of any primitive factor of \(\Psi\): writing \(\Psi=g h\) with primitive integral factors, the product of the leading coefficients is not divisible by \(p\), so neither factor's leading coefficient is divisible by \(p\). Thus \(\overline g\) would be a nonconstant common factor of \(\overline\Psi\) and \(\overline R\), contradicting (5).

So a prime satisfying (4) certifies that the original three equations have no common solution over \(\mathbb C\). The implementation does not approximate roots or rely on floating-point calculations: all field operations and polynomial gcds are exact.

## 4. Exhaustive degree-20 scan

The companion script [scan_degree20_three_witness.py](scripts/scan_degree20_three_witness.py) enumerates every
\[
\binom{18}{3}=816
\]
support triple \(S\subseteq\{2,\ldots,19\}\). For each support it searches the listed primes, factors \(\overline\Psi\), constructs every quotient field \(K_i\), and computes the gcd in \(K_i[v]\).

Completed run:

| Certificate prime | Supports certified |
|---:|---:|
| \(1009\) | 812 |
| \(1013\) | 4 |
| **Total** | **816** |

The four supports for which the first prime \(1009\) did not certify the exclusion, and which were instead certified at \(1013\), are
\[
(2,4,16),\quad(3,14,15),\quad(4,16,18),\quad(5,6,17).
\]
For these four supports, a separate direct calculation over \(\mathbb Q\) also gives
\(\gcd(\Psi,R)=1\). The modular certificate table can be generated with

    python -m pip install sympy==1.14.0
    python Leinster/CasasAlvero/scripts/scan_degree20_three_witness.py --csv certificates.csv

The script exits nonzero and lists any support for which it cannot find a prime certificate. Such a support is unresolved, not an exclusion.

## 5. Consequence for degree 20

The degree-20 support-size-three stratum is split by the number of distinct nonzero witnesses used by the three supported derivative conditions:

- One distinct nonzero witness: excluded by Marashdeh's descent-set determinant obstruction.
- Two distinct nonzero witnesses: excluded for every degree \(5\le d\le24\), in particular degree 20, by the exact gcd scan in [ATTACK-001.md](ATTACK-001.md).
- Three distinct nonzero witnesses: excluded in degree 20 for all 816 support triples by the finite-field certificates above.

The published support reduction also excludes support sizes one and two. Therefore any hypothetical degree-20 counterexample must have
\[
|S|\ge4.
\]
This is a meaningful narrowing of the degree-20 search, not a solution: support sizes \(4\) through \(18\) remain open in degree 20, and this calculation makes no claim about those supports or about unrestricted degree.

## 6. Reproducibility and audit limits

- Software: SymPy 1.14.0; Python 3.11 or later.
- Arithmetic: exact integer arithmetic, finite fields, and quotient finite fields only.
- Search: every 3-element support in the reverse-indexed degree-20 range was visited.
- Prime choice: the script skips any prime that makes either the leading coefficient of \(\Psi\) or the leading coefficient of \(H\) vanish modulo \(p\); it tries a fixed documented list and records which prime succeeds.
- Audit output: --csv certificates.csv prints one record per support, including the prime, both preserved leading-coefficient residues, factor degrees of \(\overline\Psi\), and gcd degrees in each extension field.

The degree-20 three-witness conclusion is only as reproducible as this implementation. The mathematical criterion is stated above so that the quotient-field gcds can be independently checked or replaced by a computer-algebra certificate. The scanner rejects a prime dividing either leading coefficient, and the CSV records both residues. For the reported primes 1009 and 1013, the values \(-\binom{20}{c}\) are nonzero modulo the prime for every \(2\le c\le19\). A future formal proof should ideally turn the finite table into independently verifiable certificates (or a Lean formalisation of the resultant/gcd checks).

## 7. Literature provenance

- M. Marashdeh, [*A descent-set obstruction for the Casas-Alvero conjecture*](https://arxiv.org/abs/2608.14726), 2026. Theorem D excludes support size two; the descent-set argument excludes the one-nonzero-witness scenario. The paper explicitly leaves multiple-nonzero-witness scenarios with support size at least three as the remaining elimination problem.
- V. Jandhyala, [*Root multiplicities of hypothetical Casas-Alvero counterexamples: degree twenty and the degrees \(8p^a\)*](https://hexagonmath.org/pdf/2612.04894v1.pdf), December 2026. Its degree-20 root-multiplicity bound is an independent constraint; it is not used in this support-stratum certificate.

### 2026-12-29 — Degree-20 three-witness scan

- Derived the three-witness coefficient parametrisation and equations (1)–(2).
- Implemented an exact finite-field quotient-algebra gcd test.
- Certified all 816 support triples: 812 at \(p=1009\), four at \(p=1013\), none unresolved.
- Checked the four alternate-prime supports independently by direct rational resultant gcd.
- Together with the two-witness scan and published reductions, this eliminates all degree-20 support triples. Support size at least four remains open.


## Relation to the three-recycled-root theorem

Massri's Theorem 7.10 excludes degree-20 CA polynomials whose derivative
witnesses all lie in a set of three recycled roots. In the present centred
normalisation, zero is one such root. Therefore the two-nonzero-witness
pattern is already covered by Massri. This note treats three distinct
nonzero witness values, giving four recycled roots after zero is included;
that is the first support-size-three witness pattern not covered by the
three-recycled-root theorem.

Reference: C. Massri, [*The Casas-Alvero conjecture for three recycled
roots in degree 20*](https://arxiv.org/abs/1806.09561), Theorem 7.10.
