# Attack 14 — third exact chart exclusion for \(14+2+1+1+1+1\)

**Result:** the chart \((1,14,1,1,1,2)\) is excluded by 371 exact modular unit-ideal certificates. Four charts of this multiplicity profile remain open after this result.

## 1. Chart and centroid equation

Translate the centroid root of multiplicity 1 to \(0\). Normalize a nonzero root of minimum \(p\)-adic valuation and multiplicity 14 to \(1\). The remaining roots have multiplicities \(1,1,1,2\), so
\[
(0,1,x,y,z,w),\qquad
1+14+x+y+z+2w=0.
\]
Thus
\[
w=-\frac{15+x+y+z}{2}.
\]
The denominator 2 is invertible for every certification prime \(p>20\).

## 2. Exact certificate result

At each root, the expansion in powers of \(T\) converts the Hasse conditions of orders \(18,17,16,15\) into the root-difference symmetric equations \(e_2,e_3,e_4,e_5=0\). The shared chart runner enumerates all 371 canonical witness assignments and computes exact Gröbner bases over finite fields.

The local exact run gives:
- 365 unit-ideal certificates modulo \(101\);
- 6 unit-ideal certificates modulo \(103\);
- zero unresolved assignments.

Reproduce the audit:
~~~sh
python research/casas-alvero/degree20_six_root_profile14_chart.py \
  --chart 1,14,1,1,1,2 \
  --output degree20_profile14_chart_3_certificates.json
~~~

The GitHub Actions workflow runs this chart together with the first two charts and uploads the certificate tables.

## 3. Scope

Attacks 12–14 now exclude three of the seven charts of the profile \(14+2+1+1+1+1\), with 1,518 witness systems certified in total. The remaining charts are \((2,1,1,1,1,14)\), \((2,14,1,1,1,1)\), \((14,1,1,1,1,2)\), and \((14,2,1,1,1,1)\). No exclusion of the full multiplicity profile or of degree 20 is claimed.
