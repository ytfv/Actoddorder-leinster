# S1: exact elimination of the nonzero first-residue branch

**Result.** Under the common-root-factor hypotheses and recurrence inputs in [the S1 root-cluster bridge](degree20_seven_S1_root_cluster_bridge.md), the nonzero first-residue branch is excluded by exact polynomial gcd certificates. The calculation is uniform in the residual constant \(C\); it does not specialize \(C\) to the earlier test polynomial \(Z^{17}+Z-2\).

The standard-library verifier is [degree20_seven_S1_nonzero_residue_global_audit.py](degree20_seven_S1_nonzero_residue_global_audit.py). It performs the polynomial arithmetic over \(\mathbb F_{19}\) and \(K=\mathbb F_{19^{17}}\) from scratch.

## 1. Residue equations

The common integral factor in the root-cluster bridge reduces to
\[
P_C(Z)=Z^{17}+Z+C.
\]
The six scaled support-witness residues are denoted \((a,b,c,d,e,f)\), in support order \((3,4,10,12,14,15)\). Each is a root of \(P_C\), where zero is allowed when \(C=0\).

The exact recurrence gives the two first-order equations
\[
C=10a+17c+9d+18e,\tag{1}
\]
and
\[
14a+12c+12d=0.\tag{2}
\]
Put \(h(z)=z^{17}+z\), so \(h(a)=h(c)=h(d)=h(e)=-C\). Since \(12^{-1}=8\) in \(\mathbb F_{19}\), (2) is equivalent to
\[
d=2a-c.
\]

## 2. A universal gcd forces \(c=d=a\)

Assume \(c\ne a\), and set \(x=c-a\ne0\), \(r=a/x\). Then \(c=a+x\), \(d=a-x\). The equal-root equations \(h(c)=h(a)\) and \(h(d)=h(a)\) become
\[
x^{16}u(r)+1=0,\qquad x^{16}v(r)-1=0,
\]
where
\[
u(r)=(r+1)^{17}-r^{17},\qquad
v(r)=(r-1)^{17}-r^{17}.
\]
Consequently
\[
S(r):=u(r)+v(r)=0,\qquad x^{16}=v(r)^{-1}.
\]
The H\(_2\) equation (1), after substituting \(c=a+x,d=a-x\) and using \(C=-h(a)\), gives
\[
e=a^{17}-a+8x.
\]
Writing \(e=xq_0\), we have
\[
q_0=r^{17}x^{16}-r+8
=\frac{N(r)}{v(r)},\qquad
N(r)=r^{17}+(8-r)v(r).
\]
The remaining equal-root equation \(h(e)=h(a)\), after clearing the denominator \(v(r)^{18}\), gives
\[
T(r)=N(r)^{17}-r^{17}v(r)^{17}
       +N(r)v(r)^{17}-r v(r)^{18}=0.
\]
The checker constructs these polynomials exactly:
\[
\deg S=15,\quad \deg T=289,\quad
\boxed{\gcd_{\mathbb F_{19}[r]}(S,T)=1.}
\]
This is an algebraic-closure statement: no extension of \(\mathbb F_{19}\) can contain a common root. It contradicts \(c\ne a\), so
\[
c=a,\qquad d=a.
\]
Returning to (1) then gives
\[
e=a^{17}-a.
\]

## 3. The nonzero case reduces to one parameter

Assume \(a\ne0\), and set \(q=a^{16}\). Since \(a\) and \(e\) are roots of the same residual polynomial,
\[
e^{17}+e=a^{17}+a.
\]
Using \(e=a(q-1)\), this becomes
\[
q(q-1)^{17}=2.
\]
Over \(\mathbb F_{19}\) the exact factorization is
\[
q(q-1)^{17}-2=(q-2)M(q),
\]
where
\[
\begin{aligned}
M(q)={}&q^{17}+4q^{16}-8q^{15}+7q^{14}
+6q^{12}+8q^{10}+6q^9+3q^8\\
&-2q^7+8q^6-9q^5-4q^4+7q^3-8q^2+q+1.
\end{aligned}
\]
The checker verifies \(M\) is irreducible of degree \(17\) by Rabin's criterion. If \(q=2\), then
\[
C=-a^{17}-a=-3a,\qquad
C^{16}=3^{16}q=15,
\]
which is exactly the exceptional non-squarefree branch already excluded by [the companion S1 audit](degree20_seven_S1_exceptional_quadratic_audit.md).

