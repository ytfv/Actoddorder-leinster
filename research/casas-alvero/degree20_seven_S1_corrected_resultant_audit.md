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

## The common local root polynomial and its corrected reduction

The specialist's p-adic reduction is an input here: a minimum-valuation
witness displacement \(a\) has \(v(a)=1/16\), the normalized residues of
the four selected displacements \(a,c,d,e\) are all \(1\), and the
normalized parameter is \(L=2\). The recurrence audit independently
gives
\[
q=\overline{A_2(U)/a}
 =10+17+9+18=16=-3\pmod {19},
\qquad \overline{A_3(U)}=1.
\]

There is a common polynomial for the witness lifts. This uses the actual
Casas--Alvero condition correctly: for each derivative order, its
witness \(r_i\) is a common root of \(f\) and that derivative. Therefore
**every** witness \(r_i=1+U_i\) is a root of the same original polynomial
\(f\), not merely of its corresponding derivative.

Since \(f(1)=f'(1)=0\), its Hasse--Taylor expansion at \(1\), divided by
\(19a^3\), is
\[
F(Z):=\frac{f(1+aZ)}{19a^3}
 =\frac{A_2(U)}{a}Z^2+A_3(U)Z^3
  +\sum_{k=4}^{18}A_k(U)a^{k-3}Z^k
  +\frac{20a^{16}}{19}Z^{19}
  +\frac{a^{17}}{19}Z^{20}.
\]
Here \(H_k(f)(1)=19A_k(U)\) for \(2\le k\le18\). The support begins
at index \(3\), so the two final Hasse coefficients are
\(H_{19}(f)(1)=20\) and \(H_{20}(f)(1)=1\).

Under \(v(19)=1\) and \(v(a)=1/16\), all displayed coefficients are
integral. Modulo the maximal ideal, terms \(k=4,\ldots,18\) and the
degree-20 term vanish. The pivot witness \(1+a\) is also a root of
\(f\), so \(F(1)=0\); this fixes the residue of \(20a^{16}/19\) to
\(-q-1=2\). Thus
\[
\overline F(Z)
 =16Z^2+Z^3+2Z^{19}
 =Z^2\underbrace{(2Z^{17}+Z-3)}_{P(Z)}.
\]
For any witness \(1+U_i\), \(F(U_i/a)=0\). Since \(P(1)=0\) and
\(P'(1)=35=16\ne0\) in \(\mathbb F_{19}\), the root \(1\) of
\(\overline F\) is simple. Hensel uniqueness therefore proves that
any witness displacement whose normalized residue is \(1\) has
\(U_i/a=1\) exactly. This supplies the common-root bridge identifying
the actual \(a,c,d,e\) lifts, **conditional on** the preceding p-adic
reduction placing those coordinates in the residue class \(1\).

The script checks the resulting polynomial factor
\[
P(Z)=2Z^{17}+Z-3
\]
and its exact factorization:
\[
\begin{aligned}
P(Z)=2&(Z-1)(Z-2)^2(Z^2+6Z-5)(Z^2+9Z-8)\\
 &\cdot(Z^5+2Z^4+9Z^3+9Z^2+4)\\
 &\cdot(Z^5+7Z^4+8Z^3+18Z^2+3Z+14).
\end{aligned}
\]
The two quadratics and two quintics pass independent Rabin
irreducibility checks over \(\mathbb F_{19}\). The root \(1\) is
simple; the root \(2\) is exactly double.

This corrects an older exploratory calculation that used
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

This finite-field calculation gives a characteristic-zero obstruction
once the preceding p-adic reduction has placed the solution in this
nonzero-pivot chart. Indeed, after the common-root Hensel argument gives
\(a=c=d=e\) exactly, the linear part of
\(G=f(1)/19\) is
\(14a+12c+12d\pmod {19}\), which vanishes on that diagonal. Its
actual contribution therefore has valuation at least \(1+s\), where
\(s=v(a)=1/16\); terms involving zero-residue \(b\) or \(f\) have the
same or larger valuation. The checked quadratic form is nonzero on every
allowed leading-residue pair, so its contribution has exact valuation
\(2s\). Every term of degree at least three has valuation at least
\(3s>2s\). Thus the quadratic term is the first nonzero term of
\(G\), and \(G=0\) is impossible. This argument also covers the
double residual root \(2\) and the zero residual root: it uses their
leading values in the quadratic form, not simple-root uniqueness for
those coordinates.

## Reproduction and scope

Run from the repository root:

    python3 research/casas-alvero/degree20_seven_no18_initial_audit.py
    python3 research/casas-alvero/degree20_seven_S1_corrected_resultant_audit.py

**Verified here:** the normalized Taylor coefficients; the conditional
Hasse--Taylor derivation of the common local root polynomial; the
simple-root Hensel identification of the \(a,c,d,e\) lifts; the
factorization and root multiplicities of \(P\); the old-polynomial
mismatch; and the degree-34 resultant/gcd excluding every leading
residue pair in the nonzero-pivot chart.

**Still open:** an independent derivation of the p-adic valuation
\(v(a)=1/16\) and the preceding reduction placing \(a,c,d,e\) in the
simple residue class \(1\); and the separate \(a=0\) exceptional branch
(including its eight-pattern enumeration, higher-order correction
elimination, and prime-17 endpoint step). Therefore S1 is not declared
eliminated by this audit. The other seven-support cases, degree 20 as a
whole, and the Casas--Alvero conjecture remain unresolved.
