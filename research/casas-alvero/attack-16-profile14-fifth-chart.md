# Attack 16 — fifth exact chart exclusion for \(14+2+1+1+1+1\)

**Result:** the chart \((2,14,1,1,1,1)\) is excluded by 151 exact modular unit-ideal certificates. Two charts remain open.

## 1. Chart and centroid equation

Translate the centroid root of multiplicity 2 to \(0\). Normalize a nonzero root of minimum \(p\)-adic valuation and multiplicity 14 to \(1\). The remaining roots all have multiplicity 1:
\[
(0,1,x,y,z,w),\qquad
14+x+y+z+w=0,
\]
so \(w=-(14+x+y+z)\). No denominator occurs in this chart.

## 2. Exact certificate result

The four high Hasse orders \(18,17,16,15\) again give four root-difference elementary-symmetric equations \(e_2,e_3,e_4,e_5=0\). The canonical assignment enumeration has 151 cases, and exact finite-field Gröbner bases give:
- 150 unit-ideal certificates modulo \(101\);
- 1 unit-ideal certificate modulo \(103\);
- zero unresolved assignments.

Reproduce:
~~~sh
python research/casas-alvero/degree20_six_root_profile14_chart.py \
  --chart 2,14,1,1,1,1 \
  --output degree20_profile14_chart_5_certificates.json
~~~

## 3. Scope

Five of the seven charts in the profile \(14+2+1+1+1+1\) are now excluded, covering 2,040 of 2,562 canonical witness assignments. The remaining charts are \((14,1,1,1,1,2)\) and \((14,2,1,1,1,1)\). This is not yet a complete exclusion of the profile or a degree-20 proof.
