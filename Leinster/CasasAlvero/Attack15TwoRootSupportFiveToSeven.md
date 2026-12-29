# Attack 15 — exclude two nonzero witness roots for support sizes five through seven

**Proposition.** Let
\[
P(X)=X^{20}+\sum_{m\in S}a_m X^{20-m}\in\mathbb C[X]
\]
be a hypothetical degree-20 Casas–Alvero polynomial in centroid normal form, where
\[
S\subseteq\{2,\ldots,19\},\qquad 19\in S,\qquad a_m\ne0.
\]
If \(|S|\in\{5,6,7\}\), then its active Hasse derivative conditions cannot be witnessed by exactly two distinct nonzero roots of \(P\).

Equivalently, for these support sizes, there is no configuration with exactly three distinct recycled roots in total: the centroid root \(0\) and two nonzero witness roots.

This is an exact characteristic-zero calculation over \(\mathbb Q[z]\). It uses no modular prime and no p-adic lifting.

## 1. Why the gap-support contains 19

The self-contained centroid-simple-root argument in Degree20CentroidSimpleRoot.md proves that the centroid is a simple root in degree 20. In centred form,
\[
P(X)=X^{20}+\sum_{j=1}^{18}c_jX^j,
\]
this gives \(c_1\ne0\). Reindex the nonzero coefficients by their gaps from degree 20:
\[
m=20-j.
\]
Then \(19\in S\), and all other gaps lie in \(\{2,\ldots,18\}\). The number of supports of cardinality \(s\) is therefore
\[
\binom{17}{s-1}.
\]

## 2. The two-root scenario recurrence

Write the gap support as
\[
S=\{m_1<\cdots<m_s\},\qquad 2\le m_1,\quad m_s=19.
\]
Marashdeh's triangularity theorem says that, once the assignment of active derivative orders to recycled roots is fixed, the coefficients are forced recursively:
\[
a_{m_k}
=-\sum_{i<k}
\binom{20-m_i}{m_k-m_i}
a_{m_i}\theta_{\sigma(k)}^{m_k-m_i},
\qquad a_{m_0}=1,\quad m_0=0.
\]
The remaining root equations say that each distinct nonzero recycled root is itself a root of \(P\). ([Marashdeh, Theorem 4.1](https://arxiv.org/abs/2608.14726)).

Suppose there are exactly two distinct nonzero witness roots, \(\theta_1,\theta_2\). Relabel them so that the witness for the first gap \(m_1\) is \(\theta_1\). The scenario is encoded by a positive even mask
\[
2\le q<2^s,\qquad q\equiv0\pmod2,
\]
where bit \(k-1\) records whether the witness for \(m_k\) is \(\theta_2\). This gives exactly
\[
2^{s-1}-1
\]
surjective scenarios modulo swapping the two root labels.

Scale the polynomial so that \(\theta_1=1\), and put
\[
z=\theta_2/\theta_1.
\]
The two distinct nonzero roots require \(z\ne0,1\). The recurrence makes every \(a_{m_k}\) an explicit integer polynomial in \(z\). The two remaining root equations become
\[
G_1(z)=1+\sum_{k=1}^s a_{m_k}(z)=0,
\]
\[
G_2(z)=z^{m_s}+\sum_{k=1}^s
a_{m_k}(z)z^{m_s-m_k}=0.
\]
Indeed \(P(1)=G_1(z)\) and
\[
P(z)=z^{20-m_s}G_2(z).
\]
A hypothetical polynomial in this scenario would force \(G_1\) and \(G_2\) to have a common root.

The centroid itself is already a recycled root because the nineteenth derivative is linear. Earlier work establishes that a hypothetical degree-20 counterexample has at least three distinct recycled roots in total and excludes the case of only one nonzero recycled root. The two-nonzero-root case is therefore the next possible scenario after the centroid. (see [Marashdeh, Theorem 4.6 and the degree-20 discussion](https://arxiv.org/abs/2608.14726)).

## 3. Exhaustive exact gcd calculation

The script support_five_to_seven_two_root_sweep.py enumerates every support and every canonical surjective two-root scenario, builds the recurrence using low-to-high integer coefficient arrays, and computes the gcd in \(\mathbb Z[z]\). By Gauss's lemma, a degree-zero gcd is equivalent to coprimality in \(\mathbb Q[z]\), so the two root equations have no common root over any characteristic-zero extension.

The complete census is:

| Number of nonzero lower coefficients | Supports | Two-root scenarios per support | Exact gcd checks |
|---:|---:|---:|---:|
| 5 | 2,380 | 15 | 35,700 |
| 6 | 6,188 | 31 | 191,828 |
| 7 | 12,376 | 63 | 779,688 |
| **Total** | **20,944** | — | **1,007,216** |

All 1,007,216 gcds have degree zero. The implementation additionally checks the triangular recurrence directly against the Hasse derivative formula and verifies the two polynomial root identities on sample cases from each support size. A per-support SHA-256 audit table is emitted by the runner, so the entire input/output stream is fingerprinted without committing a million-row file.

Reproduce from the repository root:
~~~sh
python -m unittest discover -s Leinster/CasasAlvero -p "test_support_five_to_seven_two_root_sweep.py" -v
python Leinster/CasasAlvero/support_five_to_seven_two_root_sweep.py --support-sizes 5,6,7 --csv artifacts/support-five-to-seven-two-root.csv --summary-json artifacts/support-five-to-seven-two-root-summary.json
~~~

## 4. What remains open

This result excludes exactly two distinct nonzero witness roots for support cardinalities five, six, and seven. It does not exclude scenarios with three or more distinct nonzero witness roots, does not settle supports of size eight or greater, and does not solve degree 20 or the unrestricted conjecture. The result does not rely on the December 2026 external multiplicity bound \(M\le6\).

The general scenario with \(t\ge3\) nonzero recycled roots still has \(t-1\) root-ratio variables. This calculation only resolves \(t=2\) for the stated support sizes; it is not a global t=2 theorem across every support. (Marashdeh, final discussion of scenarios with at least three nonzero recycled roots).

The unrestricted Casas–Alvero conjecture remains open, and degree 20 remains the smallest unresolved degree in the literature currently recorded here. ([Formal Conjectures catalogue](https://google-deepmind.github.io/formal-conjectures/src/FormalConjectures/Paper/CasasAlvero/)).
