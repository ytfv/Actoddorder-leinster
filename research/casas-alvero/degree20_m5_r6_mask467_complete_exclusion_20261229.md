# Complete characteristic-zero exclusion of degree-20 M=5 mask 467

**Result:** mask (J=467) is completely excluded, conditional only on the exact (p=19) phase/outer-scale reductions recorded in `degree20_m5_r6_centroid_special_checkpoint.md`. Both branches of that reduction are now covered:
1. nonzero-active outer phase, by `degree20_m5_r6_mask467_nonzero_phase_bezout_20261229.md`;
2. all-zero outer phase with its possible deeper root, by the exhaustive exact verifier `degree20_m5_r6_mask467_deeper_branch_bezout_20261229.js`.

This is one mask exclusion, not a proof of all (M=5) or of the degree-20 conjecture.

## 1. Setup and branch dichotomy

For (J=467), the centroid indices and free indices are
[
J_0=\{5,6,9,11,12,13\},\qquad
F=\{7,8,10,14,15,16,17,18\}.
]
As in the special-case checkpoint, at an outer minimum (q) the normalized residual polynomial is
[
H_0(z)=z+c_0-(1+c_0)z^{14},\qquad
c_0=16\alpha_8+15\alpha_{10}+\alpha_{18},
]
and the first-order equation is
[
2\alpha_8+4\alpha_{10}+13\alpha_{18}=0.
]
There are two cases.

**Nonzero-active case: an independent exact phase certificate.** Put
[
a=\alpha_8,qquad b=\alpha_{10},qquad c=\alpha_{18},qquad C=c_0.
]
The recorded linear equations are
[
2a+4b+13c=0,qquad C=16a+15b+c.
]
Over (mathbb F_{19}), these imply
[
c=13a+7b,qquad C=10a+3b.
]
At least two of (a,b,c) must be nonzero.

If (a=0), then (b
e0); normalize (b=1), giving (c=7,C=3). The required root equation for (c) fails:
[
H_3(7)=7+3-4\cdot7^{14}=4\ne0\pmod{19}.
]
So (a\ne0), and we may normalize (a=1). Then (c=13+7b, C=10+3b). If (b=0), the nonzero (c) must satisfy (H_C(c)=0), but this value is (Q(0)=6\ne0). If (c=0), then (b=9), and the required (H_C(b)=0) fails because (P(9)=8\ne0).

It remains that (a,b,c\ne0). Both (b) and (c) must be roots of (H_C(z)=z+C-(1+C)z^{14}). Substitution gives
[
P(b)=4b+10-(11+3b)b^{14},qquad
Q(b)=4+10b-(11+3b)(13+7b)^{14}.
]
In ascending coefficient order, these are
[
egin{aligned}
P:&\ (10,4,0,0,0,0,0,0,0,0,0,0,0,0,8,16),\\
Q:&\ (6,13,4,3,18,7,17,3,6,3,15,5,16,3,9,5).
end{aligned}
]
The following exact identity holds in (mathbb F_{19}[b]):
[
U(b)P(b)+V(b)Q(b)=b-1,
]
where the ascending coefficient lists are
[
egin{aligned}
U:&\ (1,3,16,6,12,0,11,0,18,10,10,6,9,13),\\
V:&\ (14,18,18,10,18,0,2,16,16,0,5,10,4,4).
end{aligned}
]
Thus (b=1), and then (c=1,C=13). The identity and boundary evaluations are independently verified by `degree20_m5_r6_mask467_phase_classifier_20261229.js`; since the Bezout identity is polynomial, it excludes other common roots in every extension of (mathbb F_{19}).

