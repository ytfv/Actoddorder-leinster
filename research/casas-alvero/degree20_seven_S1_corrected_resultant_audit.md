# Degree-20 S1: corrected nonzero-branch root polynomial and resultant

Support:
\[
S_1=(3,4,10,12,14,15,19).
\]

The executable check is **degree20_seven_S1_corrected_resultant_audit.py**.
It uses only the Python standard library and the repository's normalized
Taylor-recurrence checker.

## The corrected common local-root polynomial

Write the six witness displacements in support order as
\((a,b,c,d,e,f)\), with the derivative-order-one witness normalized to
\(1\). The existing recurrence audit verifies
\[
G_1=14a+12c+12d,
\qquad
(A_2)_1=10a+17c+9d+18e,
\qquad
A_3(0)=1,
\]
where \(G=f(1)/19\) and \(A_k=H_k(f)(1)/19\) for
\(2\le k\le18\).

On the reported nonzero chart, the specialist reduction gives
\[
c=d=1,\qquad L=2,\qquad e=L-1=1
\]
after normalizing the pivot \(a=1\). The coefficient data then give
\[
q=\overline{A_2/a}
 =10+17+9+18
 =16=-3\pmod {19},
\qquad q=-L-1.
\]
The preceding \(u\)-factorization that forces these residue identities is
still a separate proof obligation; this verifier does not claim to have
reconstructed that step.

The common-root/Hensel bridge can, however, be made explicit once those
residues are known. Let \(v(19)=1\), \(v(a)=1/16\), and let \(a\) be
a minimum-valuation displacement. All other displacements divided by
\(a\) are integral. Since the normalized polynomial has a common root
at \(1\) with its first derivative,
\[
f(1)=H_1(f)(1)=0.
\]
The support starts at index 3, so the Hasse Taylor coefficients satisfy
\[
H_k(f)(1)=19A_k\quad(2\le k\le18),\qquad
H_{19}(f)(1)=20,\qquad H_{20}(f)(1)=1.
\]
Consequently the same polynomial \(f\), rescaled at the pivot, gives
\[
F(Z):=\frac{f(1+aZ)}{19a^3}
 =\frac{A_2}{a}Z^2+A_3Z^3
  +\sum_{k=4}^{18}A_ka^{k-3}Z^k
  +\frac{20a^{16}}{19}Z^{19}
  +\frac{a^{17}}{19}Z^{20}.
\]
Every coefficient is integral. Modulo the maximal ideal, the sum from
\(k=4\) to \(18\) and the final degree-20 term vanish. Since the pivot
itself is a root, \(F(1)=0\), so the residue of
\(20a^{16}/19\) is \(-q-1=L=2\). Thus
\[
\overline F(Z)
 =-3Z^2+Z^3+2Z^{19}
 =Z^2\underbrace{(2Z^{17}+Z-3)}_{P(Z)}.
\]

This is a common integral local polynomial for all the normalized witness
roots: each \(1+\delta_i\) is a root of the same Casas--Alvero
polynomial \(f\), hence \(F(\delta_i/a)=0\). The root \(Z=1\) of
\(P\) is simple because
\[
P'(1)=34+1=35=16\pmod {19}=1-2L\ne0.
\]
Therefore any two witness displacements whose normalized residues are
both 1 are exactly equal by the simple-root Hensel uniqueness lemma. This
supplies the common-polynomial bridge for the coincident \(a,c,d,e\)
coordinates, conditional only on the preceding residue reduction.

## Why the older residue polynomial is wrong here

An earlier finite-field script used
\[
P_{\rm old}(Z)=Z^{17}+Z-2.
\]
The corrected branch has \(q=-3\), not \(-2\), and hence
\[
P(Z)=2Z^{17}+Z-3.
\]
The verifier proves
\[
\gcd_{\mathbb F_{19}[Z]}(P,P_{\rm old})=Z-1.
\]
They share the normalized pivot root but not the other sixteen roots.
Thus the old 99,144-assignment enumeration over the roots of
\(P_{\rm old}\) is not evidence for the corrected S1 branch and must
not be used as its exclusion certificate.

The corrected polynomial factors as
\[
\begin{aligned}
P(Z)=2&(Z-1)(Z-2)^2(Z^2+6Z-5)(Z^2+9Z-8)\\
 &\cdot(Z^5+2Z^4+9Z^3+9Z^2+4)\\
 &\cdot(Z^5+7Z^4+8Z^3+18Z^2+3Z+14).
\end{aligned}
\]
The two quadratics and two quintics are independently checked irreducible
by the Rabin criterion. In particular, the splitting field of the
nonzero roots has degree 10 over \(\mathbb F_{19}\). The root 1 is
simple; the root 2 is exactly double and is not treated as simple.

## Exact terminal quadratic obstruction

After \(a=c=d=e=1\), the recurrence-derived quadratic centroid term is
\[
G_2=6+8b^2+3b+f^2+17f.
\]
If both \(b\) and \(f\) are nonzero residual roots of \(P\) and
\(G_2=0\), then
\[
f^2-2f+8b^2+3b+6=0.
\]
Put \(A(b)=-8b^2-3b-6\), so \(f^2=2f+A(b)\). Reduce
\(P(f)=2f^{17}+f-3\) modulo this quadratic:
\[
P(f)\equiv R_0(b)+R_1(b)f.
\]
Taking the norm from the quadratic algebra gives the exact resultant
\[
R(b)=R_0(b)^2+2R_0(b)R_1(b)-A(b)R_1(b)^2.
\]
The program constructs \(R\) by the recurrence
\[
f^n=r_{0,n}(b)+r_{1,n}(b)f,\qquad
r_{0,n+1}=A r_{1,n},\quad
r_{1,n+1}=r_{0,n}+2r_{1,n},
\]
and verifies
\[
\deg R=34,\qquad \gcd(R(b),P(b))=1
\]
in \(\mathbb F_{19}[b]\). This excludes all nonzero pairs, including
the double-root value 2.

The zero-residue cases are handled separately, rather than dropped:
\[
R(0)=16\ne0,\qquad
\gcd(P(b),8b^2+3b+6)=1,
\]
and \(G_2(0,0)=6\ne0\). Hence no pair
\((b,f)\in(\{0\}\cup V(P))^2\) makes this specialized \(G_2\) vanish.

## Reproduction and proof boundary

Run the following from the repository root:

    python3 research/casas-alvero/degree20_seven_no18_initial_audit.py
    python3 research/casas-alvero/degree20_seven_S1_corrected_resultant_audit.py

The second program checks the Taylor data, the corrected residual
polynomial and its factorization, the simple/double root assertions, the
old-polynomial mismatch, and the degree-34 resultant using exact
arithmetic modulo 19.

**What this closes:** the common-root Hensel bridge and terminal
finite-field quadratic obstruction on the nonzero S1 chart, conditional
on the reported preceding reduction to \(c=d=e=a\) and \(L=2\).

**What it does not close:** the \(u\)-factorization/field calculations
that force those residues, the \(a=0\) exceptional branch (including
the eight patterns and prime-17 endpoint argument), the other
seven-support masks, degree 20 as a whole, or the Casas--Alvero
conjecture. S1 remains unresolved until the missing branches and
preceding reductions are independently reconstructed.
