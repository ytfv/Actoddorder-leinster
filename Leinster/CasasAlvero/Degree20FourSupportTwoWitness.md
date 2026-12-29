# Degree 20: support size four with two nonzero witnesses

**Status:** exact finite modular-certificate check; all 21,420 support/assignment cases covered. In degree 20 this witness pattern is already excluded by Massri's three-recycled-root theorem, so the computation is an independent certificate check rather than a new frontier exclusion.

This note treats one next stratum after the support-size-three elimination: a centred degree-20 polynomial with exactly four nonzero lower coefficients, where exactly two distinct nonzero roots witness the four nonautomatic Hasse-derivative conditions.

It does **not** eliminate support size four with three or four distinct nonzero witnesses, nor any support size five or larger. It is not a proof of the degree-20 case or of the general Casas–Alvero conjecture.

## 1. Centred support form

Write a hypothetical degree-20 counterexample, after translating the common root of the \((20-1)\)-st Hasse derivative to zero, as
\[
f(x)=x^{20}+\sum_{m\in S}a_mx^{20-m},
\qquad S=\{i_1<i_2<i_3<i_4\}\subseteq\{2,\ldots,19\},
\qquad a_m\ne0.
\]
Set \(a_0=1\) and \(a_j=0\) for indices outside \(S\cup\{0\}\).

For each \(m\in S\), the Hasse derivative equation is
\[
D^{[20-m]}f(z)
=\sum_{j=0}^{m}\binom{20-j}{m-j}a_jz^{m-j}=0.
\]
At \(z=0\), its value is \(a_m\ne0\). Thus its common-root witness \(\theta_m\) must be nonzero.

If exactly two distinct nonzero witnesses occur, rescale the variable so that the witness assigned to \(i_1\) is \(1\), and write the other witness as \(\lambda\ne0,1\). The remaining three witness labels are bits
\[
(\varepsilon_2,\varepsilon_3,\varepsilon_4)\in\{0,1\}^3\setminus\{(0,0,0)\},
\qquad
\theta_{i_k}=\lambda^{\varepsilon_k}.
\tag{1}
\]
There are exactly \(2^3-1=7\) assignments for each support.

## 2. Triangular coefficient recurrence

Once the witness assignment is fixed, the Hasse equations determine the supported coefficients in increasing index order:
\[
a_{i_k}
=
-\sum_{\substack{j\in\{0,i_1,\ldots,i_{k-1}\}}}
\binom{20-j}{i_k-j}\,
a_j\,\theta_{i_k}^{\,i_k-j},
\qquad a_0=1.
\tag{2}
\]
Because every \(\theta_{i_k}\) is either \(1\) or \(\lambda\), each \(a_{i_k}\) is an explicit polynomial in \(\mathbb Z[\lambda]\).

Put \(r=i_4\) and define
\[
G(z)=z^r+\sum_{m\in S}a_mz^{r-m}.
\]
Since \(f(z)=z^{20-r}G(z)\), and every witness is nonzero, the root conditions at the two witnesses imply
\[
\Phi_1(\lambda):=G(1)=1+\sum_{m\in S}a_m=0,
\]
\[
\Phi_\lambda(\lambda):=G(\lambda)
=\lambda^r+\sum_{m\in S}a_m\lambda^{r-m}=0.
\tag{3}
\]
Thus a hypothetical polynomial in this stratum forces \(\Phi_1\) and \(\Phi_\lambda\) to have a common complex root. Equivalently,
\[
\gcd_{\mathbb Q[\lambda]}(\Phi_1,\Phi_\lambda)
\quad\text{must have positive degree.}
\tag{4}
\]

## 3. Exact modular certificates

