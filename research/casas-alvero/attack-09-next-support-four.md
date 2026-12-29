# Degree 20: next exact support-four families

**Status:** endpoint computations have been independently reproduced; the complete 27-support exact scan is wired into the existing Casas–Alvero research workflow and remains pending. This is a finite characteristic-zero elimination, not a solution of degree 20 or the unrestricted Casas–Alvero conjecture.

## 1. Scope

Write
\[
P(X)=X^{20}+A X+B X^2+C X^t+D X^u,
\qquad 1\le 2<t<u\le18.
\]
The active Hasse-derivative orders are \(1,2,t,u\). This note adds three families beyond the 65 support-four sets in Attack 08:

- \((r,s,t,u)=(1,2,8,u)\), \(9\le u\le18\): 10 supports;
- \((r,s,t,u)=(1,2,9,u)\), \(10\le u\le18\): 9 supports;
- \((r,s,t,u)=(1,2,10,u)\), \(11\le u\le18\): 8 supports.

Thus the stacked computation with Attack 08 covers 92 of the \(\binom{18}{4}=3,060\) support-four sets. The other 2,968 support-four sets are not covered by this particular direct-resultant calculation.

## 2. Elimination setup

Choose a common root of \(P\) and each active Hasse derivative. The witness for order \(1\) is nonzero since \(D^{[1]}P(0)=A\ne0\); weighted scaling normalizes it to \(1\). Write \(z\ne0\) for the witness of order \(u\).

The equations \(P(1)=D^{[1]}P(1)=P(z)=D^{[u]}P(z)=0\) give
\[
D=-\binom{20}{u}z^{20-u}
\]
and a \(3\times3\) linear system for \(A,B,C\). Let \(\Delta(z)\) be its determinant and \(A_0,B_0,C_0\) the Cramer numerators. For \(\Delta\ne0\), substitute these rational coefficients into \(P\) and the remaining Hasse derivatives \(D^{[2]}P,D^{[t]}P\), clearing denominators by \(\Delta\). A solution forces both univariate resultants in \(z\) to vanish.

For \(\Delta=0\), consistency requires \(A_0=B_0=C_0=0\); this is checked by \(\gcd(\Delta,A_0,B_0,C_0)\). The cases \(z=0\) and \(z=1\) are treated separately: \(z=0\) is impossible because the order-\(u\) witness is nonzero, while \(z=1\) is the coincident-witness branch.

## 3. Family \((1,2,8,u)\)

Set
\[
Q_5(z)=z^5+2z^4+3z^3+4z^2+5z+6.
\]
For each \(u=9,\ldots,18\), the asserted exact identities are
\[
\begin{aligned}
\Delta(z)&=z(z-1)^2Q_5(z),\\
\gcd(\Delta,A_0,B_0,C_0)&=z(z-1)^2,\\
\gcd(R_2,R_8)&=z^{32}(z-1)^{64}Q_5(z)^{12},\\
(\deg R_2,\deg R_8)&=(616,496).
\end{aligned}
\]
The factor \(Q_5\) in the resultant gcd is also a factor of \(\Delta\), but is absent from the singular-consistency gcd. Therefore it contributes no singular solutions. Away from \(\Delta=0\), the common resultant roots can only be \(z=0,1\), which are excluded from this generic branch.

At \(z=1\), put \(T=\binom{20}{u}\) and leave \(C=c\) free. Solving \(P(1)=D^{[1]}P(1)=D^{[u]}P(1)=0\) gives
\[
D=-T,\qquad A=6c+18-(u-2)T,\qquad
B=-7c-19+(u-1)T.
\]
The remaining order-2 and order-8 resultants in \(\mathbb Q[c]\) have gcd \(1\); independent endpoint computations at \(u=9,18\) give degrees \(26\) and \(20\), respectively. The exact scan checks coprimality for every \(u=9,\ldots,18\).

Independent endpoint recomputations at \(u=9\) and \(u=18\) reproduce the determinant, singular gcd, generic resultant gcd and degrees, together with the coincident-branch gcd \(1\).

## 4. Family \((1,2,9,u)\)

Set
\[
Q_6(z)=z^6+2z^5+3z^4+4z^3+5z^2+6z+7.
\]
For each \(u=10,\ldots,18\), the asserted exact identities are
\[
\begin{aligned}
\Delta(z)&=z(z-1)^2Q_6(z),\\
\gcd(\Delta,A_0,B_0,C_0)&=z(z-1)^2,\\
\gcd(R_2,R_9)&=z^{31}(z-1)^{62}Q_6(z)^{11},\\
(\deg R_2,\deg R_9)&=(639,499).
\end{aligned}
\]
The factor \(Q_6\) is again in the singular determinant but absent from the consistency gcd. The generic branch therefore has only the excluded resultant candidates \(z=0,1\).

At \(z=1\), with \(T=\binom{20}{u}\) and \(C=c\), the equations give
\[
D=-T,\qquad A=7c+18-(u-2)T,\qquad
B=-8c-19+(u-1)T.
\]
The remaining order-2 and order-9 resultants in \(\mathbb Q[c]\) have gcd \(1\); independent endpoint computations at \(u=10,18\) give degrees \(27\) and \(20\), respectively. The exact scan checks coprimality for every \(u=10,\ldots,18\).

Independent endpoint recomputations at \(u=10\) and \(u=18\) reproduce the generic resultant identities and the coincident-branch gcd \(1\).

## 5. Family \((1,2,10,u)\)

Set
\[
Q_7(z)=z^7+2z^6+3z^5+4z^4+5z^3+6z^2+7z+8.
\]
For each \(u=11,\ldots,18\), the scan asserts
\[
\begin{aligned}
\Delta(z)&=z(z-1)^2Q_7(z),\\
\gcd(\Delta,A_0,B_0,C_0)&=z(z-1)^2,\\
\gcd(R_2,R_{10})&=z^{30}(z-1)^{60}Q_7(z)^{10},\\
(\deg R_2,\deg R_{10})&=(660,500).
\end{aligned}
\]
The factor \(Q_7\) is present in both \(\Delta\) and the generic resultant gcd, but is absent from the singular-consistency gcd. Thus it is not a singular solution, and away from \(\Delta=0\) only the excluded candidates \(z=0,1\) remain.

At \(z=1\), with \(T=\binom{20}{u}\) and \(C=c\), the coefficient solution is
\[
D=-T,\qquad A=8c+18-(u-2)T,\qquad
B=-9c-19+(u-1)T.
\]
The remaining order-2 and order-10 resultants in \(\mathbb Q[c]\) have degrees \(28\) and \(20\), with gcd \(1\). Independent exact calculations at \(u=11\) and \(u=18\) reproduce the generic determinant, singular gcd, resultant gcd and degrees, and the coincident-branch gcd. The coincident-branch gcd was also checked at the interior member \(u=14\). The full exact CI scan checks every \(u=11,\ldots,18\).

## 6. Reproduction and limits

The script degree20_support_four_next_families.py imports the Cramer/resultant implementation from Attack 08 and rechecks all 27 supports. It asserts each determinant, singular-consistency gcd, generic resultant gcd and degree pair, the \(z=1\) coefficient solution, and coprimality of the two coincident-branch resultants. The fast tests check support enumeration, centred-support conversion, resultant factors/degrees, and coefficient formulas. The next-support-four job in .github/workflows/casas-alvero.yml reruns the full exact scan and uploads a per-support JSON audit.

This is still computer-assisted algebra, not a Lean-checked resultant certificate. A second computer-algebra-system audit of the new families remains desirable. The remaining support-four sets, all support sizes at least five, and the unrestricted conjecture are not resolved by this note.
