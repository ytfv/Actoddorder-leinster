# Degree 20, maximum multiplicity five, r=6: mask 1555 nonzero-c0 branch

**Result:** the entire nonzero-c0 outer-phase branch of the centroid-special mask J=1555 is excluded by its exact p=19 second-order equation. The c0=0 branch remains open; this is not a complete exclusion of mask 1555 or of degree 20.

## 1. Mask and first-order equation

The mask convention is bit i-5 for i in J. For
\[
J=1555=\{5,6,9,14,15\},
\qquad
F=\{7,8,10,11,12,13,16,17,18\},
\]
the centroid witnesses are y_i=1 for i in J, and the other witnesses have outer phases alpha_i.

Direct descent from
\[
b_{20}=1,\quad b_{19}=-1,\qquad
b_i=-\sum_{j=i+1}^{20}\binom{20-i}{j-i}b_jy_i^{\,j-i}
\]
gives the first two homogeneous parts of
\[
E=-1+\sum_{i=5}^{18}\frac{\binom{20}{i}}{19}b_i
\]
in F_19[alpha_7,alpha_8,alpha_10,alpha_11,alpha_12,alpha_13,alpha_16,alpha_17,alpha_18]:
\[
E_1=8\alpha_8+11\alpha_{18},
\]
and
\[
\begin{aligned}
E_2={}&9\alpha_7^2+\alpha_7\alpha_8
+7\alpha_8\alpha_{18}
+3\alpha_{13}^2+13\alpha_{13}\alpha_{18}\\
&+3\alpha_{17}^2+13\alpha_{17}\alpha_{18}
+4\alpha_{18}^2.
\end{aligned}
\]
The accompanying Python verifier recomputes these two pieces from the full coefficient recurrence, truncating only terms of total phase degree at least three.

Since 11^{-1}=7 in F_19,
\[
-\frac8{11}=-56=1\pmod {19}.
\]
Thus the first-order equation has exactly two cases:
\[
\alpha_8=\alpha_{18}=0,
\quad\text{or}\quad
\alpha_8=\alpha_{18}=u\ne0.
\]
This note treats the second case.

## 2. Normalize the nonzero branch

The leading root polynomial for this special mask is
\[
H_{c_0}(z)=z+c_0-(1+c_0)z^{14},
\qquad
c_0=6\alpha_8+7\alpha_{18}.
\]
On the nonzero branch, c_0=13u. Since alpha_8=u itself is a root phase, H_{13u}(u)=0, so
\[
14u=(1+13u)u^{14}.
\]
For every z,
\[
\begin{aligned}
H_{13u}(uz)
&=uz+13u-(1+13u)u^{14}z^{14}\\
&=u(z+13-14z^{14})\\
&=u(z-6+5z^{14}).
\end{aligned}
\]
Consequently rescaling the outer root parameter by u permits
\[
\alpha_8=\alpha_{18}=1,\qquad c_0=13,
\qquad H(z)=z-6+5z^{14}.
\]

The root z=1 is simple:
\[
H(1)=0,\qquad H'(1)=1+70=14\ne0\pmod {19}.
\]
The two witnesses therefore belong to the same simple Hensel residue class and have the same first correction, say w. In the q^2 coefficient of E, the corrections to the linear terms contribute
\[
8w+11w=19w=0.
\]
Every other variable has zero coefficient in E_1, so its first root correction contributes nothing at this order. Hence the corrected second-order condition is exactly E_2=0 after setting alpha_8=alpha_18=1:
\[
\boxed{
9\alpha_7^2+\alpha_7+
3\alpha_{13}^2+13\alpha_{13}+
3\alpha_{17}^2+13\alpha_{17}+11=0.
}
\]

No assumptions about the remaining free witnesses alpha_10, alpha_11, alpha_12, alpha_16 are needed: they do not occur in this necessary equation.

## 3. Exact root field and exhaustive obstruction

The polynomial H factors over F_19 as
\[
\begin{aligned}
H(z)=5(z-1)&(z^3+18z^2+8z+7)\\
&\cdot(z^5+2z^3+7z^2+18z+17)\\
&\cdot(z^5+2z^4+12z^3+z+1).
\end{aligned}
\]
The cubic and both quintics are irreducible over F_19. The standard Frobenius irreducibility tests are checked in the verifier. The degree-three and degree-five extensions are linearly disjoint, so the splitting field is F_(19^15).

The existing r=6 checkpoint supplies the fourteen nonzero roots in a seven-coordinate representation of the union of the cubic and quintic subfields. The verifier embeds those coordinates into
\[
K=F_{19}[s,t]/(h_3(s),h_5(t))
\cong F_{19^{15}},
\]
with h_3,h_5 the displayed irreducible cubic and quintic. It independently verifies that the fourteen embedded vectors are distinct and all satisfy H(z)=0. Since deg H=14, they are the complete root set.

Each of alpha_7, alpha_13, alpha_17 is either the exact root-zero phase 0 or one of these fourteen roots. Thus there are exactly
\[
15^3=3375
\]
possibilities for the three entries in the boxed equation. The standard-library program evaluates the left-hand side in K for every triple and finds no zero. All field arithmetic is exact modulo 19; there is no floating-point or numerical-root step.

It follows that the nonzero-c_0 branch of J=1555 is impossible.

## 4. Precise remaining gap

The other first-order branch is
\[
\alpha_8=\alpha_{18}=0,\qquad c_0=0,\qquad
H(z)=z(1-z^{13}).
\]
Here zero is itself a simple root of the outer polynomial. A witness with zero outer phase may therefore be either the exact root 0 or the unique deeper nonzero root. It is not valid to replace all such witnesses by exact zeros. This certificate does not classify the other witnesses in {0} union mu_13, nor the possible deeper-root assignments, nor their cross-prime identity restrictions.

Accordingly, **mask 1555 is not yet completely excluded**. The exact remaining task is to eliminate its c_0=0 branch while distinguishing exact-zero witnesses from witnesses at the deeper root and retaining their p=17/p=5 identities. The other centroid-special masks 1043, 10375, 10907, and the lower multiplicities M=2,3,4, are also outside this result.

## 5. Reproduction

From research/casas-alvero, run:
    python3 degree20_m5_r6_mask1555_nonzero_outer_phase_20261229.py

It uses only the Python standard library and reads the already-committed
degree20_m5_r6_p19_e2_phase_checkpoint.json for the root vectors; every imported vector is checked against H inside the script.
