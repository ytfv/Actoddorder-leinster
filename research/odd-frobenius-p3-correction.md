# Odd Frobenius correction for the cyclic p^4 module core

This note records a more promising route than the cyclic correction alone.
It combines the mixed-conductor p^4 core with an odd Frobenius correction
whose complement shares the p-primary center, while first repairing the
necessary p-adic divisibility obstruction.

## 1. The p^4 core

Let p be an odd prime, q a prime with q ≡ 1 (mod p^3), and K=C_(p^4).
Let P be the direct sum of p+1 pairwise nonisomorphic one-dimensional
F_q[K]-modules, with c1 characters of conductor p, c2 of conductor p^2,
and c3 of conductor p^3, where

    c1+c2+c3=p+1,   1 ≤ c1 ≤ p-1,   c2+c3 ≥ 2.

Put B0=P⋊K. Write

    U0=(1+q)^(p+1),
    U2=(1+q)^(p+1-c3) q^c3,
    U3=(1+q)^c1 q^(c2+c3),
    U4=q^(p+1).

The normal-subgroup classification by the image D≤K gives

    D(B0)=(1+p)U0+p^2 U2+p^3 U3+p^4 U4,
    |B0|=p^4 U4.

In particular D(B0) is odd: the first three terms are even, while the
last is odd. Also D(B0)/|B0| tends to 1 as p grows (with the profile
counts bounded as specified).

## 2. Repairing the p-adic obstruction

For this semisimple core,

    D(B0) ≡ U0 ≡ 2^(p+1) (mod p),

so p does not divide D(B0). If one tries to attach a Frobenius group
C_u⋊C_(p^r), with p^r | u-1, the term (u+1)D(B0) is nonzero modulo p,
whereas every other term and the required Leinster value are divisible
by p. That correction cannot work with B0 alone.

Choose a further prime r with r ≡ -1 (mod p), r distinct from p,q,5,
and set

    B = B0 × C_r × C_5.

The direct factors have coprime orders. Thus

    D(B)=6(r+1)D(B0),   |B|=5r|B0|.

The proper-normal sum of B is S_B=6(r+1)S+(r+6)|B0|, and each
center-weighted sum is T_s^B=6(r+1)T_s+(r+6)|B0|, as detailed in
Section 3. Now p divides D(B), while the p-primary centers of normal
quotients are unchanged by the C_r and C_5 factors. Moreover

    D(B)/|B| = (6/5)(1+1/r) D(B0)/|B0| → 6/5.

This is the desired limiting ratio for a complement of order p^3.

## 3. Center-weighted normal-subgroup sums

For s=1,2,3 define

    T_s = Σ_{N ◁ B, N≠B} |N| |Z(B/N)[p^s]|.

The center of every quotient B0/N is a cyclic p-group: it is the common
kernel in K/D of the characters on the modules that remain in P/W.
If the largest conductor among those remaining modules is p^j and
|D|=p^k, the center has order p^(4-j-k). If no module remains, it is
K/D. Consequently the p^s-torsion size is p^min(s,4-j-k).

A direct partition of the allowed submodules by their largest remaining
conductor gives the following exact expressions (the C_r and C_5 factors
multiply each T_s by 6(r+1)):

    S = D(B0)-|B0| = (1+p)U0+p^2 U2+p^3 U3,

    T1 = 2p U0 +(2p^2-p)U2 +(2p^3-p^2)U3 +(p^4-p^3)U4,

    T2 = 2p U0 +(3p^2-2p)U2 +(3p^3-2p^2)U3 +(2p^4-2p^3)U4,

    T3 = 2p U0 +(3p^2-2p)U2 +(4p^3-3p^2)U3 +(3p^4-3p^3)U4.

These formulas are for B0. For the actual core used in the Frobenius
product, take B=B0×C_r×C_5. The proper-normal sum and the weighted center
sums for B are not simply 6(r+1) times the B0 sums: the cases N0=B0 with
a proper subgroup in one of the two cyclic factors also contribute. Direct
factorisation of normal subgroups gives

    S_B = 6(r+1)S + (r+6)|B0|,
    T_s^B = 6(r+1)T_s + (r+6)|B0|.

Put L_B=S_B+pT_1^B+p^2T_2^B+p^3T_3^B. Since |B0|=p^4U4, the extra
terms are independent of U2,U3. The coefficient matrix from (U2,U3) to
(S_B,L_B) is therefore

    6(r+1) * [ p^2              p^3 ]
                [ p^4(3p+1)        4p^6 ].

