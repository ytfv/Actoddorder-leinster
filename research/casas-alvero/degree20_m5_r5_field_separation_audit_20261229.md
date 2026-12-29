# Degree-20 M=5, r=5: exact exclusion of witness mask 193

**Result:** mask \(J=193\) is excluded by the p-19 phase equations through order \(q^2\). This is one mask exclusion, not a degree-20 or all-M=5 proof.

## Correction to the earlier field-separation interpretation

An initial version of this audit misread the E2 sieve's ph/mm tables as substituting p=17 residue values for p=19 tangent coordinates. That interpretation was wrong. The full-lift certificate **degree20_m5_r5_full_lift_certificate.md** supplies the relevant p=19 Newton-polygon/Hensel argument: the labels 1,...,14 encode the fourteen possible p=19 root phases \(\mu_{14}\), not p=17 residue values. The product table mm is multiplication in that phase group. The p=17 information is used for exact-root identity restrictions, including that witness 17 cannot be the exact root 0.

## 1. The mask and the p=19 phase field

The mask convention is that bit \(i-5\) is set exactly when witness \(y_i\) is the distinguished p=19 centroid root 1. Thus
\[
193=2^7+2^6+2^0,\quad
J=\{5,11,12\},\quad
F=\{6,7,8,9,10,13,14,15,16,17,18\}.
\]
The supplied census contains this mask in its p=5 list and in all six p=17 shape survivor lists. Its signed-gradient record is \(L=((10,3),(18,6))\).

For \(r=5\), the frozen coefficient \(B_5=b_5|_{y_i=0\ (i\notin J)}\) is a 19-adic unit. For this mask, direct descent gives
\[
B_5=2,\qquad B_6=0,\qquad
A_5=\binom{20}{5}/19\equiv18,\quad
A_6=\binom{20}{6}/19\equiv7\pmod {19}.
\]
In \(f(X)/X^5\), the Newton-polygon points at exponents 0,14,15 are
\[
(0,1),\quad(14,0),\quad(15,0).
\]
For exponents 1,...,13, the coefficients have valuation at least one, so they lie strictly above the segment from (0,1) to (14,0). Consequently the heavy cluster consists of fourteen nonzero roots of depth 1/14, in addition to the exact root 0 of multiplicity five; the remaining root is the simple centroid root 1.

Choose \(q\) with
\[
q^{14}=\frac{19A_5B_5}{20}.
\]
After writing a nonzero heavy root as \(y=q u\), its normalized root equation reduces modulo \(q\) to
\[
1-u^{14}=0.
\]
All fourteen roots are simple in the residue field because \(19\nmid14\). Hensel uniqueness therefore gives a one-to-one correspondence between the fourteen exact nonzero heavy roots and
\[
\mu_{14}=\{\,\pm t^j:0\le j\le6\,\},
\]
where \(t\) is a primitive seventh root of unity. A free witness has phase \(u_i=0\) exactly when its exact root is 0, and otherwise \(u_i\in\mu_{14}\). Equal phases designate the same exact root.

The phase arithmetic is exact in
\[
\mathbb F_{19}[t]/(1+t+t^2+t^3+t^4+t^5+t^6).
\]
The cyclotomic polynomial is irreducible because \(\operatorname{ord}_7(19)=6\). The seven signed basis coordinates used by ph represent \(\pm t^j\); their all-equal vector is precisely the unique relation \(1+t+\cdots+t^6=0\). Thus the ph/mm zero test and multiplication table are valid phase arithmetic.

## 2. Why phase u_17 is nonzero

In each of the six M=5 p=17 proportional residue shapes, the residual cubic \(A\) in
\[
\bar f(X)=X^{17}A(X)
\]
has \(A(0)\ne0\); equivalently, its three roots are all nonzero. The Hasse derivative of order 17 of \(X^{17}A(X)\) is \(A(X)\) in characteristic 17 (the three relevant Lucas binomial coefficients are all 1). Therefore the order-17 witness is a root of \(A\), and is not the exact root 0.

