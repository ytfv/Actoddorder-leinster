# Degree 20, M=5: exclude p=19 mask 15566 by a p=17 obstruction

**Result.** The r=6 witness mask
\[
J=15566=\{6,7,8,11,12,15,16,17,18\}
\]
is excluded, conditional on the existing p=19 common-root phase certificate. All 16 p=17 residue branches are checked exactly. This excludes one mask only; it is not an M=5 or degree-20 proof.

## Upstream data and scope

This calculation does not redo the r=5 lift. It uses three existing branch artifacts:

- **degree20_m5_p19_p17_census.json** (blob a319366f3c4e839f594ccd56725d0f07826198c6) records {J:15566,r:6}, p=5 compatibility, and the p=17 survivor lists. Of the six oriented p=17 records (triple, exterior+, exterior−, cube, double+, double−), only triple contains this mask.
- **degree20_m5_crossprime_first_census.js** (blob 099670b2973bb3b3f491a7c4f7a5a5da682b690e) encodes the compatible triple record as roots {0,1} with centroid 1.
- **degree20_m5_r6_p19_e2_phase_checkpoint.json** (blob 053df84e993defc2297bae8f991406902d02201f) contains the surviving second-order p=19 phase record for this mask. Its free indices are \(F=\{5,9,10,13,14\}\), and its assigned phases are
  \[
  (\lambda_5,\lambda_{10},\lambda_{13},\lambda_{14})=(1,0,0,1),
  \]
  with index 9 not constrained by that phase record. The residual phase polynomial, in ascending coefficient order, is
  \[
  H(T)=13+T+5T^{14}\in\mathbb F_{19}[T].
  \]

The verifier independently checks the displayed factorization and all p=17 arithmetic. It consumes the p=19 phase projection and p=17 census classification as exact upstream inputs; it does not regenerate the global p=19 phase census.

## 1. The p=19 phase identity

Over \(\mathbb F_{19}\),
\[
\begin{aligned}
H(T)=5(T-1)&(T^3-T^2+8T+7)\\
&\cdot(T^5+2T^3+7T^2-T-2)\\
&\cdot(T^5+2T^4-7T^3+T+1).
\end{aligned}
\]
In particular,
\[
H(1)=0,\qquad H'(1)=1+70=71\equiv14\pmod{19},
\]
so phase 1 is a simple residual root. In the checkpoint's root-phase convention, phase 1 is the scalar root vector \((1,0,\ldots,0)\). Both witnesses \(y_5,y_{14}\) have this phase. The local normalized root equation is common to these witnesses; by the simple-root uniqueness part of Hensel's lemma, two roots with this same simple residual phase have the same actual lift. Thus
\[
y_5=y_{14}=:\alpha.
\]
This uses the common normalized root equation and simplicity of the phase-1 root; equality is not inferred merely from equal residues.

For the p=17 calculation we do **not** assume that the phase-zero entries at 10 and 13 force exact zero witnesses. We include both possible residues at those indices below.

## 2. The only compatible p=17 root shape

The p=19/p=17 census says the only compatible p=17 record for \(J=15566\) is triple. That record has root set \(\{0,1\}\), with centroid 1. Thus every witness reduces to either 0 or 1 modulo 17, and all marked positions in \(J\) have witness residue 1:
\[
(y_6,y_7,y_8,y_{11},y_{12},y_{15},y_{16},y_{17},y_{18})
\equiv(1,1,1,1,1,1,1,1,1)\pmod{17}.
\]
The unmarked positions are \(F=\{5,9,10,13,14\}\). Since \(y_5=y_{14}\), their common residue is one value \(u\in\{0,1\}\). The other three residues are independent:
\[
y_9\equiv v_9,\quad y_{10}\equiv v_{10},\quad y_{13}\equiv v_{13},
\qquad v_9,v_{10},v_{13}\in\{0,1\}.
\]
There are exactly \(2^4=16\) branches. No other p=17 root-shape branch is compatible with this mask, by the exact survivor-list comparison in the census.

