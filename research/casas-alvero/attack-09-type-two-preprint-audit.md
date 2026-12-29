# Attack 09 — an independent audit of the degree-20 type-two obstruction

**Status:** independent implementation committed; full degree-20 execution is run by a targeted GitHub Actions job. This audits a preprint computation; it is not a proof of the Casas–Alvero conjecture.

## 1. The external claim and its exact logical role

David Niedbala Giraudin's Hexagon v1, *Recycled Roots Under Reduction and Descent in the Casas–Alvero Problem* (2 November 2026), claims that every characteristic-zero Casas–Alvero polynomial of degree 20 has **type at least 3**. Here
\[
\operatorname{type}(f)=\min\{|R|:R\text{ is a set of roots of }f
\text{ meeting every }H_i(f),\ 1\leq i<20\}-1.
\]
Thus type at least 3 means that every recycling set has at least four roots.

The proof route in that preprint is:
1. Theorem 1.2: absence of degree-20 type-\(\leq2\) Casas–Alvero polynomials over \(\overline{\mathbb F}_p\) transfers to characteristic zero.
2. Proposition 4.2: for a prime \(p\), such a finite-field polynomial exists exactly when \(p\mid N_{20}\), for an explicitly defined integer \(N_{20}\).
3. Proposition 4.3: for \(q=2^{31}-1\), a finite exact computation establishes \(q\nmid N_{20}\).

The degree-20 finite check consists of:
- all \(2^{18}-1=262,143\) nonempty type-one subsets \(S\), checking \(c_{20}(S)\not\equiv0\pmod q\);
- all \(193,448,101\) canonical assignments \(\sigma:\{1,\ldots,18\}\to\{0,1,2\}\) using both labels 1 and 2, with first nonzero label 1, checking that \(E_2^\sigma\) has degree 20 and \(\gcd(E_1^\sigma,E_2^\sigma)=1\) in \(\mathbb F_q[y]\).

The preprint supplies Python and C implementations. The C runner embeds the finite-field computation and reports a source hash; the source files are available at [the Hexagon source browser](https://hexagonmath.org/src/2611.00040v1/files).

## 2. Provenance and evidential status

The Hexagon record's metadata says **“Primarily AI-generated text — Human understanding: no parts.”** Its provenance statement says that the research and writing were carried out by the author with Claude, that proofs were checked by independent AI reviews and exact computation, and that no professional mathematician has reviewed the note. These statements should be reported together, not selectively. The preprint is not peer reviewed.

Accordingly, this branch treats Theorem 1.3 as a serious, testable preprint claim. We do not yet use it as an unconditional imported theorem. The purpose of this attack is to reproduce its most consequential degree-20 finite computation in a third implementation and to audit the reduction argument separately.

## 3. Our independent implementation

[degree20_type2_audit.c](degree20_type2_audit.c) is a fresh C implementation derived from the recurrence in Lemma 2.2, not a copy of the submitted t2f.c. It uses:
- direct coefficient arrays over \(\mathbb F_q\), \(q=2^{31}-1\);
- a fraction-free Euclidean polynomial-gcd routine using pseudo-remainders, rather than the source program's gcd routine;
- a depth-first enumeration of canonical assignments;
- a separate enumeration of all nonempty type-one subsets.

For each label \(s\in\{0,1,2\}\), the coefficient recurrence is
\[
a_m(y)=
\begin{cases}
0,&s=0,\\[2mm]
-\displaystyle\sum_{j<m}\binom{20-j}{m-j}a_j(y),&s=1,\\[3mm]
-\displaystyle\sum_{j<m}\binom{20-j}{m-j}a_j(y)y^{m-j},&s=2.
\end{cases}
\]
At a leaf, the verifier forms
\[
E_1(y)=\sum_{m=0}^{19}a_m(y),\qquad
E_2(y)=\sum_{m=0}^{19}a_m(y)y^{20-m}.
\]
A common root of \(E_1,E_2\), with the leading coefficient of \(E_2\) nonzero, would give a type-\(\leq2\) configuration. The verifier flags either a zero leading coefficient or a nonconstant gcd. For type one it checks \(c_{20}(S)=E_1(1)\) modulo \(q\).

The local prototype passed:
- degree 4: 3 type-one subsets; 1 canonical assignment; 0 flags;
- degree 8: 63 type-one subsets; 301 canonical assignments; 0 flags;
- degree 18: 65,535 type-one subsets; 21,457,825 canonical assignments; 0 flags.

The local execution limit stopped the full degree-20 prototype before completion; no local degree-20 pass is claimed. The targeted workflow job runs the checked-in independent implementation at degree 20 with a 25-minute job limit. It first repeats the degree-4 and degree-8 controls. A successful degree-20 run must report exactly 262,143 type-one subsets, exactly 193,448,101 canonical assignments, and zero flags.

## 4. Consequence for support-triple reasoning

In centred form,
\[
f(X)=X^{20}+\sum_{m\in S}a_mX^{20-m},
\]
the root \(0\) is compulsory in every recycling set because \(H_{19}(f)=20X\) has only the root \(0\). For each active index \(m\in S\), \(a_m\ne0\), so \(0\) is not a common root of \(f\) and \(H_{20-m}f\). If the active derivative conditions could all be served by at most two distinct nonzero roots, those roots together with \(0\) would form a recycling set of size at most three, giving type at most two.

Consequently, **conditional on the type-two obstruction**, every support system must use at least three distinct nonzero witnesses. In particular, for \(|S|=3\) the three active conditions must have three distinct witnesses. This supplies an alternative route to the witness-pattern reduction in [Attack 04B](attack-04-support-scenario-degree20.md), alongside Massri's degree-20 result.

This observation does not by itself settle support four or support five. For support five it restricts the partitions of the five active conditions to 3, 4 or 5 distinct nonzero witnesses (25 + 10 + 1 patterns), but each remaining polynomial system still has to be eliminated.

## 5. References

- D. N. Giraudin, [Recycled roots under reduction and descent in the Casas–Alvero problem](https://hexagonmath.org/2611.00040v1), Hexagon v1, 2 November 2026. See Theorems 1.2–1.3 and Propositions 4.2–4.3.
- [Ancillary source files](https://hexagonmath.org/src/2611.00040v1/files), including verify_ca_type.py and run_t2f.py.
