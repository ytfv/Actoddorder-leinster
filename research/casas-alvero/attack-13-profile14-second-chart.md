# Attack 13 — second exact chart exclusion for \(14+2+1+1+1+1\)

**Result:** the second centroid/normalization chart for the six-root profile \(14+2+1+1+1+1\) is also excluded by exact modular unit-ideal certificates. The chart is \((1,2,1,1,1,14)\) and has 371 canonical witness assignments. Four charts of this multiplicity profile remain open after also accounting for Attack 14.

## 1. Chart and centroid equation

Translate the centroid root of multiplicity 1 to \(0\). Normalize a nonzero root of minimum \(p\)-adic valuation and multiplicity 2 to \(1\). The remaining four roots have multiplicities \(1,1,1,14\), and the six-root coordinates are
\[
(0,1,x,y,z,w).
\]
The centroid equation is
\[
2+x+y+z+14w=0,
\qquad
w=-\frac{2+x+y+z}{14}.
\]
For every certification prime \(p>20\), the denominator 14 is invertible.

## 2. Exact certificate result

The four Hasse orders \(18,17,16,15\) again translate to the root-difference equations \(e_2,e_3,e_4,e_5=0\), with one witness root chosen for each order. The shared exact modular audit enumerates all 371 canonical assignments and checks their ideals over finite fields.

The local exact run gives:
- 365 unit-ideal certificates modulo \(101\);
- 6 unit-ideal certificates modulo \(103\);
- zero unresolved assignments.

Reproduce this chart with:
~~~sh
python research/casas-alvero/degree20_six_root_profile14_chart.py \
  --chart 1,2,1,1,1,14 \
  --output degree20_profile14_chart_2_certificates.json
~~~

The GitHub Actions workflow runs this audit as well as the first chart \((1,1,1,1,2,14)\) and uploads both JSON certificate tables.

## 3. Scope

Together with Attacks 12 and 14, this excludes three of the seven charts of the profile \\((14+2+1+1+1+1)\\), covering 1,298 witness systems in total (776 + 371 + 151). Four charts remain unexcluded. No conclusion for the entire six-root profile, all six-root profiles, degree 20, or the unrestricted Casas–Alvero conjecture is claimed.
