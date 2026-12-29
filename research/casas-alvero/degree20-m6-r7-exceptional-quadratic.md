# Degree 20, multiplicity six: the exceptional first-unit-index-seven case

**Status:** exact necessary-condition reduction for one of the 80 cases in the multiplicity-six two-prime sieve. It removes four of eight p=5 witness-label patterns. It does not exclude the case, the full multiplicity-six branch, degree 20, or the unrestricted conjecture.

## 1. The exceptional case

The exact (19^2, 5) sieve for a root of multiplicity six leaves 347 witness-pattern sets. There are 80 with first unit index \(r=7\). For 79, the lowest homogeneous part of the centroid equation is linear. There is exactly one exception:
\[
J=(6,7,8,9,10,11,12,13,14).
\]
Its free witness variables are \(y_{15},y_{16},y_{17},y_{18}\), and the lowest homogeneous part has degree two.

The script degree20_m6_r7_exceptional_quadratic.py reconstructs the 80-case census from the repository's exact sieve, builds the sparse centroid polynomial, and checks its expansion at deterministic points against direct witness recursion.

## 2. First-slope root cluster

For \(r=7\), the first Newton slope is \(1/(19-r)=1/12\). The nonzero first-scale witness residues lie in \(\mu_{12}\), the twelfth roots of unity in \(\overline{\mathbb F}_{19}\). A zero first-scale residue places the corresponding witness in the higher-valuation cluster.

The Newton polygon has a zero-residue cluster of total multiplicity \(r=7\). The selected characteristic-zero root already has multiplicity six, so this cluster contains at most one further root counted with multiplicity. In particular, it has at most two distinct characteristic-zero roots. This is the cluster-count input used below; it is separate from the finite-field computation.

## 3. Three successive initial forms

Write the centroid equation as \(E(y_{15},y_{16},y_{17},y_{18})=0\), with coefficients reduced modulo 19. The exact first nonzero homogeneous part is
\[
Q_2=y_{17}^2+17y_{17}y_{18}
   =y_{17}(y_{17}+17y_{18}).
\]
If \(y_{17}\ne0\), then \(y_{18}\ne0\) and
\[
y_{17}/y_{18}=-17=2\pmod {19}.
\]
But \(2^{12}=11\ne1\pmod {19}\), so \(2\notin\mu_{12}\). Hence \(y_{17}=0\).

After setting \(y_{17}=0\), the next nonzero homogeneous part is
\[
Q_3=y_{16}^3+16y_{16}^2y_{18}
   =y_{16}^2(y_{16}+16y_{18}).
\]
A nonzero \(y_{16}\) would force \(y_{16}/y_{18}=-16=3\), while
\(3^{12}=11\ne1\pmod {19}\). Thus \(y_{16}=0\).

After also setting \(y_{16}=0\), the next nonzero homogeneous part is
\[
Q_4=16y_{15}^4+12y_{15}^3y_{18}
   =y_{15}^3(16y_{15}+12y_{18}).
\]
A nonzero \(y_{15}\) would force
\[
y_{15}/y_{18}=-12/16=4\pmod {19}.
\]
Since \(4^{12}=7\ne1\pmod {19}\), we obtain \(y_{15}=0\).

Therefore the first-scale reductions of the witnesses for orders \(15,16,17\) all lie in the zero-residue cluster. Since that cluster contains at most two distinct characteristic-zero roots, the three corresponding p=5 labels can take at most two distinct values. The order-18 witness is not included in this cluster conclusion: \(y_{18}\) is not forced to vanish.

## 4. Exact p=5 label filter

The exact p=5 recursion and the condition \(s_k=c_0\) for \(k\in J\) leave these eight possibilities for \((s_{15},s_{16},s_{17},s_{18})\):
\[
\begin{gathered}
(0,0,0,0),\ (0,0,1,1),\ (0,1,0,-1),\ (0,1,-1,0),\\
(0,1,-1,1),\ (0,1,-1,-1),\ (0,-1,0,0),\ (0,-1,1,1).
\end{gathered}
\]
Four have three distinct labels among the first three coordinates and are impossible by the two-root cluster bound. The four remaining patterns are
\[
\boxed{
(0,0,0,0),\quad
(0,0,1,1),\quad
(0,1,0,-1),\quad
(0,-1,0,0).
}
\]
This is a one-way filter: every actual witness assignment must survive it, but surviving label patterns are not asserted to lift.

## 5. Reproduction

From the repository root:
\`\`\`sh
python3 research/casas-alvero/degree20_m6_r7_exceptional_quadratic.py
python3 -m unittest -v research/casas-alvero/test_degree20_m6_r7_exceptional_quadratic.py
\`\`\`

The script uses the existing exact p=19 polynomial builder and p=5 witness-label sieve. It verifies the three homogeneous forms and the complete eight-pattern p=5 census by assertions.

## 6. What remains open

This calculation only treats the unique nonlinear-initial-form case among the 80 \(r=7\) patterns. It leaves four p=5 label patterns for that case, all 79 linear \(r=7\) cases, every \(r=8,\ldots,14\) case, and every multiplicity-five-or-less case. The multiplicity cap \(M\le6\) itself is still conditional on the external, computer-assisted degree-20 preprint and its independent audit. No degree-20 conclusion is claimed.
