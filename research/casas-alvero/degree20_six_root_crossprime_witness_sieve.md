# Degree 20: cross-prime witness-label sieve for the last six-root profile

**Status:** exact necessary-condition refinement for the remaining profile \((1,1,2,5,5,6)\). It does not yet eliminate that profile.

Write the six characteristic-zero roots as
\[
C,A,B,D,E,F
\]
with multiplicities \(1,1,2,5,5,6\), respectively, and take \(C\) to be the simple centroid root.

The existing p=2, p=5 and p=19 reductions, together with the unique groupings of these multiplicities, give:
- p=2: \(\{D,E,F\}\) has weight 16 and reduces to 0; \(\{C,A,B\}\) has weight 4 and reduces to 1, so \(\bar f=X^{16}(X-1)^4\).
- p=5: \(\{C,A,B,F\}\) has weight 10 and reduces to 0; \(D,E\) are the two weight-5 blocks at 1 and -1, so \(\bar f=X^{10}(X-1)^5(X+1)^5\).
- p=19: \(C\) is the simple centroid block at 1 and the other five roots form the weight-19 block at 0, so \(\bar f=X^{19}(X-1)\).

The p=3 sieve leaves two centroid-compatible labelled patterns for this profile:
1. \(\{C,A\}\) of weight 2 at 0 and \(\{B,D,E,F\}\) of weight 18 at 1.
2. \(\{C,B,F\}\) of weight 9 at 0, \(A\) of weight 1 at 1, and \(\{D,E\}\) of weight 10 at 2.

The raw centroid-linear partition census has one additional p=3 pattern, \((11,9)\) with the centroid in the 11-block. It is discarded before intersecting witness labels: its reduction \(X^{11}(X-1)^9\) has no root of its 11th Hasse derivative, as shown in the p=3 sieve. For p=17, the small-block pattern \((1,1,1)\) cannot be labelled by this multiplicity profile: after accounting for the centroid, it would require two non-centroid labels of multiplicity 1, but only \(A\) has multiplicity 1. A nominal \((1,1,18)\) partition is also impossible by the p=17 large-block theorem (and directly fails Hasse order 18). The two patterns below are therefore the complete surviving Hasse-CA labelled partitions for this profile.

The p=17 analysis leaves two possible patterns:
1. \(\{C,B\}\) of weight 3 at 0 and \(\{A,D,E,F\}\) of weight 17 at 1.
2. \(\{C,D,E,F\}\) of weight 17 at 0, \(B\) of weight 2 at 1, and \(A\) of weight 1 at 15. The last coordinate is forced by the centroid relation \(2\cdot1+1\cdot15=0\pmod {17}\).

For each prime and each derivative order \(k=1,\ldots,19\), the checker computes the Hasse derivative exactly modulo that prime, evaluates it at every residue-block root, and records the original root labels in blocks where it vanishes. The actual characteristic-zero witness of order \(k\) must belong to the intersection of these five label sets.

Three of the four p=3/p=17 pattern combinations are impossible:
- p=3 pattern \((2,18)\) with p=17 pattern \((17,2,1)\): no common label for order 18.
- p=3 pattern \((9,1,10)\) with either p=17 pattern: no common label for orders 10 and 18.

Thus only the first p=3 pattern and first p=17 pattern survive. In that combination the witness-label intersections are
\[
\begin{array}{c|c}
k&\text{possible labels}\hline
1&ABDEF\\
2&BDEF\\
3&ADEF\\
4&DEF\\
5&ABCF\\
6,7,8,9&ABCDEF\\
10&DE\\
11&BDEF\\
12,13,14&ABCDEF\\
15&ABCF\\
16&ABC\\
17&BC\\
18&C\\
19&C
\end{array}
\]
In particular, the p=19 centroid-witness set \(J\) must satisfy
\[
18\in J,\qquad 10,11\notin J.
\]
The p=5 quintuple-root swap leaves these conclusions unchanged.

Run:
```bash
python3 research/casas-alvero/degree20_six_root_crossprime_witness_sieve.py
```