The companion script
[\`scripts/scan_degree20_four_support_two_witness.py\`](scripts/scan_degree20_four_support_two_witness.py)
constructs the coefficient arrays in (2) using integer arithmetic only. It takes the primitive parts of the two integer polynomials and searches a fixed list of primes.

A prime \(p\) is accepted only when:
1. \(p\) divides neither leading coefficient; and
2. the gcd of the two reduced polynomials in \(\mathbb F_p[\lambda]\) has degree zero.

This is a characteristic-zero certificate, not just evidence about solutions modulo \(p\). If the primitive integer polynomials had a common nonconstant factor over \(\mathbb Q\), Gauss's lemma would give a primitive common factor in \(\mathbb Z[\lambda]\). Since \(p\) divides neither leading coefficient, that factor retains its positive degree modulo \(p\). It would then divide both reductions, contradicting the computed modular gcd of \(1\).

The code uses exact modular polynomial division and Euclidean gcds. No floating-point arithmetic or third-party package is used.

## 4. Exhaustive scan

There are
\[
\binom{18}{4}=3060
\]
four-element supports in \(\{2,\ldots,19\}\), and seven onto assignments in (1), for
\[
3060\cdot7=21,420
\]
support/assignment cases.

Completed run:

| Certificate prime | Cases certified |
|---:|---:|
| \(2\) | 1,240 |
| \(3\) | 3,860 |
| \(5\) | 2,639 |
| \(7\) | 5,266 |
| \(11\) | 5,014 |
| \(13\) | 1,619 |
| \(17\) | 571 |
| \(19\) | 137 |
| \(23\) | 932 |
| \(29\) | 125 |
| \(31\) | 15 |
| \(37\) | 2 |
| **Total** | **21,420** |

Uncertified cases: **0**. The largest certificate prime needed was \(37\).

The CSV option writes one row per case, including the support, witness pattern, certifying prime, preserved leading coefficients modulo that prime, and the full integer coefficient arrays for both polynomials:
~~~bash
python Leinster/CasasAlvero/scripts/scan_degree20_four_support_two_witness.py \
  --csv degree20-support4-two-witness-certificates.csv
~~~

As an independent implementation check, 120 randomly sampled cases were reconstructed separately and their gcds were computed directly over \(\mathbb Q[\lambda]\); all 120 gcds were \(1\). This spot-check does not replace the per-case modular certificates, which are the exhaustive argument.

## 5. Relation to the degree-20 frontier

Combining this calculation with the support-size-three work in
[Degree20ThreeWitnessScan.md](Degree20ThreeWitnessScan.md) and
[ATTACK-001.md](ATTACK-001.md):

- Support size three is eliminated for one, two, and three distinct nonzero witnesses.
- Support size four with one distinct nonzero witness is excluded by the published one-witness obstruction.
- Support size four with exactly two distinct nonzero witnesses is eliminated here, for all 3,060 supports and all seven assignments.

Therefore, if a degree-20 counterexample has support size exactly four, at least three distinct nonzero roots must witness its four supported derivative conditions. The remaining degree-20 search consists of:
- support size four with three or four distinct nonzero witnesses; and
- support sizes five through eighteen, with all admissible witness patterns.

This is a genuine reduction of the next support stratum, but it does not settle degree 20. For degree 20, this particular two-nonzero-witness stratum is also already ruled out by Massri's three-recycled-root theorem: the translated origin together with the two nonzero witness roots forms a recycling set of size at most three. The per-case modular certificates are therefore an independent exact verification of a literature-excluded subcase, not the new degree-20 frontier.

## 6. Research log

### 2026-12-29 — Support size four, two witnesses

- Extended the triangular coefficient recurrence from three to four support indices.
- Enumerated all 3,060 supports and seven exactly-two-witness assignments per support.
- Found an exact modular coprimality certificate for every one of the 21,420 cases; no cases were unresolved.
- Independently spot-checked 120 sampled cases by direct rational-polynomial gcds.
- Added the complete per-case CSV certificate output and a CI step.
- The \(t=3,4\) support-size-four cases and support sizes at least five remain open.


## Relation to Massri's theorem

After centering, the root zero is a recycled root. Exactly two distinct
nonzero witnesses therefore give a total recycled-root set of size three.
Massri's Theorem 7.10 already excludes this degree-20 case. The 21,420
modular certificates in this note independently verify the same witness
pattern on every four-element coefficient support; they are valuable as
explicit reproducible checks, but they do not extend the published
degree-20 frontier.

The support-size-four patterns not covered by Massri are those with three
or four distinct nonzero witnesses. Those, along with support sizes five
through eighteen, remain unresolved.

Reference: C. Massri, [*The Casas-Alvero conjecture for three recycled
roots in degree 20*](https://arxiv.org/abs/1806.09561), Theorem 7.10.
