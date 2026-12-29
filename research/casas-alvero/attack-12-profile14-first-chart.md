# Attack 12 — exact six-root chart exclusion for \(14+2+1+1+1+1\)

**Result:** the chart \\(1,1,1,1,2,14\\) is excluded by 776 exact modular unit-ideal certificates. A second chart, \\(14,2,1,1,1,1\\), is excluded separately in [Attack 13](attack-13-profile14-centroid14-chart.md). The remaining five charts of this profile are not covered here. This is not a complete six-root exclusion, a degree-20 proof, or a solution of the unrestricted Casas–Alvero conjecture.

## 1. The chart

The ordered chart is
\[
(m_0,m_1,m_2,m_3,m_4,m_5)=(1,1,1,1,2,14).
\]
The centroid root is \(\alpha_0=0\), and \(\alpha_1=1\) is a nonzero root of minimum \(p\)-adic valuation. Write the remaining roots as \(x,y,z,w\), with multiplicities \(1,1,2,14\), respectively. The centroid equation gives
\[
1+x+y+2z+14w=0,
\qquad
w=-\frac{1+x+y+2z}{14}.
\]
For each prime \(p>20\), the denominator 14 is invertible in \(\mathbb Z_p\).

## 2. The four exact equations

For each root \(\alpha_j\), let \(\Delta_j\) contain \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for every \(\ell\ne j\). The expansion
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell}
\]
shows that \(H^{[k]}f(\alpha_j)=e_{20-k}(\Delta_j)\) whenever \(k\ge m_j\). All six multiplicities in this chart are at most 14, so this applies to \(k=18,17,16,15\) at every root.

Choose a witness index \(j_k\in\{0,\ldots,5\}\) for each of those four Hasse orders. After eliminating \(w\), the corresponding four necessary equations are
\[
e_2(\Delta_{j_{18}})=e_3(\Delta_{j_{17}})
=e_4(\Delta_{j_{16}})=e_5(\Delta_{j_{15}})=0
\]
in \(\mathbb Q[x,y,z]\).

## 3. Exact modular certificates

The script degree20_six_root_profile14_chart.py calls the shared exact root-difference construction from degree20_six_root_profile15.py. For every canonical witness assignment it clears rational denominators, takes primitive integer equations, reduces modulo a prime \(p>20\), and computes an exact Gröbner basis over \(\mathbb F_p\).

The full independent local run checked all 776 assignments:
- 763 systems have unit-ideal certificates modulo \(101\);
- the remaining 13 have unit-ideal certificates modulo \(103\);
- no system remains unresolved.

These are exact finite-field computations, not floating-point tests. Since a hypothetical characteristic-zero solution with the chosen minimum-valuation normalization would reduce to a common zero in the corresponding residue field, a unit ideal excludes that assignment. The chart is therefore impossible.

Reproduce the complete calculation from the repository root:
~~~sh
python -m pip install sympy==1.14.0
python research/casas-alvero/degree20_six_root_profile14_chart.py --output degree20_profile14_chart_certificates.json
~~~

The JSON output records the witness assignment and chosen certificate prime for every case. A successful run must report 776 unit-ideal certificates and zero unresolved systems.

## 4. Scope

This excludes only the chart \((1,1,1,1,2,14)\) within the unordered profile \(14+2+1+1+1+1\). Together with Attack 13, two of the seven charts are excluded; five remain. The all-profile reduction is tracked separately in attack-11-six-root-all-profiles.md; it enumerates 90 profiles and 1,038 charts but does not certify all of them. Seven-or-more-root degree-20 cases remain open, and this work does not solve the unrestricted conjecture.
