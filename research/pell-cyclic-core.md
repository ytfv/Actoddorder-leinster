# Pell core with a cyclic fixed-point-free kernel

This is a more economical specialization of the cyclic-square correction
target. It reduces the required group construction to one exact divisor-sum
equation along a Pell sequence.

## 1. Infinite Pell parameters

The recurrence in `Leinster/CyclicSquarePell.lean` produces infinitely many
strictly increasing odd pairs (r,s) satisfying

    r^2 + r + 1 = 3 s^2,
    r ≡ s ≡ 1 (mod 3).

Every prime q dividing s is congruent to 1 modulo 3: q divides
r^2+r+1, and r modulo q is a nontrivial cube root of unity. In particular
3 does not divide s.

Also gcd(r,3s)=1, since any common divisor of r and 3s divides
r^2+r+1 and r, hence divides 1.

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

## 3. Exact remaining equation

Since gcd(r^2,|B_s|)=1, the coprime-product theorem applies to
B_s × C_(r^2). Its normal-subgroup sum is

    (σ(s^2)+3s^2) * σ(r^2)
      = (σ(s^2)+3s^2) * (r^2+r+1).

As |B_s|=r^2+r+1, this product is Leinster exactly when

    σ(s^2) + 3s^2 = 2r^2,

or, using r^2+r+1=3s^2,

    σ(s^2) = 3s^2 - 2r - 2.

Thus the group-theoretic construction is explicit. The unresolved question
is now a sharply stated arithmetic one: does the Pell sequence contain
infinitely many (r,s) for which this divisor-sum identity holds?

The first several Pell parameters do not satisfy the identity. The infinite
Pell family alone does not prove it, and no infinitude claim is made here.
