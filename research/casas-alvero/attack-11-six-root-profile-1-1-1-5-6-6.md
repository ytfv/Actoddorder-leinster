# Attack 11 — exclude the degree-20 six-root profile (1,1,1,5,6,6)

**Status:** explicit degree-at-most-5 Bézout certificates over \(\mathbb F_5\) for every one of the 2,848 labelled Hasse-witness systems, with a standard-library verifier. The calculation is also cross-checked using the Buchberger and F5B implementations in SymPy 1.14.0. This is a conditional exclusion of one multiplicity profile, not a proof of the degree-20 case or the unrestricted Casas–Alvero conjecture. The finite algebra now has explicit certificates; the structural p-adic input is not yet formalized in Lean.

## Proposition

Assume the centroid of a hypothetical degree-20 Casas–Alvero polynomial is a simple root, and assume the characteristic-zero configuration admits the usual algebraic-point and \(5\)-adic integral-model reduction. Then no such polynomial has exactly six distinct roots with multiplicity multiset
\[
\{1,1,1,5,6,6\}.
\]

The centroid-simple-root proposition is recorded in degree20_p19_simple_root.md. Its proof currently depends on Jandhyala's external 19-adic integrality lemma; this dependency is not formalized in Lean in this repository. The argument below makes the additional \(5\)-adic normalization needed for this profile explicit.

## Root labels and the three valuation charts

Let \(C\) be the simple centroid root. Translate it to \(0\). Among the five non-centroid roots, choose one whose difference from \(C\) has minimum \(5\)-adic valuation, and scale that root to \(1\). This is the standard maximum-distance normalization: all other root coordinates then lie in the valuation ring.

The minimum-valuation root can have multiplicity \(1\), \(5\), or \(6\). In each case there is a different simple root available to eliminate by the weighted-centroid equation. Label the six roots
\[
(C,M,R_1,R_2,R_3,E)=(0,1,x,y,z,w),
\]
where \(E\) is a simple root distinct from \(C,M\). The three possible multiplicity charts are
\[
\begin{array}{c|c|c}
\text{chart}&(m_C,m_M,m_{R_1},m_{R_2},m_{R_3},m_E)
&\text{permitted free-root symmetry}\\ \hline
0&(1,1,5,6,6,1)&R_2\leftrightarrow R_3\\
1&(1,5,1,6,6,1)&R_2\leftrightarrow R_3\\
2&(1,6,1,5,6,1)&\text{none}.
\end{array}
\]

There is always such an \(E\). If \(M\) is simple, the third simple root is \(E\). If \(M\) has multiplicity \(5\) or \(6\), the two remaining simple roots provide \(R_1\) and \(E\). The weighted-centroid equation is
\[
m_M+m_{R_1}x+m_{R_2}y+m_{R_3}z+w=0,
\]
so
\[
w=-(m_M+m_{R_1}x+m_{R_2}y+m_{R_3}z).
\]
The coefficient of \(w\) is exactly \(1\). Thus this elimination is integral at \(5\); no division by \(5\) or any nonunit is used.

## Hasse witness equations

For each root \(\alpha_j\), let \(\Delta_j\) be the multiset containing \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for each \(\ell\ne j\). From
\[
f(\alpha_j+T)=T^{m_j}
  \prod_{\ell\ne j}(T+\alpha_j-\alpha_\ell)^{m_\ell},
\]
the coefficient of \(T^k\), i.e. the \(k\)-th Hasse derivative \(f^{[k]}(\alpha_j)\), is
\[
f^{[k]}(\alpha_j)=e_{20-k}(\Delta_j)
\qquad(k\ge m_j).
\]
All multiplicities in this profile are at most \(6\), so the identity applies to every root for \(k=18,17,16,15\). The four required symmetric orders are \(2,3,4,5\), respectively.

For each chart, the program constructs these four polynomials for every possible choice of witness root for each Hasse order. There are \(6^4=1296\) raw labelled assignments per chart. It quotients only by permutations of equal-multiplicity roots among the three free roots \(R_1,R_2,R_3\), while fixing the centroid \(C\), the normalized root \(M\), and the eliminated simple root \(E\). This leaves
\[
776,\quad 776,\quad 1296
\]
systems in the three charts, respectively. The regression test verifies that these orbits cover all \(1296\) raw assignments in every chart.

