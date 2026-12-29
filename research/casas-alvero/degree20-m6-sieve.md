# Degree 20, multiplicity six: first two-prime sieve

**Status:** exact necessary-condition computation, independently reproduced in Python; not a proof that multiplicity six is impossible.

## Input and mathematical conditions

Assume a hypothetical degree-20 CA polynomial has a root of multiplicity exactly six. Translate it to zero and use the binomial basis
\[
f(x)=\sum_{i=6}^{20}\binom{20}{i}b_i x^i,\qquad b_{20}=1.
\]
At 19, normalise the centroid (the order-19 witness) to 1. Let \(J\subseteq\{6,\ldots,18\}\) be the orders whose witnesses are this centroid; for orders outside \(J\), the witnesses reduce to zero modulo 19.

The centroid equation \(f(1)/19=0\), evaluated at zero values of all free witnesses, gives the necessary congruence
\[
\sum_{i=6}^{20}\binom{20}{i}B_i\equiv0\pmod{19^2},
\]
where \(B_i\) are computed by the exact witness recursion with \(y_i=1\) on \(J\) and \(y_i=0\) off \(J\). This leaves 494 subsets \(J\).

At 5, the reduction is
\[
\bar f=x^{10}(x-1)^5(x+1)^5.
\]
Thus each witness label \(s_i\) is in \(\{0,1,-1\}\), the centroid residue \(c_0\) is in \(\{0,1\}\), \(s_{10}\ne0\), and \(s_{15}=0\). The exact downward recursion modulo 5, together with \(b_{10}=-1\), \(b_{15}=0\), and the first divided centroid equation (the label equation), leaves 137,522 labels. A set \(J\) is compatible only if some such label has \(s_i=c_0\) for every \(i\in J\).

## Exact output

The script 'degree20_multiplicity_sieve.py' gives:

| multiplicity lower bound m | 19-adic sets | 5-adic labels | sets surviving compatibility |
|---:|---:|---:|---:|
| 6 | 494 | 137,522 | **347** |
| 7 | 226 | 47,319 | 153 |
| 8 | 119 | 15,471 | 72 |

The m=7 and m=8 rows reproduce the published control counts in Jandhyala's v1 preprint (December 2026). The m=6 run was performed with the same formulas and exact integer arithmetic.

For m=6, the 347 surviving sets have first unit index counts:
\[
\begin{array}{c|rrrrrrrrr}
r&6&7&8&9&10&11&12&13&14\\\hline
\#&182&80&49&16&11&4&3&1&1.
\end{array}
\]
All 182 sets with first unit index 6 have \(r=\min J=6\).

## What this does and does not prove

It proves that any hypothetical degree-20 counterexample with a root of multiplicity six must lie in one of these 347 exact witness-pattern cases, assuming the p-adic normalisations and reductions stated above. It does **not** eliminate those cases. The m=7 paper's later Newton-polygon and lifting arguments cannot simply be copied: with m=r=6 the first scaled polynomial is especially simple, proportional to \(1-z^{13}\), but the number of compatible witness patterns increases.

The immediate next attack is the r=6 block: use the simple 13th-root structure of the scaled polynomial at 19, together with the 5-adic labels, to run the lowest-form test on the 182 surviving sets. Then treat r=7,...,14, using the 17-adic reduction where the centroid pattern makes it available. Every branch must be certified; no surviving case may be silently discarded.

## Reproduction

\`\`\`sh
python3 research/casas-alvero/degree20_multiplicity_sieve.py --m 6 --json m6_survivors.json
python3 research/casas-alvero/degree20_multiplicity_sieve.py --m 7 --check-control
python3 research/casas-alvero/degree20_multiplicity_sieve.py --m 8 --check-control
\`\`\`

The first command writes all 347 surviving \((J,r)\) pairs. The control commands assert the published m=7 and m=8 counts. The current execution environment does not have python-flint, Singular or SageMath, so this first sieve deliberately uses only the Python standard library.
