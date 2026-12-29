# Degree 20: first support-four exclusions

**Status:** exact hand reductions plus symbolic resultant calculations exclude ten supports. The full support-four stratum is not yet settled.

## 1. General setup

Use the centroid-centred normal form. The centroid-simple-root reduction in [Degree20CentroidSimpleRoot.md](Degree20CentroidSimpleRoot.md), conditional on Jandhyala's valuation-integrality lemma, gives \(a_1\ne0\). Therefore every support-four polynomial has the form
\[
P(x)=x^{20}+A x+B x^s+C x^t+D x^u,
\qquad 2\le s<t<u\le18,
\]
with \(ABCD\ne0\). In the notation below put \(r=1\). Thus there are only
\[
\binom{17}{3}=680
\]
support quadruples to consider, rather than the 2,990 obtained from the older multiplicity-only restriction \(r\le10\). The ten checked examples below are all in this reduced family.

Only the four derivative orders \(r,s,t,u\) need nonzero witnesses. Normalize the witness for order \(r\) to \(1\), and call the witness for order \(u\) \(z\ne0\). The Hasse-derivative equation at order \(u\), multiplied by \(z^u\), gives
\[
D=-\binom{20}{u}z^{20-u}.
\]

The remaining conditions \(P(1)=D^{[r]}P(1)=P(z)=0\) are linear in \((A,B,C)\):
\[
\begin{pmatrix}
1&1&1\\
1&\binom{s}{r}&\binom{t}{r}\\
z^r&z^s&z^t
\end{pmatrix}
\begin{pmatrix}A\\B\\C\end{pmatrix}
=
\begin{pmatrix}
-1-D\\
-\binom{20}{r}-\binom{u}{r}D\\
-z^{20}-Dz^u
\end{pmatrix}.
\]
Let the determinant be
\[
\Delta(z)=
\left(\binom{t}{r}-\binom{s}{r}\right)z^r
+\left(1-\binom{t}{r}\right)z^s
+\left(\binom{s}{r}-1\right)z^t.
\]

### Nonsingular branch

When \(\Delta(z)\ne0\), Cramer's rule expresses \(A,B,C\) as rational functions of \(z\). Clear the denominator \(\Delta\) and denote the resulting integer numerators by \(A_0,B_0,C_0\). Define
\[
\begin{aligned}
P_0(X,z)&=\Delta X^{20}+A_0X^r+B_0X^s+C_0X^t+D\Delta X^u,\\
H_{s,0}(X,z)&=\Delta\binom{20}{s}X^{20-s}
+B_0+\binom{t}{s}C_0X^{t-s}
+\binom{u}{s}D\Delta X^{u-s},\\
H_{t,0}(X,z)&=\Delta\binom{20}{t}X^{20-t}
+C_0+\binom{u}{t}D\Delta X^{u-t}.
\end{aligned}
\]
Every solution in this branch forces
\[
R_s(z)=\operatorname{Res}_X(P_0,H_{s,0})=0,
\qquad
R_t(z)=\operatorname{Res}_X(P_0,H_{t,0})=0.
\]
Thus a gcd of \(R_s,R_t\) supported only on roots of \(z\Delta(z)\) excludes all nonsingular nonzero \(z\).

### Singular branch

If \(\Delta(z)=0\), Cramer's rule cannot be used. Consistency requires the three Cramer numerators \((A_0,B_0,C_0)\) to vanish as well. Hence any singular solution must be a common root of
\[
\Delta(z),A_0(z),B_0(z),C_0(z).
\]
This is a separate exact univariate gcd test. Any surviving value of \(z\) must be substituted into the original linear system.

### Coincident endpoint witnesses (\(z=1\))

The case \(z=1\) is always singular and must not be discarded: the witnesses for orders \(r\) and \(u\) may coincide. At \(x=1\), the three equations
\[
P(1)=D^{[r]}P(1)=D^{[u]}P(1)=0
\]
typically leave one coefficient parameter. The two remaining active derivative orders then give two resultants in that parameter. Their gcd must be checked; this handles the \(z=1\) branch without assuming distinct witnesses.

## 2. Exact exclusions

All calculations below use integer polynomials and exact resultants.

### Support \(S=\{1,2,3,4\}\)

The determinant is
\[
\Delta(z)=z(z-1)^2.
\]
The common gcd of the three singular-consistency polynomials is also \(z(z-1)^2\). Thus the only singular values are \(z=0,1\); \(z=0\) is impossible because the order-4 witness is nonzero.

