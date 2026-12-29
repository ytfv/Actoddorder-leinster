# Degree 20, maximum root multiplicity 5: exact exclusion of mask 13178 (r = 6)

**Status: this one witness mask is excluded.** This is not a proof of the full maximum-multiplicity-five case, still less of degree 20 as a whole.

The companion verifier is \`degree20_m5_r6_mask13178_exact_exclusion.py\`. It uses exact integer, rational, and finite-field arithmetic; no floating-point computation or numerical root finding is used.

## 1. Locate the mask in the cross-prime census

The mask convention is that bit \(i-5\) of \(J\) is set exactly when the derivative witness \(y_i\) is the normalized centroid root \(1\). For

\[
J=13178=\mathtt{0x337A},
\]

the centroid and free index sets are

\[
C=\{6,8,9,10,11,13,14,17,18\},\qquad
F=\{5,7,12,15,16\}.
\]

The exact p=19/p=17 census records \((J,r)=(13178,6)\), with only the p=17 **triple** reduction compatible, and the p=5 census retains this mask. The signed-gradient checkpoint has 528 initial masks, excludes 68, and still lists \(J=13178\) among its 460 remaining masks. Thus this is not one of the previously excluded masks. The p=2 light-mass condition requires the free witness \(y_{16}\) to be nonzero; the calculation below independently forces its phase to be the same as \(y_5\). The p=5 condition that \(y_{10}\) and \(y_{15}\) cannot both be zero is respected: \(y_{10}=1\), while the second-order calculation will force \(y_{15}=0\).

Throughout, use the normalized binomial-basis polynomial

\[
f(X)=\sum_{i=5}^{20}\binom{20}{i}b_iX^i,
\qquad b_{20}=1,\quad b_{19}=-1,
\]

and the exact descending witness recurrence

\[
b_i=-\sum_{j=i+1}^{20}\binom{20-i}{j-i}b_jy_i^{j-i}.
\tag{1}
\]

Since the maximum root multiplicity is exactly five, the root at zero has multiplicity exactly five. The p=19 reduction is

\[
\bar f(X)=X^{19}(X-1),
\]

so the normalized centroid root \(1\) is the unique simple root reducing to 1; all other roots reduce to 0.

## 2. The fourteen simple nonzero root phases

Write the exact factorization

\[
f(X)=X^5(X-1)h(X),\qquad h(X)=\sum_{k=0}^{14}h_kX^k,
\qquad h_{14}=1.
\]

Comparing coefficients gives

\[
h_0=-\binom{20}{5}b_5,\qquad
h_{i-6}-h_{i-5}=\binom{20}{i}b_i\quad(6\le i\le19).
\tag{2}
\]

The witness \(A:=y_5\) is a root of \(f\). It is neither 0 (the order-five Hasse derivative at the root of multiplicity exactly five is nonzero) nor 1 (the mask has \(5\notin J\)). Thus \(A\ne0\) and \(v_{19}(A)>0\). From (1),

\[
b_5=-15b_6A+O(A^2).
\]

The r=6 designation means that the constant term of \(b_6\), after setting all free witnesses to zero, is a 19-adic unit; hence \(b_6\) itself is a unit. Equations (2), together with \(19\mid\binom{20}{i}\) for \(5\le i\le18\), show

\[
\begin{aligned}
h_0&=15\binom{20}{5}b_6A+O(19A^2),\\
h_1&=-\binom{20}{6}b_6+O(19A),\\
19&\mid h_k\quad(2\le k\le13).
\end{aligned}
\]

In particular,

\[
\frac{h_0}{h_1A}\equiv
-\frac{15\binom{20}{5}}{\binom{20}{6}}=-6\pmod{19}.
\]

The root equation \(h(A)=0\) now has terms of valuations \(1+v(A)\) from \(h_0+h_1A\), strictly larger valuations from \(h_kA^k\) for \(2\le k\le13\), and valuation \(14v(A)\) from \(A^{14}\). The leading coefficient of \(h_0+h_1A\) is nonzero because \(-6+1=-5\ne0\) in \(\mathbb F_{19}\). Therefore cancellation is possible only when

\[
14v(A)=1+v(A),\qquad v(A)=\frac1{13}.
\]

After scaling by \(h_1A\), the reduction of \(h(AT)\) is consequently

\[
T+cT^{14}-6.
\]

Since \(A\) itself is a root, \(T=1\) is a root of this reduction, which gives \(c=5\). Thus the residual phase polynomial is

\[
H(T)=5T^{14}+T-6
=5T^{14}+T+13\in\mathbb F_{19}[T].
\tag{3}
\]

Its discriminant is \(17\pmod{19}\), so all fourteen roots are simple. In particular, Hensel uniqueness says that two nonzero roots of \(f\) whose quotients by \(A\) reduce to the same root of \(H\) are the same exact root. A phase zero is the exact root 0: the polynomial \(H\) has no zero root, and the separate factor \(X^5\) accounts for the root zero of \(f\).

For the exact first-order root-identity computation, factor (3) as

\[
H(T)=5(T-1)g_3(T)g_{5a}(T)g_{5b}(T),
\]

where

\[
\begin{aligned}
g_3(T)&=T^3-T^2+8T+7,\\
g_{5a}(T)&=T^5+2T^3+7T^2-T-2,\\
g_{5b}(T)&=T^5+2T^4-7T^3+T+1.
\end{aligned}
\]

All three displayed factors are irreducible over \(\mathbb F_{19}\). Their roots lie in \(\mathbb F_{19^3}\) and \(\mathbb F_{19^5}\), respectively; these subfields meet in \(\mathbb F_{19}\). Their sum therefore has dimension \(3+5-1=7\) over \(\mathbb F_{19}\), with additive basis

\[
(1,u,u^2,v,v^2,v^3,v^4),
\]

where \(u\) is a root of \(g_3\) and \(v\) a root of \(g_{5a}\). One root of \(g_{5b}\) in \(\mathbb F_{19}[v]\) is

\[
w=6+5v+18v^2+v^3+13v^4.
\]

The companion script verifies \(g_{5b}(w)=0\), generates the Frobenius orbits, and reconstructs the checkpoint's complete 15-row phase-vector table (the zero phase followed by the fourteen roots of \(H\)). This is the root-identity bookkeeping: vectors are coordinates of algebraic roots in the common seven-dimensional additive span, not arbitrary labels or comparisons of unrelated residues.

## 3. Exact first- and second-order centroid equations

The normalized centroid condition is

\[
E:=-1+\sum_{i=5}^{18}\frac{\binom{20}{i}}{19}b_i=0,
\tag{4}
\]

because direct evaluation gives \(f(1)=19E\). Substitute \(y_i=1\) for \(i\in C\) and \(y_i=qz_i\) for \(i\in F\) into (1) and (4), and expand exactly in \(q\):

\[
E=E_0+qE_1+q^2E_2+O(q^3).
\]

The integer constant is

\[
E_0=4305843555,\qquad v_{19}(E_0)=1.
\]

Modulo 19 the first two homogeneous forms are

\[
E_1=2z_5+4z_7+15z_{12}+17z_{16},
\tag{5}
\]

and

\[
\begin{aligned}
E_2={}&10z_5z_7+z_5z_{12}+18z_5z_{16}
+13z_7^2+9z_7z_{12}+12z_7z_{16}\\
&+18z_{12}^2+11z_{12}z_{16}
+14z_{15}^2+10z_{15}z_{16}+3z_{16}^2.
\end{aligned}
\tag{6}
\]

Since \(v_{19}(A)=1/13\), the terms \(AE_1\) and \(A^2E_2\), if nonzero modulo 19, have valuations \(1/13\) and \(2/13\), strictly below the constant carry \(E_0\) (valuation 1) and every subsequent term. Thus both necessary conditions \(E_1=0\) and \(E_2=0\) hold in the residue splitting field.

### First order

Let \(\tau_i\in S:=\{0\}\cup Z(H)\) denote the exact residual phase of \(y_i/A\) for a free witness. Since \(y_5=A\), \(\tau_5=1\). Equation (5) becomes

\[
2\tau_5+4\tau_7+15\tau_{12}+17\tau_{16}=0.
\tag{7}
\]

Using the seven-coordinate root table described above, an exhaustive enumeration of all \(15^3\) choices for \((\tau_7,\tau_{12},\tau_{16})\in S^3\) gives exactly

\[
(\tau_7,\tau_{12},\tau_{16})=(k,k,1),\qquad k\in S.
\tag{8}
\]

The Python verifier reconstructs the table from the factorization of \(H\), checks it against the saved checkpoint, and reproduces all fifteen solutions of (7).

### Second order and all exceptional branches

Put \(\ell=\tau_{15}\). Substitution of (8) into (6) gives

\[
2(k-1)^2+14\ell^2+10\ell=0.
\tag{9}
\]

All cases are covered:

1. **\(\ell=0\).** Equation (9) gives \(2(k-1)^2=0\), hence \(k=1\).
2. **\(\ell\ne0\), \(k=0\).** Then \(H(\ell)=0\) and \(14\ell^2+10\ell+2=0\). Exact Euclidean computation gives
   \[
   \gcd_{\mathbb F_{19}[T]}(H(T),14T^2+10T+2)=1,
   \]
   so this branch is impossible.
3. **\(\ell\ne0\), \(k\ne0\).** Both \(k\) and \(\ell\) are roots of \(H\). Set
   \[
   U=2(k-1)^2=-14\ell^2-10\ell.
   \]
   A common value \(U\) would be a root of both norm resultants
   \[
   N_K(U)=\operatorname{Res}_T(H(T),U-2(T-1)^2),
   \]
   \[
   N_L(U)=\operatorname{Res}_T(H(T),U+14T^2+10T).
   \]
   Reducing coefficients modulo 19, these are
   \[
   \begin{aligned}
   N_K(U)={}&6U^{14}+3U^{13}+18U^{12}+8U^{11}+13U^{10}+5U^9+4U^8\\
   &+18U^7+7U^6+2U^5+13U^4+U^3+8U^2+U,
   \\
   N_L(U)={}&6U^{14}+15U^6+15U^5+18U^4+7U^3+5U^2+2.
   \end{aligned}
   \]
   Their gcd in \(\mathbb F_{19}[U]\) is 1, so this branch is impossible.

The only possible phase pattern is therefore

\[
(\tau_5,\tau_7,\tau_{12},\tau_{15},\tau_{16})=(1,1,1,0,1).
\tag{10}
\]

By the simple-root Hensel uniqueness established in Section 2, (10) is an identity of **actual roots**:

\[
y_5=y_7=y_{12}=y_{16}=A,\qquad y_{15}=0.
\tag{11}
\]

This step is why merely matching leading residues would not have been enough; it is the separability of the residual polynomial (3) that upgrades equal phase labels to equality of the characteristic-zero witnesses.

## 4. Characteristic-zero resultant contradiction

Insert (11), together with \(y_i=1\) for \(i\in C\), into the exact recurrence (1). Define

\[
P(A)=\frac{f(A)}{2A^6},\qquad R(A)=\frac{E(A)}{51}.
\]

The recurrence shows these are integer polynomials of degrees 14 and 15. Their descending coefficient lists are:

```text
P = [
  64859505791, -695313556660, 2941494573530,
  -4682630998140, -8684407386525, 64499032112160,
  -172956807015480, 289979919316920, -337445133885405,
  281000329102220, -167346492835522, 69536833648100,
  -19074036966075, 3082543846200, -220181703300
]

