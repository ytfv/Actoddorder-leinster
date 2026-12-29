# Degree-20 seven-support S1 — specialist calculations pending independent proof audit

Support \(S_1=(3,4,10,12,14,15,19)\). This document records a specialist's proposed exact-coincidence and exceptional-root argument. Its calculations are research leads, **not a complete independent reconstruction**. The closing claim in the earlier version that S1 was excluded (and that 57 of 68 masks were eliminated) is not accepted in the current proof ledger.

The nonzero branch's terminal arithmetic is now checked separately in degree20_seven_S1_corrected_resultant_audit.py. Conditional on the specialist's preceding valuation/residue reduction, that verifier derives the common local polynomial \(f(1+aZ)/(19a^3)\) from the Hasse--Taylor expansion; this is valid because each Casas--Alvero witness is also a root of \(f\). The simple residual root at 1 then gives exact coincidence of the selected lifts. The verifier also detects that the older \(Z^{17}+Z-2\) sweep is not the residual polynomial in the \(L=2\) chart: the latter is \(2Z^{17}+Z-3\), and the two share only \(Z-1\). The preceding factor-field/valuation reduction and the zero-pivot branch remain to be independently audited.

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

The common-polynomial Hensel step can be written explicitly. Every
Casas--Alvero witness is a common root of \(f\) and its corresponding
derivative, so all witness shifts are roots of the same \(f(1+U)\).
Under the reported valuation \(v(a)=1/16\) and residue specialization
\(a=c=d=e=1\), the Hasse--Taylor expansion gives
\[
F(Z)=\frac{f(1+aZ)}{19a^3},\qquad
\overline F(Z)=Z^2(2Z^{17}+Z-3).
\]
The coefficient of \(Z^2\) is \(q=16\), that of \(Z^3\) is \(1\), and
the coefficient of \(Z^{19}\) is forced to be \(2\) by \(F(1)=0\).
The root \(1\) of \(2Z^{17}+Z-3\) is simple because its derivative is
\(16\) modulo \(19\). Hence the actual lifts of \(a,c,d,e\), whose
normalized residues are \(1\), are equal by ordinary Hensel uniqueness.
This part is derived in
\`degree20_seven_S1_corrected_resultant_audit.md\`; the remaining
dependency is the preceding p-adic calculation which forces
\(v(a)=1/16\) and those four residues.

Once \(a=c=d=e\) exactly, the linear part of \(G=f(1)/19\) is
\(14a+12c+12d\) modulo \(19\), and therefore is divisible by \(19\)
on this diagonal. Terms involving zero-residue \(b\) or \(f\) also
have valuation greater than \(2v(a)\). The degree-two restricted form
is
\[
G_2=6+8b^2+3b+f^2+17f.
\]
Every other normalized witness is a root of \(\overline F\), hence its
leading residue lies in \(\{0\}\cup V(P)\). The exact resultant checker
shows that \(G_2\) is nonzero on every pair in
\((\{0\}\cup V(P))^2\). Since \(3v(a)>2v(a)\), this is the first
nonzero term of \(G\) on each such branch, and it excludes the
nonzero-pivot S1 case **conditional on the reported preceding
valuation/residue reduction**.

The factor-field reduction forcing \(c=d=e=a\) and \(L=2\), including
the factor equations in \(u\), is still specialist-reported and has not
yet been independently reconstructed by an executable checker.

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



**Status:** the S1 nonzero-pivot branch has a conditional proof: the common
root polynomial and its simple-root Hensel identification are now derived,
and the terminal quadratic/resultant is checked exactly. The p-adic
valuation and factor-field reduction leading to \(v(a)=1/16\) and
\(a=c=d=e\) still need an independent executable reconstruction. The
zero-pivot branch (eight exceptional patterns, higher-order corrections,
and the prime-17 endpoint) is still specialist-reported, not independently
verified. Therefore S1 as a whole remains unresolved; the earlier claim
that 57 of 68 masks have been eliminated is not certified by this audit.
Degree 20 and the full Casas--Alvero conjecture remain unresolved.