For the nonsingular branch, the two resultants have degrees 471 and 451, and
\[
\gcd(R_2,R_3)=z^{37}(z-1)^{74}.
\]
There is no common root with \(z\ne0,1\).

At \(z=1\), the equations at \(1\) give, with \(c=C\),
\[
D=-4845,\qquad A=c-9672,\qquad B=14516-2c.
\]
The resultants for the remaining derivative orders 2 and 3, viewed as polynomials in \(c\), have gcd 1. Hence this support is excluded in both branches.

### Support \(S=\{1,2,3,5\}\)

Here
\[
\Delta(z)=z(z-1)^2.
\]
The singular-consistency gcd is \(z(z-1)^2\), so the only consistent singular values are \(z=0,1\); \(z=0\) is impossible because the order-5 witness is nonzero.

The nonsingular-branch resultants again have degrees 471 and 451, with
\[
\gcd(R_2,R_3)=z^{37}(z-1)^{74}.
\]
Thus they have no common root with \(z\ne0,1\).

At \(z=1\), the remaining coefficient parameter gives two resultants for derivative orders 2 and 3 whose gcd is 1. This excludes the coincident-witness branch as well.

### Support \(S=\{1,2,4,5\}\)

Here
\[
\Delta(z)=z(z-1)^2(z+2).
\]
The singular-consistency gcd is \(z(z-1)^2\), so \(z=-2\) is inconsistent and the only consistent singular value is \(z=1\) (apart from the impossible \(z=0\)).

The two nonsingular-branch resultants have degrees 504 and 464, with
\[
\gcd(R_2,R_4)=z^{36}(z-1)^{72}(z+2)^{16}.
\]
Every common root is a singular value, so there is no nonsingular solution.

At \(z=1\), with \(c=C\), the equations give
\[
D=-15504,\qquad A=2c-46494,\qquad B=61997-3c.
\]
The resultants for derivative orders 2 and 4 have gcd 1 in \(\mathbb Q[c]\). Thus this support is also excluded.

### The family \(S=\{1,2,3,u\}\), \(4\le u\le12\)

The exact calculation was extended to every \(u=6,\ldots,12\). Together with the existing \(u=4,5\) computations, all nine supports in this family are excluded. For each of them:
\[
\Delta(z)=z(z-1)^2,\qquad
\gcd(\Delta,A_0,B_0,C_0)=z(z-1)^2,
\]
the two generic-branch resultants have degrees \(471\) and \(451\), and
\[
\gcd(R_2,R_3)=z^{37}(z-1)^{74}.
\]
Thus no nonsingular solution with \(z\ne0,1\) exists, and the only consistent singular value other than the impossible \(z=0\) is \(z=1\). The coincident-witness branch \(z=1\) was checked separately for every \(u\); its two remaining resultants, as polynomials in the free coefficient \(c=C\), have gcd \(1\).

The exact parameter solutions in the \(z=1\) branch for the newly checked cases are:

| \(u\) | \(A(c)\) | \(B(c)\) | \(D\) | gcd of the two \(z=1\) resultants |
|---:|---|---|---:|---:|
| 6 | \(c-155022\) | \(193781-2c\) | \(-38760\) | \(1\) |
| 7 | \(c-387582\) | \(465101-2c\) | \(-77520\) | \(1\) |
| 8 | \(c-755802\) | \(881771-2c\) | \(-125970\) | \(1\) |
| 9 | \(c-1175702\) | \(1343661-2c\) | \(-167960\) | \(1\) |
| 10 | \(c-1478030\) | \(1662785-2c\) | \(-184756\) | \(1\) |
| 11 | \(c-1511622\) | \(1679581-2c\) | \(-167960\) | \(1\) |
| 12 | \(c-1259682\) | \(1385651-2c\) | \(-125970\) | \(1\) |

The support_four_examples.py script now checks both branches for all nine values \(u=4,\ldots,12\), as well as the separate support \(\{1,2,4,5\}\). No claim is made about \(u\ge13\) or about supports with \(s>2\).

## 3. Reproduction and remaining work

The ten examples are reproducible with support_four_examples.py, which checks the Cramer determinants, both generic-branch resultants, the singular-consistency gcd, and the coincident-witness gcd using exact SymPy arithmetic.

The same procedure can be applied to the remaining 670 support quadruples, with careful treatment of:
- roots of \(\Delta\) where the linear system is inconsistent;
- consistent singular values other than \(z=1\);
- the coincident-endpoint branch \(z=1\);
- exact degree preservation if modular certificates are used.

No genericity argument is being used. A support is excluded only after every singular and nonsingular branch has been checked.
