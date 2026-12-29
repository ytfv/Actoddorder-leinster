# Independent standard-library audit of the degree-20 (10,2,2,2,2,2) profile

## Purpose

This adds a package-independent Buchberger audit for the six-root profile
\((10,2,2,2,2,2)\). The implementation uses only the Python standard
library. It performs sparse polynomial arithmetic over \(\mathbb F_{19}\),
runs Buchberger's algorithm in grevlex order, and tracks explicit
representations of every generated basis element in terms of the four
original Hasse equations.

Whenever the computation obtains the unit ideal, it extracts and verifies
`h_1,ldots,h_4` by direct multiplication:
\[
1=h_1E_{18}+h_2E_{17}+h_3E_{16}+h_4E_{15}.
\]
The verifier shares its arithmetic engine with the companion
`(5,3,3,3,3,3)` audit, but instantiates and checks this second profile's
three distinct valuation charts independently. It does not call SymPy,
python-flint, Sage, or Singular.

## Complete finite family

The order-19 Hasse condition identifies a weighted-centroid root. After
translating that root to zero and normalizing a minimum-valuation nonzero
root to one, the unordered profile has exactly three chart types:
\[
(2,2,2,2,2,10),\quad
(2,10,2,2,2,2),\quad
(10,2,2,2,2,2).
\]
The four remaining roots are quotiented only by permutations preserving
their multiplicities. The exact witness-orbit counts are 371, 151, and 151,
for 673 systems in total.

For a root \(\alpha_j\) of multiplicity \(m_j\), shifted factorization
gives
\[
H^{[k]}f(\alpha_j)=e_{20-k}
\bigl(\{\alpha_j-\alpha_\ell\}_{\ell\ne j}
\text{ with each difference repeated }m_\ell\text{ times}\bigr).
\]
Every multiplicity is at most 15, so the four Hasse orders 18, 17, 16, and
15 are all at least the multiplicity at any selected witness root. The
scripts verify the root-difference formula by an independent direct Taylor
expansion for every chart.

## Reproduction

From the repository root:

~~~sh
python -m unittest -v research/casas-alvero/test_degree20_six_root_10_2_independent_buchberger.py
python research/casas-alvero/degree20_six_root_10_2_independent_buchberger.py
~~~

The test executes all 673 systems and checks every extracted Bezout identity.
Do not treat the calculation as accepted until the dedicated GitHub Actions
run passes and the arithmetic implementation receives review.

## Scope

This certifies only the finite-field algebra for one multiplicity profile.
It does not formalize the p-adic valuation-transfer lemma, exclude the other
89 six-root profiles, prove the degree-20 case, or prove the unrestricted
Casas--Alvero conjecture.
