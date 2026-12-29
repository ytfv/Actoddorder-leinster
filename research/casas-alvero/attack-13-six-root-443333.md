# Degree 20: six-root profile (4,4,3,3,3,3)

**Status:** a profile-specific exact finite-field exclusion candidate. Local exact scans with both SymPy 1.14.0 algorithms, f5b and buchberger, returned unit ideals for all 1,349 symmetry-reduced systems over F_19. The regression suite checks all 96 root/order equations against direct Taylor-shift coefficients. Dedicated repository CI is pending. No global maximum-root-multiplicity theorem is used.

## Proposition

A degree-20 Casas–Alvero polynomial in characteristic zero cannot have exactly six distinct roots with multiplicities
\[
(4,4,3,3,3,3).
\]

## Four valuation-normalized charts

Let the six roots be alpha_0,...,alpha_5 with multiplicities m_0,...,m_5. The order-19 Hasse derivative is linear, so its unique zero is the weighted centroid
\[
c=\frac{1}{20}\sum_{j=0}^5m_j\alpha_j.
\]
This point must be a root of f. Translate it to alpha_0=0. The other five roots are nonzero. Choose a place above 19 in an algebraic number field containing the normalized configuration and scale a non-centroid root of minimum valuation to 1. Every other normalized root coordinate is 19-integral.

The centroid multiplicity and the valuation-minimal root multiplicity are each either 4 or 3. After sorting the remaining equal-multiplicity roots, the four charts are
\[
\begin{array}{c|c|c|c}
\text{chart}&(m_0,m_1,m_2,m_3,m_4,m_5)&
\text{free-root symmetry}&\text{witness orbits}\\ \hline
A&(4,4,3,3,3,3)&S_4&151\\
B&(4,3,4,3,3,3)&S_3&371\\
C&(3,4,4,3,3,3)&S_3&371\\
D&(3,3,4,4,3,3)&S_2\times S_2&456\\ \hline
&&\text{total}&1349
\end{array}
\]
The coordinates are (0,1,x,y,z,w). Every chart has m_5=3, so the centroid relation eliminates w with denominator 3, a 19-adic unit.

## Four necessary Hasse equations

For a root alpha_j let Delta_j contain m_l copies of alpha_j-alpha_l for every l != j. The local expansion
\[
f(\alpha_j+T)=T^{m_j}
\prod_{\ell\ne j}(\alpha_j-\alpha_\ell+T)^{m_\ell}
\]
shows
\[
D^{[k]}f(\alpha_j)=e_{20-k}(\Delta_j)
\quad\text{for }k\ge m_j.
\]
All multiplicities are at most four, so this applies to every root for Hasse orders 18,17,16,15. The four witness choices give 6^4 labelled assignments. Modulo the equal-multiplicity stabilizers, the four charts have 151,371,371,456 representatives.

The script degree20_six_root_443333.py computes each four-equation system in F_19[x,y,z]. Both SymPy 1.14.0 algorithms f5b and buchberger returned unit ideals in all 1,349 cases in local exact runs. The direct Taylor regression checks every root/order equation in the four charts, independently of the elementary-symmetric recurrence.

## Characteristic-zero descent

Fix one chart and one four-tuple of derivative witnesses. The four equations have integer coefficients after eliminating w, since the only denominator is m_5=3. Adjoin an inverse variable for the product of all six pairwise root differences. A complex configuration gives a point of this locally closed affine variety over Q, so the defining ideal is proper. By the weak Nullstellensatz it has a point over the algebraic closure of Q, hence over a number field K.

Choose a place of K above 19. Among the five non-centroid roots choose one of minimum valuation and scale it to 1. The other four free root coordinates are integral. Since m_5=3 is a 19-adic unit, the eliminated coordinate w is integral as well. Reducing the four Hasse equations gives a common zero over a residue-field extension of F_19. Permuting roots of equal multiplicity moves the witness tuple into its canonical orbit representative and only permutes coordinates, contradicting the unit ideal computed for that representative.

Root collisions after reduction do not matter: the unit ideals exclude all points of affine three-space, not only configurations with distinct reduced roots.

**Conclusion, conditional on independent verification of the computation and descent:** the profile (4,4,3,3,3,3) is excluded in characteristic zero.

## Reproduction

From the repository root:
~~~sh
python -m pip install "sympy==1.14.0"
python -m unittest discover -s research/casas-alvero -p "test_degree20_six_root_443333.py" -v
python research/casas-alvero/degree20_six_root_443333.py --method both --csv /tmp/degree20-six-root-443333.csv
~~~

This is a computer-assisted profile exclusion candidate, not a Lean formalisation. The p-adic/Nullstellensatz descent still needs an independent specialist audit. It does not settle the other six-root profiles, cases with other root counts, degree 20 or the unrestricted conjecture.