It remains to rule out \(M(q)=0\).

## 4. Exact second-order obstruction over \(K=\mathbb F_{19^{17}}\)

Let \(K=\mathbb F_{19}[q]/(M(q))\), and define
\[
P_q(X)=qX^{17}+X-q-1.
\]
Since \(b,f\) are roots of \(P_C\), the normalized values \(B=b/a\) and \(F=f/a\) both satisfy
\[
P_q(B)=P_q(F)=0.
\]

The recurrence-derived quadratic part of \(G=f(1)/19\) is
\[
G_2=8b^2+3ab+6a^2+f^2+17ef.
\]
After division by \(a^2\), using \(e/a=q-1\), the equation \(G_2=0\) is
\[
8B^2+3B+W(F)=0,\qquad
W(F)=F^2+17(q-1)F+6.\tag{3}
\]

Work modulo the quadratic polynomial in \(B\) in (3). Write
\[
B^n=A_n(F)B+D_n(F),
\]
starting with \(A_0=0,D_0=1\). Since
\[
B^2=-\frac{3B+W(F)}8,
\]
the exact recurrence is
\[
A_{n+1}=D_n-\frac38A_n,\qquad
D_{n+1}=-\frac18A_nW.
\]
Thus modulo (3),
\[
P_q(B)=qB^{17}+B-q-1
\equiv \alpha(F)B+\beta(F),
\]
where
\[
\alpha=qA_{17}+1,\qquad \beta=qD_{17}-q-1.
\]
A common root in \(B\) of (3) and \(P_q(B)\) therefore forces
\[
R(F):=8\beta(F)^2-3\alpha(F)\beta(F)
       +W(F)\alpha(F)^2=0.
\]
But the exact polynomial gcd in \(K[F]\) is
\[
\boxed{\gcd(P_q(F),R(F))=1.}
\]
The verifier constructs \(K\) from the stated irreducible modulus, performs the recurrence, and checks this gcd directly. Hence no pair \(B,F\) can satisfy the two root equations and the quadratic equation. This contradicts \(G_2=0\), excluding the entire \(M(q)=0\) branch.

## 5. Scope

The calculation excludes every hypothetical S1 configuration with nonzero first residue \(a\), subject to the common integral root-factor construction and the exact recurrence data in the root-cluster bridge. It also independently shows that the four first-order residues obey \(c=d=a\) and \(e=a^{17}-a\).

It does **not** close the zero first-residue chart \(a=0\). In that chart the residual polynomial has a simple zero, but a support witness with zero scaled residue may be either the exact center \(1\) or a nonzero exceptional displacement of higher valuation. Those possibilities need a separate higher-order argument; simple-root uniqueness cannot identify them without first establishing that both are roots of the common factor. No full S1, degree-20, or unrestricted Casas–Alvero proof is claimed.


## Exact-centre witness cases

The common residual polynomial only governs a support witness when its shift is a root of the degree-17 factor. A witness equal to the normalized centre \(1\) has shift zero and need not be a root of that factor. The verifier therefore covers these cases separately rather than treating every \(B,F\) as a root of \(P_q\).

For the irreducible \(M(q)\) branch:
- If \(f=0\) is exact-centre, the quadratic equation reduces to \(8B^2+3B+6=0\); the verifier checks \(\gcd(P_q,8X^2+3X+6)=1\).
- If \(b=0\) is exact-centre, it checks \(\gcd(P_q,W)=1\).
- If both are exact-centre, the quadratic obstruction is the nonzero constant \(6\).

For \(q=2\), the companion exceptional-branch audit checks all \(16^2\) pairs of non-centre residual roots. Its old coordinate \(W=b/t\) is \(10B\), since \(t=2a\). Under this substitution its quadratic residual is
\[
8(10B)^2+11(10B)+(10F)^2+18(10F)+11
=5\bigl(8B^2+3B+F^2+17F+6\bigr)
\]
in \(\mathbb F_{19}\). The present verifier adds the exact-centre cases by checking
\[
\gcd(2X^{17}+X-3,\,8X^2+3X+6)=
\gcd(2X^{17}+X-3,\,X^2+17X+6)=1.
\]
If both are exact-centre, the residual is again \(6\ne0\).

Thus the zero-shift alternatives for \(b\) and \(f\) are included in the nonzero-\(a\) exclusion. The separate \(a=0\) chart remains open.
