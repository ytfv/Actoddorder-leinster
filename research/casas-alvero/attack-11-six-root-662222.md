# Degree 20: six-root profile (6,6,2,2,2,2)

**Status:** a profile-specific exact finite-field exclusion candidate. Two SymPy 1.14.0 Groebner algorithms, f5b and buchberger, have independently within the same CAS returned unit ideals for all 1,349 symmetry-reduced systems over F_19. The script and tests are committed; the dedicated CI run has yet to report its result. This excludes one multiplicity profile only if the written p-adic descent is accepted. No global M<=6 hypothesis is used.

## Proposition

A degree-20 Casas–Alvero polynomial in characteristic zero cannot have exactly six distinct roots with multiplicities
\[
(6,6,2,2,2,2).
\]

The multiplicity profile itself has maximum part six. This statement is independent of any claim that all degree-20 counterexamples have maximum root multiplicity at most six.

## Four valuation-normalized charts

Let the six distinct roots be alpha_0,...,alpha_5, with multiplicities m_0,...,m_5. The nineteenth Hasse derivative is linear, and its root is the weighted centroid
\[
c=\frac{1}{20}\sum_{j=0}^5m_j\alpha_j.
\]
The Casas–Alvero condition forces c to be one of the six roots. Translate it to alpha_0=0. The remaining five roots are nonzero.

For a characteristic-zero solution algebraic over Q, extend a place above 19 to its number field. Choose among the five nonzero root differences alpha_j-c one of minimum 19-adic valuation and scale it to 1. All other normalized root coordinates are then 19-integral. There are four possibilities for the multiplicity of the centroid root and of the valuation-minimal non-centroid root. After permuting equal-multiplicity free roots, the four charts are
\[
\begin{array}{c|c|c|c}
\text{chart}&(m_0,m_1,m_2,m_3,m_4,m_5)&
\text{free-root symmetry}&\text{witness orbits}\\ \hline
A&(6,6,2,2,2,2)&S_4&151\\
B&(6,2,6,2,2,2)&S_3&371\\
C&(2,6,6,2,2,2)&S_3&371\\
D&(2,2,6,6,2,2)&S_2\times S_2&456\\ \hline
&&\text{total}&1349
\end{array}
\]
The root coordinates are (0,1,x,y,z,w). In every chart m_5=2, so the centroid equation
\[
m_1+m_2x+m_3y+m_4z+m_5w=0
\]
eliminates w with denominator 2, a 19-adic unit.

## Four necessary Hasse equations

For each root alpha_j, let Delta_j be the multiset containing m_l copies of alpha_j-alpha_l, for l != j. Expanding locally,
\[
f(\alpha_j+T)=T^{m_j}
\prod_{\ell\ne j}(\alpha_j-\alpha_\ell+T)^{m_\ell},
\]
gives
\[
D^{[k]}f(\alpha_j)=e_{20-k}(\Delta_j)
\quad\text{for } k\ge m_j.
\]
Here every m_j<=6, so this applies to all six roots for k=18,17,16,15. Their four common-root witnesses are independent; all 6^4 labelled assignments are considered before quotienting by permutations of equal-multiplicity free roots.

The script degree20_six_root_662222.py builds these equations in F_19[x,y,z] and enumerates the complete four-chart witness-orbit cover. Exact computation gives
\[
151+371+371+456=1349
\]
unit ideals over F_19. Both SymPy 1.14.0 algorithms f5b and buchberger return the unit ideal in every one of these systems. The regression suite checks the symmetry orbit counts, centroid elimination, and all 4*6*4=96 root-difference equations against a direct truncated Taylor-shift expansion.

A unit ideal over F_19 remains the unit ideal over every residue-field extension, so no system has a common zero over the algebraic closure of F_19.

## Characteristic-zero descent

The finite-field calculation rules out a hypothetical complex configuration as follows. Fix the multiplicity chart and the four derivative-witness labels. The four Hasse equations are polynomial equations over Q in the normalized root coordinates x,y,z. Add an inverse variable for the product of all pairwise root differences, ensuring that the six roots stay distinct. A complex configuration gives a point of this locally closed variety, so its defining ideal over Q is proper. By the weak Nullstellensatz it has an algebraic point; all its coordinates lie in a number field K.

Choose a place of K above 19. Translate the centroid to zero and choose a non-centroid root of minimum valuation, scaling it to one. The other four free root coordinates have nonnegative valuation. Since the eliminated multiplicity is m_5=2, the centroid equation can be solved using a 19-adic unit denominator. The four witness equations have integral coefficients, so their reduction gives a common zero over the residue field of K, an extension of F_19. Permuting equal-multiplicity roots among the free labels sends the witness tuple to one of the listed canonical representatives and applies an invertible coordinate permutation; the representative ideal is still unit.

This contradicts the 1,349 unit-ideal calculations. Root collisions after reduction cause no difficulty: the unit ideals exclude every point of affine three-space, not just configurations with distinct reduced roots.

**Conclusion, conditional on the computation being independently checked:** the profile (6,6,2,2,2,2) is impossible for a degree-20 characteristic-zero Casas–Alvero counterexample.

## Reproduction

From the repository root:
~~~sh
python -m pip install "sympy==1.14.0"
python -m unittest discover -s research/casas-alvero -p "test_degree20_six_root_662222.py" -v
python research/casas-alvero/degree20_six_root_662222.py --method both --csv /tmp/degree20-six-root-662222.csv
~~~

The CSV output records each canonical witness assignment, chart, prime, algorithm and Groebner-basis size. The script is a reproducible computer-assisted calculation, not a proof-assistant formalisation. The p-adic/Nullstellensatz argument should still receive a specialist audit, and the finite-field result should ultimately be supported by explicit Bezout certificates checked by a small independent verifier.

This profile exclusion does not settle the other 89 six-root profiles, the cases with seven or more distinct roots, degree 20, or the unrestricted conjecture.
