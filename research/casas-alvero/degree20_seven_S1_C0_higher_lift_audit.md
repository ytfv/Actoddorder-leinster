# Exact higher-order exclusion of the S1 C=0 mixed-lift charts

**Result.** All four valuation-two mixed charts left by
[the C=0 leading-chart census](degree20_seven_S1_C0_mixed_lift_chart.py)
are excluded by the next exact \(\pi\)-adic equations. The fourth chart
requires two separate treatments because its \(U_{15}/\pi\) residue is zero:
the witness at index 15 can be the exact centre \(1\), or it can be the
exceptional root \(\Delta\). Both lifts are handled below.

The standard-library/SymPy checker is
[degree20_seven_S1_C0_higher_lift_audit.py](degree20_seven_S1_C0_higher_lift_audit.py);
its regression tests are
[test_degree20_seven_S1_C0_higher_lift_audit.py](test_degree20_seven_S1_C0_higher_lift_audit.py).
It rebuilds the coefficient jets from the triangular recurrence rather than
copying the Taylor coefficients from the exploratory derivation.

## 1. Exact recurrence and common root polynomial

Write \(U_m=w_m-1\), for \(m\in(3,4,10,12,14,15)\), and let \(b_m\) be
the normalized coefficient variables from the root-cluster bridge. The
triangular recurrence is
\[
b_0=1,\qquad
b_m=-\sum_{\substack{j<m\\j\in\{0,3,4,10,12,14,15\}}}
\binom mj b_j(1+U_m)^{m-j}.
\]
Eliminating the coefficient \(b_{19}\) with the normalized order-one
witness gives the integral centroid polynomial
\[
G(U)=\frac{f(1)}{19}
=-1+\sum_{m\in\{3,4,10,12,14,15\}}
\frac{\binom{20}{m}-20\binom{19}{m}}{19}\,b_m.
\]
For \(2\le k\le5\), put
\[
H_k(U)=\frac{f^{[k]}(1)}{19}
=\frac{\binom{20}{k}}{19}
\sum_{m\le20-k}\binom{20-k}{m}b_m.
\]
All these polynomials have integral coefficients. The checker reconstructs
\(G,H_2,\ldots,H_5\) from this recurrence through total degree four, which
is enough for every coefficient used below.

Let \(t=\pi\), with \(t^{16}=19\). If \(g\) is the common monic
degree-17 factor from the root-cluster bridge and
\[
f(1+T)=(1+T)T^2g(1+T),
\]
then the scaled root polynomial
\[
\Phi(Z)=t^{-17}g(1+tZ)
\]
has the expansion
\[
\Phi(Z)=Z^{17}+(H_3-H_2)Z+\frac{H_2}{t}
+t(H_4-H_3+H_2)Z^2
+t^2(H_5-H_4+H_3-H_2)Z^3+\cdots.
\tag{1}
\]
For a bulk witness write
\[
U_4=tB+t^2B_1+t^3B_2+\cdots,\qquad
U_{15}=tF+t^2F_1+\cdots.
\]
The exceptional high root has
\[
\Delta=t^2\eta+t^3\eta_1+t^4\eta_2+\cdots,
\qquad
Z_\Delta=\Delta/t=t\eta+t^2\eta_1+t^3\eta_2+\cdots.
\]
The fourth chart has \(F=0\), so its two actual possibilities are
\(U_{15}=0\) and \(U_{15}=\Delta\); they must not be conflated.

## 2. The three charts with \(B,F\ne0\)

The leading census gives the following three cases. In all of them
\(B^{16}=F^{16}=-1\), so \(r=F/B\) is defined.

| Chart | high-root pattern \((U_3,U_{10},U_{12},U_{14})\) | \(r^2\) | \(\eta/B^2\) |
|---|---|---:|---:|
| 1 | \((\Delta,0,0,0)\) | \(1\) | \(17\) |
| 2 | \((0,\Delta,\Delta,0)\) | \(1\) | \(2\) |
| 3 | \((\Delta,\Delta,0,\Delta)\) | \(-1\) | \(-1\) |

