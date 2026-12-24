# No-go for a single cyclic-square correction at complement order 27

This note rules out one tempting infinite-family variant of the known
(C_{1729}\rtimes C_{27}\) construction. It is an exact arithmetic
obstruction, not a claim about all possible odd-order Leinster groups.

## Setup

Let (m=q_1\cdots q_k) be squarefree, with distinct primes
(q_i\equiv1\pmod 3). Suppose (C_{27}) acts fixed-point-freely on
each (C_{q_i}) through an automorphism of exact order three, and put
[
H=(C_m)\rtimes C_{27}.
]
The standard normal-subgroup count for this Frobenius-type ZM group is
[
\delta(H)=\frac{D(H)}{|H|}
=1+\delta(m)\left(\frac13+\frac19+\frac1{27}\right)
=1+\frac{13}{27}\frac{a}{b},
]
where
[
a=\sigma(m)=\prod_i(q_i+1),\qquad b=m=\prod_iq_i.
]
In particular (3\nmid a b).

Try to correct (H) by a single cyclic square (A=C_{r^2}), where (r)
is an odd prime distinct from 3. Since
[
\delta(C_{r^2})=\frac{r^2+r+1}{r^2},
]
the Leinster equation (\delta(H)\delta(A)=2) is equivalent to
[
(r^2+r+1)(27b+13a)=54br^2. \tag{1}
]

## Contradiction modulo 9

Set (c=27b+13a). As (3\nmid a), we have
[
c\equiv 13a\equiv a\not\equiv0\pmod3,
]
so (c) is coprime to (27). Equation (1) therefore forces
[
27\mid r^2+r+1.
]
But for every integer (r), if (3\mid r^2+r+1), then
(r\equiv1\pmod3). Writing (r=1+3s) gives
[
r^2+r+1=3(1+3s+3s^2)\equiv3\pmod9.
]
Thus (9\nmid r^2+r+1), a contradiction.

## Consequence and scope

There is no correction of the form (C_{r^2}) for this entire
squarefree (m\) / order-three-action / (C_{27})-complement family.
The obstruction is independent of the number and sizes of the primes
(q_i\equiv1\pmod3).

This does **not** rule out:
- complement orders (3^t) with (t\ne3);
- correction factors with more than one prime or with higher/mixed
  prime-power structure;
- noncyclic correction groups;
- changing the action order or the core architecture.

The known (m=1729), (A=C_{833}) candidate is not contradicted:
(833=7^2\cdot17), not a prime square, and the argument above only
excludes a single factor (C_{r^2}).

The calculation is an exact filter for future searches. Any search for
a (C_{27})-complement family should not waste time testing the
single-cyclic-square correction ansatz.
