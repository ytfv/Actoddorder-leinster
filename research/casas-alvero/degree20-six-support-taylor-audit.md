# Independent Taylor audit of the four remaining degree-20 six-support cases

**Status:** exact coefficient-algebra verification only. This audit does not eliminate any of the four supports and does not validate the subsequent Hensel-lifting exclusions.

The six-support checkpoint records four difficult supports after the initial modular sieve and a reported Hensel pass on the other cases:

\[
\begin{aligned}
S_A&=(2,4,10,12,18,19),&
S_B&=(3,4,10,13,18,19),\\
S_C&=(2,4,10,17,18,19),&
S_D&=(4,10,16,17,18,19).
\end{aligned}
\]

I independently reconstructed the normalized coefficient recurrence and expanded the equations through total degree three, using exact integer arithmetic before reduction modulo 19. The checker is [degree20-six-support-taylor-audit.py](degree20-six-support-taylor-audit.py). It uses
\[
c_0=1,\qquad
c_m=-\sum_{j<m}\binom mj c_j(1+X_m)^{m-j},
\]
and
\[
G=\frac{f(1)}{19}
=-1+\sum_{m\in S,\,m<19}
\frac{\binom{20}{m}-20\binom{19}{m}}{19}c_m,
\]
together with
\[
A_k=\frac{f^{[k]}(1)}{19}
=\frac{\binom{20}{k}}{19}
\sum_m\binom{20-k}{m}c_m.
\]

The following checkpoint data reproduce exactly:

| Support | (G) linear part | First nonzero (A_k) data |
|---|---|---|
| (S_A) | (9a+11b+17c+17d+3e) | (A_2=16e+15e^2+17ae+12be+7ce+16de+O(3)); (A_3(0)=1); (A_4(0)=7) |
| (S_B) | (9a+3c+9d+17e) | (A_2=2e+e^2+15ae+4ce+13de+O(3)); (A_3(0)=12); (A_4(0)=3) |
| (S_C) | (4a+17b+18c+18d) | (A_2=8e^2+3de+O(3)); (A_3=-d+O(2)); (A_4(0)=5) |
| (S_D) | (18a+2b+18c) | (A_2=2e^3+13ce^2+13d^2e+12cde); (A_3=2d^2+15cd+O(3)); (A_4=c+O(2)); (A_5(0)=15) |

Here (a,b,c,d,e) correspond, in increasing order, to the five support indices below 19. (O(r)) denotes terms of total degree at least (r), and all displayed coefficients are in (mathbb F_{19}).

This independently confirms the coefficient expansions quoted in [degree20_six_support_checkpoint.md](degree20_six_support_checkpoint.md). It does **not** verify:
- the Newton polygon assertions and root counts;
- the finite-field splitting-field enumeration of residue tuples;
- the treatment of the double root and its two Hensel branches;
- the second-order compatibility calculation;
- the higher-degeneracy case analysis beyond these initial forms.

Those remain separate proof obligations. The next audit should reconstruct the residue-field enumeration and the Hensel correction equations for (S_A,S_B), then the higher-order branches for (S_C,S_D), without treating specialist-reported counts as certificates.


## Independent residue-field and second-order audit

The finite-field/Hensel arithmetic for the two (A_3)-unit cases has now been independently re-executed by [degree20_six_support_residue_audit.py](degree20_six_support_residue_audit.py), using only the Python standard library.

The checker constructs (mathbb F_{19^{10}}) from an explicitly tested irreducible degree-ten modulus (Rabin criterion), splits the squarefree degree-16 residue polynomial completely, and verifies all 16 distinct roots. It then exhausts every four-coordinate assignment from ({0}) together with those roots, with the fifth coordinate fixed to (1), subject to the exact linear condition (E\cdot r=0).

| Case | First-order tuples | Tuples using double residue 2 | Signed double-root branches | Simple second-order tests | Survivors |
|---|---:|---:|---:|---:|---:|
| A: (2,4,10,12,18,19) | 49 | 6 | 0 | 43 | 0 |
| B: (3,4,10,13,18,19) | 289 | 49 | 15 | 240 | 0 |

Crucially, the script now checks that (P_1(2)\ne0) for **every** first-order tuple. This is the hypothesis needed for the double residue to split into its two half-order Hensel branches. In case B, all 15 signed branches use the double residue only in the second coordinate, whose (G)-gradient coefficient is zero; their remaining second-order centroid condition is nonzero. The simple-root second-order test was also run on the all-\(\{0,1\}\) residue patterns, even though those are already excluded by the separate two-value lemma, so this part of the computation does not rely on that exclusion.

This verifies the stated finite-field enumeration and the recorded second-order compatibility calculation for cases A and B. It does **not** prove the Newton-polygon reductions that produce the initial polynomials and Taylor forms, and it does not address the two higher-degeneracy cases (S_C,S_D). The degree-20 problem therefore remains open in this research track.
