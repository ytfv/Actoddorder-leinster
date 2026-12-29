# Degree 20, maximum multiplicity 5: exact exclusion of p19 witness mask J=1555

**Status.** This closes one of the five exceptional r=6 masks left by the existing M=5 p19 lift. It is a necessary-condition exclusion for this mask, not a proof of the full M=5 stratum or of the degree-20 conjecture.

The standalone verifier is [degree20_m5_r6_J1555_exact_exclusion_20261229.js](degree20_m5_r6_J1555_exact_exclusion_20261229.js). It uses bounded exact-integer arithmetic (all Number intermediates are safe integers below 2^53), BigInt for the base lift, and finite fields; it uses no approximate numerical computation or external package.

## 1. Mask and common-witness input

Use the project normalization
\[
 f(X)=\sum_{i=0}^{20}\binom{20}{i}b_iX^i,\qquad b_{20}=1,
\]
and, for each derivative witness \(y_i\),
\[
 b_i=-\sum_{j>i}\binom{20-i}{j-i}b_jy_i^{\,j-i}.
\]
Put \(A_i=\binom{20}{i}/19\) for \(5\leq i\leq18\). The necessary equation is
\[
 E=-1+\sum_{i=5}^{18}A_i b_i=0. \tag{1}
\]

In the p=19 bit convention, J=1555 means that precisely
\[
 C=\{5,6,9,14,15\}
\]
are tagged by the normalized centroid residue 1, while
\[
 F=\{7,8,10,11,12,13,16,17,18\}
\]
are free (residue 0). The base point used below sets \(y_i=1\) on C and \(y_i=0\) on F.

The common-label condition needed here is only
\[
 y_{17}\ne0\quad\text{in characteristic zero}. \tag{2}
\]
This is supplied by the existing p17 census: J=1555 occurs in the surviving p17 records of types triple, exterior+, exterior−, cube, double+, and double− in degree20_m5_p19_p17_census.json; the companion degree20_m5_crossprime_first_census.js anchors the same labelled witness y17 to residue 1 in every such p17 record. Thus y17 cannot be the exact root 0. No nonzero assumption is made for y16, y10, or any other free witness.

## 2. Exact base point and homogeneous equations

With the free y_i set to zero and the centroid labels set to one, the integer recurrence gives
\[
 b_5^{(0)}=27\,766\,467=19(1\,461\,393),\qquad
 b_6^{(0)}=-2\,477\,098,
\]
and
\[
 E^{(0)}=17\,665\,471\,255=19(929\,761\,645).
\]
In particular,
\[
 b_5^{(0)}/19\equiv8,\quad b_6^{(0)}\equiv8,\quad E^{(0)}/19\equiv8\pmod{19}.
\]
Also \(A_5=816\equiv18\), \(A_6=2040\equiv7\pmod{19}\), so
\[
 \frac{A_5}{A_6b_6^{(0)}}\equiv1\pmod{19}. \tag{3}
\]

Expanding (1) by total degree in the nine free witness variables, using the displayed descent recurrence, gives
\[
 E_1=8y_8+11y_{18},
\]
and
\[
\begin{aligned}
 E_2={}&y_7y_8+9y_7^2+7y_8y_{18}
       +13y_{13}y_{18}+3y_{13}^2\\
     &+13y_{17}y_{18}+3y_{17}^2+4y_{18}^2.
\end{aligned} \tag{4}
\]
The further restricted homogeneous pieces used below are
\[
 E_3\big|_{y_7=y_8=y_{13}=y_{17}=y_{18}=0}
       =y_{12}^3+11y_{16}^3, \tag{5}
\]
\[
 E_4\big|_{\text{only }y_{11}\text{ nonzero}}=11y_{11}^4, \tag{6}
\]
\[
 E_5\big|_{\text{only }y_{10},y_{11}\text{ nonzero}}
       =3y_{10}^5+4y_{10}y_{11}^4. \tag{7}
\]
The required terms of b5 are
\[
 (b_5)_1=6y_8+7y_{18},\quad
 (b_5)_4\big|_{y_{11}}=8y_{11}^4,\quad
 (b_5)_5\big|_{y_{10},y_{11}}
       =11y_{10}^5+2y_{10}y_{11}^4. \tag{8}
\]
The verifier reconstructs the recurrence symbolically and asserts every coefficient in (4)–(8), rather than taking these expansions as input.