The checker re-substitutes each pattern into (1), and the first-order
equations from \(\Phi(B+tB_1+\cdots)=0\) and
\(\Phi(F+tF_1+\cdots)=0\) become
\[
3B_1+6B^2+7F^2+\kappa\eta=0,\qquad
3F_1+15B^2+17F^2+\kappa\eta=0,
\tag{2}
\]
where \(\kappa=10\) in chart 1 and \(\kappa=7\) in charts 2 and 3.
Solving (2), then using the coefficient of \(t^2\) in
\(\Phi(Z_\Delta)=0\), determines the first corrections. Substitution into
the coefficient of \(t^3\) in \(G=0\) gives:

| Chart | \(B_1/B^2\) | \(F_1/B^2\) | \(\eta_1/B^3\) | \(G[t^3]/B^3\) |
|---|---:|---:|---|---|
| 1 | \(15\) | \(15\) | \(8-7r\) | \(8r+3\) |
| 2 | \(10\) | \(10\) | \(4-8r\) | \(8-r\) |
| 3 | \(9\) | \(3\) | \(4-7r\) | \(-3r-3\) |

These are nonzero in every possible residue field:

- In chart 1, \(r^2=1\), so \(r=\pm1\) and \(8r+3\) is \(11\) or \(14\).
- In chart 2, \(r^2=1\), so \(8-r\) is \(7\) or \(9\).
- In chart 3, if \(-3r-3=0\), then \(r=-1\), contradicting \(r^2=-1\).

Thus charts 1--3 are impossible.

## 3. The fourth chart: split the zero-residue witness

Here
\[
(U_3,U_{10},U_{12},U_{14})=(0,\Delta,\Delta,\Delta),
\qquad F=0,\qquad \eta=6B^2,\quad B\ne0.
\]
The same leading/root equations give, in order,
\[
B_1=5B^2,\qquad
\eta_1=7B^3,\qquad
B_2=-B^3.
\tag{3}
\]
The coefficient of \(t^3\) in \(G=0\) then vanishes, so one more order
is necessary. The \(t^3\) coefficient of the high-root equation is
different in the two actual lifts of \(U_{15}\):

| Actual index-15 lift | equation for \(\eta_2\) | \(\eta_2/B^4\) | \(G[t^4]/B^4\) |
|---|---|---:|---:|
| \(U_{15}=0\) (exact centre) | \(7\eta_2+8B^4=0\) | \(7\) | \(1\) |
| \(U_{15}=\Delta\) (exceptional root) | \(7\eta_2+3B^4=0\) | \(5\) | \(12\) |

Both fourth-order centroid coefficients are nonzero because \(B\ne0\).
So neither the exact-centre interpretation nor the exceptional-root
interpretation survives.

This split is essential: a zero first residue by itself does not identify
the actual witness as the centre.

## 4. Scope and conclusion

The earlier valuation comparison in the root-cluster bridge excludes
\(v_t(\Delta/t)\ne1\), and the \(\Delta=0\) case reduces to the exact
two-value configuration. The four charts above are exactly the remaining
\(v_t(\Delta/t)=1\) cases from the exhaustive leading census. Therefore
the C=0 branch of this S1 support is now excluded under the stated
root-cluster hypotheses.

Together with the separate C\(\ne0\) resultant/Groebner/repeated-root
certificates in
[degree20_seven_S1_residual_exclusion.py](degree20_seven_S1_residual_exclusion.py)
and
[degree20_seven_S1_repeated_root_census.py](degree20_seven_S1_repeated_root_census.py),
this closes the S1 seven-support profile
\((3,4,10,12,14,15,19)\), conditional on the common-factor construction,
the valuation reductions, and the exact two-value certificate. It does not
exclude every degree-20 support profile and does not solve the unrestricted
Casas--Alvero conjecture.

Run:
\[
\texttt{python3 research/casas-alvero/degree20\_seven\_S1\_C0\_higher\_lift\_audit.py}
\]
and
\[
\texttt{python3 -m unittest discover -s research/casas-alvero -p "test\_degree20\_seven\_S1\_C0\_higher\_lift\_audit.py" -v}.
\]
