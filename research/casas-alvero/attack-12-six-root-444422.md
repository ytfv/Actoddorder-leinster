# Degree 20: six-root profile (4,4,4,4,2,2)

**Status:** a profile-specific exact finite-field exclusion candidate. Two SymPy 1.14.0 Groebner algorithms, f5b and buchberger, returned unit ideals for all 1,349 symmetry-reduced systems over F_19 in local exact runs. The script and tests are committed; the dedicated CI run has yet to report its result. This does not use a global maximum-root-multiplicity claim.

## Proposition

A degree-20 Casas–Alvero polynomial in characteristic zero cannot have exactly six distinct roots with multiplicities
\[
(4,4,4,4,2,2).
\]

## Four valuation-normalized charts

Let the six distinct roots be alpha_0,...,alpha_5 with multiplicities m_0,...,m_5. The nineteenth Hasse derivative is linear, and its root is the weighted centroid
\[
c=\frac{1}{20}\sum_{j=0}^5m_j\alpha_j.
\]
The Casas–Alvero condition forces c to be one of the six roots. Translate it to alpha_0=0. For a characteristic-zero solution algebraic over Q, choose a place above 19 and normalize a non-centroid root of minimum valuation to 1. Every other normalized root coordinate is then 19-integral.

The centroid multiplicity and the valuation-minimal root multiplicity are each either 4 or 2. After permuting free roots of equal multiplicity, the four charts are
\[
\begin{array}{c|c|c|c}
\text{chart}&(m_0,m_1,m_2,m_3,m_4,m_5)&
\text{free-root symmetry}&\text{witness orbits}\\ \hline
A&(4,4,4,4,2,2)&S_2\times S_2&456\\
B&(4,2,4,4,4,2)&S_3&371\\
C&(2,4,4,4,4,2)&S_3&371\\
D&(2,2,4,4,4,4)&S_4&151\\ \hline
&&\text{total}&1349
\end{array}
\]
The coordinates are (0,1,x,y,z,w). Each chart has m_5=2, so the centroid equation eliminates w using the 19-adic unit 2.

## Necessary Hasse equations

For a root alpha_j, let Delta_j contain m_l copies of alpha_j-alpha_l for each l != j. The local expansion
\[
f(\alpha_j+T)=T^{m_j}
\prod_{\ell\ne j}(\alpha_j-\alpha_\ell+T)^{m_\ell}
\]
gives
\[
D^{[k]}f(\alpha_j)=e_{20-k}(\Delta_j)
\quad (k\ge m_j).
\]
All multiplicities are at most four, so this formula applies to all six roots for Hasse orders 18,17,16,15. Four independently chosen common-root witnesses therefore give 6^4 assignments. Quotienting by equal-multiplicity permutations leaves 456, 371, 371 and 151 assignments in the four charts.

The script degree20_six_root_444422.py builds all four systems in F_19[x,y,z]. Local exact scans found all 1,349 ideals to be the unit ideal using both SymPy 1.14.0 algorithms f5b and buchberger. The regression tests verify the chart orbit counts, centroid elimination, and all 96 equations against a direct truncated Taylor-shift expansion.

## Characteristic-zero descent

Fix a chart and four witness labels. The witness equations have integer coefficients after eliminating w, since the only denominator is m_5=2. Adjoin an inverse variable for the product of the six pairwise root differences. A complex configuration gives a point of this locally closed affine variety over Q, so its defining ideal is proper. The weak Nullstellensatz provides a point over the algebraic closure of Q, hence over a number field K.

Choose a place of K above 19. Among the five non-centroid roots, choose one of minimum valuation and scale it to 1. The remaining root coordinates are integral. Since m_5=2 is a 19-adic unit, the eliminated coordinate w is also integral. Reducing the four Hasse equations gives a common zero in a residue-field extension of F_19. The witness assignment is equivalent under the equal-multiplicity stabilizer to one of the canonical representatives, contradicting its unit ideal.

No distinctness condition is imposed after reduction: the unit ideals cover all affine three-space, including points where reduced roots collide.

**Conclusion, conditional on independent verification of the computation and descent:** the multiplicity profile (4,4,4,4,2,2) is excluded in characteristic zero.

## Reproduction

From the repository root:
~~~sh
python -m pip install "sympy==1.14.0"
python -m unittest discover -s research/casas-alvero -p "test_degree20_six_root_444422.py" -v
python research/casas-alvero/degree20_six_root_444422.py --method both --csv /tmp/degree20-six-root-444422.csv
~~~

The CSV records each canonical assignment, chart, prime, algorithm, unit-ideal result and Groebner basis size. The computation is not yet formalised in Lean; the p-adic and Nullstellensatz argument merits specialist review. This profile result does not settle other six-root profiles, the full degree-20 case or the unrestricted conjecture.
