# Degree 20: exact exclusion of the six-root multiplicity-15 profile

**Status:** a complete exact-algebra exclusion of the degree-20 multiplicity profile \((15,1,1,1,1,1)\) when there are exactly six distinct roots. This is not a proof of the full six-root case or of the degree-20 Casas–Alvero case.

## Statement proved by this computation

A degree-20 Casas–Alvero polynomial cannot have exactly six distinct roots with multiplicities

\[
(15,1,1,1,1,1).
\]

No global root-multiplicity theorem is used. Six distinct roots alone imply that every root multiplicity is at most \(20-5=15\). In the profile under consideration, exactly one root has multiplicity 15 and the other five roots are simple.

The order-19 Hasse derivative has degree one. Its unique root is the weighted centroid, and the Casas–Alvero property forces that centroid to be one of the six roots. There are exactly two possibilities: the centroid root is simple, or it is the unique root of multiplicity 15. Both possibilities are checked below.

## Normal forms and equations

In either case translate the centroid to zero and scale a non-centroid root to one.

- If the centroid root is simple, scale the unique multiplicity-15 root to one. The multiplicities at \((0,1,x,y,z,w)\) are \((1,15,1,1,1,1)\), and the centroid equation gives \(w=-15-x-y-z\).
- If the centroid root has multiplicity 15, scale any one of the five simple roots to one. The multiplicities are \((15,1,1,1,1,1)\), and the centroid equation gives \(w=-1-x-y-z\).

Thus both configurations have three free variables over \(\mathbb Q\).

For a root \(\alpha_j\), let \(\Delta_j\) be the multiset containing \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for every \(\ell\ne j\). Expanding at that root gives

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

The four witnesses may be different; no equality or distinctness assumption is imposed.

## Exact symmetry reduction and computation

In each normal form, roots \(x,y,z,w\) are all simple. Their labels may be permuted, so the \(1,296=6^4\) labelled witness assignments fall into 151 orbits under \(S_4\). First-occurrence relabelling selects one representative from each orbit.

For each of the 151 representatives in each centroid placement, the script constructs the four elementary-symmetric polynomials in \(\mathbb Q[x,y,z]\) and computes a Gröbner basis exactly over \(\mathbb Q\).

| Centroid root | Multiplicities at \((0,1,x,y,z,w)\) | Unit ideals |
|---|---|---:|
| Simple | \((1,15,1,1,1,1)\) | 151 / 151 |
| Multiplicity 15 | \((15,1,1,1,1,1)\) | 151 / 151 |
| **Total** | Both possibilities | **302 / 302** |

Hence all 2,592 labelled witness systems are excluded. A unit ideal over \(\mathbb Q\) remains the unit ideal over \(\mathbb C\), so none of these systems has a common zero even before imposing the inequalities that the six roots be distinct.

No finite-field point search, specialization, or disputed multiplicity-six theorem is involved.

Reproduce with:

~~~sh
python -m pip install sympy==1.14.0
python -m unittest discover -s research/casas-alvero -p "test_degree20_m15_six_root_slice.py" -v
python research/casas-alvero/degree20_m15_six_root_slice.py
~~~

## Precise limitation

This excludes one six-root multiplicity profile only. Six-root profiles with all multiplicities at most 14 remain open, as do all cases with seven or more distinct roots. It does not prove the degree-20 case or the unrestricted Casas–Alvero conjecture.

The computation uses SymPy's exact F5 Gröbner implementation over \(\mathbb Q\). An independent second-CAS audit and Lean formalization of the elimination certificates remain desirable.