## Explicit finite-field certificates

For every representative, let \(F_1,F_2,F_3,F_4\) be the Hasse-witness polynomials for orders \(18,17,16,15\), respectively, in \(\mathbb F_5[x,y,z]\). For each of the
\[
776+776+1296=\boxed{2848}
\]
systems, the repository now stores explicit sparse polynomials \(Q_1,Q_2,Q_3,Q_4\) satisfying
\[
Q_1F_1+Q_2F_2+Q_3F_3+Q_4F_4=1
\quad\text{in }\mathbb F_5[x,y,z],
\]
with
\[
\deg(Q_iF_i)\le5\quad\text{for every }i.
\]
The certificate file contains 25,735 nonzero multiplier monomials in total; the largest individual certificate has 32 terms.

The verifier verify_degree20_six_root_111566_bezout_certificates.py uses only the Python standard library. It reconstructs the four generators from the root-difference identity and checks every polynomial identity by exact sparse multiplication modulo \(5\). It also checks that the certificate list covers exactly the permitted witness-orbit representatives. Thus the unit-ideal conclusion does not depend on trusting a Gröbner-basis implementation. Separately, the original scan recomputes all 2,848 unit ideals using both the Buchberger and F5B algorithms in SymPy 1.14.0, and the regression test directly expands \(f(T)\) at the centroid to check the Hasse coefficient identities.

A unit ideal over \(\mathbb F_5\) remains the unit ideal after every field extension. Therefore none of these systems has a common zero over \(\overline{\mathbb F}_5\). The committed computational artifacts are:
- degree20_six_root_111566_profile.py
- degree20_six_root_111566_bezout_certificates.json
- verify_degree20_six_root_111566_bezout_certificates.py
- test_degree20_six_root_111566_profile.py

## Characteristic-zero descent

Suppose a characteristic-zero configuration with this multiplicity profile existed. Choose witnesses for Hasse orders \(18,17,16,15\), retaining their original root labels. The root coordinates, the weighted-centroid relation, and these four Hasse incidence equations are polynomial equations over \(\mathbb Q\). Add an inverse-variable equation asserting that the six roots are pairwise distinct. A complex solution makes this rational ideal proper; by the weak Nullstellensatz it has a solution over \(\overline{\mathbb Q}\), hence over a number field.

Extend the \(5\)-adic valuation to that number field. Translate the centroid root \(C\) to zero, choose a non-centroid root \(M\) with minimum valuation of its difference from \(C\), and scale \(M\) to \(1\). Every other root coordinate is integral. According to the multiplicity of \(M\), relabel the remaining roots into one of the three charts above, choosing a remaining simple root as \(E\). The centroid equation eliminates \(w\) with integral coefficients.

Hasse derivatives commute with reduction modulo the maximal ideal of the valuation ring. The fixed characteristic-zero witness labels therefore give a common zero of one of the 2848 systems over the residue field, which may be an extension of \(\mathbb F_5\). This contradicts the explicit Bézout identity in the certificate for that system. The argument does not require reduced roots to remain distinct: the unit-ideal certificate excludes common zeros on the whole affine space.

**Conditional conclusion:** the six-root multiplicity profile \((1,1,1,5,6,6)\) is impossible, subject to the centroid-simple-root input and the stated algebraic \(5\)-adic reduction. The finite polynomial identities are explicitly verified, but the structural centroid / p-adic transfer inputs are not yet formalized in Lean. This excludes only this one profile.

## Reproduction

From the repository root:

~~~sh
python -m pip install "sympy==1.14.0"
python research/casas-alvero/degree20_six_root_111566_profile.py
python research/casas-alvero/verify_degree20_six_root_111566_bezout_certificates.py
python -m unittest discover -s research/casas-alvero -p "test_degree20_six_root_111566_profile.py" -v
~~~

The workflow reruns the pinned Gröbner scan, independently checks all 2,848 Bézout identities with the standard-library verifier, and runs the regression suite.