Its determinant is [6(r+1)]^2 p^7(p-1), which is nonzero for p>1.
This is the first genuinely two-dimensional invariant map in this
construction. The correction terms above are essential; omitting them
would give the wrong Frobenius equation.

## 4. Odd Frobenius correction

Choose a prime u with p^3 | u-1 and let F=C_u⋊C_(p^3), with faithful
fixed-point-free action. Its normal subgroups are

    1, C_u, C_u⋊C_p, C_u⋊C_(p^2), F.

For any finite B whose normal quotients have p-primary centers, Goursat's
lemma gives

    D(B×F) = (u+1)(|B|+S)
             + u Σ_(s=1)^3 p^s (|B|+T_s).

Using the B-level quantities S_B and T_s^B, the Leinster equation is

    (u+1)S_B + u(p T_1^B+p^2 T_2^B+p^3 T_3^B)
      = (u(p^3-p^2-p-1)-1)|B|.

Equivalently, with L_B=S_B+pT_1^B+p^2T_2^B+p^3T_3^B,

    S_B + u L_B = (u(p^3-p^2-p-1)-1)|B|.

The two independent profile parameters now enter through S and L. Since
gcd(u+1,up)=1 when u ≡ 1 (mod p^3), there is no coefficient-gcd
obstruction to solving the resulting lattice equation.

## 5. Remaining gaps

1. Prove the center formula and the T_s expressions from the group
   construction, preferably in Lean.
2. Prove that the attainable profile pairs (S,L), using several blocks
   and suitable q_i in the required arithmetic progressions, contain a
   sufficiently large lattice box.
3. Choose u prime in the required residue class and inside the range
   supplied by that lattice box.
4. Formalise the prime-distribution input and prove the resulting family
   has strictly increasing group orders.

The determinant calculation is elementary and is being added to the Lean
project. No infinitude theorem is claimed yet.


## 6. A necessary divisibility condition on the Frobenius prime

The compact equation

    S+uL=(u(p^3-p^2-p-1)-1)|B|

has a strong immediate consequence on reducing modulo u:

    S+|B| ≡ 0 (mod u).

Since S is the sum of the proper normal-subgroup orders of the core and the whole group contributes |B|, the left side is precisely the full normal-subgroup sum D(B). Thus

    u | D(B).

In particular, the prime u cannot be selected independently by Dirichlet's theorem in the progression u ≡ 1 (mod p^3). It must be a prime divisor of the already-constructed integer D(B), and that divisor must also satisfy the required congruence. This is a substantial extra arithmetic constraint, not supplied by the determinant calculation or the proposed lattice coverage.

The Lean file Leinster/OddFrobeniusCorrection.lean now proves the general integer divisibility statement oddFrobeniusEquation_forces_dvd and its exact factorization oddFrobeniusEquation_mod. This does not solve the prime-divisor problem, but it prevents future correction arguments from silently choosing an unrelated prime.

## 6. Satisfying the newly formalised complement-prime divisibility condition

Reducing the compact Leinster equation modulo the Frobenius complement prime
u gives the necessary condition

    u | S + |B| = D(B),

where D(B) is the full normal-subgroup order sum of the core. This is now
formalised as `oddFrobeniusEquation_forces_dvd` in
`Leinster/OddFrobeniusCorrection.lean`.

The condition can be built into the auxiliary prime r rather than left as
an accidental constraint. First choose a prime u with

    u ≡ 1 (mod p^3),

using Dirichlet's theorem. Then choose r prime in the simultaneous
congruence class

    r ≡ 1 (mod 4),
    r ≡ -1 (mod p),
    r ≡ -1 (mod u).

The moduli 4, p, and u are pairwise coprime (choose u distinct from p),
so the Chinese remainder theorem gives a reduced residue class modulo
4pu. Dirichlet then supplies infinitely many such r. Choose r distinct
from the finitely many module primes and from 5 and u.

For B = B0 × C_r × C_5, the coprime direct-product formula gives

    D(B) = 6(r+1)D(B0).

Thus both p | D(B) and u | D(B) hold by construction, while
gcd(u, |B|)=1 can be maintained by excluding u from the finite set of
prime divisors of |B0| and by r ≠ u. The condition r ≡ 1 (mod 4)
also keeps v_2(r+1)=1, although the factor 6 in D(B) contributes its
own 2-adic valuation.

This removes one necessary congruence obstruction from the odd-Frobenius
route. It does not solve the remaining exact equation: after imposing
u | D(B), the residual equation still has to be solved by an attainable
profile pair (S,L), and the profile-coverage theorem and the group-theoretic
center classification remain unproved. In particular, Dirichlet chooses
r after u, but does not make the two-dimensional profile equation hold.
