# The centroid is a simple root in degree 20

**Status:** a necessary structural consequence of Jandhyala's valuation normalisation. It does not solve degree 20.

## Proposition

The centroid of every hypothetical characteristic-zero Casas–Alvero counterexample of degree \(20\) is a simple root.

If the distinct roots are \(\alpha_\nu\) with multiplicities \(m_\nu\), the centroid is
\[
c=\frac1{20}\sum_\nu m_\nu\alpha_\nu.
\]
In Jandhyala's binomial normal form it is \(c=-b_{19}\), the unique root of
\(N_{19}=X+b_{19}\). The Casas–Alvero condition at derivative order \(19\)
therefore makes \(c\) a root of \(f\).

## Proof

If every root of \(f\) is already simple, the centroid is a root by the
order-19 condition and is therefore simple. Suppose instead that \(f\) has
a root of multiplicity \(m\ge2\).

Use Jandhyala's Lemma 2.1 to pass to a number field containing the roots and
derivative witnesses, translate the chosen multiplicity-\(m\) root to \(0\),
and rescale by a nonzero root of least \(19\)-adic valuation. In the
resulting normalisation:
- all roots and all derivative witnesses are \(19\)-adically integral;
- \(1\) is a root of \(f\);
- the coefficients \(b_i\) in the binomial normal form
  \[
  f(X)=\sum_{i=0}^{20}\binom{20}{i}b_iX^i,\qquad b_{20}=1,
  \]
  are \(19\)-adically integral;
- since \(0\) has multiplicity \(m\ge2\), \(b_0=b_1=0\).

The integrality of the \(b_i\) follows from Jandhyala's downward recursion
expressing each \(b_i\) in terms of the integral common-root witness of
order \(i\).

For \(2\le i\le18\), \(19\mid\binom{20}{i}\), whereas
\(\binom{20}{19}=20\equiv1\pmod{19}\) and
\(\binom{20}{20}=1\). Reducing the binomial expansion therefore gives
\[
\bar f(X)=X^{20}+\bar b_{19}X^{19}
        =X^{19}(X+\bar b_{19}).
\]
Because \(1\) is a root before reduction, \(\bar f(1)=0\), so
\(\bar b_{19}=-1\). Hence
\[
\bar f(X)=X^{19}(X-1).
\]

The centroid \(c=-b_{19}\) is a root of \(f\) by the order-19
Casas–Alvero condition. Its reduction is \(\bar c=1\). The root \(1\) of
\(\bar f=X^{19}(X-1)\) has multiplicity exactly one. Since all original
roots are integral, reduction of the factorisation of \(f\) shows that the
total characteristic-zero multiplicity of roots reducing to \(1\) is
exactly one. In particular the centroid \(c\), which reduces to \(1\), is
simple. \(\square\)

## Consequence for the p=5 degree-20 reduction

We may choose the centroid itself as the root translated to \(0\) before
applying the p=5 transfer lemma. It has characteristic-zero multiplicity
exactly \(1\). The p=5 quartic classification then gives the three
reductions \(U_1,U_2,U_3\) in
[degree20_p5_low_multiplicity.md](degree20_p5_low_multiplicity.md).
The characteristic-zero multiplicity partition in the residue-zero class
must contain the centroid, a part equal to \(1\).

Together with the per-root multiplicity bound \(m_\nu\le6\) and the lower
bound of five distinct roots, the standard-library enumerator leaves
1,225, 1,225, and 1,274 unordered marked profile types, respectively:
**3,724 in total**.

This is only a necessary-condition filter. In particular, the
characteristic-zero witnesses for different derivative orders have not
been identified or eliminated by this argument.

## Scope warning

The simple-root proposition uses only the integrality part of Jandhyala's
Lemma 2.1 and the binomial coefficients in degree 20. It does **not** import
the finite witness-label tables in Sections 5–9 of that paper: those
sections begin by assuming that the selected root has exact multiplicity
\(m\ge7\). They cannot simply be applied to the centroid/simple-root
branch \(m=1\).

A genuine continuation must derive the appropriate witness equations for
the centroid normalisation (or obtain a different global obstruction).
The existing high-multiplicity case analysis is not such a derivation.

## Reference

V. Jandhyala, [*Root multiplicities of hypothetical Casas–Alvero
counterexamples: degree twenty and the degrees \(8p^a\)*]
(https://hexagonmath.org/2612.04894v1), Lemma 2.1 and Section 5.


## A five-distinct-roots consequence

Combine the proposition above with Jandhyala's degree-20 multiplicity theorem: every root of a hypothetical degree-20 counterexample has multiplicity at most \(6\) (Theorem B of the cited December 2026 preprint). Since the centroid is one of the roots and is simple, a polynomial with at most four distinct roots would have total degree at most
\[
1+3\cdot 6=19,
\]
a contradiction. Therefore every hypothetical degree-20 counterexample has at least **five distinct roots**.

This is a derived bound, not a separate assumption: it uses both the simple-centroid proposition proved above and the external maximum-multiplicity bound \(M\le6\). It is exactly the lower bound used by the p=5 residue-cluster enumerator.

Reference for the multiplicity input: V. Jandhyala, *Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees \(8p^a\)*, Theorem B (20 December 2026), https://hexagonmath.org/2612.04894v1.
