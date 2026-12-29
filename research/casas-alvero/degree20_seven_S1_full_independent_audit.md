# Degree-20 seven-support S1 — specialist calculations pending independent proof audit

Support \(S_1=(3,4,10,12,14,15,19)\). This document records a specialist's proposed exact-coincidence and exceptional-root argument. Its calculations are research leads, **not a complete independent reconstruction**. The closing claim in the earlier version that S1 was excluded (and that 57 of 68 masks were eliminated) is not accepted in the current proof ledger.

The nonzero branch's terminal finite-field arithmetic has now been checked separately in degree20_seven_S1_corrected_resultant_audit.py, but only conditionally on the specialist's preceding reduction. That verifier does not establish that roots of the different Hasse derivatives lie in one common local polynomial. It also detects that the older \(Z^{17}+Z-2\) sweep is not the residual polynomial in the \(L=2\) chart: the latter is \(2Z^{17}+Z-3\), and the two share only \(Z-1\). The zero-residue branch, its eight-pattern enumeration, correction calculation, and prime-17 endpoint are still specialist-reported and lack a self-contained executable reproduction.

## Nonzero first residue a (specialist reduction; partial independent audit)

The specialist argument asserts a minimum shift valuation \(s=1/16\), then
normalizes a minimum-valuation shift \(a\). It reports that the residual
equations give \(q=-L-1\) and \(c+d=2\), and writes
\(c=1+u,d=1-u\). The sum of the 17th-power equations is said to yield a
polynomial divisible by \(u^2\), with quotient factors (ascending
coefficient lists)
[2,11,1], [2,8,1], [13,1,18,8,12,1], [6,1,1,8,7,1].
The specialist reports that the factor-field calculations force \(L=2\)
and \(c=d=1\), and that the remaining relation gives \(e=L-1=1\).
Those factor-field calculations and the derivation of the residual
equations are not yet reproduced by an executable independent checker.

The Hensel-coincidence step is also still conditional: the report says
the relevant normalized coordinates are the same simple root, but a
proof must exhibit the same integral local polynomial for the different
Hasse-derivative witness equations. Simplicity of a proposed residue
factor by itself does not identify roots of different polynomials.

After the reported specialization \(a=c=d=e=1\), the normalized
coefficient recurrence independently gives the terminal quadratic
\[
G_2=6+8b^2+3b+f^2+17f.
\]
Put \(A(b)=-8b^2-3b-6\), so \(f^2=2f+A(b)\). For the reported residual
factor \(P(Z)=2Z^{17}+Z-3\), the new verifier constructs the exact
quadratic-algebra norm/resultant
\[
R(b)=R_0(b)^2+2R_0(b)R_1(b)-A(b)R_1(b)^2
\]
and checks \(\deg R=34\) and \(\gcd(R,P)=1\) over \(\mathbb F_{19}\).
It separately checks the \(b=0\), \(f=0\), and \((b,f)=(0,0)\) leading
residue cases. This finite calculation is sufficient to show that the
specialized quadratic has no zero on the finite set
\((\{0\}\cup V(P))^2\), **provided** the proposed residual factor and
the leading-form reduction are valid for the actual lifts.

The factor-field reduction forcing \(a=c=d=e\), the construction of a
common local polynomial for the different witnesses, and the higher-order
argument showing \(G_2\) is the decisive term remain open.

## Zero first residue a (specialist-reported; executable reproduction pending)

For \(q=0\), the specialist report claims that the Newton residual zero
has multiplicity 3, that at most one exceptional root can occur apart
from the center cluster, and that the equations force \(e^{17}=0\).
It reports the bulk forms
\(G_2=8b^2+f^2\) and \(H_{2,2}=15b^2+7f^2\), followed by an exact
eight-pattern enumeration over \(\mathbb F_{19^4}\). It further reports
that a nonzero exceptional coefficient forces valuation \(v(U)=2s\),
and that a third-order combination eliminates the next unknown lift
coefficient. The claimed residual list is
\(0,0,12,1,5+5i,17,4,5-5i\).

The specialist report then claims that two of these patterns give an
actual coincident witness and that a normalization at prime 17 reduces
the polynomial to \(x^{20}-r^3x^{17}-3r^{19}x\), yielding a contradiction.
None of the eight-pattern enumeration, higher-order correction
calculation, or prime-17 endpoint has yet been independently
reconstructed in a self-contained executable checker. This branch
therefore remains open in the proof ledger.



**Status: not yet independently established.** The specialist's derivation reports both branches excluded, but the zero-residue calculations and prime-17 endpoint have not been independently reconstructed. The nonzero branch's terminal resultant is checked only under the proposed \(c=d=e=a\), \(L=2\), and common-residual-root hypotheses; the derivation of those hypotheses and the Hensel bridge remain proof obligations. Accordingly, this note does not certify S1 as excluded and does not support the numerical claim that 57 of 68 masks have been eliminated. Degree 20 and the full conjecture remain unresolved.
