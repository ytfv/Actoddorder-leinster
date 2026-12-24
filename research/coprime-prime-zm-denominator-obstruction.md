# Coprime-prime ZM correction: denominator-support obstruction

This note studies a correction of the odd-module core
\[
E_q,\qquad |E_q|=21q^3,\qquad D(E_q)=1+29q^3,
\]
where q is prime and q≡1 (mod 7). Its abundancy ratio is
\[
\delta(E_q)=\frac{29q^3+1}{21q^3}.
\]

To avoid the common-3-quotient issue of a 3-power ZM correction, take a
prime p≥5 and a ZM group ZM(m,p^t,r), with p∤m,
\(r^p\equiv1\pmod m\), and \(\gcd(r-1,m)=1\). Thus r has exact
order p on every prime-power component of m, so every prime divisor
of m is 1 modulo p. In particular, 3∤m and the correction group has
order coprime to 3. If the normal-quotient centres of E_q are indeed
all 3-groups, the Goursat common quotient is trivial and the
normal-subgroup order sum is multiplicative.

The ZM formula gives
\[
\delta(ZM(m,p^t,r))
=1+\delta(m)\left(\frac1p+\cdots+\frac1{p^t}\right).
\]
Writing \(S_t=1+p+\cdots+p^{t-1}\), the required exact correction
equation is
\[
\boxed{\frac{\sigma(m)}m
=\frac{p^t}{S_t}\frac{13q^3-1}{29q^3+1}.}
\tag{1}
\]
Here \(\delta(m)=\sigma(m)/m\).

## A denominator-support lemma

Put
\[
A=29q^3+1,\qquad B=13q^3-1.
\]
The elementary identity
\[
13A-29B=42
\]
and (1), after clearing denominators, give
\[
S_t A\sigma(m)=p^t m B.
\]
Multiplying the identity by \(p^t m\) and substituting the latter
equation shows
\[
A\mid 42p^t m.
\]
Consequently, with
\[
k=\frac{A}{\gcd(A,42p^t)},
\]
we have
\[
\boxed{k\mid m.}
\tag{2}
\]
Since every prime factor of m is 1 modulo p, we also have
\[
\boxed{k\equiv1\pmod p.}
\tag{3}
\]
Moreover every prime divisor of k must itself be 1 modulo p. These
conditions are necessary for every t; they are independent of the
unknown divisor-sum numerator beyond the exact equation.

For p not dividing A, the gcd in (2) is simply gcd(A,42). Thus the
candidate complement prime p must divide
\[
\frac{A}{\gcd(A,42)}-1.
\]
It must also divide ℓ−1 for every prime ℓ dividing that quotient. This
is a strong finite filter on p for each fixed q.

## A global parity restriction on q

The exact equation (1) also forces q≡1 mod 4. Indeed, q is odd. If
q≡3 mod 4, then
\[
A=29q^3+1\equiv0\pmod4,
\qquad
B=13q^3-1\equiv2\pmod4.
\]
The left side of the cleared equation S_t A σ(m)=p^t m B is then
divisible by 4, while the right side is congruent to 2 modulo 4,
because p and m are odd. This is impossible. Together with the
module condition q≡1 mod 7, every viable q must satisfy
\[
\boxed{q\equiv1\pmod{28}.}
\]
This is a necessary condition for the coprime-prime ZM correction
route, not an existence result.

## Infinite excluded congruence classes for each fixed p

For every fixed prime p≥11, choose primes q in the arithmetic
progression
\[
q\equiv1\pmod{84p}.
\]
Dirichlet's theorem supplies infinitely many such q. Then q≡1 mod 7,
q≡1 mod 3, and q≡1 mod 4. Hence A has exactly one factor of 2,
exactly one factor of 3, and no factor of 7, so
\[
\gcd(A,42)=6.
\]
Also A≡30 mod p. Therefore k=A/6≡5 mod p, contradicting (3).
Thus for each fixed p≥11, no correction of the form (1) exists for
these infinitely many q.

For p=7, the same argument with q≡1 mod 84 gives k≡5 mod 7, again
contradicting (3).

For p=5, choose q in the progression
\[
q\equiv1\pmod{84},\qquad q\equiv-1\pmod5.
\]
Then gcd(A,42·5^t)=6 and A/6≡2 mod 5, again contradicting (3).
Dirichlet supplies infinitely many such q.

## What this does and does not prove

This rules out infinitely many q-parameters in each fixed p-family,
and gives a necessary divisibility/congruence test for every proposed
(q,p,t,m). It does **not** rule out the remaining q residue classes,
does not show that no pairs (q,p,t,m) exist, and certainly does not
prove infinitude or finiteness of odd-order Leinster groups.

The unresolved task is now especially concrete: determine whether any
remaining q can make A/gcd(A,42p^t) have all prime factors congruent
to 1 modulo p, and then satisfy the full exact abundancy equation (1).
