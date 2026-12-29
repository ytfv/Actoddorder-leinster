# Direct characteristic-13 exclusion of the reduced support \(\{3,4,19\}\)

The six-support candidate
\[
S=(3,4,9,10,12,19)
\]
has, after reduction modulo 13 in the binomial basis, surviving indices exactly
\[
T=\{3,4,19\},
\]
because
\[
\binom{20}{3}\equiv9,\quad
\binom{20}{4}\equiv9,\quad
\binom{20}{19}\equiv7\pmod{13},
\]
whereas \(\binom{20}{9},\binom{20}{10},\binom{20}{12}\) are divisible by 13. The coefficients at the three surviving indices may themselves reduce to zero; the three-index algebraic system allows zero/collapsed coefficient and witness values.

The reduced polynomial is still a centered degree-20 Hasse–CA polynomial over the algebraic closure of \(\mathbb F_{13}\): roots and witnesses are integral before reduction; for every index whose binomial factor vanishes, the corresponding Hasse derivative has zero constant term after reduction and shares the exact root 0 with the polynomial. For the surviving indices, the original witness equations reduce. The derivative-one witness is normalized to 1.

The three-index system from [sparse_three_support.md](sparse_three_support.md) is an algebraic consequence of the three witness equations. Its finite-field gcd certificate can be applied directly in characteristic 13 here; the large-prime condition in that note is needed when reducing an *unknown characteristic-zero three-support solution* modulo a prime, not when an actual characteristic-13 CA reduction has already been obtained. All denominators in this instance are nonzero:
\[
A=\binom{20}{3}=9,\ B=\binom{20}{4}=9,\ C=\binom{20}{19}=7,
\quad K=\binom43=4,\ L=\binom{19}3=7,\ M=\binom{19}4=2,
\]
\[
D=CL-A=1,\quad E=B-CM=8,
\quad E(K-A)=12,\quad EK=6,\quad 1-A=5.
\]
The dedicated checker uses exact integer binomial coefficients before reduction (unlike the large-prime loop's modular factorial formula, which assumes the characteristic exceeds the indices). It verifies \(\gcd(D_0,R)=1\), forms the squarefree part of \(F_y\), and checks that the two equations in \(x\) have no common root on every component of the quotient algebra in \(y\).

Run:
```bash
node research/casas-alvero/degree20_p13_three_support_exclusion.js
```

**Consequence:** this particular six-support candidate is excluded by a direct \(\mathbb F_{13}\) calculation. This is not an application of a characteristic-zero theorem to a small-characteristic polynomial; it is a separate finite-characteristic verification of the reduced CA system. The other thirteen first-order survivors are not affected by this calculation.
