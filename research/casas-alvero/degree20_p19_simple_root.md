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


## Second p=19 normalisation: centre at the simple centroid

There is a further reduction after the proposition above. Apply Jandhyala's valuation-and-integrality lemma a second time, now choosing the **simple centroid itself** as the root moved to 0. This is legitimate because the lemma allows a root of any multiplicity \(M\ge1\), not only a multiple root.

After scaling by a nonzero root of least 19-adic valuation, all roots and witnesses are integral and \(1\) is a root. In the binomial normal form
\[
f(X)=\sum_{i=0}^{20}\binom{20}{i}b_iX^i,\qquad b_{20}=1,
\]
the centring and the order-19 witness give
\[
b_0=0,\qquad b_{19}=0,
\]
because \(N_{19}(X)=X+b_{19}\) and its root is the centroid.

Modulo 19, \(\binom{20}{i}=0\) for \(2\le i\le18\), while \(\binom{20}{1}=\binom{20}{19}=20\equiv1\). Hence
\[
\bar f(X)=\bar b_1X+X^{20}.
\]
The normalized root \(1\) satisfies \(\bar f(1)=0\), so \(\bar b_1=-1\). Therefore
\[
\boxed{\bar f(X)=X^{20}-X=X(X-1)^{19}\quad\text{in }\overline{\mathbb F}_{19}[X].}
\]

This has an exact root-cluster interpretation. The centroid is the unique characteristic-zero root reducing to \(0\), and it is simple; every other root, counted with multiplicity, reduces to \(1\). In particular every witness for derivative orders \(1,\ldots,18\) reduces to either \(0\) (if it is the centroid) or \(1\) (if it is any other root). The order-1 witness cannot be the centroid because the centroid is simple, so its residue is \(1\).

Write the 19 roots other than the centroid, counted with multiplicity, as
\[
\alpha_j=1+\varepsilon_j,\qquad 1\le j\le19.
\]
The residue calculation gives \(v_{19}(\varepsilon_j)>0\), but in a ramified extension this does **not** imply \(v_{19}(\varepsilon_j)\ge1\). Thus one may not conclude that \(u_j=\varepsilon_j/19\) is 19-adically integral. Since the centroid is zero, the sum of the roots is zero and hence
\[
\boxed{\sum_{j=1}^{19}\varepsilon_j=-19.}
\]
One \(\varepsilon_j\) is \(0\), corresponding to the normalized root \(1\).

The integral local polynomial
\[
E(T)=\prod_{j=1}^{19}(T-\varepsilon_j)
\]
has coefficients in the valuation ring and reduces to \(\bar E(T)=T^{19}\) at \(19\). This is the safe p-adic coordinate statement. Dividing the \(\varepsilon_j\) by \(19\) requires an additional divisibility estimate that is not supplied by the residue calculation.

This is a second, independently scaled p-adic normalization of the same characteristic-zero roots. Its residue labels must not be identified with the p=5 residue labels: the roots are the same, but the two valuations and normalizing scales are different. The reduction gives a useful local coordinate system for the next step—derive the Hasse-witness equations in the \(\varepsilon_j\), while retaining which characteristic-zero root each witness selects. It does not, by itself, eliminate any of the three p=5 quartics or prove degree 20.


## The p=5 and p=19 normalisations can use the same scale

The centroid-centred p=19 reduction shows that every non-centroid root has the same 19-adic valuation: after scaling by a least-valuation non-centroid root, every such root is a unit reducing to \(1\). Therefore the non-centroid root selected as the p=5 scale is also p=19-minimal. We may use that same characteristic-zero scale at both primes.

In the common coordinate, write the non-centroid roots as
\[
x_j=1+\varepsilon_j,\qquad
E(T)=\prod_{j=1}^{19}(T-\varepsilon_j),
\]
so that
\[
f(1+T)=(1+T)E(T).
\]
At \(19\), each \(\varepsilon_j\) has positive valuation and \(E\) is integral with \(\bar E(T)=T^{19}\). We do not assert that \(\varepsilon_j/19\) is integral at \(19\).

For the p=5 calculation it is convenient to put \(T=19U\) and define
\[
u_j=\varepsilon_j/19,\qquad P(U)=\prod_{j=1}^{19}(U-u_j).
\]
These \(u_j\) and the coefficients of \(P\) are integral at \(5\), because \(19\) is a 5-adic unit and the \(x_j\) are integral in the p=5 normalization. They need not be integral at \(19\). The exact identity is
\[
f(1+19U)=19^{19}(1+19U)P(U).
\]

If the p=5 quartic reduction is \(V_\ell\), so that \(\bar f(X)=V_\ell(X^5)\), then \(19\equiv4\pmod5\), \(19^{19}\equiv4\pmod5\), and Frobenius gives
\[
(1+4U)^5=1+4U^5.
\]
It follows that
\[
\bar P(U)=\frac{V_\ell(1+4U^5)}{4(1+4U)}.
\]
The three explicit p=5 reductions are
\[
\begin{array}{c|c}
V_\ell(T)&\bar P(U)\\ \hline
T(T-1)^2(T-2)&U^{10}(U-1)^4(U-4)^5\\
T(T-1)(T-3)^2&U^5(U-1)^4(U-3)^{10}\\
T^2(T-1)(T+1)&U^5(U-1)^9(U-2)^5.
\end{array}
\]
Equivalently, in the p=19-integral deviation coordinate \(T\), the p=5 reductions are
\[
\bar E(T)=\frac{V_\ell((1+T)^5)}{1+T}
=\frac{V_\ell(1+T^5)}{1+T},
\]
namely
\[
\begin{array}{c|c}
V_\ell(X)&\bar E(T)\\ \hline
X(X-1)^2(X-2)&T^{10}(T+1)^4(T-1)^5\\
X(X-1)(X-3)^2&T^5(T+1)^4(T-2)^{10}\\
X^2(X-1)(X+1)&T^5(T+1)^9(T-3)^5.
\end{array}
\]
These identities are compatible via \(T=4U\) in \(\mathbb F_5\). The \(E\)-description is integral at \(19\); the \(P\)-description is useful at \(5\). One must not reduce \(P\) modulo \(19\) without an additional divisibility argument.

## Exact form of the remaining witness equations

Put \(F(U)=(1+19U)P(U)\). The Hasse-derivative change of variables is
\[
D_X^{[i]}f(1+19U)=19^{19-i}D_U^{[i]}F(U).
\]
Thus each order \(1\le i\le18\) has one of two exact characteristic-zero forms.

If its witness is the centroid \(X=0\), corresponding to \(U=-1/19\), then
\[
D_U^{[i-1]}P(-1/19)=0.
\]
If its witness is a non-centroid root \(X=1+19u_j\), then
\[
(1+19u_j)D_U^{[i]}P(u_j)
+19D_U^{[i-1]}P(u_j)=0.
\]
These equations retain the identity of the selected characteristic-zero witness root. They are exact algebraic equations; however, \(u_j\) need not be 19-adically integral, so they cannot be naively reduced modulo \(19\). This is a reformulation of the necessary conditions, not yet an elimination.
