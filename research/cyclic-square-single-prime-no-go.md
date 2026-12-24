# Parity no-go for cyclic-square corrections to order-three ZM cores

This note rules out an entire tempting infinite-family variant of the
known odd-order ZM construction. The obstruction is elementary and
uniform in the complement exponent.

## Setup

Let (m=q_1\cdots q_k) be squarefree, with (k\ge1) and distinct
primes (q_i\equiv1\pmod 3). Suppose (C_{3^t}), for any (t\ge1),
acts on (C_m) through an automorphism of exact order three that is
fixed-point-free on every prime coordinate. Put
[
H_t=(C_m)\rtimes C_{3^t}.
]
Write
[
a=\sigma(m)=\prod_i(q_i+1),\qquad b=m=\prod_iq_i.
]
Then (a) is even and (b) is odd. The standard normal-subgroup
count gives
[
\delta(H_t)=1+\frac{3^t-1}{2\cdot3^t}\frac ab
=\frac{2\cdot3^t b+(3^t-1)a}{2\cdot3^t b}.
]

Try to correct (H_t) by a single cyclic square (A=C_{r^2}), with
(r) an odd prime. Since
[
\delta(C_{r^2})=\frac{r^2+r+1}{r^2},
]
the Leinster equation (\delta(H_t)\delta(A)=2) is equivalent to
[
(r^2+r+1)\bigl(2\cdot3^t b+(3^t-1)a\bigr)
=4\cdot3^t b r^2. \tag{1}
]

## Contradiction modulo 4

Let
[
c=2\cdot3^t b+(3^t-1)a.
]
Because (3^t) and (b) are odd, the first term is congruent to
(2\pmod4). Because (t\ge1), (3^t-1) is even; since (a) is
even, the second term is divisible by (4). Hence
[
c\equiv2\pmod4.
]
For odd (r), the number (r^2+r+1) is odd. Thus the left-hand side
of (1) is congruent to (2\pmod4), whereas the right-hand side is
divisible by (4). Contradiction.

## Consequence and scope

There is no correction of the form (C_{r^2}) for any complement
(C_{3^t}) in this whole squarefree (m\) / order-three-action
family. The obstruction is independent of the number and sizes of the
primes (q_i\equiv1\pmod3), and independent of (t\ge1).

This does **not** rule out:
- correction factors with more than one prime or with mixed
  prime-power structure;
- noncyclic correction groups;
- changing the action order or the core architecture;
- other families whose core normal-subgroup sum has different parity.

The known (m=1729), (t=3), (A=C_{833}) candidate is not
contradicted: (833=7^2\cdot17), not a prime square. The result
specifically excludes the tempting (C_{r^2}) correction ansatz.

This is an exact filter for future searches. Any search based on these
order-three ZM cores should not spend time testing a single cyclic
prime-square correction.
