# Independent exact Hensel audit: the two degree-20 six-support H3-unit cases

**Result:** the finite-field root enumeration and second-order compatibility tests for the two H3-unit cases in [degree20_six_support_checkpoint.md](degree20_six_support_checkpoint.md) have now been independently reproduced. This is not a proof of the full six-support exclusion: two higher-degeneracy supports remain, and the valuation/Newton-polygon bridge still needs a fully audited write-up.

## Exact splitting field

The common initial polynomial is
\[
P_0(Z)=5Z^{17}+12Z+2\in\mathbb F_{19}[Z].
\]
Its factorization has:
- the simple root (1);
- the double root (2);
- two irreducible quadratic factors (Z^2+6Z-5) and (Z^2+9Z-8);
- two irreducible quintic factors
\[
Z^5+7Z^4+8Z^3+18Z^2+3Z+14,
\quad
Z^5+2Z^4+9Z^3+9Z^2+4.
\]

The checker constructs
\[
K=\mathbb F_{19}[t]/(h(t))[v]/(v^2+6v+14),
\]
where (h(t)=t^5+7t^4+8t^3+18t^2+3t+14). It verifies the degree-five polynomial is irreducible using the Frobenius criterion. The quadratic extension is irreducible because its discriminant is (-20\equiv-1\pmod{19}), and (-1) is nonsquare in (mathbb F_{19^5}) (since (19^5\equiv3\pmod4)).

All sixteen distinct roots are explicitly constructed and checked in (K): the two rational roots, the two pairs of quadratic roots, and the five Frobenius conjugates of each quintic root. The derivative check shows that only (2) is repeated, and it is exactly double because (P_0) has degree 17. Thus the list accounts for all seventeen roots with multiplicity.

## Tuple enumeration and second-order test

For each case the fifth residue is fixed to (1), and the first four residues range over (\{0\}\cup\operatorname{Roots}(P_0)). The exact linear condition (E\cdot r=0) leaves:

| Case | Compatible tuples | No double-root entry | Double-root entry | Sign-compatible double-root tuples |
|---|---:|---:|---:|---:|
| A: (S=(2,4,10,12,18,19)) | 49 | 43 | 6 | 0 |
| B: (S=(3,4,10,13,18,19)) | 289 | 240 | 49 | 15 |

For each tuple, the checker evaluates
\[
A=A_{2,\mathrm{quad}}(r),\qquad
B=\nabla A_3\cdot r,\qquad
L_1=-(A+B+h_4+L),
\]
and
\[
P_1(Z)=A+BZ+h_4Z^2+L_1Z^{17}+LZ^{18}.
\]
It verifies (P_1(2)\ne0) for every compatible tuple. Therefore a tuple containing the double root requires the signed half-order correction condition
\[
\sum_{i:r_i=2}\epsilon_i E_i=0,
\qquad \epsilon_i\in\{-1,1\}.
\]
Case A has no such assignment. In case B, all fifteen sign-compatible tuples put the double root only at the second coordinate, whose coefficient (E_2) is zero. Its correction therefore contributes nothing to the next equation.

For simple roots the first correction is
\[
\delta_i=-\frac{P_1(r_i)}{P_0'(r_i)}.
\]
The exact second-order compatibility condition is
\[
\sum_i E_i\delta_i+G_{\mathrm{quad}}(r)=0.
\]
The checker finds zero solutions in both cases, including the fifteen sign-compatible double-root cases in B.

## Reproduction

Run:
```bash
python3 research/casas-alvero/degree20-six-support-hensel-audit.py
```
The program uses only the Python standard library, exact arithmetic in the explicitly constructed finite field, and asserts the root set, all tuple counts, all double-root sign cases, and the final zero-survivor counts.

## Scope and remaining gap

This independently verifies the finite-field calculations reported for cases A and B. It does not independently prove the Newton-polygon valuation (1/16), the initial-form reduction from a characteristic-zero CA polynomial to these residue tuples, or the Hensel expansion formula itself. Those are mathematical lemmas, not consequences of running the finite-field script.

The two higher-degeneracy cases
\[
(2,4,10,17,18,19),\qquad (4,10,16,17,18,19)
\]
remain unresolved in the current six-support attack. Their low-order Taylor coefficients are independently checked in [degree20-six-support-taylor-audit.md](degree20-six-support-taylor-audit.md); their higher-order residue and lifting branches still need an independent exact audit.

### Cross-check against the independent Cantor–Zassenhaus implementation

A second implementation, [degree20_six_support_residue_audit.py](degree20_six_support_residue_audit.py), constructs \(\mathbb F_{19^{10}}\) using a different degree-10 modulus and factors the squarefree initial polynomial by deterministic-seed Cantor–Zassenhaus. It independently reports 42 and 238 simple-root tuples after removing the one-value patterns, and the same 6/49 double-root counts and 0/15 first-order sign survivors. The explicit tower-field checker above counts all simple-root tuples before that separate one-value exclusion (43 and 240); its second-order equation rejects those extra one-value tuples as well. Thus the two implementations agree on the relevant two-witness-filtered counts and the final zero-survivor result.
