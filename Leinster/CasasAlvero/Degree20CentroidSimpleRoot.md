# The centroid is a simple root in degree 20

**Status:** a degree-20 structural reduction conditional on Jandhyala's valuation-integrality lemma. It narrows support strata; it is not a proof of the degree-20 case.

## Proposition

Let \(f\in\mathbb C[X]\) be a monic degree-20 Casas–Alvero polynomial. Its centroid
\[
c=\frac1{20}\sum_\nu m_\nu\alpha_\nu
\]
is a root of \(f\), and that root is simple.

Here the \(\alpha_\nu\) are the distinct roots and \(m_\nu\) their multiplicities.

## Proof

Write the binomial normal form
\[
f(X)=\sum_{i=0}^{20}\binom{20}{i}b_iX^i,
\qquad b_{20}=1.
\]
The nineteenth Hasse derivative is
\[
D^{[19]}f(X)=20(X+b_{19}).
\]
Thus it has the unique root \(c=-b_{19}\), which is the centroid. The Casas–Alvero condition at order 19 gives \(f(c)=0\).

If every root of \(f\) is simple, this already proves the proposition. Otherwise choose a root of multiplicity \(m\ge2\), translate it to zero, and apply Jandhyala's Lemma 2.1 at \(p=19\): after extending the number field and rescaling by a nonzero root of least 19-adic valuation, all roots and all derivative witnesses are integral, one root reduces to \(1\), and the coefficients \(b_i\) in the binomial normal form are integral. The algebraic-coefficient reduction is legitimate because the finite witness equations are polynomial equations over \(\mathbb Q\); a nonempty such variety has a closed point over \(\overline{\mathbb Q}\).

Because the translated root has multiplicity at least two, \(b_0=b_1=0\). For every \(2\le i\le18\), \(19\mid\binom{20}{i}\), whereas \(\binom{20}{19}=20\equiv1\pmod{19}\). Reduction therefore gives
\[
\bar f(X)=X^{20}+\bar b_{19}X^{19}
=X^{19}(X+\bar b_{19}).
\]
The root reducing to \(1\) forces \(\bar b_{19}=-1\), so
\[
\bar f(X)=X^{19}(X-1).
\]
All roots are integral. Reducing their factorisation shows that the total characteristic-zero multiplicity of roots reducing to \(1\) is exactly one. The centroid \(c=-b_{19}\) reduces to \(1\), and it is a root by the order-19 Casas–Alvero condition. It must therefore be simple.

This proves the proposition. \(\square\)

## Consequence for the centred coefficient support

Translate the centroid to zero and keep the polynomial monic. Since the centroid is a root and is simple,
\[
P(0)=0,\qquad P'(0)\ne0.
\]
Equivalently, in
\[
P(X)=X^{20}+\sum_{j=1}^{18}a_jX^j,
\]
we have \(a_1\ne0\). The centroid normalisation also removes the \(X^{19}\) term. Hence the coefficient support
\[
S=\{j\in\{1,\ldots,18\}:a_j\ne0\}
\]
necessarily contains \(1\).

This is stronger than the older root-multiplicity bound \(\min S\le10\) for the support-four enumeration. In degree 20, every support-four case in centroid normal form is
\[
S=\{1,s,t,u\},\qquad 2\le s<t<u\le18.
\]
There are exactly
\[
\binom{17}{3}=680
\]
such supports, rather than the 2,990 supports obtained by allowing \(1\le\min S\le10\).

The three exact support-four examples in Degree20SupportFour.md already lie in this reduced family. The remaining count after those examples is 677.

## Formal interface

The elementary implication from a nonzero linear coefficient to support membership is formalised in SupportReduction.lean as
one_mem_coefficientSupport_of_coeff_one_ne_zero.
The valuation argument above still depends on Jandhyala's external Lemma 2.1; it is not asserted as a Lean theorem in this file.

## Reference

V. Jandhyala, [*Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees \(8p^a\)*](https://hexagonmath.org/2612.04894v1), Lemma 2.1 and the degree-20 discussion (Hexagon preprint, 20 December 2026).