R = [
  140907104, -1547601120, 6765462960, -11656758880,
  -16836393600, 145515495840, -408914986480,
  713778256620, -867899741280, 762042458320,
  -485989753392, 221969011745, -70133773060,
  14371569030, -1688566100, 84428305
]
```

The CA condition makes \(A=y_5\) a root of \(f\), so \(P(A)=0\) (and \(A\ne0\)). The centroid root gives \(f(1)=0\), equivalently \(E(A)=0\), so \(R(A)=0\). But exact integer elimination gives

```text
Res_A(P,R) =
-1483311526956715461607931105736910734887009626608780590624339129484069087229317132822424012180736681763106070608621401900676502338124511103229338033892166859218177477121739023453335991349502830447732117505122768554454570000
```

This integer is congruent to 1 modulo 3, hence is nonzero. Therefore \(P\) and \(R\) have no common root over \(\overline{\mathbb Q}\), contradicting the existence of the required \(A\). Mask \(J=13178\) is excluded.

## 5. Reproduction and precise scope

From a checkout of the \`research/casas-alvero\` branch, run:

```bash
python degree20_m5_r6_mask13178_exact_exclusion.py
```

The script reads the three existing input files in the same directory:

- \`degree20_m5_p19_p17_census.json\`;
- \`degree20_m5_r5_signed_gradient_checkpoint.json\`;
- \`degree20_m5_r6_p19_e2_phase_checkpoint.json\`.

It checks the cross-prime mask membership, reconstructs \(E_0,E_1,E_2\) directly from (1), reconstructs the phase vector table from the irreducible factors of (3), exhausts all first-order phase choices and all second-order exceptional branches, and recomputes the exact characteristic-zero resultant and its coefficient lists.

**What this closes:** only the single unresolved M=5, r=6 mask \(J=13178\). The existing r=6 checkpoint has 18 unresolved masks; after this exclusion, the other 17 masks (and their listed phase assignments) remain. The other M=5 strata, and the maximum multiplicities M=4,3,2, are not addressed by this certificate. No degree-20 proof or unrestricted Casas--Alvero proof is claimed.
