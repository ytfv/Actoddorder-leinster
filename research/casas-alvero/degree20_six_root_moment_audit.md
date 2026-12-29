# Independent moment audit for the last six-root profile

**Scope:** this is an exact equation-construction and symmetry audit. It is not itself a proof that the six-root witness systems are empty.

The current conditional six-root reduction leaves the multiplicity profile
\[
(1,1,2,5,5,6).
\]
The simple centroid root is translated to \(0\), the other simple root is scaled to \(1\), and the weighted-centroid relation eliminates the final root:
\[
(a_0,\ldots,a_5)=(0,1,u,v,w,z),\qquad
z=-\frac{1+2u+5v+5w}{6}.
\]

## Moment form of the witness equations

Define weighted moments
\[
\mu_r=\sum_{j=0}^5m_ja_j^r,\qquad
(m_0,\ldots,m_5)=(1,1,2,5,5,6).
\]
The centroid normalization gives \(\mu_0=20\) and \(\mu_1=0\). For a proposed witness root \(t=a_j\), let \(\Delta_j\) contain \(m_\ell\) copies of \(t-a_\ell\) for each \(\ell\ne j\). Its power sums satisfy
\[
p_r(t)=\sum_{\ell\ne j}m_\ell(t-a_\ell)^r
=\sum_{s=0}^r(-1)^s\binom rs t^{r-s}\mu_s.
\]
Newton's identities recover the elementary symmetric functions:
\[
q e_q(t)=\sum_{r=1}^q(-1)^{r-1}e_{q-r}(t)p_r(t),\qquad e_0=1.
\]
Since \(H^{[20-q]}f(t)=e_q(t)\), the four necessary conditions can be represented by the following integer polynomials. Each displayed expression is the indicated nonzero scalar multiple of the actual Hasse evaluation:
\[
\begin{aligned}
2H^{[18]}f(t)&=380t^2-\mu_2,\\
3H^{[17]}f(t)&=3420t^3-27\mu_2t-\mu_3,\\
24H^{[16]}f(t)&=3\mu_2^2-1836\mu_2t^2-136\mu_3t-6\mu_4+116280t^4,\\
30H^{[15]}f(t)&=60\mu_2^2t+5\mu_2\mu_3-12240\mu_2t^3\\
&\quad-1360\mu_3t^2-120\mu_4t-6\mu_5+465120t^5.
\end{aligned}
\]
The scalar factors are nonzero in characteristic zero, so replacing the direct Hasse generators by these moment generators does not change any ideal over \(\mathbb Q\). The exact scan is implemented in `degree20_six_root_groebner_moment.py`; its generators are these lower-degree moment polynomials rather than the expanded direct Hasse evaluations. The independent audit script proves their generator-by-generator equivalence. The scan uses graded reverse lexicographic order; being the unit ideal is independent of monomial order.

The script degree20_six_root_moment_audit.py constructs the direct Hasse evaluations from the expanded polynomial and independently constructs the moment equations from Newton identities. It checks all \(6\times4=24\) polynomial identities exactly over \(\mathbb Q[u,v,w]\). It also verifies the variable-swap symmetry of the two roots of multiplicity \(5\).

## Witness-orbit count

There are \(6^4=1296\) labelled choices of witnesses for orders \(18,17,16,15\). Swapping the two multiplicity-\(5\) roots acts on these tuples. Exactly \(4^4=256\) tuples are fixed (none of the four witness slots uses either swapped root), so the number of orbits is
\[
\frac{1296+256}{2}=776.
\]
The exact Gröbner script degree20_six_root_groebner_exclusion.py checks one representative from each orbit. The independent audit verifies the group-action count and checks the required polynomial symmetry under \(v\leftrightarrow w\).

## Reproducibility and limitations

Run:
~~~sh
python research/casas-alvero/degree20_six_root_moment_audit.py
python research/casas-alvero/degree20_six_root_groebner_moment.py --shard 0 --shards 16
~~~
The first command is a fast equation-generation audit. The second is one sixteenth of the exact rational Gröbner scan; the dedicated workflow runs all sixteen shards.

Even a successful four-shard scan excludes only the profile \((1,1,2,5,5,6)\) within the stated normal form. Its use for all degree-20 six-root candidates still depends on the upstream p-adic residue-fibre reductions and the proposed global root-multiplicity bound \(M\le6\). Those characteristic-zero transfer and multiplicity-bound inputs are not formalized by this audit. The unrestricted Casas–Alvero conjecture is not claimed solved.
