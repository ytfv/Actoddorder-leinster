# Attack 13 — exclude the balanced six-root degree-20 profile

**Proposition.** A degree-20 Casas–Alvero polynomial over a characteristic-zero field cannot have exactly six distinct roots with multiplicity multiset
\[
\{5,3,3,3,3,3\}.
\]

This is an exact computer-assisted exclusion of one of the 90 six-root multiplicity profiles. It does not use the unverified global multiplicity-six claim, and it does not solve the six-root case, degree 20, or the unrestricted conjecture.

## 1. The centroid and a fixed 19-adic chart

Let the six distinct roots be \(\alpha_0,\ldots,\alpha_5\), with multiplicities \(m_0,\ldots,m_5\) a permutation of \((3,3,3,3,3,5)\). The nineteenth Hasse derivative is linear. Its unique root is the weighted centroid
\[
c=\frac1{20}\sum_{j=0}^5m_j\alpha_j.
\]
The Casas–Alvero condition at order 19 forces this centroid to be one of the six roots. Translate it to zero, so
\[
\sum_{j=0}^5m_j\alpha_j=0.
\]

Fix the prime \(p=19\) before choosing the minimum-valuation root, and extend the 19-adic valuation to the splitting field. Among the five nonzero roots, choose one of minimum valuation and scale it to 1. Every normalized root is then 19-adically integral. After relabelling, write the roots as
\[
(0,1,x,y,z,w),\qquad
w=-\frac{m_1+m_2x+m_3y+m_4z}{m_5}.
\]
All multiplicities are at most 5, so \(m_5\) is a unit modulo 19; also 20 is a unit modulo 19. Thus the eliminated coordinate is integral, and reduction gives a point of \(\overline{\mathbb F}_{19}^{\,3}\).

The centroid-root choice and minimum-valuation-root choice give exactly three chart types:
\[
(3,3,3,3,3,5),\quad
(3,5,3,3,3,3),\quad
(5,3,3,3,3,3).
\]

## 2. Four necessary Hasse equations

For each root \(\alpha_j\), let \(\Delta_j\) be the multiset containing \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for every \(\ell\ne j\). The local factorization
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell}
\]
gives
\[
H^{[k]}f(\alpha_j)=e_{20-k}(\Delta_j)\qquad(k\ge m_j).
\]
Here every \(m_j\le5\), so the formula applies at all six roots for \(k=18,17,16,15\).

Choose a witness root \(j_k\) for each of these four derivative orders. A hypothetical Casas–Alvero polynomial would therefore give a common zero of
\[
e_2(\Delta_{j_{18}}),\quad
e_3(\Delta_{j_{17}}),\quad
e_4(\Delta_{j_{16}}),\quad
e_5(\Delta_{j_{15}}).
\]
After substituting the centroid relation, these are four exact polynomials in \(\mathbb Q[x,y,z]\).

There is a necessary algebraic-point step before using a 19-adic valuation. A hypothetical complex solution need not itself have algebraic coordinates. Fix one of the finitely many centroid/minimum-root labelings and one of the finitely many witness assignments; impose pairwise distinctness of the six roots as an open condition by adjoining an inverse for the product of their pairwise differences. The resulting parameter scheme is of finite type over \(\mathbb Q\). If a complex solution exists, one such scheme is nonempty, hence has a closed point whose residue field is a finite extension of \(\mathbb Q\) by Zariski's lemma. We may therefore work with a number-field solution. Extend the 19-adic valuation to that number field, choose a nonzero root of minimum valuation, and relabel it as root 1. All possible centroid/minimum-root labelings are among the three charts above, so the fixed-prime reduction applies without assuming the original complex coordinates were algebraic.

## 3. Exact modular certificate

For each chart, permutations are used only among tail roots having equal multiplicity. This gives the complete canonical witness counts
\[
371,\quad151,\quad151,
\]
for a total of 673 assignments. No order-15 witness exclusion is needed because no root has multiplicity 15.

For every one of the 673 systems, the four rational equations are cleared of denominators (the denominators are units modulo 19) and reduced to \(\mathbb F_{19}\). Integer content is not removed during reduction. The reduced Gröbner basis in graded lexicographic order contains a nonzero constant in every case; hence every ideal is the unit ideal.

The computation has an independent second formulation. It builds the elementary symmetric equations by inserting each root difference one at a time, explicitly enumerates the stabilizer orbits, and uses graded lexicographic order. It also checks the Hasse/root-difference identity against direct polynomial expansion at the six distinct roots
\[
(0,1,2,3,4,-6).
\]
The independent audit reproduces all 673 unit ideals over the same \(\mathbb F_{19}\).

Reproduce from the repository root:
~~~sh
python -m unittest discover -s research/casas-alvero -p "test_degree20_six_root_balanced_333335.py" -v
python research/casas-alvero/degree20_six_root_balanced_333335.py
python research/casas-alvero/degree20_six_root_common_prime.py --partition 3,3,3,3,3,5 --primes 19
~~~

## 4. Boundary

The certificate excludes exactly the profile \((5,3,3,3,3,3)\). It does not exclude any other six-root multiplicity profile, does not settle degree 20, and does not address polynomials with seven or more distinct roots. The Gröbner calculations are exact and reproducible but are not yet Lean-checked Buchberger certificates; the valuation-transfer argument should still receive independent formal review.
