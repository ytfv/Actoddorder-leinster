# The centroid is a simple root in degree 20

**Status:** self-contained characteristic-zero structural reduction. The valuation-and-integrality step is proved below from the weak Nullstellensatz and the coefficient recurrence; it is not an external dependency. This is not a proof of the degree-20 case.

## Proposition

Let \(f\in\mathbb C[X]\) be a monic degree-20 Casas–Alvero polynomial. Its centroid
\[
c=\frac1{20}\sum_\nu m_\nu\alpha_\nu
\]
is a root of \(f\), and that root is simple.

Here the \(\alpha_\nu\) are the distinct roots and \(m_\nu\) their multiplicities.

## Valuation-and-integrality lemma

We first prove the reduction needed at the prime 19, in arbitrary degree.

**Lemma.** Suppose a characteristic-zero Casas–Alvero counterexample \(f\) of degree \(d\) has a chosen root of multiplicity \(M\). Then there is such a counterexample, with the same multiplicity at \(0\), whose coefficients, roots, and chosen derivative witnesses lie in a number field. For any rational prime \(p\), choose an extension \(v\) of the \(p\)-adic valuation to that number field, normalized by \(v(p)=1\). After scaling all roots by a suitable nonzero root of minimum valuation, every root and every witness is \(v\)-integral, and one root is exactly \(1\).

**Proof.** Fix the multiplicity partition of the roots of the given counterexample. Introduce variables for its distinct roots and for one chosen common root of \(f\) and each derivative. The factorization
\[
f(X)=\prod_{\nu=1}^r(X-\alpha_\nu)^{m_\nu}
\]
and all witness equations are polynomial equations over \(\mathbb Q\). Add inverse variables for the differences \(\alpha_\mu-\alpha_\nu\) to encode that the \(\alpha_\nu\) are distinct. This gives a nonempty affine variety over \(\mathbb Q\).

The defining ideal is proper over \(\mathbb Q\): if it contained \(1\), the same identity would hold after extending scalars to \(\mathbb C\), contradicting the given complex solution. By the weak Nullstellensatz over \(\overline{\mathbb Q}\), this variety has an algebraic point. Thus the coefficients, roots, and chosen witnesses may all be taken in one number field \(K\).

Translate the chosen multiplicity-\(M\) root to \(0\). Choose a nonzero root \(\lambda\) of minimum \(v\)-valuation and replace \(f(X)\) by \(\lambda^{-d}f(\lambda X)\). All roots now have nonnegative valuation and the root \(\lambda\) becomes \(1\). Every witness is itself a root of \(f\), so every witness is integral as well.

Write the monic polynomial in binomial normal form
\[
f(X)=\sum_{i=0}^{d}\binom di b_iX^i,\qquad b_d=1.
\]
For \(1\le k<d\), put
\[
N_k(X)=\frac{(d-k)!}{d!}f^{(k)}(X)
=\sum_{i=k}^{d}\binom{d-k}{i-k}b_iX^{i-k}.
\]
If \(y_k\) is the chosen witness for derivative order \(k\), then \(N_k(y_k)=0\), hence
\[
b_k=-\sum_{i>k}\binom{d-k}{i-k}b_i y_k^{\,i-k}.
\]
Starting from \(b_d=1\) and descending in \(k\), this recurrence proves that every \(b_k\) is integral. \(\square\)

The number-field reduction is legitimate because the multiplicity pattern, root distinctness, and witness equations are expressible by finitely many polynomial equations over \(\mathbb Q\); nonvanishing conditions are encoded by inverse variables. The choice of the valuation extension to \(K\) is the standard extension theorem for valuations on finite algebraic extensions.

## Proof of the proposition

Write
\[
f(X)=\sum_{i=0}^{20}\binom{20}{i}b_iX^i,\qquad b_{20}=1.
\]
The nineteenth Hasse derivative is
\[
D^{[19]}f(X)=20(X+b_{19}).
\]
Thus it has the unique root \(c=-b_{19}\), which is the centroid. The Casas–Alvero condition at order 19 gives \(f(c)=0\).

If every root of \(f\) is simple, this already proves the proposition. Otherwise choose a root of multiplicity \(M\ge2\), translate it to \(0\), and apply the lemma at \(p=19\). We may assume all roots and all derivative witnesses are integral, one root is \(1\), and all binomial-normal-form coefficients \(b_i\) are integral. Since \(0\) is a root of multiplicity at least two, \(b_0=b_1=0\).

For \(2\le i\le18\), \(19\mid\binom{20}{i}\), whereas \(\binom{20}{19}=20\equiv1\pmod{19}\). Reducing \(f\) therefore gives
\[
\bar f(X)=X^{20}+\bar b_{19}X^{19}
=X^{19}(X+\bar b_{19}).
\]
The root that was scaled to \(1\) forces \(\bar b_{19}=-1\), so
\[
\bar f(X)=X^{19}(X-1).
\]

All roots of \(f\) are integral, so reducing its factorization shows that the total multiplicity of characteristic-zero roots reducing to \(1\) is exactly one. The centroid \(c=-b_{19}\) reduces to \(1\), and it is a root of \(f\). It must therefore be simple.

This proves the proposition. \(\square\)

## Consequence for the centered coefficient support

Translate the centroid to zero and keep the polynomial monic. Since the centroid is a simple root,
\[
P(0)=0,\qquad P'(0)\ne0.
\]
Equivalently, in
\[
P(X)=X^{20}+\sum_{j=1}^{18}a_jX^j,
\]
we have \(a_1\ne0\). Thus the coefficient support
\[
S=\{j\in\{1,\ldots,18\}:a_j\ne0\}
\]
necessarily contains \(1\).

Every support-four case in centroid normal form is consequently
\[
S=\{1,s,t,u\},\qquad 2\le s<t<u\le18,
\]
so there are exactly
\[
\binom{17}{3}=680
\]
such supports, rather than the 2,990 supports obtained by allowing \(1\le\min S\le10\).

All 680 support-four configurations \(\{1,s,t,u\}\), \(2\le s<t<u\le18\), now have local exact characteristic-zero exclusions in all three branches: singular Cramer, coincident-witness, and distinct-endpoint generic. The generic-branch lift uses minimum-weight Sylvester valuations to force a common factor over \(\mathbb Q[z]\), then degree preservation and Gauss' lemma to prove it is the full gcd. The GitHub Actions reproduction of this 680-case scan is pending. This closes only the support-size-four stratum; support sizes five and above remain open.

## Formal interface

The elementary implication from a nonzero linear coefficient to support membership is formalized in SupportReduction.lean as one_mem_coefficientSupport_of_coeff_one_ne_zero. The valuation-and-integrality lemma and the centroid-simple-root proposition above are written proofs in this note; they have not yet been formalized in Lean.

## Relation to the literature

The valuation-and-integrality lemma is also stated in V. Jandhyala, *Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees \(8p^a\)*, Lemma 2.1 (December 2026 preprint). Its short proof is included here so that the centroid-simple-root reduction has no dependency on that external lemma. Jandhyala's separate computer-assisted multiplicity bound \(M\le6\) is not used.
