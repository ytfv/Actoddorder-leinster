# Degree-20 combined root and coefficient constraints

**Status:** rigorous literature constraints plus finite certificate packages under review in [PR #66](https://github.com/ytfv/Actoddorder-leinster/pull/66). This is a reduction of the degree-20 problem, not a proof of degree 20.

## 1. Normal form and independent constraints

Assume that a characteristic-zero Casas–Alvero counterexample of degree 20 exists. After making it monic and translating the common root of the \((20-1)\)-st Hasse derivative to zero, write
\[
f(x)=x^{20}+\sum_{m\in S}a_mx^{20-m},
\qquad S\subseteq\{2,\ldots,19\},
\qquad a_m\ne0\quad(m\in S).
\]
The set \(S\) is the coefficient support in reverse indexing. For \(m\notin S\), the order-\((20-m)\) Hasse condition is automatic at zero because
\[
D^{[20-m]}f(0)=a_m=0.
\]
For \(m\in S\), this value is nonzero, so the corresponding common-root witness cannot be zero.

Three different types of constraints must be kept separate.

1. **Coefficient support.** Marashdeh's support reduction and two-element-support theorem, together with the one-recycled-root obstruction, imply \(|S|\ge3\). The newer computations in PR #66 further eliminate every support of size three, and eliminate support size four when exactly two distinct nonzero witnesses occur. The resulting proposed degree-20 frontier is summarised in Section 5 below.

2. **Number of distinct roots.** The classical structural results recalled by Marashdeh imply that a hypothetical counterexample has at least five distinct roots. This is a statement about the roots of \(f\), not about the number of derivative-witness values appearing in a selected support stratum.

3. **Root multiplicities.** Jandhyala's December 2026 preprint proves, by a computer-assisted argument with two independent implementations, that every root of a hypothetical degree-20 counterexample has multiplicity at most six. Combining this with the five-root lower bound, the multiplicity partition of 20 has at least five positive parts, each at most six.

There is also a separate recycled-witness constraint: a counterexample needs at least three distinct nonzero roots among the derivative common-root witnesses. Do not identify this number with the total number of distinct roots of \(f\), which is at least five.

## 2. How the support/witness certificates are formed

For a fixed support
\[
S=\{i_1<\cdots<i_k\}\subseteq\{2,\ldots,19\},
\]
write \(a_0=1\) and \(a_j=0\) outside \(S\cup\{0\}\). The Hasse equation at support index \(i_r\), with nonzero witness \(\theta_{i_r}\), gives the triangular recurrence
\[
a_{i_r}
=
-\sum_{j\in\{0,i_1,\ldots,i_{r-1}\}}
\binom{20-j}{i_r-j}a_j\theta_{i_r}^{\,i_r-j}.
\tag{1}
\]
Once the witness values are fixed, this determines all supported coefficients.

If the selected witnesses take \(t\) distinct nonzero values, rescale the variable so that one is \(1\), and parameterise the others by \(\lambda_2,\ldots,\lambda_t\). The recurrence then makes each supported coefficient a polynomial with integer coefficients in those parameters. Since every witness is also a root of \(f\), dividing by the nonzero monomial factor gives root equations for a lower-degree polynomial \(G\).

For two witness values, the root equations at \(1\) and \(\lambda\) give two integer polynomials in \(\lambda\). A common complex solution would force a nonconstant gcd over \(\mathbb Q[\lambda]\). The modular scans use the following exact certificate: after taking primitive parts, find a prime \(p\) that divides neither leading coefficient and for which the reductions have gcd \(1\) in \(\mathbb F_p[\lambda]\). Gauss's lemma then rules out a nonconstant common factor over \(\mathbb Q\).

For three witness values in the degree-20 support-three case, the third root equation is retained and eliminated using resultants and quotient finite fields; see [Degree20ThreeWitnessScan.md](Degree20ThreeWitnessScan.md). These are exact finite computations, not numerical root searches.

The older support_stratum.py resultant/Groebner experiments recorded six individual support-three examples and one timeout. Those samples were exploratory only and are superseded, for the witness patterns actually covered, by the exhaustive scans linked below. A timeout or a non-unit ideal in an exploratory run is not an exclusion theorem.

## 3. Root multiplicity and the characteristic-five branch

The degree-20 multiplicity restriction and the characteristic-five transfer give a second, independent way to reduce possible counterexamples.

The exact calculation recorded in [degree20_p5_low_multiplicity.md](../../research/casas-alvero/degree20_p5_low_multiplicity.md) considers a chosen root moved to zero. Under the hypotheses of the transfer lemma in Jandhyala, reduction modulo five has the form
\[
\bar f(X)=U(X^5),
\]
where \(U\) is a monic quartic with roots \(0\) and \(1\) and is Hasse-Casas–Alvero over \(\overline{\mathbb F}_5\).

- If the selected characteristic-zero root has multiplicity at least six, the global upper bound makes its multiplicity exactly six. The reduced quartic is divisible by \(T^2\), and the Hasse-Casas–Alvero conditions force
  \[
  U=T^2(T-1)(T+1).
  \]
- If the selected root has multiplicity at most five, exact elimination over \(\mathbb F_5\) leaves three possibilities:
  \[
  U=T(T-1)^2(T-2),\qquad
  U=T(T-1)(T-3)^2,\qquad
  U=T^2(T-1)(T+1).
  \]
  All three are Hasse-Casas–Alvero over \(\mathbb F_5\), so none can be discarded using this residue calculation alone.

Thus the \(p=5\) calculation produces necessary residue shapes; it does not show that any of them lifts to characteristic zero, and it does not by itself exclude the remaining multiplicity profiles. The \(p=17\) and \(p=19\) restrictions and the witness labels must also be retained when combining these filters.

## 4. Combined finite-state target

A degree-20 proof should combine the two stratifications rather than run them as unrelated filters.

- Enumerate the partitions \(20=m_1+\cdots+m_r\) with \(r\ge5\) and \(1\le m_i\le6\). These are the only possible root-multiplicity profiles under the cited bounds.
- For each profile, assign the 19 derivative orders to witness-root labels. Retain the requirement of at least three distinct nonzero recycled witnesses, but allow repeated labels and repeated algebraic constraints.
- Impose the Hasse equations \(D^{[i]}f(\alpha_{w_i})=0\), together with the root-multiplicity equations at the distinct roots. Fix translation and scale before elimination.
- Enforce the current support restrictions: \(|S|\ge4\) on the proposed PR #66 computation; if \(|S|=4\), at least three distinct nonzero witnesses remain. Supports of size five through eighteen, and the three-/four-witness part of support size four, still require actual exclusions.
- Compare the witness-equation elimination ideal with the support-stratum resultant ideal on each fixed stratum before using either as a certificate.
- Keep the characteristic-zero proof separate from residue-field filters. A modular survivor is a necessary condition, not a characteristic-zero example; a modular exclusion needs a degree-preserving coprimality or unit-ideal certificate.

The next focused target is therefore support size four with three or four distinct nonzero witnesses, followed by support sizes five and above. A uniform theorem for one of these patterns would be stronger than merely increasing a finite degree cutoff.

## 5. Current degree-20 coverage matrix

| Coefficient support | Witness pattern | Current status |
|---|---|---|
| Sizes 1 and 2 | All patterns | Excluded by published support reductions. |
| Size 3 | One distinct nonzero witness | Excluded by the published descent-set obstruction. |
| Size 3 | Two distinct nonzero witnesses | Exact univariate gcd scan; degree 20 is included in the tested range \(5\le d\le24\). |
| Size 3 | Three distinct nonzero witnesses | Exact finite-field quotient-algebra certificates for all 816 supports: 812 at \(p=1009\), four at \(p=1013\). |
| Size 4 | One distinct nonzero witness | Excluded by the published one-witness obstruction. |
| Size 4 | Exactly two distinct nonzero witnesses | Exact modular certificates for all \(3060\cdot7=21{,}420\) support/assignment cases; largest certifying prime 37. |
| Size 4 | Three or four distinct nonzero witnesses | Open. |
| Sizes 5 through 18 | General witness patterns | Open. |

The exhaustive support-three and support-four/two-witness computations are in [PR #66](https://github.com/ytfv/Actoddorder-leinster/pull/66) and remain subject to its CI and mathematical review. They are not a proof of degree 20, and they do not exclude every witness pattern for support size four.

## References

- M. F. Marashdeh, [*A descent-set obstruction for the Casas–Alvero conjecture*](https://arxiv.org/abs/2608.14726), 2026. Source for the centred support framework, the one-recycled-root obstruction, the two-element-support theorem, and the recalled distinct-root constraint.
- V. Jandhyala, [*Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees \(8p^a\)*](https://arxiv.org/abs/2612.04894), December 2026. Source for the degree-20 multiplicity bound and the characteristic-five transfer used above.
- [PR #66: Eliminate degree-20 Casas–Alvero supports of size three](https://github.com/ytfv/Actoddorder-leinster/pull/66), the current finite certificate workstream.

Both preprints give constraints, not an unconditional resolution of the Casas–Alvero conjecture. The degree-20 multiplicity theorem is computer-assisted and must not be represented as a Lean theorem.
