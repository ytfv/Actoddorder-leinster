# Degree 20, maximum multiplicity five, r=6: mask 467 nonzero-phase branch

**Status (restricted subcase only):** the certificate excludes the specialisation in which y8=y10=y18=q and all five other free witnesses are exactly zero. It does **not** exclude the entire nonzero-active phase branch: the five inactive free witnesses may take nonzero roots of the residual phase polynomial. See `degree20_m5_r6_mask467_phase_coverage_audit_20261229.md`.

## 1. Position in the existing census

The inputs are:

- `degree20_m5_p19_p17_census.json`;
- `degree20_m5_r6_p19_e2_phase_checkpoint.json`;
- `degree20_m5_r6_centroid_special_checkpoint.md).

The current special-case checkpoint identifies five (r=6), (y_5=1) masks (467,1043,1555,10375,10907). The other 167 (r=6) masks are treated separately in `degree20_m5_r6_p19_nonspecial_proof.md`.

For (J=467), the centroid-witness indices are
[
J_0=\{5,6,9,11,12,13\},
]
and the free indices are
[
F=\{7,8,10,14,15,16,17,18\}.
]
The special checkpoint records the exact first-order data
[
L=2\alpha_8+4\alpha_{10}+13\alpha_{18}=0,
\qquad
c_0=16\alpha_8+15\alpha_{10}+\alpha_{18}.
]
Its finite phase classification for the nonzero-active branch leaves only
[
(\alpha_8,\alpha_{10},\alpha_{18})=(1,1,1)
]
after the common phase normalization, hence (c_0=16+15+1=32=13) in (mathbb F_{19}).

## 2. Why this phase pattern fixes the actual witnesses

The leading normalized root equation is
[
H_0(z)=z+c_0-(1+c_0)z^{14}
      =z-6+5z^{14}\quad (\bmod 19).
]
We have
[
H_0(1)=0,\qquad H'_0(1)=1+70=14\ne0\quad (\bmod 19),
\qquad H_0(0)=13\ne0.
]

The three witnesses with phase (1) are roots of the same polynomial (f), in the same simple Hensel residue class. Uniqueness of the Hensel lift therefore gives
[
y_8=y_{10}=y_{18}=q
]
for one actual nonzero root (q).

For any other free index (i\in F\setminus\{8,10,18\}), phase zero means (y_i/q\equiv0\pmod{\mathfrak m}). If (y_i\ne0), it would give a deeper root whose normalized residue is zero, contradicting (H_0(0)=13\ne0). Thus these witnesses are exactly zero. The centroid witnesses are exactly (1), because the residue root (1) of the (p=19) reduction is simple. Consequently this branch has the exact assignment
[
\begin{aligned}
&y_5=y_6=y_9=y_{11}=y_{12}=y_{13}=1,\\
&y_8=y_{10}=y_{18}=q,\\
&y_7=y_{14}=y_{15}=y_{16}=y_{17}=0.
\end{aligned}
\]
The remaining CA conditions include (f(1)=f(q)=0), with (q\ne0).

## 3. Exact recurrence and the two univariate equations

Use
[
f(X)=\sum_{i=5}^{20}\binom{20}{i}b_iX^i,
\qquad b_{20}=1,\quad b_{19}=-1,
]
and descend
[
b_i=-\sum_{j=i+1}^{20}
       \binom{20-i}{j-i}b_jy_i^{j-i}
       \qquad (i=18,\ldots,5).
]
Substitute the witness assignment above, treating (q) as an indeterminate. Define
[
E(q)=-1+\sum_{i=5}^{18}\frac{\binom{20}{i}}{19}b_i(q).
]
The binomial quotients are integers. Since (b_{19}=-1) and (b_{20}=1),
[
f(1)=19E(q).
]
Also (f(q)=q^5F(q)), where
[
F(q)=\sum_{i=5}^{20}\binom{20}{i}b_i(q)q^{i-5}.
]
Thus a CA polynomial in this branch would give (E(q)=F(q)=0).

The exact coefficient lists below are in ascending powers of (q):
[
\begin{aligned}
E(q)=\;&-8818498367
+119618815660q
-595748321990q^2\\
&+1463245349280q^3
-1954730902410q^4
+1444817396880q^5\\
&-551442691800q^6
+84356672400q^7
+0q^8
+1673305920q^9\\
&-6871406256q^{10}
+6181016400q^{11}
-1599918450q^{12},
\end{aligned}
]
and
[
\begin{aligned}
F(q)=\;&-215654376384
+2991003230160q
-15434991618480q^2\\
&+39941270612880q^3
-57687835194080q^4
+48152145201160q^5\\
&-22598149982720q^6
+5216091941580q^7
-241079913120q^8\\
&-75562077360q^9
-162441020448q^{10}
+197111809440q^{11}\\
&-78740319840q^{12}
+8831168840q^{13}
+1285566200q^{14}
-349499755q^{15}.
\end{aligned}
]

These polynomials are recomputed from the witness recurrence by
`degree20_m5_r6_mask467_nonzero_phase_bezout_20261229.js`, not hard-coded as the calculation. The program then checks that the recomputed coefficient arrays equal the lists above.

## 4. Coprimality certificate modulo 23

The leading coefficients reduce to
[
\operatorname{lc}(\bar E)=6,\qquad
\operatorname{lc}(\bar F)=11\quad (\bmod 23),
]
so the degrees remain (12) and (15).

Let the following coefficient lists be ascending:
[
\begin{aligned}
U(q):\;&(1,10,10,11,11,17,6,17,13,7,2,15,7,1,19),\\
V(q):\;&(17,20,0,1,5,2,18,9,16,9,6,21).
\end{aligned}
]
Direct polynomial multiplication modulo (23) gives the exact identity
[
U(q)\bar E(q)+V(q)\bar F(q)=1
\quad\text{in }\mathbb F_{23}[q].
]
The executable verifier checks every coefficient of this identity. Hence
[
\gcd_{\mathbb F_{23}[q]}(\bar E,\bar F)=1.
]
Because both degrees are preserved, a nonconstant common factor over (mathbb Q) would, by Gauss's lemma, yield a nonconstant common factor after reduction modulo (23). Therefore
[
\gcd_{\mathbb Q[q]}(E,F)=1.
]
No (q) in any characteristic-zero extension can satisfy both (E(q)=0) and (F(q)=0). This excludes the nonzero-active phase branch of mask (467).

## 5. Reproduction

Run:
```sh
node degree20_m5_r6_mask467_nonzero_phase_bezout_20261229.js
```
The script uses only `BigInt`, exact integer arithmetic, and arithmetic modulo (23). It verifies the descended (E,F) coefficient arrays, the preserved degrees, and the modular Bezout identity.

## 6. Remaining gap

The other branch of mask (467) is **not** covered. If all active phases vanish at the outer scale, then (c_0=0) and
[
H_0(z)=z(1-z^{13}).
]
A zero phase at that scale may correspond to a deeper nonzero root, so it cannot simply be replaced by the exact witness value zero. The special checkpoint explicitly leaves this deeper-root branch unresolved. The subcase in which every free witness is exactly zero is already excluded by
[
E(0)=-8818498367\ne0,
]
but this does not handle one or more genuinely deeper nonzero witnesses.

Masks (1043,1555,10375,10907) also remain outside this certificate. Thus this file proves only the stated specialisation. Mask 467 remains open pending the mixed-phase analysis; no claim is made that (M=5), degree (20), or the Casas–Alvero conjecture is settled.


## Subsequent full-branch result

The restricted specialisation above is subsumed by the exact full nonzero-active phase exclusion in [degree20_m5_r6_mask467_nonzero_phase_E2_resultant_20261229.md](degree20_m5_r6_mask467_nonzero_phase_E2_resultant_20261229.md). That later certificate retains all possible phases of the inactive free witnesses and closes the entire c0=13 branch. The all-zero-active c0=0 branch remains open.
