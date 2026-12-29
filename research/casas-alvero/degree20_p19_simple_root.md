# The order-19 centroid is simple in degree 20

**Status:** a necessary structural lemma, conditional on the p-adic integral normalisation supplied by Jandhyala's Lemma 2.1. This is not a proof of the degree-20 case.

## Proposition

Let \(f\) be a monic degree-20 Casas–Alvero polynomial over a characteristic-zero field. The unique common root of \(f\) and its nineteenth Hasse derivative is a simple root of \(f\).

The nineteenth Hasse derivative of a monic degree-20 polynomial is linear. Its unique root is the centroid
\[
c=\frac1{20}\sum_\nu m_\nu\alpha_\nu,
\]
where the distinct roots are \(\alpha_\nu\) with multiplicities \(m_\nu\). The Casas–Alvero condition at order 19 says precisely that this \(c\) is also a root of \(f\).

## Proof

Translate \(c\) to \(0\). The resulting monic polynomial \(P\) has
\[
P(0)=0,\qquad [X^{19}]P=0.
\]
Assume for contradiction that this centred root has multiplicity at least two.

Apply the p-adic normalisation in Jandhyala's Lemma 2.1 at \(p=19\), using \(0\) as the selected root and scaling a nonzero root of least valuation to \(1\). The normalisation preserves the centring and the Casas–Alvero property. It gives a monic polynomial with integral roots and integral binomial-normal-form coefficients, and with \(1\) as a root. Reduction modulo the chosen prime therefore gives a monic degree-20 Hasse–Casas–Alvero polynomial \(\bar P\) over a field of characteristic \(19\), with
\[
\bar P(0)=0,\qquad [X^{19}]\bar P=0,\qquad \bar P(1)=0.
\]

The characteristic-19 coefficient theorem in Leinster/CasasAlvero/ModularSupport.lean proves
\[
\bar P(X)=X^{20}+\bar a_1X.
\]
Since \(1\) is a root, \(\bar a_1=-1\). Hence
\[
\bar P(X)=X^{20}-X=X(X^{19}-1),
\]
whose root at \(0\) is simple: its first Hasse derivative at \(0\) is \(-1\ne0\).

But the original centred root was assumed to have multiplicity at least two. Since all roots are integral in the Jandhyala normalisation, its reduction at \(0\) must still have multiplicity at least two. This contradicts the displayed reduced polynomial. Thus \(c\) is simple. \(\square\`

## Formalisation boundary

ModularSupport.lean formalises the characteristic-19 implication from the centred Hasse–Casas–Alvero hypotheses to the shape \(X^{20}+a_1X\), and the nonvanishing of \(a_1\) in the presence of a nonzero root. The number-field valuation normalisation and its transfer to characteristic \(19\) remain an external input from Jandhyala's Lemma 2.1; they are not yet formalised in this repository.

## Consequence for the p=5 reduction

The centroid can be selected as the root translated to zero in the p=5 transfer. It has multiplicity exactly one. The p=5 quartic classification therefore induces a residue-zero root cluster containing a part equal to \(1\). The accompanying enumerator records the compatible multiplicity profiles, but does not eliminate them or prove that they lift to characteristic zero.

## References

- V. Jandhyala, *Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees \(8p^a\)*, Lemma 2.1.
- D. Laterveer and A. Ounaïes, *Constraints on hypothetical counterexamples to the Casas–Alvero conjecture*, for the independent lower bound of five distinct roots.