## 3. A necessary p=17 coefficient equation

The normalization is
\[
f(X)=\sum_{i=0}^{20}\binom{20}{i}b_iX^i,\qquad
b_0=\cdots=b_4=0,\quad b_{19}=-1,\quad b_{20}=1.
\]
The centroid root gives \(f(1)=0\). Since \(17\in J\), the order-17 Hasse derivative has the same witness 1, so \(f^{[17]}(1)=0\). Also,
\[
f(1)=\sum_{i=5}^{20}\binom{20}{i}b_i,\qquad
\frac{f^{[17]}(1)}{\binom{20}{17}}
=\sum_{i=17}^{20}\binom{3}{i-17}b_i,
\]
using
\[
\binom{i}{17}\binom{20}{i}
=\binom{20}{17}\binom{3}{i-17}.
\]
Subtracting these two exact characteristic-zero equalities and dividing by 17 gives
\[
\sum_{i=5}^{20}W_ib_i=0,\qquad
W_i:=\frac{\binom{20}{i}-\binom{3}{i-17}}{17},
\]
where \(\binom{3}{i-17}=0\) for \(i<17\). Every \(W_i\) is an integer: Lucas' theorem gives
\(\binom{20}{i}\equiv\binom{3}{i-17}\pmod{17}\).

The exact coefficient vector modulo 17 is
\[
(W_5,\ldots,W_{20})=(11,2,4,15,3,5,3,15,4,2,11,13,16,11,1,0).
\]
The normalized coefficients are integral in the p-adic model, so this exact equality may be reduced modulo 17.

## 4. Exhaustion of all 16 branches

For each \((u,v_9,v_{10},v_{13})\in\{0,1\}^4\), set
\[
y_5=y_{14}=u,\quad y_9=v_9,\quad
y_{10}=v_{10},\quad y_{13}=v_{13},
\]
set the nine marked witnesses to 1, and descend from \(b_{20}=1,b_{19}=-1\) by
\[
b_i=-\sum_{j=i+1}^{20}\binom{20-i}{j-i}b_jy_i^{j-i}
\pmod{17},\qquad i=18,17,\ldots,5.
\]
The final obstruction \(\sum W_ib_i\) is:

| \(u\) | \(v_9\) | \((v_{10},v_{13})=(0,0)\) | (0,1) | (1,0) | (1,1) |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 5 | 6 | 11 | 10 |
| 0 | 1 | 15 | 2 | 16 | 14 |
| 1 | 0 | 16 | 2 | 16 | 16 |
| 1 | 1 | 1 | 11 | 1 | 10 |

Every entry is nonzero in \(\mathbb F_{17}\). Hence none of the 16 residue assignments can satisfy the necessary exact coefficient equation. This excludes mask \(J=15566\), subject to the stated upstream p=19 phase-to-lift and p-adic integrality inputs.

## Reproduction

Run:

~~~sh
python3 degree20_m5_r6_mask15566_crossprime_identity_20261229.py
~~~

The script uses only the Python standard library. It verifies the factorization of \(H\), its simple-root derivative, the mask/index decoding, exact divisibility defining every \(W_i\), and all 16 descending coefficient recurrences. It prints the full \(b_5,\ldots,b_{20}\) vectors and obstruction values.

## Exact remaining dependency

This closes the individual mask conditional on the existing p=19 r=6 phase projection being a valid common-root phase certificate: specifically, its claim that phase 1 is the common normalized root phase for both \(y_5\) and \(y_{14}\), and that \(H\) governs the same normalized root equation. The new script independently checks the displayed algebra and every p=17 branch, but it does not reconstruct the complete 172-record p=19 E1 / 160-record E2 phase projection from the original Newton-polygon equations. That upstream derivation is the precise audit gap. No claim is made here that all M=5 masks, any lower-multiplicity stratum, or degree 20 as a whole is settled.
