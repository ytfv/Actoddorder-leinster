# Degree 20, maximum multiplicity five: exact branch certificates for mask 1555

**Scope.** This note gives exact characteristic-zero exclusions for the two outer-scale branches recorded for the remaining centroid-y5 special mask
\[
J_0=\{5,6,9,14,15\}
\]
under the special-case Newton/Hensel reduction in degree20_m5_r6_centroid_special_checkpoint.md. The executable certificate recomputes every polynomial from the binomial-basis descending recurrence and verifies all modular Bezout identities. It does **not** independently prove that the upstream outer-scale reduction exhausts every possible characteristic-zero witness configuration; that is the remaining mathematical gap stated at the end.

## 1. Mask coordinates and recorded outer-scale data

The bit convention is the branch convention: bit \(i-5\) of \(J\) is 1 exactly when derivative \(i\) uses the centroid root 1. For \(J=1555\),
\[
J_0=\{5,6,9,14,15\},\qquad
F=\{7,8,10,11,12,13,16,17,18\}.
\]
The special-case checkpoint records the first-order linear form and outer-scale coefficient
\[
L=8\alpha_8+11\alpha_{18}=0,
\qquad
c_0=6\alpha_8+7\alpha_{18},
\]
and \(b_6\equiv8\pmod{19}\), so the outer scale is non-degenerate.

The checkpoint's nonzero-active phase classification gives, after common phase normalization,
\[
\alpha_8=\alpha_{18}=1,\qquad c_0=13.
\]
Indeed, if the active phase is nonzero then \(\alpha_8\ne0\) (the displayed linear equation forces \(\alpha_{18}=0\) if \(\alpha_8=0\)); normalizing \(\alpha_8=1\) gives \(\alpha_{18}=-8/11=1\) in \(\mathbb F_{19}\). The leading residual polynomial is
\[
H_{13}(z)=z+13-14z^{14}=z-6+5z^{14}\in\mathbb F_{19}[z].
\]
It satisfies
\[
H_{13}(1)=0,\qquad H'_{13}(1)=1-14\cdot14=14\ne0,
\qquad H_{13}(0)=13\ne0.
\]
The checkpoint records the remaining free phases in this projected branch as zero. Thus the simple-root lift identifies \(y_8=y_{18}=q\), while a zero phase cannot lift to a deeper nonzero root because \(H_{13}(0)\ne0\). The branch has the exact witness assignment
\[
y_i=1\ (i\in J_0),\qquad y_8=y_{18}=q,\qquad
 y_i=0\ (i\in F\setminus\{8,18\}).
\]

