# Attack 09 — exclude five six-root multiplicity profiles in degree 20

**Status:** exact rational Gröbner-basis exclusion of five six-distinct-root
multiplicity profiles:
\[
(15,1,1,1,1,1),\quad
(14,2,1,1,1,1),\quad
(13,3,1,1,1,1),\quad
(13,2,2,1,1,1),\quad
(12,4,1,1,1,1).
\]
The computation checks all non-degenerate assignments of the witnesses for
derivative orders \(18,17,16,15\). These are five strata, not a degree-20
proof.

## 1. Why four high-order equations suffice

Assume a monic degree-20 Casas–Alvero polynomial has exactly six distinct
roots \(\alpha_0,\ldots,\alpha_5\), with multiplicities \(m_0,\ldots,m_5\).
The order-19 Hasse derivative is linear. Its root is the weighted centroid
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

Every profile considered below has maximum multiplicity at most 15.
Therefore the Casas–Alvero conditions at orders \(18,17,16,15\) give four
necessary equations, with witnesses \(j_{18},j_{17},j_{16},j_{15}\):
\[
e_2(\Delta_{j_{18}})=
e_3(\Delta_{j_{17}})=
e_4(\Delta_{j_{16}})=
e_5(\Delta_{j_{15}})=0.
\]
No lower-order Casas–Alvero condition is needed for these exclusions.

For the profile \((15,1,1,1,1,1)\), if \(m_{j_{15}}=15\), the final
equation is the product of the five nonzero differences from that root to
the other five roots. It cannot vanish when the roots are distinct. Those
assignments are discarded before Gröbner computation. This degeneracy does
not occur for the other four profiles.

## 2. Complete witness and multiplicity normalization

Order the four witness choices by derivative order \(18,17,16,15\).
If the first non-centroid witness occurs at one of these orders, relabel
that root as root 1 and scale it to 1. All earlier witnesses are then root
0 (the centroid); all later witness indices may be any of \(0,\ldots,5\).
If all four witnesses are the centroid, choose any non-centroid root as
root 1. This reduces the \(6^4=1296\) raw assignments to 260 canonical
assignments.

The other four non-centroid roots are interchangeable. After sorting their
multiplicities, the five profiles yield \(3,7,7,8,7\) ordered tuples,
respectively. Thus the computation has \(32\cdot260=8,320\) canonical
systems before removing the 131 impossible order-15 witnesses. It checks
exactly
\[
649+1820+1820+2080+1820=8,189
\]
non-degenerate systems.

## 3. Exact computation

The script [degree20_six_root_profile15.py](degree20_six_root_profile15.py)
constructs all four equations in \(\mathbb Q[x,y,z]\) by exact elementary
symmetric recurrences. For every one of the 8,189 cases it computes a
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

This excludes five of the 90 unordered multiplicity profiles possible for
six distinct roots of a degree-20 polynomial:
\[
\begin{aligned}
&(15,1,1,1,1,1),\quad(14,2,1,1,1,1),\\
&(13,3,1,1,1,1),\quad(13,2,2,1,1,1),\\
&(12,4,1,1,1,1).
\end{aligned}
\]
The other 85 six-root profiles and all cases with seven or more distinct
roots remain. None of these exclusions uses the unverified global
multiplicity-six claim or any other imported root-multiplicity bound.

This is a computer-assisted exact proof of five finite strata, not a Lean
formalisation, not a proof of degree 20, and not a solution of the
unrestricted Casas–Alvero conjecture.
