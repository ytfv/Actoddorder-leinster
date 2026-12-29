# Attack 14 — exclude the centroid-multiplicity-14 chart of the degree-20 six-root profile

**Result:** the chart \\(14,2,1,1,1,1\\) is excluded by 151 exact Gröbner unit-ideal certificates. This is the third chart excluded within the unordered multiplicity profile \\(14+2+1+1+1+1\\); it is not a complete exclusion of that profile, of all six-root cases, or of degree 20.

## 1. Normalized chart

Let the six distinct roots have multiplicities \\(14,2,1,1,1,1\\), with the centroid root first. The order-19 Hasse derivative is linear, so the Casas–Alvero property forces its unique root—the weighted centroid—to be one of the roots. Translate this root to zero. Choose a nonzero root of minimum \\(p\\)-adic valuation and scale it to one; in this chart its multiplicity is two.

Write the roots as
\\[
(0,1,x,y,z,w),\\qquad (m_0,m_1,m_2,m_3,m_4,m_5)=(14,2,1,1,1,1).
\\]
The centroid equation is
\\[
2+x+y+z+w=0,
\\qquad w=-2-x-y-z.
\\]
The denominator is a unit at every certification prime, and the valuation normalization makes every coordinate integral.

## 2. The four necessary Hasse equations

For root \\(\\alpha_j\\), let \\(\\Delta_j\\) be the multiset containing \\(m_\\ell\\) copies of \\(\\alpha_j-\\alpha_\\ell\\) for every \\(\\ell\\ne j\\). The local expansion
\\[
f(\\alpha_j+T)=T^{m_j}\\prod_{\\ell\\ne j}
(\\alpha_j-\\alpha_\\ell+T)^{m_\\ell}
\\]
gives
\\[
H^{[k]}f(\\alpha_j)=e_{20-k}(\\Delta_j)
\\quad\\text{for } k\\ge m_j.
\\]
Here every multiplicity is at most 14, so this identity applies at every root for orders \\(18,17,16,15\\). A hypothetical Casas–Alvero polynomial therefore yields a witness assignment
\\[
e_2(\\Delta_{j_{18}})=
e_3(\\Delta_{j_{17}})=
e_4(\\Delta_{j_{16}})=
e_5(\\Delta_{j_{15}})=0.
\\]
The four witness roots are independent; no common-witness assumption is made.

## 3. Exhaustive witness assignments and exact certificates

The four remaining roots are all simple, so their labels may be permuted by \\(S_4\\), while the centroid and valuation-minimal roots remain fixed. The complete set of \\(6^4=1296\\) labelled witness assignments has exactly 151 orbits. The script's orbit representatives were cross-checked against an independent first-occurrence canonicalization of all 1296 assignments.

For every one of the 151 representatives, the four rational equations are cleared of denominators and integer content, then reduced modulo a prime greater than 20. SymPy 1.14.0 computes an exact Gröbner basis over the finite field. The complete local run gives:

| Certification prime | Unit ideals |
|---:|---:|
| 101 | 150 |
| 103 | 1 |
| **Total** | **151** |

No assignment remains unresolved. A direct integer expansion at the distinct centroid-normalized roots \\((0,1,2,3,4,-11)\\) separately checks all 24 root/order instances of the Hasse/root-difference identity against the encoded elementary-symmetric equations.

The reproducible driver is `degree20_six_root_profile14_centroid14_chart.py`; its JSON output records every witness assignment and its certifying prime. Re-run from the repository root:

```sh
python -m pip install sympy==1.14.0
python research/casas-alvero/degree20_six_root_profile14_centroid14_chart.py --output degree20_profile14_centroid14_chart_certificates.json
python -m unittest discover -s research/casas-alvero -p 'test_degree20_six_root_profile14_centroid14_chart.py' -v
```

The unit-ideal certificates are exact finite-field calculations. Under the stated minimum-valuation normalization, a hypothetical characteristic-zero solution would give an integral common zero and hence a common zero after reduction (possibly over an algebraic residue-field extension). A unit ideal over the base finite field remains the unit ideal over its algebraic closure, so each assignment is excluded.

## 4. Scope and next frontier

This excludes only the chart with centroid multiplicity 14 and normalized minimum-valuation-root multiplicity 2. The profile \\(14+2+1+1+1+1\\) has seven distinct valuation/centroid charts in total. Attack 12 excludes \\((1,1,1,1,2,14)\\), and Attack 13 excludes \\((1,2,1,1,1,14)\\). With this chart, three of the seven charts are excluded; four remain. This computation does not assume the unverified global multiplicity-six bound, since the profile itself has multiplicities at most 14.

The next task is to run the same exact certificate engine on the remaining four charts of this profile, then move to the other 89 six-root multiplicity partitions. Profiles with seven or more distinct roots and the unrestricted degree-20 case remain open.
