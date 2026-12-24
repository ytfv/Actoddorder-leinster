# Pell core with a cyclic fixed-point-free kernel

This is a candidate group family for the cyclic-square correction, with
the exact remaining arithmetic equation stated below. It is not yet an
infinitude proof.

## 1. Infinite Pell parameters

The recurrence in `Leinster/CyclicSquarePell.lean` produces infinitely many
strictly increasing odd pairs (r,s) satisfying

    r^2 + r + 1 = 3 s^2,
    r ≡ s ≡ 1 (mod 3).

Every prime q dividing s is congruent to 1 modulo 3: q divides
r^2+r+1, and r modulo q is a nontrivial cube root of unity. Also 3 does
not divide s. In particular gcd(r,3s)=1.

## 2. A simple nonabelian group of order 3s^2

Because every prime divisor q of s is 1 modulo 3, a primitive cube root
of unity exists modulo every prime power dividing s^2. By CRT choose
lambda modulo s^2 with

    lambda^3 = 1 (mod s^2),
    gcd(lambda-1,s^2)=1,
    lambda ≠ 1 (mod s^2).

Let P=C_(s^2), and let C_3 act on P by multiplication by lambda. This
action has order exactly three and is fixed-point-free. Set

    B_s = C_(s^2) ⋊ C_3.

The group is nonabelian and has order 3s^2=r^2+r+1.

Its normal subgroups are exactly the subgroups of P together with B_s:
every subgroup of the cyclic P is characteristic, and a normal subgroup
whose projection to C_3 is nontrivial must contain [P,C_3]=P because
lambda-1 is invertible. Consequently

    D(B_s) = σ(s^2) + 3s^2.

## 3. Exact correction equation

The correction factor C_(r^2) is coprime to B_s because
gcd(r,3s)=1. The coprime-product theorem therefore gives

    D(B_s × C_(r^2)) = (σ(s^2)+3s^2) σ(r^2).

The product has order 3s^2 r^2, so it is Leinster exactly when

    (σ(s^2)+3s^2) σ(r^2) = 6 s^2 r^2,

equivalently,

    (σ(s^2)/s^2 + 3) * (σ(r^2)/r^2) = 6.

This is the correct equation for composite as well as prime r. If r happens
to be prime, then σ(r^2)=r^2+r+1=3s^2 and the condition simplifies to

    σ(s^2) = 3s^2 - 2r - 2.

But the Pell recurrence does not prove that r is prime; requiring infinitely
many prime values of this recurrence would be an additional, unjustified
assumption. The general abundancy equation above is the actual remaining
problem.

The first several Pell parameters do not satisfy the general equation.
The infinite Pell family alone does not prove it, and no infinitude claim
is made here.

## 4. Prime-parameter gap

The Pell recurrence gives infinitely many integer pairs, but it does not
show that the corresponding r values are prime. Since the cyclic-square
correction identity uses σ(r²)=r²+r+1, the prime-r condition is an
independent unresolved requirement.

## 5. A mod-three obstruction to the prime-parameter equation

The prime-parameter special case requires

    σ(s²) = 3s² - 2r - 2.

Since r≡1 (mod 3), the right side is congruent to 2 modulo 3.
Every prime q dividing s satisfies q≡1 (mod 3), from the Pell identity
and the fact that r is a nontrivial cube root modulo q. Write

    s = ∏ q^e.

Multiplicativity of σ gives

    σ(s²) = ∏ (1 + q + q² + ... + q^(2e)).

Modulo 3, each local factor is 2e+1. Therefore a necessary condition
for the exact equation is:

- no prime exponent e in s is congruent to 1 modulo 3;
- an odd number of prime exponents e are congruent to 2 modulo 3;
- all remaining prime exponents are congruent to 0 modulo 3.

In particular, **s cannot be squarefree**. If s is squarefree, every
local factor is 1+q+q²≡0 (mod 3), so σ(s²)≡0 (mod 3), contradicting
the required residue 2.

This is a genuine obstruction to the naive Pell construction: any
solution must occur at an index where the second Pell coordinate has
a very special prime-factor exponent pattern. It does not prove that
such indices do not exist.

## 6. Stronger obstruction: any correction group of order r^2 forces r prime

The prime restriction is not merely an artefact of choosing the correction
group to be cyclic. Suppose H is *any* finite group of odd order r^2 with

    D(H) = 1 + r + r^2,    r > 1.

The trivial subgroup and H itself already contribute 1+r^2 to D(H).
Thus the sum of the orders of all proper nontrivial normal subgroups is
exactly r.

By the Feit--Thompson odd-order theorem, H is solvable. It cannot be simple,
since a simple group of odd order is cyclic of prime order, whereas |H|=r^2.
Choose a maximal proper normal subgroup M. The quotient H/M is simple
and has odd order, so it is cyclic of prime order p. Hence

    |H| = p |M|,    p | r^2.

Since M is a proper nontrivial normal subgroup, its order is one of the
positive terms in the sum r, so |M|≤r. Therefore

    r^2 = p |M| ≤ p r,

which gives r≤p. On the other hand p is a prime divisor of r^2, so p≤r.
Consequently p=r, and **r must be prime**. Moreover |M|=r, exhausting
the entire proper-normal-subgroup sum; H has exactly three normal
subgroups. Since a group of order p^2 is abelian, H must be cyclic.

The elementary arithmetic implication is formalized in
`Leinster/CyclicSquareCorrectionPrime.lean`. The extraction of M and
the fact that its simple odd-order quotient is cyclic of prime order use
Feit--Thompson; that theorem is not currently formalized in Mathlib.

Thus *any* correction group of order r^2 with normal-subgroup sum
1+r+r^2 forces r to be prime. This square-order correction route would
therefore require infinitely many prime values of the Pell r-sequence,
or a different correction group whose order is not r^2. The latter
remains open and is the more promising way to avoid the prime-value
bottleneck.
