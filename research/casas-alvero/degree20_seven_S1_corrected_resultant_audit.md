# Degree-20 S1: conditional audit of the corrected terminal residual

Support:
\[
S_1=(3,4,10,12,14,15,19).
\]

The executable check is **degree20_seven_S1_corrected_resultant_audit.py**.
It uses exact polynomial arithmetic over \(\mathbb F_{19}\) and
independently rebuilds the Taylor data from
**degree20_seven_no18_initial_audit.py**.

## What the recurrence audit verifies

Write the six displacement variables in support order as
\((a,b,c,d,e,f)\). The normalized recurrence gives
\[
G_1=14a+12c+12d,
\qquad
(A_2)_1=10a+17c+9d+18e,
\qquad
A_3(0)=1,
\]
where \(G=f(1)/19\) and \(A_k=H_k(f)(1)/19\) are the divided Taylor
coefficients used by the support calculation.

On the specialist-reported nonzero chart, the reduction is claimed to
force \(c=d=e=a\), with the normalized parameter \(L=2\). Setting
\(a=c=d=e=1\), the verified linear form for \(A_2\) gives
\[
q=10+17+9+18=16=-3\pmod {19},
\qquad q=-L-1.
\]
The recurrence-derived quadratic part of \(G\), on this chart, is
\[
G_2=6+8b^2+3b+f^2+17f.
\]

The reduction forcing \(c=d=e=a\) and \(L=2\) is **not** independently
derived by this program. It is an input from the specialist's p-adic
argument, which still needs a line-by-line independent proof audit.

## Corrected residual polynomial: finite algebra only

The specialist's terminal reduction supplies the proposed residual factor
\[
P(Z)=LZ^{17}+Z-(L+1)=2Z^{17}+Z-3.
\]
The script checks its exact factorization:
\[
\begin{aligned}
P(Z)=2&(Z-1)(Z-2)^2(Z^2+6Z-5)(Z^2+9Z-8)\\
 &\cdot(Z^5+2Z^4+9Z^3+9Z^2+4)\\
 &\cdot(Z^5+7Z^4+8Z^3+18Z^2+3Z+14).
\end{aligned}
\]
The two quadratics and two quintics pass independent Rabin
irreducibility checks over \(\mathbb F_{19}\). The root \(1\) is
simple, since \(P'(1)=16\), and the root \(2\) is exactly double.

This is a correction to an older exploratory calculation that used
\[
P_{\rm old}(Z)=Z^{17}+Z-2.
\]
The script verifies
\[
\gcd(P,P_{\rm old})=Z-1.
\]
Thus their other roots are different; the earlier 99,144-value sweep
over roots of \(P_{\rm old}\) is not evidence for the corrected
terminal residual.

**Important proof boundary:** the program treats \(P\) as the residual
polynomial supplied by the specialist reduction. It does not derive an
integral polynomial common to the roots of the different Hasse
derivatives, and does not prove that the actual witness lifts are roots
of this same \(P\). The fact that \(P'(1)\ne0\) would yield exact
coincidence by Hensel uniqueness only after that common-polynomial
bridge has been proved. The witness values are roots of different
Hasse derivatives, not automatically roots of \(f\) itself; the
shortcut \(f(1+aZ)\) is not a valid common-root argument.

## Conditional terminal quadratic/resultant check

Suppose the missing p-adic reduction has been established and the
relevant leading residues \(b,f\) belong to
\(\{0\}\cup V(P)\). If \(G_2=0\), then
\[
f^2-2f+8b^2+3b+6=0.
\]
Set \(A(b)=-8b^2-3b-6\), so \(f^2=2f+A(b)\). Reducing
\(P(f)=2f^{17}+f-3\) modulo this quadratic gives
\[
P(f)\equiv R_0(b)+R_1(b)f.
\]
The norm in the quadratic algebra is the resultant
\[
R(b)=R_0(b)^2+2R_0(b)R_1(b)-A(b)R_1(b)^2.
\]
The checker constructs it exactly using
\[
f^n=r_{0,n}(b)+r_{1,n}(b)f,
\quad r_{0,n+1}=A r_{1,n},
\quad r_{1,n+1}=r_{0,n}+2r_{1,n},
\]
and verifies
\[
\deg R=34,\qquad \gcd(R(b),P(b))=1
\]
in \(\mathbb F_{19}[b]\). This excludes a simultaneous solution of
these two residue equations when both entries are nonzero roots of
\(P\).

The finite check also evaluates the remaining leading-residue cases:
\[
R(0)=16\ne0,\qquad
\gcd(P(b),8b^2+3b+6)=1,
\qquad G_2(0,0)=6\ne0.
\]
So the specialized quadratic has no zero on any pair in
\((\{0\}\cup V(P))^2\).

This last paragraph is an exact finite-field statement about the
specialized leading form. Turning it into a characteristic-zero
exclusion still requires the missing root-lifting/correction argument
that makes this leading form the first nonzero term on every actual
witness branch. In particular, it is not enough to know only the
residue polynomial if some residue roots are multiple.

## Reproduction and scope

Run from the repository root:

    python3 research/casas-alvero/degree20_seven_no18_initial_audit.py
    python3 research/casas-alvero/degree20_seven_S1_corrected_resultant_audit.py

**Verified here:** the Taylor coefficients; the specialization
\(q=-3\); the factorization and root multiplicities of the
specialist-reported \(P\); the old-polynomial mismatch; and the
degree-34 resultant/gcd and leading-residue table.

**Still open:** the p-adic reduction forcing \(c=d=e=a\) and \(L=2\);
the common-root/Hensel bridge across the different Hasse derivatives;
the higher-order analysis at multiple/zero residues; and the separate
\(a=0\) exceptional branch (including its eight-pattern enumeration
and prime-17 endpoint step). Therefore S1 is not declared eliminated
by this audit. The other seven-support cases, degree 20 as a whole, and
the Casas--Alvero conjecture remain unresolved.
