# Attack 14 — exclude the degree-20 six-root profile (4,4,4,4,2,2)

**Proposition.** A degree-20 Casas–Alvero polynomial over a characteristic-zero field cannot have exactly six distinct roots with multiplicity multiset
\[
\{4,4,4,4,2,2\}.
\]

This is an exact computer-assisted exclusion of one of the 90 six-root multiplicity profiles. It does not rely on the December 2026 global multiplicity-six preprint claim. It is not a proof of the whole degree-20 case or of the unrestricted Casas–Alvero conjecture.

## 1. Centroid and fixed 19-adic normalization

Let the six distinct roots be \(\alpha_0,\ldots,\alpha_5\), with multiplicities \(m_0,\ldots,m_5\) a permutation of \((2,2,4,4,4,4)\). The nineteenth Hasse derivative is
\[
f^{[19]}(X)=20X-\sum_{j=0}^5m_j\alpha_j.
\]
Its unique zero is the weighted centroid
\[
c=\frac1{20}\sum_{j=0}^5m_j\alpha_j.
\]
The Casas–Alvero condition at order 19 forces this centroid to be one of the roots. Translate it to zero.

For a fixed chart and witness assignment, the four necessary equations below define a finite-type scheme over \(\mathbb Q\). A hypothetical characteristic-zero configuration gives a point on the corresponding open subscheme where the six roots are distinct. If such a point exists over an arbitrary characteristic-zero extension, the scheme is nonempty over \(\mathbb Q\), and hence has a closed point with finite residue extension of \(\mathbb Q\) (Zariski's lemma). It is therefore enough to rule out algebraic configurations.

Fix \(p=19\) before choosing the minimum-valuation root and extend the 19-adic valuation to the finite number field containing the algebraic configuration. Among the five nonzero roots choose one of minimum valuation and scale it to 1. Every normalized root coordinate is then 19-adically integral. Write
\[
(0,1,x,y,z,w),\qquad
w=-\frac{m_1+m_2x+m_3y+m_4z}{m_5}.
\]
Every multiplicity is 2 or 4, so \(m_5\) is a 19-adic unit; 20 is also a 19-adic unit. Thus the eliminated coordinate is integral and the hypothetical configuration reduces to a point over an extension of \(\mathbb F_{19}\).

## 2. Four independent Hasse witnesses

For each root \(\alpha_j\), let \(\Delta_j\) contain \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for every \(\ell\ne j\). The shifted factorization
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell}
\]
implies
\[
f^{[k]}(\alpha_j)=e_{20-k}(\Delta_j)\qquad(k\ge m_j).
\]
Since every \(m_j\le4\), the Hasse conditions at orders \(18,17,16,15\) apply at every root. Their witnesses may be different, so one obtains four equations
\[
e_2(\Delta_{j_{18}})=
e_3(\Delta_{j_{17}})=
e_4(\Delta_{j_{16}})=
e_5(\Delta_{j_{15}})=0.
\]
No common-witness or distinct-witness assumption is made.

## 3. Complete charts and exact modular certificates

The centroid root and valuation-minimal nonzero root are distinguished. Only the other four labels may be permuted, and only when their multiplicities agree. The four complete charts are
\[
(2,2,4,4,4,4),\quad
(2,4,2,4,4,4),\quad
(4,2,2,4,4,4),\quad
(4,4,2,2,4,4).
\]
The exact witness-orbit counts are respectively
\[
151,\quad371,\quad371,\quad456,
\]
for a total of 1,349 systems.

After eliminating \(w\), each assignment gives four rational polynomials in \(\mathbb Q[x,y,z]\). At the single fixed prime \(p=19\), every denominator is a unit. The primary fixed-prime runner checks every chart and witness assignment at this same prime; all 1,349 ideals are the unit ideal over \(\mathbb F_{19}\). Therefore they remain unit ideals over every residue-field extension, contradicting the reduction of a hypothetical algebraic configuration.

A separate implementation independently reconstructs the equations by inserting every repeated root difference one at a time, enumerates the equal-multiplicity orbits using explicit permutation actions, verifies the Hasse/root-difference identity against direct Taylor expansion in all four charts, maps rational coefficients coefficientwise to \(\mathbb F_{19}\), and rechecks all 1,349 ideals in graded-lex order. It also returns 1,349 unit ideals.

Reproduce from the repository root:
~~~sh
python -m unittest discover -s research/casas-alvero -p "test_degree20_six_root_2_2_4_4_4_4.py" -v
python -m unittest discover -s research/casas-alvero -p "test_degree20_six_root_2_2_4_4_4_4_grlex.py" -v
python research/casas-alvero/degree20_six_root_2_2_4_4_4_4.py
python research/casas-alvero/degree20_six_root_2_2_4_4_4_4_grlex.py
~~~

## 4. Scope and audit boundary

This excludes exactly one of the 90 degree-20 six-root multiplicity profiles. It does not exclude the other six-root profiles, cases with seven or more distinct roots, or the entire degree-20 case. The exact Gröbner checks are computer-assisted and are not yet Lean-checked Buchberger certificates. The p-adic valuation and reduction argument still merits independent mathematical review and formalization.
