# Degree 20: an exact six-root slice with one root of multiplicity 15

**Status:** a complete exact-algebra exclusion of one normalized multiplicity stratum. This is not a proof of the six-root case or of the degree-20 Casas–Alvero case.

## Statement proved by this computation

Let a hypothetical degree-20 Casas–Alvero polynomial have exactly six distinct roots, with multiplicity profile

\[
(15,1,1,1,1,1).
\]

Assume that the root selected by the order-19 Hasse derivative (the weighted centroid) is simple. Then this configuration is impossible.

No global root-multiplicity theorem is used. Six distinct roots alone imply that every root multiplicity is at most \(20-5=15\).

## Normal form and equations

The order-19 Hasse derivative is linear. Its unique root is the weighted centroid, and the Casas–Alvero property forces that centroid to be a root. Translate it to zero. Under the hypothesis that this root is simple, scale the unique root of multiplicity 15 to one. The six roots, with multiplicities attached, are

\[
(0,1,x,y,z,w),\qquad (1,15,1,1,1,1).
\]

The centroid equation gives

\[
15+x+y+z+w=0,\qquad w=-15-x-y-z.
\]

Thus there are three free variables over \(\mathbb Q\).

For the root \(\alpha_j\), let \(\Delta_j\) be the multiset containing \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for every \(\ell\ne j\). Expanding at that root gives

\[
f(\alpha_j+T)
=T^{m_j}\prod_{\ell\ne j}(\alpha_j-\alpha_\ell+T)^{m_\ell}.
\]

Since every \(m_j\le15\), the Hasse derivatives of orders \(15,16,17,18\) satisfy

\[
f^{[k]}(\alpha_j)=e_{20-k}(\Delta_j)
\quad (k=15,16,17,18).
\]

A hypothetical Casas–Alvero polynomial must therefore admit witnesses \(j_{15},j_{16},j_{17},j_{18}\in\{0,\ldots,5\}\) such that

\[
e_5(\Delta_{j_{15}})
=e_4(\Delta_{j_{16}})
=e_3(\Delta_{j_{17}})
=e_2(\Delta_{j_{18}})=0.
\]

The witnesses may be different; all \(6^4=1,296\) labelled assignments are included.

## Exact symmetry reduction and computation

The four roots \(x,y,z,w\) are all simple. Their labels may be permuted, so the 1,296 witness assignments fall into 151 orbits under \(S_4\). The script uses first-occurrence relabelling to select one representative from each orbit.

For each of the 151 representatives, it constructs the four elementary-symmetric polynomials in \(\mathbb Q[x,y,z]\) by exact integer/rational arithmetic and computes a Gröbner basis over \(\mathbb Q\). Every one of the 151 ideals has reduced Gröbner basis \(\{1\}\). Hence none of the 1,296 witness assignments has a common zero, even before imposing the inequalities that the six roots be distinct.

A unit ideal over \(\mathbb Q\) remains the unit ideal over \(\mathbb C\), so this excludes complex as well as algebraic-root configurations. No finite-field point search or specialization argument is involved.

Reproduce with:

~~~sh
python -m pip install sympy==1.14.0
python -m unittest discover -s research/casas-alvero -p "test_degree20_m15_six_root_slice.py" -v
python research/casas-alvero/degree20_m15_six_root_slice.py
~~~

## Precise limitation

The centroid root could instead be the unique root of multiplicity 15. That is a different normalized configuration and is **not** covered here. Nor does this result address any other six-root multiplicity profile, or any case with seven or more distinct roots. The external December 2026 multiplicity-six preprint is not used.

The local exact scan was carried out with SymPy's F5 Gröbner implementation over \(\mathbb Q\). A second-CAS audit and a Lean formalization of the elimination certificate remain desirable. The result is a genuine partial exclusion, not a solution of degree 20 or of the unrestricted Casas–Alvero conjecture.
