# Order-three ZM correction: exact exponent obstruction

This note isolates a restriction on the earlier odd-module correction
construction. It is an arithmetic consequence of the De Medts--Maróti
normal-subgroup formula for ZM groups.

## 1. Exact equation

For a ZM triple (m, 3^t, r) in which r has exact order 3 modulo m,
the divisors of 3^t give

    δ(ZM(m,3^t,r))
      = 1 + δ(m) (1/3 + 1/3^2 + ... + 1/3^t)
      = 1 + δ(m)/2 * (1 - 3^(-t)).

For the odd-module core E_q from the earlier note, the cyclic correction
must have abundancy ratio

    R_q = 42 q^3 / (29 q^3 + 1).

Consequently the kernel m must satisfy

    δ(m) = 2/(1 - 3^(-t)) * (R_q - 1)
          = 2/(1 - 3^(-t)) * (13 q^3 - 1)/(29 q^3 + 1).

The action of exact order three modulo m forces every prime divisor of m
to be 1 modulo 3. In particular, if m > 1, then 7 divides m or m has
a prime divisor at least 7, and multiplicativity of δ gives

    δ(m) >= 1 + 1/7 = 8/7.

## 2. Exponent t=2 is impossible

At t=2 the required ratio is

    δ(m) = (9/4) * (13 q^3 - 1)/(29 q^3 + 1).

For every q>0,

    (9/4) * (13 q^3 - 1)/(29 q^3 + 1) < 8/7,

because after clearing positive denominators this is just

    63(13 q^3 - 1) < 32(29 q^3 + 1),

whose difference is 109 q^3 + 95 > 0.

This contradicts δ(m) >= 8/7. The Lean file
`Leinster/OddZMCorrection.lean` formalises the rational inequality and
the resulting no-solution theorem, conditional only on the elementary
lower bound for δ(m).

## 3. Exponents t>=3 are also impossible

For t>=3,

    2/(1 - 3^(-t)) <= 27/13,

while

    (13 q^3 - 1)/(29 q^3 + 1) < 13/29.

Thus the required δ(m) is less than 27/29 < 1, impossible for every
positive integer m. This estimate is recorded here; its Lean proof has
not yet been added.

## 4. Only t=1 survives

The sole remaining exponent in this exact-order-three ZM correction
family is t=1, for which

    δ(m) = 3(13 q^3 - 1)/(29 q^3 + 1).

For q>=1 this target lies strictly between 1 and 39/29. No existence
result for such an m is known here. In particular, the restriction on
the prime factors of m and the exact abundancy equation still need to
be solved. This is a narrowing of one construction, not an infinitude
proof.
