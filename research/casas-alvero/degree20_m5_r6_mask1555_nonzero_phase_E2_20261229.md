# Degree 20, maximum multiplicity five, r=6, mask \(J=1555\): nonzero-phase branch

**Scope.** This certificate excludes the branch of the \(J=1555\) witness mask in which at least one of the two first-order active free witnesses has nonzero outer phase. It does **not** exclude the all-zero-active/deeper-root branch, and it does not close all of \(M=5\) or degree 20.

The exact verifier is `degree20_m5_r6_mask1555_nonzero_phase_E2_20261229.py`. It uses only the Python standard library and was run successfully with Python 3.

## 1. Mask and normalized recurrence

We use
\[
f(X)=\sum_{i=5}^{20}\binom{20}{i}b_iX^i,\qquad
b_{20}=1,\quad b_{19}=-1,
\]
and
\[
b_i=-\sum_{j=i+1}^{20}\binom{20-i}{j-i}b_jy_i^{\,j-i}.
\]
For \(J=1555\), the p=19 centroid witnesses are exactly
\[
J_0=\{5,6,9,14,15\},
\]
and the free indices are
\[
F=\{7,8,10,11,12,13,16,17,18\}.
\]
The marked witnesses are exactly \(y_i=1\) for \(i\in J_0\). A free witness is in the 19-adic zero-residue cluster. Let \(q\) be the outer scale and write
\[
y_i=qz_i,\qquad \alpha_i=\overline{z_i}\quad(i\in F).
\]