If all free phases vanish at the outer scale, then \(c_0=0\) and
\[
H_0(z)=z(1-z^{13}).
\]
Its root at zero is simple, \(H'_0(0)=1\). Hence the zero-phase disk contains exactly one deeper nonzero root \(t\), in addition to the exact root 0. Every free derivative witness is therefore either 0 or this one root \(t\). This branch is exhausted by subsets \(S\subseteq F\):
\[
y_i=1\ (i\in J_0),\qquad
 y_i=t\ (i\in S),\qquad y_i=0\ (i\in F\setminus S).
\]
The two branches above are precisely the outer-scale alternatives recorded in the special-case checkpoint. The polynomial arithmetic below treats each possible assignment within those branches.

## 2. Exact polynomial equations

Use
\[
f(X)=\sum_{i=5}^{20}\binom{20}{i}b_iX^i,
\qquad b_{20}=1,\quad b_{19}=-1,
\]
with the descending recurrence
\[
b_i=-\sum_{j=i+1}^{20}\binom{20-i}{j-i}b_jy_i^{j-i},
\qquad i=18,17,\ldots,5.
\]
All coefficients are integers. Define
\[
E=-1+\sum_{i=5}^{18}\frac{\binom{20}{i}}{19}b_i.
\]
Since \(19\mid\binom{20}{i}\) for \(5\le i\le18\), this is an integer polynomial in the selected witness parameter(s), and the centroid condition \(f(1)=0\) is exactly \(E=0\). If a nonzero free witness is \(q\) or \(t\), it is also a root of \(f\), so we additionally require
\[
F(z):=\frac{f(z)}{z^5}
=\sum_{i=5}^{20}\binom{20}{i}b_i z^{i-5}=0.
\]
Thus every branch requiring a nonzero root parameter gives a common root of two explicitly computed integer polynomials \(E(z),F(z)\).

## 3. Nonzero-active branch: one modular Bezout certificate

Substituting the assignment in Section 1 gives the following ascending coefficient lists:
\[
\begin{aligned}
E(q)=(&17665471255,-129523913900,260742104950,-109723185000,0,0,\\
&9893683800,-48650144400,32359041000,-4463316000,0,-67626000,36630750),\\
F(q)=(&430491304368,-3283665261360,7242883601520,-4344875611440,\\
&677412800,43602416000,225890075840,-1279893494880,1114610777280,\\
&-312059163120,17063919456,5538106320,342793440,-229265400,\\
&-15116040,8187861).
\end{aligned}
\]
Their degrees are 12 and 15. Modulo 7, the leading coefficients are respectively 2 and 3, so both degrees are preserved. With ascending coefficient lists
\[
\begin{aligned}
U(q)&=(1,0,1,3,5,6,4,4,1,3,4,4,0,3),\\
V(q)&=(4,0,3,0,4,1,3,2,1,2,5),
\end{aligned}
\]
exact multiplication in \(\mathbb F_7[q]\) gives
\[
U(q)\overline E(q)+V(q)\overline F(q)=1.
\]
Therefore \(\gcd_{\mathbb Q[q]}(E,F)=1\): a nonconstant common factor over \(\mathbb Q\) would have a primitive integral representative, and since both degrees are preserved modulo 7 its reduction would remain nonconstant, contradicting the identity. No characteristic-zero \(q\) can satisfy both CA equations. This excludes the recorded nonzero-active branch.

## 4. All-zero-active branch: 511 modular Bezout certificates

For each subset \(S\subseteq F\), specialize the recurrence by \(y_i=t\) for \(i\in S\) and \(y_i=0\) for \(i\in F\setminus S\), keeping \(y_i=1\) for \(i\in J_0\). Let the resulting polynomials be \(E_S(t),F_S(t)\).

For the empty subset, the exact calculation gives
\[
E_{\varnothing}(0)=17665471255\ne0,
\]
so this assignment is impossible from the centroid equation alone.

For each of the other 511 subsets, the verifier finds a prime \(p_S\) and polynomials \(U_S,V_S\in\mathbb F_{p_S}[t]\) such that
\[
U_S(t)\overline{E_S}(t)+V_S(t)\overline{F_S}(t)=1,
\]
with both polynomial degrees preserved by reduction. This proves \(\gcd_{\mathbb Q[t]}(E_S,F_S)=1\) for every nonempty \(S\), hence no nonzero deeper root \(t\) can satisfy the CA equations.

The selected-prime census is:

| Prime | Number of subsets |
|---:|---:|
| 7 | 226 |
| 11 | 154 |
| 13 | 69 |
| 23 | 54 |
| 29 | 8 |
| **Total** | **511** |

The script emits the complete 511-entry certificate table as JSON. Each entry records the subset, selected prime, characteristic-zero degrees, leading coefficients modulo the prime, and the ascending coefficient lists of \(U_S,V_S\). The output also records the nonzero-active branch polynomials and its modulo-7 Bezout identity.

## 5. Reproduction

From the research directory, run:

    node degree20_m5_r6_mask1555_bezout_20261229.js > degree20_m5_r6_mask1555_bezout_20261229.json

The JavaScript uses only BigInt and exact finite-field arithmetic. It recomputes all coefficient polynomials from the specified descending recurrence, checks the active-branch modular identity, enumerates all \(2^9=512\) deeper-root subsets, and verifies every one of the 511 modular Bezout identities coefficient-by-coefficient. There is no numerical root finding or floating-point step.

## 6. Exact remaining gap

The arithmetic exclusion is complete **conditional on the special-case outer-scale reduction and phase classification** in degree20_m5_r6_centroid_special_checkpoint.md. In particular, an independent proof still has to establish from the original characteristic-zero CA equations that:

1. for mask 1555, the nonzero-active outer phase possibilities are exhausted by \(\alpha_8=\alpha_{18}=1\) with every other free phase zero; and
2. if all free phases are zero at the outer scale, the zero root of \(H_0=z(1-z^{13})\) yields exactly one deeper nonzero root and every free derivative witness must be either that root or the exact root 0.

The checkpoint supplies these as its latest Newton/Hensel reduction, but the present certificate does not independently reconstruct the valuation argument, the common-field Hensel-lift bridge, or completeness of its finite phase projection. Thus this is a strong exact closure of the two recorded branches of one genuine M=5 frontier mask, not yet an unconditional exclusion of mask 1555, much less of the M=5 stratum or degree 20 as a whole.
