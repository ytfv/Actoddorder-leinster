# Attack 09 — exclude one six-root multiplicity profile in degree 20

**Status:** exact rational Gröbner-basis exclusion of the six-distinct-root
multiplicity profile \((15,1,1,1,1,1)\). The computation checks all
non-degenerate assignments of the witnesses for derivative orders
\(18,17,16,15\). It is one multiplicity profile, not a degree-20 proof.

## 1. Why four high-order equations suffice for this profile

Assume a monic degree-20 Casas–Alvero polynomial has exactly six distinct
roots \(\alpha_0,\ldots,\alpha_5\), with multiplicities
\[
(m_0,\ldots,m_5)=(15,1,1,1,1,1)
\]
up to permutation. The order-19 Hasse derivative is linear. Its root is
the weighted centroid
\[
c=\frac{1}{20}\sum_{j=0}^5m_j\alpha_j.
\]
The Casas–Alvero condition at order 19 forces \(c\) to be one of the six
roots. Translate this root to 0 and scale a second, distinct root to 1.

Write the six roots as
\[
(0,1,x,y,z,w)
\]
and let their multiplicities in this ordering be \((m_0,\ldots,m_5)\).
The centroid condition gives
\[
m_1+m_2x+m_3y+m_4z+m_5w=0,\qquad
w=-\frac{m_1+m_2x+m_3y+m_4z}{m_5}.
\]
Thus all remaining equations lie in \(\mathbb Q[x,y,z]\).

For each root index \(j\), let \(\Delta_j\) be the multiset containing
\(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for every \(\ell\ne j\).
Expanding at \(\alpha_j\),
\[
f(\alpha_j+T)
=T^{m_j}\prod_{\ell\ne j}(\alpha_j-\alpha_\ell+T)^{m_\ell},
\]
shows that, whenever \(k\ge m_j\),
\[
H^{[k]}f(\alpha_j)=e_{20-k}(\Delta_j).
\]
Here \(H^{[k]}\) denotes the \(k\)-th Hasse derivative and \(e_s\) the
elementary symmetric polynomial of degree \(s\).

Every multiplicity in this profile is at most 15. Therefore the
Casas–Alvero conditions at orders \(18,17,16,15\) give four necessary
equations, with witnesses \(j_{18},j_{17},j_{16},j_{15}\):
\[
e_2(\Delta_{j_{18}})=
e_3(\Delta_{j_{17}})=
e_4(\Delta_{j_{16}})=
e_5(\Delta_{j_{15}})=0.
\]
No lower-order Casas–Alvero condition is needed for this exclusion.

If \(m_{j_{15}}=15\), the final equation is the product of the five
nonzero differences from that root to the other five roots. It cannot
vanish when the roots are distinct. These assignments are therefore
discarded before Gröbner computation.

## 2. Complete witness and multiplicity normalization

Order the four witness choices by derivative order \(18,17,16,15\).
If the first non-centroid witness occurs at one of these orders, relabel
that root as root 1 and scale it to 1. All earlier witnesses are then root
0 (the centroid); all later witness indices may be any of \(0,\ldots,5\).
If all four witnesses are the centroid, choose any non-centroid root as
root 1. This reduces the \(6^4=1296\) raw assignments to 260 canonical
assignments.

The other four non-centroid roots are interchangeable. After sorting their
multiplicities, the only ordered multiplicity tuples are
\[
(1,1,1,1,1,15),\quad
(1,15,1,1,1,1),\quad
(15,1,1,1,1,1).
\]
There are 131 impossible order-15 witness assignments, leaving
\(217+216+216=649\) non-degenerate systems.

## 3. Exact computation

The script [degree20_six_root_profile15.py](degree20_six_root_profile15.py)
constructs all four equations in \(\mathbb Q[x,y,z]\) by exact elementary
symmetric recurrences. For every one of the 649 cases it computes a
reduced Gröbner basis in graded reverse lexicographic order over
\(\mathbb Q\). Every basis is \(\{1\}\), so each corresponding ideal is the
unit ideal. Consequently no point over \(\mathbb C\) can satisfy all four
necessary witness equations.

Reproduce from the repository root with:
~~~sh
python -m unittest discover -s research/casas-alvero \
  -p 'test_degree20_six_root_profile15.py' -v
python research/casas-alvero/degree20_six_root_profile15.py
~~~

The workflow pins SymPy 1.14.0. The computation uses only exact rational
arithmetic, not numerical roots or a reduction modulo a prime.

## 4. Scope and next gap

This excludes only the six-root multiplicity profile \((15,1,1,1,1,1)\).
It assumes neither the unverified global multiplicity-six claim nor any
other external bound on root multiplicities. A degree-20 polynomial with
six distinct roots can have other multiplicity profiles, and cases with
seven or more distinct roots are untouched. The six-root case has 90
unordered multiplicity profiles before further constraints; 89 profiles
remain after this one-profile exclusion.

This is a computer-assisted exact proof of a finite stratum, not a Lean
formalisation, not a proof of degree 20, and not a resolution of the
unrestricted Casas–Alvero conjecture.
