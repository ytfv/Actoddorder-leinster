# Degree-20 seven-support S1 — specialist calculations pending independent proof audit

Support \(S_1=(3,4,10,12,14,15,19)\). This document records a specialist's proposed exact-coincidence and exceptional-root argument. Its calculations are research leads, **not a complete independent reconstruction**. The closing claim in the earlier version that S1 was excluded (and that 57 of 68 masks were eliminated) is not accepted in the current proof ledger.

The nonzero branch's terminal finite-field arithmetic has now been checked separately in degree20_seven_S1_corrected_resultant_audit.py, but only conditionally on the specialist's preceding reduction. That verifier does not establish that roots of the different Hasse derivatives lie in one common local polynomial. It also detects that the older \(Z^{17}+Z-2\) sweep is not the residual polynomial in the \(L=2\) chart: the latter is \(2Z^{17}+Z-3\), and the two share only \(Z-1\). The zero-residue branch, its eight-pattern enumeration, correction calculation, and prime-17 endpoint are still specialist-reported and lack a self-contained executable reproduction.

## Nonzero first residue a (specialist derivation; not fully reproduced)

Minimum shift valuation \(s=1/16\), even if the \(A_2\) constant merely vanishes modulo 19 instead of identically: its valuation is at least 1 while \(s<1\), and \(H_3\) is a unit after division by 19. Normalize actual shift \(a\). The residual equations give \(q=-L-1\) and \(c+d=2\). Put \(c=1+u,d=1-u\). The sum of the 17th-power equations yields a polynomial whose quotient by \(u^2\) has factors (ascending coefficient lists)
[2,11,1], [2,8,1], [13,1,18,8,12,1], [6,1,1,8,7,1].
In each field, verified \(L=2,\ e=1+8u\ne0,\ P(e)\ne0\); at \(u=\pm1\), direct \(e=9,12,\ P(e)=2,6\). Hence \(c=d=1\). The relation for \(q\) yields \(e=L-1\), with cases \(e=0,1,\deg17\). In all, \(P'(1)=1-2L\) is a unit and the constant \(P_0\) is a unit; actual \(a,c,d\) are the SAME simple root, so the G-linear contribution is negligible on this restriction. Unlike earlier incorrect scripts, no derivative-root equation is treated as independent after normalization, and no nonzero Hensel correction is dropped.

After the reported specialization, the normalized recurrence independently gives the following terminal quadratic form:
\(G_2=6a^2+8b^2+3ab+f^2+17ef\).
Write \(f^2=2ef+A(b)\), \(A=-8b^2-3b-6\); iterate residual powers to form resultant \(r_0^2+2er_0r_1-Ar_1^2\) of degree 34. Its gcd with \(P(b)\) is 1 in each of the three fields. The value at \(b=0\) is nonzero and \(\gcd(8b^2+3b+6,P)=1\) in all cases. The degree-17 field modulus [2 repeated 17 times,1] passes Rabin irreducibility.

## Zero first residue a (specialist-reported; executable reproduction pending)

For \(q=0\), the Newton residual zero has multiplicity 3, permitting at most one exceptional root besides the center of multiplicity at least 2. The equations exclude \(c=-d\ne0,\ e=8c\), and force \(e^{17}=0\). Recomputed \(G_2=8b^2+f^2\) on the bulk and \(H_{2,2}=15b^2+7f^2\). No nontrivial bulk zero of the former since 11 is not in \(\mu_8\). Exact subset enumeration over GF(19^4) yields eight patterns. The specialist report says the nonzero \(E_J\) forces exceptional valuation \(v(U)=2s\). Simple bulk relative corrections are \(O(t)\), so \(G=0\) forces \(U=t^2u+O(t^3)\) through the unit \(E_J\), with unknown next correction \(w\). The expansion
\[
f(1+U)/(19U^2)=A_2+A_3U+O(t^4)
\]
is valid (the \(H_{19}\) term has valuation at least \(-1+34s>3s\)). At order \(t^3\) eliminate \(w\) via \(E_JF_3-q_JG_3\), not via a raw quadratic evaluation. Independent residuals:
\(0,0,12,1,5+5i,17,4,5-5i\).

The specialist report further claims that for the first two exceptional patterns, \(w_3=w_{19}=1\) are an actual coincident witness. Now normalize at prime 17 by a maximal-norm root. Only indices 3 and 19 survive; common witness \(r\) gives normalized \(c_3=-r^3,c_{19}=-r^{19}\) (all \(\binom{19}{m}\) for \(m=3,4,10,12,14,15\) vanish mod17). Ordinary polynomial is \(x^{20}-r^3x^{17}-3r^{19}x\). If \(r=0\) there is no unit root; otherwise \(f(r)=-3r^{20}\ne0\), contradiction.

**Status: not yet independently established.** The specialist's derivation reports both branches excluded, but the zero-residue calculations and prime-17 endpoint have not been independently reconstructed. The nonzero branch's terminal resultant is checked only under the proposed \(c=d=e=a\), \(L=2\), and common-residual-root hypotheses; the derivation of those hypotheses and the Hensel bridge remain proof obligations. Accordingly, this note does not certify S1 as excluded and does not support the numerical claim that 57 of 68 masks have been eliminated. Degree 20 and the full conjecture remain unresolved.