The unique nonzero-active phase is therefore
[
(a,b,c)=(1,1,1),qquad c_0=13.
]
Then (H_0(z)=z-6+5z^{14}), with (H_0(1)=0), (H'_0(1)=14\ne0), and (H_0(0)=13\ne0). The three equal simple phases lift to one actual root (q); all other free zero phases must be exactly zero.
[
(\alpha_8,\alpha_{10},\alpha_{18})=(1,1,1),\quad c_0=13.
]
Then (H_0(z)=z-6+5z^{14}), with (H_0(1)=0), (H'_0(1)=14\ne0), and (H_0(0)=13\ne0). The three equal simple phases lift to one actual root (q); all other free zero phases must be exactly zero. The resulting exact witness assignment and its coprime (E,F) certificate are given in the preceding nonzero-phase proof note. This eliminates that branch.

**All-zero-active case.** Here every free witness has zero phase at the outer scale, so (c_0=0) and
[
H_0(z)=z(1-z^{13}).
]
This is the branch that could not be dismissed by merely setting the zero phases equal to zero. Its root at (z=0) is simple:
[
H'_0(0)=1.
]
The other thirteen roots are the simple (13)-th roots of unity. Thus among the fourteen nonzero roots in the heavy cluster, precisely one root lies in the deeper zero-residue disc. Call it (t). It is nonzero: the exact root (0) has multiplicity exactly five, so after removing (X^5) the residual polynomial does not vanish at (0). Hensel uniqueness at the simple zero of (H_0) shows there is exactly one such deeper nonzero root (t).

All free derivative witnesses lie in that zero-residue disc. Each is a root of (f), so it is either the exact root (0), or the unique deeper root (t). Therefore there is a subset
[
S\subseteq F
]
such that
[
y_i=t\ (i\in S),\qquad y_i=0\ (i\in F\setminus S).
]
This is the exhaustive reduction of the all-zero-active case; no assumption is made that all free witnesses are zero.

## 2. Exact equations for each subset

For every (S\subseteq F), specialize the witness variables by
[
y_i=
\begin{cases}
1,&i\in J_0,\\
t,&i\in S,\\
0,&i\in F\setminus S.
\end{cases}
]
Descend the exact integer recurrence
[
b_{20}=1,\quad b_{19}=-1,\qquad
b_i=-\sum_{j=i+1}^{20}\binom{20-i}{j-i}b_jy_i^{j-i}
\quad (i=18,\ldots,5).
]
Set
[
E_S(t)=-1+\sum_{i=5}^{18}\frac{\binom{20}{i}}{19}b_i(t),
\qquad
F_S(t)=\frac{f(t)}{t^5}
       =\sum_{i=5}^{20}\binom{20}{i}b_i(t)t^{i-5}.
]
All coefficients are integers. The centroid root (1) forces (E_S(t)=f(1)/19=0). If (S\ne\varnothing), at least one derivative witness equals the nonzero root (t), so (f(t)=0), hence (F_S(t)=0).

If (S=\varnothing), the recurrence gives the exact integer
[
E_{\varnothing}(0)=-8818498367\ne0,
]
so this assignment is excluded immediately.

## 3. The 255 exact coprimality certificates

For each of the other (255) subsets (S\ne\varnothing), the verifier searches the fixed prime list
[
\{5,7,11,13,17,23,29\}.
]
It finds a prime (p_S) for which both polynomial degrees are preserved and constructs polynomials (U_S,V_S\in\mathbb F_{p_S}[t]) satisfying
[
U_S(t)\,\overline{E_S}(t)
+V_S(t)\,\overline{F_S}(t)=1.
]
The code checks this identity coefficient-by-coefficient, using exact finite-field polynomial division. Therefore (E_S,F_S) are coprime over (mathbb Q[t]). Indeed, a nonconstant common factor over (mathbb Q) would have a primitive integral representative; since both leading coefficients are nonzero modulo (p_S), this factor would remain nonconstant modulo (p_S), contradicting the displayed Bezout identity.

The selected-prime census is:

| Prime | Number of subsets |
|---:|---:|
| 5 | 16 |
| 7 | 68 |
| 11 | 88 |
| 13 | 36 |
| 17 | 1 |
| 23 | 42 |
| 29 | 4 |
| **Total** | **255** |

For every nonempty (S), the common-root requirement (E_S(t)=F_S(t)=0) is therefore impossible in characteristic zero. Together with the empty subset, this excludes the entire all-zero-active branch.

## 4. Reproduction

Run:
```sh
node degree20_m5_r6_mask467_deeper_branch_bezout_20261229.js
```
The program:
- enumerates all (256) subsets of the eight free indices;
- recomputes the exact integer (b_i(t)), (E_S(t)), and (F_S(t)) from the descending recurrence;
- checks the empty-subset value exactly;
- for each of the (255) nonempty subsets, finds a degree-preserving prime and constructs (U_S,V_S) by extended Euclid;
- verifies (U_S\bar E_S+V_S\bar F_S=1) exactly in the selected finite field;
- prints all (255) Bezout certificates, including the chosen prime, degrees, leading coefficients and coefficient lists of (U_S,V_S).

Only JavaScript `BigInt` and small-prime exact arithmetic are used. There is no floating-point computation, root approximation, or numerical evidence.

## 5. Conclusion and remaining degree-20 frontier

Combining the nonzero-active and all-zero-active exclusions, **the (M=5, r=6, J=467) mask is completely excluded** under the stated phase/Hensel reductions.

The other four centroid-(y_5) exceptional masks
[
1043,\quad1555,\quad10375,\quad10907
]
are not covered by this certificate. The (r=5) stratum and the (167) non-special (r=6) masks have their separate provisional branch certificates in the research directory. No conclusion is claimed here for the four remaining specials, the higher (r) strata, all of (M=5), (M=2,3,4), or the full degree-20 Casas–Alvero conjecture.