For \(J=193\), \(17\notin J\), so the p=19 residue of \(y_{17}\) is in the heavy cluster, not at the centroid. Since \(y_{17}\ne0\) exactly, its heavy-cluster phase satisfies
\[
u_{17}\in\mu_{14},\qquad u_{17}\ne0.
\]

## 3. The exact q and q^2 equations

Recompute the coefficient recurrence
\[
b_{20}=1,\quad b_{19}=-1,\qquad
b_i=-\sum_{j=i+1}^{20}\binom{20-i}{j-i}b_jy_i^{\,j-i}
\]
in the truncated polynomial ring over \(\mathbb F_{19}\), with \(y_i=1\) for \(i\in J\) and \(y_i=u_i\) for \(i\in F\). Put
\[
E=-1+\sum_{i=5}^{18}A_i b_i,\qquad
A_i=\binom{20}{i}/19.
\]
The constant term is zero. The degree-one term is
\[
E_1=3u_{10}+6u_{18}.
\]

The first Hensel digit of a simple heavy root is
\[
u_i(q)=u_i+k u_i^2q+O(q^2),\qquad
k=\frac{A_5B_5+A_6B_6}{14A_5B_5}
\equiv15\pmod {19}.
\]
Substituting these root lifts into E, the coefficient of q^2, on E_1=0, is the following exact homogeneous quadratic:
\[
\begin{aligned}
Q_2={}&8u_9^2+3u_9u_{10}+2u_{10}^2
       +2u_{10}u_{18}\\
     &+6u_{17}^2+7u_{17}u_{18}+11u_{18}^2.
\end{aligned}
\]
The coefficient calculation is reproduced independently by
degree20_m5_r5_field_separation_audit_20261229.py; it truncates the exact descent at total witness-phase degree two and applies the Hensel correction \(k\sum_i L_i u_i^2\). The omitted linear correction is \(-kE_1\), which vanishes on the first equation.

Now use the phase restriction, not arbitrary elements of \(\mathbb F_{19}\). If \(u_{10}\) and \(u_{18}\) are both nonzero, the first equation gives
\[
u_{10}/u_{18}=-2\in\mathbb F_{19}^{\times}.
\]
But \(-2=17\) has multiplicative order 9 modulo 19, whereas every element of \(\mu_{14}\) has order dividing 14. Since \(\gcd(9,14)=1\) and \(-2\ne1\), this is impossible. If either \(u_{10}\) or \(u_{18}\) is zero, the first equation forces the other to be zero. Hence
\[
u_{10}=u_{18}=0.
\]

The second equation consequently becomes
\[
8u_9^2+6u_{17}^2=0.
\]
Since \(u_{17}\ne0\), \(u_9\) cannot be zero. Otherwise,
\[
(u_9/u_{17})^2=-6/8=4\pmod {19}.
\]
The element \(4\in\mathbb F_{19}^{\times}\) has order 9, so it does not belong to \(\mu_{14}\). But \(u_9/u_{17}\in\mu_{14}\), and therefore its square must also lie in \(\mu_{14}\). This contradiction proves that no phase assignment for mask 193 satisfies the first two lifted equations.

Thus **mask J=193 is completely excluded**.

## 4. Reproduction and scope

Run from research/casas-alvero:
    python3 degree20_m5_r5_field_separation_audit_20261229.py

The verifier uses only the Python standard library. It recomputes E1, the corrected Q2, B5,B6,k, the two order-9 facts, and cross-checks that 193 is in the supplied p=5/p=17 survivor lists and that the E2 checkpoint also marks it excluded.

This closes one specific mask independently. It does not audit every branch of the 119-mask full-lift certificate, all r>=6 M=5 masks, or the M=2,3,4 strata. No characteristic-zero counterexample has been produced, and the degree-20 conjecture remains open.
