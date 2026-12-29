# Degree 20, M=5, r=6, mask 467: full nonzero-active phase exclusion by an exact E2 resultant

**Result:** the entire nonzero-active (\(c_0=13\)) branch of mask \(J=467\) is excluded, including mixed nonzero phases for all five formerly omitted free witnesses \(7,14,15,16,17\). The remaining all-zero-active (\(c_0=0\)) branch is **not** excluded here, so mask 467 as a whole remains open.

The accompanying standard-library script derives the homogeneous terms from the descending binomial-coefficient recurrence, constructs the resultant by a Sylvester determinant, and checks an explicit polynomial Bézout identity over \(\mathbb F_{19}\).

## 1. The p=19 phase input

For \(J=467\),
\[
J_0=\{5,6,9,11,12,13\},\qquad
F=\{7,8,10,14,15,16,17,18\}.
\]
The existing special-mask phase calculation gives
\[
L=2\alpha_8+4\alpha_{10}+13\alpha_{18}=0,\qquad
c_0=16\alpha_8+15\alpha_{10}+\alpha_{18}.
\tag{1}
\]
In the nonzero-active branch, the exact \(\mathbb F_{19}\) phase classification (the separate degree20_m5_r6_mask467_phase_classifier_20261229.js certificate) gives, after common scaling,
\[
\alpha_8=\alpha_{10}=\alpha_{18}=1,\qquad c_0=13.
\tag{2}
\]
The residual root polynomial is
\[
H_0(z)=z-6+5z^{14}.
\tag{3}
\]
It is squarefree, \(H_0(0)=13\), and \(H_0(1)=0,\ H'_0(1)=14\). The actual witnesses \(y_8,y_{10},y_{18}\) are roots of the same polynomial in the same simple residue class, so Hensel uniqueness identifies them as one and the same characteristic-zero root. Write
\[
y_8=y_{10}=y_{18}=q.
\tag{4}
\]
Let \(q\) be a nonzero root of \(P\) of minimum positive valuation, so all free witnesses become integral after division by \(q\); put \(\nu=v_{19}(q)>0\) and \(y_i=q\alpha_i\) for \(i\in F\). The Newton polygon of \(P\) gives \(\nu\le1/13\): its coefficient of \(X^{14}\) is a unit, its coefficient of \(X^{13}\) has valuation \(1\), its coefficients of \(X^2,\ldots,X^{12}\) have valuation at least \(1\), and its coefficient of \(X\) has valuation exactly \(1\). Thus the segment from \((1,1)\) to \((14,0)\) is a lower side of length \(13\); a further lower side from the constant coefficient can only produce a root of still smaller positive valuation. Since each \(y_i\) is an actual root of \(f\), its leading phase obeys the residual root equation
\[
\alpha_iH_0(\alpha_i)=0.
\tag{5}
\]
This includes both the exact root \(0\) and every nonzero root of \(H_0\). No zero-phase assumption is made for \(i=7,14,15,16,17\).

The phase polynomial (3) factors as
\[
5(z-1)(z^3+18z^2+8z+7)
(z^5+2z^3+7z^2+18z+17)
(z^5+2z^4+12z^3+z+1).
\]
Thus equation (5) is equivalently \(\alpha_i\in Z(R)\), where
\[
R(z)=zH_0(z)=5z^{15}+z^2-6z.
\tag{6}
\]

## 2. Exact homogeneous expansion of the centroid equation

Use the exact recurrence
\[
b_{20}=1,\quad b_{19}=-1,\qquad
b_i=-\sum_{j=i+1}^{20}\binom{20-i}{j-i}b_jy_i^{j-i}
\quad (i=18,\ldots,5),
\]
and
\[
E(y)=-1+\sum_{i=5}^{18}\frac{\binom{20}{i}}{19}b_i(y).
\tag{7}
\]
All coefficients in (7) are integers. Treat the eight free variables \(y_i\), \(i\in F\), as indeterminates and the marked variables \(y_i\), \(i\in J_0\), as \(1\). The script performs the exact recurrence over \(\mathbb Z\), retaining total degrees at most two, then reduces the homogeneous pieces modulo 19.

It obtains
\[
E_0=-8818498367,\qquad v_{19}(E_0)=1,
\tag{8}
\]
and the linear term
\[
E_1=2\alpha_8+4\alpha_{10}+13\alpha_{18}\pmod{19}.
\tag{9}
\]
The quadratic term, before substituting the active phases, is
\[
\begin{aligned}
E_2={}&7\alpha_7^2+5\alpha_7\alpha_8
+7\alpha_8\alpha_{10}+9\alpha_8\alpha_{18}\\
&+14\alpha_{10}\alpha_{18}+13\alpha_{10}^2
+18\alpha_{17}^2+2\alpha_{17}\alpha_{18}
+3\alpha_{18}^2.
\end{aligned}
\tag{10}
\]
No \(\alpha_{14},\alpha_{15},\alpha_{16}\) term occurs in (10).

By (2), the three active phases are all \(1\). Hence (10) becomes
\[
S(a,c)=7a^2+5a+18c^2+2c+8,
\qquad a=\alpha_7,\quad c=\alpha_{17}.
\tag{11}
\]

### Why \(S(a,c)=0\) is necessary

Substitute the actual witness values \(y_i=q\alpha_i\) into the exact integer polynomial \(E\). Its constant term has valuation \(1\) by (8). Its linear homogeneous term has coefficients reducing to (9); because the three corresponding actual witnesses are equal to \(q\), and \(2+4+13=0\) in \(\mathbb F_{19}\), its value is divisible by \(19q\), with valuation at least \(1+\nu\). Every homogeneous term of degree at least three has valuation at least \(3\nu\), since all \(\alpha_i\) are integral. The quadratic term is \(q^2(E_2(\alpha)+19u)\) for an integral \(u\), and has valuation \(2\nu\) precisely when \(E_2(\alpha)\ne0\) in the residue field.

Since \(0<\nu\le1/13\), we have
\[
2\nu<3\nu,\qquad 2\nu<1,\qquad 2\nu<1+\nu.
\]
Consequently a nonzero \(E_2(\alpha)\) would give the unique lowest-valuation term in \(E\), which cannot occur when \(E=0\). Therefore
\[
S(a,c)=0\quad\text{in the residue field}.
\tag{12}
\]
This argument retains the actual witnesses and allows every phase in (5); it does not identify unrelated witnesses or suppress higher-order lifts.

## 3. Eliminate all allowed \(a,c\) with one resultant

From (5) and (6),
\[
R(a)=0,\qquad R(c)=0.
\tag{13}
\]
If (12) also held, \(R(c)\) and \(S(a,c)\), considered as polynomials in \(c\), would have a common root. Consequently their resultant
\[
G(a)=\operatorname{Res}_c\!\left(
5c^{15}+c^2-6c,\,
18c^2+2c+7a^2+5a+8
\right)
\]
would vanish.

The exact ascending coefficient lists in \(\mathbb F_{19}[a]\) are
\[
\begin{aligned}
R(a):\;&(0,13,1,0,0,0,0,0,0,0,0,0,0,0,0,5),\\
G(a):\;&(16,14,11,2,9,18,11,12,0,13,16,1,7,18,16,0,\\
&\qquad13,10,10,0,10,1,1,8,1,10,2,18,9,10,6).
\end{aligned}
\tag{14}
\]
The following exact Bézout identity holds in \(\mathbb F_{19}[a]\):
\[
U(a)R(a)+V(a)G(a)=1,
\tag{15}
\]
where coefficients are listed in ascending powers:
\[
\begin{aligned}
U:\;&(8,10,8,3,5,1,14,5,7,6,6,0,12,12,18,6,7,4,4,11,12,7,12,10,14,1,2,1,4,4),\\
V:\;&(6,12,10,6,5,1,5,3,5,7,7,2,17,17,3).
\end{aligned}
\]
The script independently recomputes \(G\) as the determinant of the \(17\times17\) Sylvester matrix and verifies (15) coefficient-by-coefficient. In particular \(R\) and \(G\) have no common zero in any extension field of \(\mathbb F_{19}\).

But (12)–(13) would force \(R(a)=G(a)=0\), contradicting (15). Therefore no characteristic-zero CA polynomial can realize the nonzero-active phase branch of \(J=467\).

## 4. Scope and remaining branch

This excludes all nonzero-active phase assignments, not merely the subcase in which the five inactive free witnesses are exactly zero. The variables \(\alpha_{14},\alpha_{15},\alpha_{16}\) are absent from the necessary quadratic form, while \(\alpha_7,\alpha_{17}\) are handled universally by the resultant. Each may be zero or any permitted root of \(H_0\).

The all-zero-active branch \(c_0=0\) is different: its leading polynomial is
\[
H_0(z)=z(1-z^{13}),
\]
and the thirteen nonzero thirteenth-root phases, along with possible deeper-root lifts, require a separate higher-order analysis. The earlier deeper-branch Bezout script only handles the restricted assignments \(y_i\in\{0,t\}\); this note does not silently extend that certificate to the missing phases.

**Conclusion:** the nonzero-active branch of \(J=467\) is excluded. The all-zero-active branch remains open, so \(J=467\), the full \(M=5\) case, and degree 20 as a whole are not settled.

## 5. Reproduction

Run:
~~~
python3 degree20_m5_r6_mask467_nonzero_phase_E2_resultant_20261229.py
~~~
The script uses only the Python standard library. It checks the exact coefficient recurrence, \(E_0,E_1,E_2\), the Sylvester determinant (14), and the Bézout identity (15).
