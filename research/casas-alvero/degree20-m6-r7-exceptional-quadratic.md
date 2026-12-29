# Degree 20, multiplicity six: audit of the exceptional first-unit-index-seven case

**Status:** exact coefficient and residue census, with one valid first-slope consequence. This does not eliminate any p=5 label pattern or exclude the case.

## 1. The exceptional case

The exact (19^2, 5) sieve for a root of multiplicity six leaves 347 witness-pattern sets. There are 80 with first unit index \(r=7\). For 79, the lowest homogeneous part of the centroid equation is linear. The unique exception is
\[
J=(6,7,8,9,10,11,12,13,14).
\]
Its free witness variables are \(y_{15},y_{16},y_{17},y_{18}\), and its lowest homogeneous part has degree two.

The accompanying Python script reconstructs the 80-case census, builds the sparse centroid polynomial, and checks its expansion at deterministic points against direct witness recursion.

## 2. The first-slope calculation

For \(r=7\), the first Newton slope is \(1/(19-r)=1/12\). The nonzero first-scale witness residues lie in \(\mu_{12}\), while a zero first-scale residue means the corresponding witness lies in the higher-valuation cluster. The Newton polygon puts the selected multiplicity-six root and at most one further root in that cluster.

The exact first nonzero homogeneous part of the centroid equation modulo 19 is
\[
Q_2=y_{17}^2+17y_{17}y_{18}
   =y_{17}(y_{17}+17y_{18}).
\]
If the first-scale residue of \(y_{17}\) were nonzero, the equation would force the first-scale residue of \(y_{18}\) to be nonzero and
\[
y_{17}/y_{18}=-17=2\pmod {19}.
\]
But \(2^{12}=11\ne1\pmod {19}\), so \(2\notin\mu_{12}\). Therefore the valid conclusion is:
\[
\boxed{\text{the order-17 witness has zero first-scale residue.}}
\]

This does **not** say that its characteristic-zero witness is the selected root \(0\). It may be the additional inner root \(\omega\). A single witness in the inner cluster imposes no restriction on its p=5 label.

## 3. Why the tempting next step is not yet valid

If one formally sets \(y_{17}=0\) in the sparse polynomial, its next homogeneous part is
\[
Q_3=y_{16}^3+16y_{16}^2y_{18}.
\]
After also formally setting \(y_{16}=0\), the next part is
\[
Q_4=16y_{15}^4+12y_{15}^3y_{18}.
\]
The coefficients are exactly verified by the script. However, these are **formal specialisations**, not consequences for a hypothetical counterexample: a zero first-scale residue can be the nonzero inner root \(\omega\), and the terms involving \(\omega\) must be retained in a higher-scale lift. Simply substituting \(y_{17}=0\) and proceeding to \(Q_3\) would discard that branch.

## 4. Exact p=5 label census

The exact p=5 recursion and the condition \(s_k=c_0\) for \(k\in J\) leave eight possibilities for \((s_{15},s_{16},s_{17},s_{18})\):
\[
\begin{gathered}
(0,0,0,0),\ (0,0,1,1),\ (0,1,0,-1),\ (0,1,-1,0),\\
(0,1,-1,1),\ (0,1,-1,-1),\ (0,-1,0,0),\ (0,-1,1,1).
\end{gathered}
\]
Since only the order-17 witness has been shown to lie in the inner cluster, none of these eight patterns is removed by the current calculation.

## 5. Reproduction

From the repository root:
\`\`\`sh
python3 research/casas-alvero/degree20_m6_r7_exceptional_quadratic.py
python -m unittest -v research/casas-alvero/test_degree20_m6_r7_exceptional_quadratic.py
\`\`\`

The script checks the complete r=7 count, the unique nonlinear case, all three coefficient expressions (with the latter two marked as formal specialisations), and the eight p=5 labels.

## 6. Remaining task

The next meaningful step is a genuine higher-scale analysis of the inner root \(\omega\), retaining its nonzero valuation rather than setting it to zero. This note leaves all eight p=5 label patterns alive. The other 79 r=7 cases, every r=8 through 14 case, multiplicity at most five, and the independent audit of the external degree-20 multiplicity bound also remain open. No degree-20 or general Casas–Alvero proof is claimed.
