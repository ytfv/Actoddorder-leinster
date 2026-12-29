# Attack 15 — fourth exact chart exclusion for \(14+2+1+1+1+1\)

**Result:** the chart \((2,1,1,1,1,14)\) is excluded by 371 exact modular unit-ideal certificates. Three charts of this multiplicity profile remain open after this result.

## 1. Chart and centroid equation

Translate the centroid root of multiplicity 2 to \(0\). Normalize a nonzero root of minimum \(p\)-adic valuation and multiplicity 1 to \(1\). The six roots are
\[
(0,1,x,y,z,w)
\]
with multiplicities \((2,1,1,1,1,14)\). The weighted-centroid relation is
\[
1+x+y+z+14w=0,
\qquad
w=-\frac{1+x+y+z}{14}.
\]
For every certification prime \(p>20\), 14 is invertible.

## 2. Exact certificate result

Because every root multiplicity is at most 14, the four Hasse orders \(18,17,16,15\) are represented at every root by root-difference symmetric functions \(e_2,e_3,e_4,e_5\). Enumerating the canonical witness assignment for each order gives 371 exact polynomial systems.

The local modular Gröbner audit gives:
- 362 unit-ideal certificates modulo \(101\);
- 9 unit-ideal certificates modulo \(103\);
- zero unresolved systems.

Reproduce the result with:
~~~sh
python research/casas-alvero/degree20_six_root_profile14_chart.py \
  --chart 2,1,1,1,1,14 \
  --output degree20_profile14_chart_4_certificates.json
~~~

## 3. Scope

Attacks 12–15 exclude four of the seven charts of this multiplicity profile, covering 1,889 witness systems. The remaining charts are \((2,14,1,1,1,1)\), \((14,1,1,1,1,2)\), and \((14,2,1,1,1,1)\). This is not yet an exclusion of the full profile \(14+2+1+1+1+1\), let alone of degree 20 or the unrestricted conjecture.
