# Divisibility obstruction for the Pell cyclic-core equation

For Pell parameters satisfying
[
r^2+r+1=3s^2,
]
the proposed core (B_s=C_{s^2}times C_3) has
[
D(B_s)=sigma(s^2)+3s^2.
]
After taking the coprime cyclic correction (C_{r^2}), the exact
Leinster equation is
[
(sigma(s^2)+3s^2)sigma(r^2)=6s^2r^2.
	ag{1}
]

## 1. A necessary divisibility condition

Equation (1) implies
[
sigma(r^2)mid 6s^2r^2.
]
Put (g=gcd(sigma(r^2),r^2)). Cancelling the common factor gives
[
rac{sigma(r^2)}{g}mid 6s^2.
]
Since (r) is odd, (r^2) and (sigma(r^2)) are odd, so the quotient
is odd. Hence
[
oxed{rac{sigma(r^2)}{gcd(sigma(r^2),r^2)}mid 3s^2.}
	ag{2}
]
Using (3s^2=r^2+r+1), this sharply restricts the prime factors of
(sigma(r^2)) that are not already shared with (r).

## 2. The coprime case forces r to be prime

If
[
gcd(sigma(r^2),r)=1,
]
then (1) implies (sigma(r^2)mid 3s^2=r^2+r+1). But (1,r,r^2)
are distinct divisors of (r^2), so
[
sigma(r^2)ge 1+r+r^2.
]
Therefore equality must hold:
[
sigma(r^2)=1+r+r^2.
]
This happens exactly when (r) is prime. In particular, a composite
prime power (r=p^a) with (a>1) cannot solve (1), since
(sigma(p^{2a})equiv1pmod p), making
(gcd(sigma(r^2),r)=1).

Thus any composite (r) solving (1) must have a nontrivial
cross-divisibility between distinct prime-power components of (r).

## 3. What cross-divisibility would be required?

Write (r=prod_i p_i^{a_i}). Multiplicativity gives
[
sigma(r^2)=prod_i sigma(p_i^{2a_i}).
]
For each (i),
[
sigma(p_i^{2a_i})equiv1pmod {p_i}.
]
Consequently, if a prime (p_imid r) also divides (sigma(r^2)),
that divisibility must come from another factor:
[
p_imid sigma(p_j^{2a_j})
=rac{p_j^{2a_j+1}-1}{p_j-1}
quad	ext{for some }j
e i.
]
There are two cases. If (p_j\not\equiv1\pmod {p_i}), then the
multiplicative order of (p_j) modulo (p_i) is a nontrivial divisor
of (2a_j+1). If (p_j\equiv1\pmod {p_i}), the quotient formula and
the lifting-the-exponent lemma instead give
(p_i\mid 2a_j+1).

This gives a concrete next search target: composite Pell parameters
can only survive the integrality test if their prime factors form
such a cross-divisibility pattern. The condition is necessary, not
sufficient; it does not rule out all composite (r).
