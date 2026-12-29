# A simple-root reduction in degree 20 from the prime 19

**Status:** a short necessary structural consequence of Jandhyala's valuation normalisation. It does not solve degree 20.

## Proposition

Every hypothetical characteristic-zero Casas–Alvero counterexample of degree \(20\) has at least one simple root.

## Proof

If every root is already simple, there is nothing to prove. Suppose instead that \(f\) has a root of multiplicity \(m\ge2\).

Use Jandhyala's Lemma 2.1 to pass to a number field containing the roots and derivative witnesses, translate the chosen multiplicity-\(m\) root to \(0\), and rescale by a nonzero root of least \(19\)-adic valuation. In the resulting normalisation:
- all roots and all derivative witnesses are \(19\)-adically integral;
- \(1\) is a root of \(f\);
- the coefficients \(b_i\) in the binomial normal form
  \[
  f(X)=\sum_{i=0}^{20}\binom{20}{i}b_iX^i,\qquad b_{20}=1,
  \]
  are \(19\)-adically integral;
- since \(0\) has multiplicity \(m\ge2\), \(b_0=b_1=0\).

The integrality of the \(b_i\) is the important input from Lemma 2.1: it follows there by the downward recursion expressing \(b_i\) in terms of the integral common-root witnesses.

For \(2\le i\le18\),
\[
19\mid\binom{20}{i},
\]
whereas \(\binom{20}{19}=20\equiv1\pmod{19}\) and \(\binom{20}{20}=1\). Reducing the binomial expansion therefore gives
\[
\bar f(X)=X^{20}+\bar b_{19}X^{19}
        =X^{19}(X+\bar b_{19}).
\]
Because \(1\) is a root before reduction, \(\bar f(1)=0\), so \(\bar b_{19}=-1\). Hence
\[
\bar f(X)=X^{19}(X-1).
\]

Now factor \(f\) over the chosen splitting field as
\[
f(X)=\prod_{\nu}(X-\alpha_\nu)^{m_\nu}.
\]
All the \(\alpha_\nu\) are integral, so reduction preserves the factorisation as
\[
\bar f(X)=\prod_{\nu}(X-\bar\alpha_\nu)^{m_\nu}.
\]
The root \(1\) of \(\bar f=X^{19}(X-1)\) has multiplicity exactly one. Thus the sum of the positive integers \(m_\nu\) over all roots reducing to \(1\) is one. Exactly one original root reduces to \(1\), and its characteristic-zero multiplicity is \(1\). This is a simple root of \(f\). \(\square\)

## Consequence for the p=5 degree-20 reduction

We may therefore choose a simple root of the characteristic-zero polynomial as the root translated to \(0\) before applying the p=5 transfer lemma. The selected root has multiplicity exactly \(1\), not merely at most \(4\).

The p=5 quartic classification then gives the three reductions \(U_1,U_2,U_3\) in [degree20_p5_low_multiplicity.md](degree20_p5_low_multiplicity.md). The characteristic-zero multiplicity partition in the residue-zero class must contain a part equal to \(1\). Together with the per-root multiplicity bound \(m_\nu\le6\) and the lower bound of five distinct roots, the standard-library enumerator leaves 1,225, 1,225, and 1,274 unordered marked profile types, respectively: **3,724 in total**.

This is still only a necessary-condition filter. In particular, the characteristic-zero witnesses for different derivative orders have not been identified or eliminated by this argument.

## Scope warning

The simple-root proposition above uses only the integrality part of Jandhyala's Lemma 2.1 and the binomial coefficients in degree 20. It does **not** import the finite witness-label tables in Sections 5–9 of that paper: those sections begin by assuming that the selected root has exact multiplicity \(m\ge7\). They cannot simply be applied to the simple-root branch \(m=1\).

A genuine continuation must derive the appropriate witness equations for the simple-root normalisation (or obtain a different global obstruction). The existing high-multiplicity case analysis is not such a derivation.

## Reference

V. Jandhyala, [*Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees \(8p^a\)*](https://arxiv.org/abs/2612.04894), Lemma 2.1 and Section 5.
