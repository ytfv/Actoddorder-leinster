# Degree 20, multiplicity profile (1,1,2,5,5,6): p=5/p=19 label census

**Status:** exact finite enumeration of the first p=5/p=19 witness-label constraints after the cross-prime sieve. It leaves 40 possible centroid-witness sets \(J\); it is not an exclusion.

The input is the cross-prime result:
\[
18\in J,\qquad 10,11\notin J,
\]
and the p=5 witness residues at orders 16, 17, 18 are all 0. The p=5 root partition has centroid in its weight-10 block, so \(c_0=0\). The earlier \(m<10\) p=5 conditions give \(s_{15}=0\) and \(s_{10}\ne0\).

The checker uses the coefficient recursion
\[
b_k=-\sum_{i>k}\binom{20-k}{i-k}b_i s_k^{i-k}
\]
and the p=5 label equation (the specialization of equation (8) in the degree-20 preprint, with \(m=6,c_0=0\)):
\[
1+3b_{16}+b_{17}+b_{18}
-\sum_{i=6}^{9}\frac{\binom{20}{i}}5b_i s_{10}^{10-i}=0
\quad(\bmod 5).
\]
It then enumerates all \(J\subseteq\{6,\ldots,18\}\) satisfying the p=19 condition
\[
E_0(J)=-1+\sum_{i=6}^{18}\frac{\binom{20}{i}}{19}B_i(J)=0
\quad(\bmod 19),
\]
where \(B_i(J)\) is obtained from the same recursion with witness values 1 on \(J\) and 0 off \(J\).

Exact counts:
- 2,368 p=5 labels satisfy the p=5 equation and the cross-prime forced residues.
- These give 144 distinct zero-position masks.
- 53 p=19 sets satisfy \(E_0=0\) and the forced in/out conditions.
- 40 of those sets are compatible with at least one p=5 label.
- 22 of the 40 contain 17.

The 40 surviving sets are printed by the script. This is the current finite p=5/p=19 frontier for the last six-root profile. The next step is to impose the higher-order p=17 lift conditions on these 40 cases.

The p=5/p=19 equations follow the setup in Section 5.1 of [arXiv:2612.04894](https://arxiv.org/abs/2612.04894).

Run:
```bash
python3 research/casas-alvero/degree20_six_root_m6_p5_p19_label_census.py
```
