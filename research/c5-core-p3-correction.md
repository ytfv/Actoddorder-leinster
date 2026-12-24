# A five-dimensional core with a 3-power correction

## 1. Core construction

Let

    F = C_31 ⋊ C_5

where the generator of C_5 acts on C_31 by multiplication by 2
(modulo 31).  Since 2 has order 5 modulo 31, this is a Frobenius
group of order 155.  Its normal subgroups are

    1, C_31, F,

so the sum of their orders is

    D(F) = 1 + 31 + 155 = 187.

For a prime q with q ≡ 1 (mod 31), choose an element λ of order 31
in F_q.  The five eigenvalues

    λ, λ^2, λ^4, λ^8, λ^16

are permuted cyclically by the C_5 action.  This gives a faithful
irreducible 5-dimensional F_q-module V with V^F = 0.  Put

    E_q = V ⋊ F.

The proposed normal-subgroup classification is: the only normal
subgroups are 1, V, V ⋊ C_31, and E_q.  In particular,

    |E_q| = 155 q^5,
    D(E_q) = 1 + 187 q^5.

The quotient centres arising from these normal subgroups have prime
divisors only 5: the only nontrivial one is
E_q/(V ⋊ C_31) ≅ C_5.

## 2. A 3-power ZM correction

Let H = ZM(m, 3^t, r), with an action of exact order 3 on the cyclic
kernel.  Thus every prime divisor of m is 1 modulo 3.  The
De Medts--Maróti normal-subgroup formula gives

    δ(H) = 1 + (σ(m)/m) (1 + 3 + ... + 3^(t-1))/3^t.

The order of H is coprime to 5, so the common-quotient obstruction
from the C_5-centred normal quotient of E_q disappears.  Assuming
the normal-subgroup classification above, the Goursat calculation
therefore gives the product formula for E_q × H.

The equation δ(E_q × H) = 2 becomes

    σ(m)/m
      = (3^t / (1 + 3 + ... + 3^(t-1)))
        * (123 q^5 - 1)/(187 q^5 + 1).             (★)

The right side is between 1 and 2 when t=1 and q is sufficiently
large; in fact the Lean file proves the t=1 bounds for q ≥ 1.

## 3. Denominator divisibility

Write

    A = 187 q^5 + 1,
    B = 123 q^5 - 1.

The exact identity

    123 A - 187 B = 310

and equation (★) imply

    A | 310 · 3^t · m.

For primes q in the progression

    q ≡ 1 (mod 31),
    q ≡ 5 (mod 9),
    q ≡ 3 (mod 4),
    q ≡ 3 (mod 5),

we have

    A ≡ 2 (mod 4),
    A ≡ 6 (mod 9),
    A ≡ 2 (mod 5),
    A ≡ 2 (mod 31).

Consequently gcd(A, 310·3^t) = 6, and hence

    A/6 | m.

Also A/6 ≡ 1 (mod 3), as required by the allowed prime support.

## 4. A concrete denominator-compatible parameter

Take q = 2543.  It is prime and satisfies the four congruences above.
For this value,

    A = 19,887,189,288,250,416,342
    B = 13,080,878,515,801,075,988
    A/6 = 3,314,531,548,041,736,057
        = 7^2 · 67,643,500,980,443,593
    B/4 = 3,270,219,628,950,268,997.

The two large displayed factors are prime; both denominator primes
are 1 modulo 3.  At t = 1, (★) reduces to the specific inverse
abundancy problem

    σ(m)/m
      = 6,540,439,257,900,537,994
        / 3,314,531,548,041,736,057,

with all prime factors of m required to be 1 modulo 3.  In
particular, m must be divisible by 7^2 and
67,643,500,980,443,593.

This is a concrete surviving target, not yet a correction group:
no m solving this exact equation has been found.  The denominator
condition is necessary, not sufficient.  Dirichlet's theorem gives
infinitely many prime q in the stated progression, but it does not
show that the corresponding inverse abundancy equations are
solvable.

## 5. Formalisation status

`Leinster/PrimeThreeCorrection.lean` formalises the rational
abundancy target, its t=1 bounds, the Bezout identity, and the
resulting denominator-divisibility lemma.  The group construction,
the Goursat product argument for this family, and the exact
abundancy equation remain to be formalised/proved.


## 6. Simpler alternative: the C_7 ⋊ C_3 core with a cyclic correction

There is a second route that avoids the restriction that every prime
of the correction kernel be 1 modulo 3.

Let F0 = C_7 ⋊ C_3, with the C_3 action of order 3, and let V be
the standard irreducible 3-dimensional module over F_q for q ≡ 1
(mod 7).  For E_q = V ⋊ F0, the normal-subgroup calculation gives

    |E_q| = 21 q^3,
    D(E_q) = 1 + 29 q^3.

The normal quotient centres have prime divisors only 3.  If n is odd
and coprime to 21q, then Goursat gives the coprime product formula for
E_q × C_n.  The exact cyclic correction equation is

    σ(n)/n = 42 q^3 / (29 q^3 + 1).                (†)

For q = 29, which is prime and 1 modulo 7,

    29 q^3 + 1 = 707282 = 2 · 353641,
    42 q^3 / (29 q^3 + 1) = 512169 / 353641,
    512169 = 3 · 7 · 29^3.

The denominator 353641 is prime and coprime to 21·29.  Thus the
remaining task is the concrete inverse abundancy problem

    σ(n)/n = 512169/353641,
    n odd, gcd(n, 21·29) = 1.

Any such n must be a square (the reduced numerator is odd), and
353641 must divide n.  This cyclic version is less restrictive than
the ZM correction because n may use any odd prime except 3, 7, and
29.  It is still not solved: no n satisfying (†) has been found.

The Lean file `Leinster/PrimeKernelCyclicCorrection.lean` formalises
the target ratio, its bounds, the q=29 identity, and the generic
denominator-divisibility calculation.