## 3. Outer-root phases

Let q be the outer Newton scale, normalized by
\[
 q^{13}=\frac{19A_6b_6^{(0)}}{20}.
\]
Since \(A_6b_6^{(0)}\) is a 19-adic unit, \(v_{19}(q)=1/13\). In this normalization,
\[
 \frac{f(X)}{X^5}=19Q(X)+X^{14}R(X),\qquad
 Q(X)=\sum_{i=5}^{18}A_i b_iX^{i-5},\quad R(X)=X-20.
\]
Set
\[
 P(z)=\frac{Q(qz)}{A_6b_6^{(0)}q}
 =\sum_{i=5}^{18}\frac{A_i b_i q^{i-6}}{A_6b_6^{(0)}}z^{i-5}.
\]
Because \(q^{13}=19A_6b_6^{(0)}/20\), the exact equation for a nonzero root \(X=qz\) is
\[
 P(z)+\frac{z^{14}}{20}R(qz)=0. \tag{9}
\]
Here \(z_i\) denotes the leading q-phase of \(y_i\). The initial form of \(P\) is \(z+\mu\), so the initial root polynomial is
\[
 H_\mu(z)=\mu+z-z^{14},\qquad
 \mu=\frac{A_5}{A_6b_6^{(0)}}(6z_8+7z_{18}). \tag{10}
\]
Equation E1, together with 8+11=19, gives
\[
 z_8=z_{18}=\alpha,\qquad \mu=13\alpha. \tag{11}

### Case alpha nonzero

Since z=alpha itself is a root phase, substituting it in (10) gives
\[
 \alpha^{13}=14.
\]
Putting z=alpha t in (10) therefore gives the normalized root polynomial
\[
 H_{13}(t)=13+t-14t^{14}. \tag{12}
\]
It has fourteen distinct roots in \(\mathbb F_{19^{15}}\). The verifier constructs this field as
\[
 \mathbb F_{19}[u,v]/(u^3+18u^2+8u+7,\;
 v^5+2v^3+7v^2+18v+17).
\]
The degree-three and degree-five moduli are checked irreducible by Frobenius/gcd tests; their coprime degrees make the tensor product a field of degree fifteen. The fourteen listed nonzero root vectors are pairwise distinct and each is checked by direct substitution in (12), so they are the complete root set.

Write \(u=z_7/\alpha,\ v=z_{13}/\alpha,\ w=z_{17}/\alpha\). Substitution of (11) in (4), followed by division by alpha squared, gives
\[
 u+9u^2+11+13(v+w)+3(v^2+w^2)=0. \tag{13}
\]
For a conservative test, the verifier allows u,v in {0} union R, where R is the fourteen-root set of (12), even if zero is not an actual root phase in this case. Condition (2) requires w in R. Exact enumeration of all
\[
 15\cdot15\cdot14=3150
\]
assignments in \(\mathbb F_{19^{15}}\) finds no solution to (13). Hence alpha nonzero is impossible.

### Case alpha zero

Now \(H_0(z)=z-z^{14}\). Its fourteen simple roots are 0 and the thirteen elements of \(\mu_{13}\). Since \(\operatorname{ord}_{13}(19)=12\), the cyclotomic polynomial
\[
 \Phi_{13}(Z)=1+Z+\cdots+Z^{12}
\]
is irreducible over \(\mathbb F_{19}\), and \(\mathbb F_{19^{12}}=\mathbb F_{19}[Z]/(\Phi_{13})\) contains all of \(\mu_{13}\).

Equation (4) reduces to
\[
 9u^2+3v^2+3w^2=0,\qquad u,v,w\in\{0\}\cup\mu_{13}. \tag{14}
\]
There are \(14^3=2744\) assignments. Exact enumeration in the degree-twelve field gives exactly one solution:
\[
 u=v=w=0. \tag{15}
\]
The zero phase in this case must be treated carefully: it can denote either the exact root 0 or the one additional, deeper simple root delta. The p17 anchor (2) forces y17=delta, not the exact root 0.

The cubic equation (5) now has z12,z16 in {0} union mu13. If both were nonzero, then
\[
 (z_{12}/z_{16})^3=-11=8.
\]
But \(z_{12}/z_{16}\in\mu_{13}\), whereas \(8^3=-1\) and \(8^{13}=8\ne1\pmod{19}\), so \(8\notin\mu_{13}\). If either variable is zero, (5) forces the other to be zero. Thus
\[
 z_7=z_{13}=z_{17}=z_{12}=z_{16}=0. \tag{16}
\]
No assertion is made yet about whether their actual witnesses are 0 or delta.

## 4. The y8,y18 identity branches

For i=8,18, let epsilon_i=0 if the actual witness is the exact root 0, and epsilon_i=1 if it is the deeper root delta. Set
\[
 c=6\epsilon_8+7\epsilon_{18},\qquad
 L=8\epsilon_8+11\epsilon_{18}. \tag{17}
\]
These are the coefficients of delta in the linear terms of b5 and E, respectively, by (8) and (4).

If y11 has nonzero phase beta in mu13, then the order-four term of the deeper-root equation gives
\[
 \delta_4=-\frac{8\beta^4}{1+c}.
\]
The order-four coefficient of E is consequently
\[
 11\beta^4+L\delta_4
 =\left(11-\frac{8L}{1+c}\right)\beta^4.
\]
For (epsilon8,epsilon18)=(0,0),(1,0),(0,1),(1,1), respectively, the bracket is
\[
 11,\ 10,\ 0,\ 11\pmod{19}. \tag{18}
\]
So the only surviving possibility with nonzero y11-phase is
\[
 \epsilon_8=0,\qquad \epsilon_{18}=1. \tag{19}
\]

If y11 has zero phase but y10 has nonzero phase a in mu13, the order-five deeper-root equation gives delta5=-11a^5/(1+c), and the order-five coefficient of E is
\[
 \left(3-\frac{11L}{1+c}\right)a^5.
\]
The four values in the same branch order are
\[
 3,\ 4,\ 14,\ 3\pmod{19}, \tag{20}
\]
all nonzero. Therefore y10 also has zero phase whenever y11 does.

In the exceptional branch (19), if y11=beta is nonzero and y10=a is nonzero, the order-five coefficient, after the order-four correction, is
\[
 14a^5+6a\beta^4.
\]
It would imply (a/beta)^4=5. Since a/beta is in mu13, this is impossible: \(5^{13}=17\ne1\pmod{19}\). Thus y10 has zero phase in this branch too.

## 5. Exact lift of the remaining 32 deep-root identity branches

The only case not eliminated by (18)–(20) has
\[
 \epsilon_8=0,\quad \epsilon_{18}=1,\quad
 y_{11}\text{ of nonzero phase}.
\]
Normalize that phase to 1, and write t=y11 and s=delta. By (15), (16), and the p17 label, the remaining witnesses have the forms
\[
\begin{array}{c|ccccccccc}
i&7&8&10&11&12&13&16&17&18\\ \hline
y_i&\epsilon_7s&0&\epsilon_{10}s&t&
\epsilon_{12}s&\epsilon_{13}s&\epsilon_{16}s&s&s
\end{array}
\]
with each of epsilon7, epsilon10, epsilon12, epsilon13, epsilon16 in {0,1}. There are exactly 2^5=32 identity assignments.

For each assignment the verifier rebuilds the b_i(t,s) by the exact descent recurrence over \(\mathbb F_{19}\). It uses the deeper-root equation
\[
 F(t,s)=\sum_{i=5}^{18} A_i b_i(t,s)s^{i-5}=0. \tag{21}
\]
The omitted i=19,20 terms occur beyond the precision relevant to the t^8 coefficient. With weights wt(t)=1, wt(s)=4, the recurrence is truncated only above weight 13. For every one of the 32 branches,
\[
 F_s(0,0)=11\ne0.
\]
The formal implicit-function recurrence therefore determines a unique s(t) through order eight. Substitution in (1) gives
\[
 [t^1]E(t,s(t))=\cdots=[t^7]E(t,s(t))=0,
 \qquad [t^8]E(t,s(t))\ne0
\]
in all 32 branches. The nonzero t^8 values, grouped by (epsilon7,epsilon10,epsilon12,epsilon13) and independent of epsilon16, are
\[
\begin{array}{c|rrrrrrrr}
(\epsilon_7,\epsilon_{10},\epsilon_{12},\epsilon_{13})
&0000&0001&0010&0011&0100&0101&0110&0111\\ \hline
[t^8]E&11&5&11&5&5&18&5&18\\[2pt]
(\epsilon_7,\epsilon_{10},\epsilon_{12},\epsilon_{13})
&1000&1001&1010&1011&1100&1101&1110&1111\\ \hline
[t^8]E&15&9&15&9&9&3&9&3
\end{array}
\]
Every entry is nonzero in \(\mathbb F_{19}\). This removes the exceptional branch with nonzero y11-phase.

## 6. All phases zero: the terminal 19-adic carry

It remains that all nine free witnesses have zero outer phase. The unique deeper root delta is still distinguished by y17 nonzero; each free witness is either 0 or delta. Only the identities of y8,y18 affect the linear terms in b5 and E, so retain the same four pairs (epsilon8,epsilon18).

From the exact base point and (8),
\[
 b_5=19B_5+c\delta+O(\delta^2),\qquad
 b_6=b_6^{(0)}+O(\delta),\qquad
 E=19E_c+L\delta+O(\delta^2),
\]
where \(B_5\equiv E_c\equiv8\pmod{19}\). The equation f(delta)=0, divided by \(19\delta^5\), has initial part
\[
 A_5b_5+A_6b_6\delta+O(\delta^2)=0.
\]
Its linear coefficient \(A_6b_6^{(0)}+A_5c\) is a unit for all four choices, so \(v_{19}(\delta)=1\) and
\[
 \frac{\delta}{19}\equiv
 -\frac{A_5B_5}{A_6b_6^{(0)}+A_5c}\pmod{19}. \tag{22}
\]
The resulting terminal E/19 residues are
\[
\begin{array}{c|c|c|c|c}
(\epsilon_8,\epsilon_{18})&c&L&\delta/19&E/19\\ \hline
(0,0)&0&0&11&8\\
(1,0)&6&8&7&7\\
(0,1)&7&11&18&16\\
(1,1)&13&0&13&8
\end{array}
\]
All four are nonzero, contradicting (1).

## 7. Conclusion and scope

Every branch for J=1555 is excluded:
- alpha nonzero: 3,150 exact finite-field assignments, no E2 solution;
- alpha zero: 2,744 exact finite-field assignments, only the all-zero phase survives E2;
- the E3/E4/E5 stage reduces to the one exceptional deep-root pattern;
- that pattern has 32 exact identity lifts, all with nonzero t^8 obstruction;
- the all-zero phase has four terminal carry branches, all nonzero.

Therefore J=1555 is not a possible witness mask for a characteristic-zero degree-20 CA polynomial of maximum multiplicity 5 in the r=6 stratum.

This complements the existing exclusion of the 167 y5-free r=6 masks in degree20_m5_r6_p19_nonspecial_proof.md. It leaves four special r=6 masks {467,1043,10375,10907} in this subproblem, in addition to the unresolved M=5 r=5 masks and the M=4,3,2 cases. It does not settle degree 20.