The existing r=6 special-mask reduction gives the first-order data
\[
E_1=8\alpha_8+11\alpha_{18}=0,\qquad
c_0=6\alpha_8+7\alpha_{18},
\]
and the outer witness polynomial
\[
H_0(Z)=Z+c_0-(1+c_0)Z^{14}.
\tag{1}
\]
These are the \(L,K\) rows for mask 1555 in \`degree20_m5_r6_centroid_special_checkpoint.md\`. The exact \(E\)-descent below independently recomputes the displayed \(E_1,E_2\) coefficients from the binomial recurrence.

The outer equation (1) follows from the exact factorization identity
\[
g(X):=\frac{f(X)}{X^5}
=19S(X)+X^{14}(X-20),\qquad
S(X)=\sum_{i=5}^{18}A_i b_iX^{i-5}.
\]
For a nonzero outer root \(q\), put
\[
P_q(Z)=\frac{S(qZ)}{A_6b_6(q)q}.
\]
The recurrence gives \(P_q(Z)\longrightarrow Z+c_0\). Since \(g(q)=0\), eliminating \(q^{13}/(19A_6b_6(q))\) from \(g(qZ)=0\) gives the exact normalized equation
\[
H_q(Z)=P_q(Z)-P_q(1)Z^{14}\frac{qZ-20}{q-20}=0.
\]
As \(q\) tends to the outer scale, \((qZ-20)/(q-20)\to1\) and \(P_q(1)\to1+c_0\), yielding precisely \(H_0(Z)=Z+c_0-(1+c_0)Z^{14}\).

## 2. The nonzero-active phase forces \(\alpha_8=\alpha_{18}=1\)

Assume \((\alpha_8,\alpha_{18})\ne(0,0)\). Since \(11^{-1}=7\) in \(\mathbb F_{19}\),
\[
8\alpha_8+11\alpha_{18}=0
\quad\Longrightarrow\quad
\alpha_{18}=-8\cdot 11^{-1}\alpha_8=\alpha_8.
\]
Thus both phases are nonzero and equal. Choose the actual root \(q=y_8\) as the scale. The residue class of this root in (1) is simple, so the unique Hensel lift in that class gives \(y_{18}=y_8=q\). Consequently
\[
z_8=z_{18}=1,\qquad c_0=6+7=13.
\]
Equation (1) becomes
\[
H_0(Z)=Z-6+5Z^{14}\in\mathbb F_{19}[Z].
\tag{2}
\]
Here
\[
H_0(0)=13\ne0,\qquad H_0(1)=0,\qquad H_0'(1)=1+70=14\ne0.
\]
Every nonzero free-witness phase is one of the fourteen roots of (2). A zero phase is an *exact* zero witness in this branch: the normalized root equation has no root reducing to zero because \(H_0(0)\) is a unit. Hence every \(\alpha_i\) for \(i\in F\) belongs to the set
\[
S=\{0\}\cup\{a\in\overline{\mathbb F}_{19}:H_0(a)=0\},
\qquad |S|=15.
\tag{3}
\]

The outer valuation scale can be justified directly from the exact recurrence, rather than assumed. Put \(b_i(q)=b_i^{(0)}+q b_i^{(1)}+O(q^2)\) after substituting \(y_i=1\) for \(i\in J_0\) and \(y_i=qz_i\) for \(i\in F\). Exact descent gives
\[
b_5^{(0)}=27\,766\,467=19\cdot1\,461\,393,\qquad
b_6^{(0)}=-2\,477\,098\equiv8\pmod{19},
\]
and
\[
b_5^{(1)}
=-75\,784\,800z_8-173\,738\,565z_{13}-129\,817\,170z_{18}.
\]
With \(A_i=\binom{20}{i}/19\), we have \(A_5=816,\ A_6=2040\), and the first-order constant in the normalized outer polynomial is
\[
c_0=\frac{A_5b_5^{(1)}}{A_6b_6^{(0)}}\pmod{19}
=6\alpha_8+7\alpha_{18};
\]
the \(z_{13}\)-coefficient is zero modulo 19. In the nonzero-active branch, \(E_1=0\) gives \(\alpha_8=\alpha_{18}\ne0\), and after normalization both equal 1, so \(c_0=13\) and \(b_5^{(1)}\) is a unit.

For completeness, let \(t\) be the minimum valuation among the fourteen non-centroid roots. If \(t\ge1\), then \(v_{19}(b_5)\ge1\) from the constant recurrence term above, while \(b_6\) is a unit. The coefficient points of \(g(X)=f(X)/X^5\) have valuation at least 2 at degree 0, exactly 1 at degree 1, at least 1 at degrees 2 through 13, and valuation 0 at degrees 14 and 15. Its Newton polygon therefore has an edge from \((1,1)\) to \((14,0)\), giving thirteen roots of valuation \(1/13\), contrary to \(t\ge1\). Thus \(t<1\). Now \(b_5=b_5^{(0)}+q b_5^{(1)}+O(q^2)\), and \(b_5^{(1)}\) is a unit, so \(v_{19}(b_5)=t\). The coefficient points for \(g\) are now \((0,1+t)\), \((1,1)\), points of height at least 1 at degrees 2 through 13, and \((14,0),(15,0)\). If \(t<1/13\), the lower hull has an edge from \((0,1+t)\) to \((14,0)\), giving fourteen roots of valuation \((1+t)/14>t\), impossible by the definition of \(t\). If \(t>1/13\), the edge from \((1,1)\) to \((14,0)\) gives thirteen roots of valuation \(1/13<t\), also impossible. Hence
\[
v_{19}(q)=t=\frac1{13}.
\tag{4}
\]
This proves the outer scale and accounts for all fourteen non-centroid roots in the \(c_0=13\) branch.

## 3. Exact first and second homogeneous parts of \(E\)

The CA condition \(f(1)=0\), using \(b_{20}+b_{19}=0\), is
\[
E:=-1+\sum_{i=5}^{18}\frac{\binom{20}{i}}{19}b_i=0.
\tag{5}
\]
All coefficients \(\binom{20}{i}/19\) in (5) are integers. Substitute \(y_i=1\) for \(i\in J_0\), \(y_i=qz_i\) for \(i\in F\), and descend the recurrence exactly. Writing
\[
E=E_0+qE_1(z)+q^2E_2(z)+O(q^3),
\]
the constant is
\[
E_0=17\,665\,471\,255
=19\cdot929\,761\,645,\qquad
v_{19}(E_0)=1,\qquad E_0/19\equiv8\pmod{19}.
\]
The linear and quadratic homogeneous forms, reduced modulo 19, are
\[
E_1=8z_8+11z_{18},
\tag{6}
\]
and
\[
\begin{aligned}
E_2={}&z_7z_8+9z_7^2+7z_8z_{18}\\
&+13z_{13}z_{18}+3z_{13}^2\\
&+13z_{17}z_{18}+3z_{17}^2+4z_{18}^2.
\end{aligned}
\tag{7}
\]
There are no \(z_{10},z_{11},z_{12},z_{16}\) terms in (7). The verifier constructs (5) from the full triangular recurrence in sparse integer polynomial arithmetic, and checks the complete homogeneous parts (6) and (7), not just selected evaluations.

Since \(z_8=z_{18}=1\), the mod-19 value of (6) is \(8+11=0\). More strongly, the two actual witnesses are the same root, so \(z_8=z_{18}=1\) exactly after choosing \(q=y_8\); the exact linear coefficient in (5) is therefore divisible by 19. Its contribution has valuation at least \(1+1/13\), which is strictly larger than \(2/13\).

Thus the coefficient of \(q^2\) in (5), at its lowest possible valuation \(2/13\), is exactly (7) evaluated at the leading phases \(\alpha_i\). Corrections \(z_i-\alpha_i=O(q)\) affect (7) only from order \(q^3\) onward. The constant \(E_0\) has valuation \(1>2/13\), and every term of degree at least three has valuation at least \(3/13>2/13\). Therefore (5) is impossible whenever
\[
E_2(\alpha)\ne0.
\tag{8}
\]

Putting \(a=\alpha_7\), \(b=\alpha_{13}\), \(c=\alpha_{17}\), and using \(\alpha_8=\alpha_{18}=1\), expression (7) reduces to
\[
Q(a,b,c)=9a^2+a+3b^2+13b+3c^2+13c+11.
\tag{9}
\]
By (3), each of \(a,b,c\) lies in the 15-element set \(S\). It remains to prove that (9) never vanishes on \(S^3\).

## 4. Exact finite-field certificate for \(Q\ne0\) on \(S^3\)

Let
\[
h_3(U)=U^3+18U^2+8U+7,\qquad
h_5(V)=V^5+2V^3+7V^2+18V+17.
\]
The verifier checks irreducibility over \(\mathbb F_{19}\) by Frobenius gcd tests:
- for \(h_3\), \(\gcd(h_3,U^{19}-U)=1\) and \(U^{19^3}=U\bmod h_3\);
- for \(h_5\), \(\gcd(h_5,V^{19^k}-V)=1\) for \(k=1,2\), and \(V^{19^5}=V\bmod h_5\).

Since \(3\) and \(5\) are coprime,
\[
K=\mathbb F_{19}[U,V]/(h_3(U),h_5(V))
\cong\mathbb F_{19^{15}}
\]
is a field. The verifier uses the basis \(U^iV^j\), \(0\le i<3,\ 0\le j<5\), and exact modular reduction by the two displayed polynomials.

The certificate contains fifteen distinct elements of \(K\): zero and fourteen elements which the program directly checks satisfy \(H_0(a)=0\). Since \(H_0\) has degree 14, these are all the elements of \(S\). It also checks \(H_0'(a)\ne0\) at each of its fourteen roots, so all the root phases used above are simple.

The verifier evaluates (9) on every ordered triple in \(S^3\), exactly \(15^3=3375\) triples. It finds no zero value. As a compact independent check on the complete enumeration, it multiplies all 3375 values in \(K\) and obtains
\[
\boxed{\prod_{(a,b,c)\in S^3}Q(a,b,c)=8\in\mathbb F_{19}^{\times}.}
\tag{10}
\]
A zero value would make this product zero, so (10) proves (8) for every allowed phase triple. No restriction on the other four free phases is used; they do not occur in (7).

Combining (4), (8), and (10), the term \(q^2Q(\alpha_7,\alpha_{13},\alpha_{17})\) is the unique lowest-valuation term of \(E\), contradicting \(E=0\). Therefore the nonzero-active phase branch of mask \(J=1555\) is excluded.

## 5. Reproduction and exact scope

Run `python3 degree20_m5_r6_mask1555_nonzero_phase_E2_20261229.py`. The script reconstructs the constant, linear and quadratic terms from the witness recurrence; proves the two extension polynomials irreducible; verifies the complete 15-element phase set; checks all 3375 values; and verifies the product (10). It uses only exact integer and \(\mathbb F_{19^{15}}\) arithmetic, with no floating-point operations or third-party packages.

**Remaining branch for this mask.** If \(\alpha_8=\alpha_{18}=0\), then \(c_0=0\) and the outer polynomial is
\[
H_0(Z)=Z(1-Z^{13}).
\]
Its zero phase is now a simple root of the outer polynomial, so a witness with zero outer phase may be a genuinely deeper nonzero root. It cannot be set equal to zero as it could when \(c_0=13\). This certificate does not analyze the next scale or the simultaneous deeper-root witness equations. That is the precise unresolved branch of \(J=1555\).

The four other r=6 centroid-\(y_5\) specials \(467,1043,10375,10907\), all higher-\(r\) M=5 masks, and the M=4,3,2 strata also remain outside this certificate. No degree-20 or unrestricted Casas–Alvero proof is claimed.
