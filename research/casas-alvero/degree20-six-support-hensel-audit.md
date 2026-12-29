# Independent finite-field audit: degree-20 six-support cases A and B

**Status:** exact reproduction of the finite-field tuple enumeration and displayed second-order compatibility tests. This is conditional on the Newton-polygon/Hensel reduction and Taylor formulas recorded in `degree20_six_support_checkpoint.md`; it does not prove those reductions, and it does not treat cases C and D.

The executable certificate is `degree20-six-support-hensel-audit.py`. It uses only the Python standard library and exact arithmetic in \\(\mathbb F_{19^{10}}\\).

## Field and initial roots

Set
[
K=\mathbb F_{19^5}[v]/(v^2+6v+14),
]
where \\(\alpha\\) is the class of (X) modulo
[
X^5+7X^4+8X^3+18X^2+3X+14.
]
The degree-five modulus is checked irreducible by the finite-field criterion; the quadratic extension is irreducible because its discriminant is \\(-1\\), which remains nonsquare in an odd-degree extension of \\(\mathbb F_{19}\\).

The initial polynomials in cases A and B are scalar multiples:
[
P_{0,A}(z)=2z^{17}+z+16,qquad
P_{0,B}(z)=5z^{17}+12z+2=12P_{0,A}(z).
]
Their common distinct root set is
[
\{1,2,v,-v-6,v-11,-v-17\}
\cup
\{\alpha^{19^j},,2-\alpha^{19^j}:0\le j<5\}.
]
The checker verifies all 16 values directly, verifies that (2) is exactly double, and verifies that every other listed root is simple.

## First-order enumeration

The five normalized witness residues are ((r_1,r_2,r_3,r_4,1)), with each of the first four chosen independently from zero or the 16 roots above. The linear constraints are the gradients recorded in the checkpoint:
[
E_A=(9,11,17,17,3),qquad
E_B=(9,0,3,9,17).
]
Exact enumeration gives:

| Case | Tuples satisfying (E\cdot r=0) |
|---|---:|
| A: ((2,4,10,12,18,19)) | 49 |
| B: ((3,4,10,13,18,19)) | 289 |

## Double-root and second-order checks

For each tuple, the checker evaluates the displayed (P_1) and (G_2) formulas from the checkpoint. It verifies (P_1(2)\ne0) in every tuple containing the double root. The split-root sign condition gives:

| Case | Tuples containing residue 2 | No sign assignment | Sign survivors |
|---|---:|---:|---:|
| A | 6 | 6 | 0 |
| B | 49 | 34 | 15 |

All 15 sign-surviving B tuples have residue (2) only in witness slot 2, whose coefficient in (E_B) is zero. Thus that slot contributes no linear correction to the second-order (G)-equation. The remaining exact second-order tests are:

| Case | Second-order tests | Zero residuals |
|---|---:|---:|
| A | 43 | 0 |
| B | 255 | 0 |

Hence neither A nor B has a tuple satisfying the recorded first- and second-order necessary conditions.

## Exact scope and remaining obligations

This independently reproduces the finite-field arithmetic for the two H3-unit supports. It does **not**:
- prove the Newton-polygon root-count assertions used to obtain the initial polynomial;
- prove that the displayed (P_0,P_1,G_2) expansions capture every possible lift;
- eliminate the two higher-degeneracy supports C and D;
- eliminate support size six in general or establish the degree-20 case.

The result should therefore be cited as an independently verified finite-field/Hensel calculation for A and B, not as a proof of degree 20 or of the unrestricted conjecture.
