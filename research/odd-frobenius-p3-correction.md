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

Choose a further prime r in the stronger progression specified in
Section 6 below, and set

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
conductor gives the following exact expressions for B0:

    S0 = D(B0)-|B0| = (1+p)U0+p^2 U2+p^3 U3,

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

    D(B×F) = (u+1)(|B|+S_B)
             + u Σ_(s=1)^3 p^s (|B|+T_s^B).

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


## 6. Simultaneous prime-divisor and p-adic alignment

Reducing the compact Leinster equation modulo u gives

    u | S_B+|B| = D(B).

Thus u must divide D(B); it cannot be chosen independently. Choose u first,
prime with u ≡ 1 (mod p^3), and exclude the finitely many primes dividing
5p|B0|. We then choose r by the Chinese remainder theorem.

There is a p-adic condition that follows from the *full* Frobenius
normal-subgroup sum. It is important to keep the combination
\`|B|+T_s^B\` intact: the term \`T_s^B\` alone has a summand not divisible
by \`r+1\`, but that summand combines with \`|B|\` and cancels it.

Indeed, with
\[
|B|=5r|B_0|,\qquad
T_s^B=6(r+1)T_s+(r+6)|B_0|,
\]
we have the exact factorisation
\[
|B|+T_s^B
=6(r+1)(|B_0|+T_s).
\]
This identity is now formalised as
\`p4AugmentedOrderPlusT_factorization\` in
\`Leinster/OddFrobeniusCorrection.lean\`.

Write \(a=v_p(r+1)\). Since \(p>5\), \(u\equiv1\pmod{p^3}\), and
\(p\nmid D(B_0)\), the first term
\((u+1)D(B)=6(u+1)(r+1)D(B_0)\) has valuation exactly \(a\).
Every remaining term
\[
u p^s(|B|+T_s^B)
=6u p^s(r+1)(|B_0|+T_s)
\]
has valuation at least \(a+s>a\). The required Leinster value
\(2u p^3|B|=10urU_4p^7\) has valuation exactly seven. Therefore
\[
v_p(r+1)=7.
\]

Write \(r+1=p^7t\), with \(p\nmid t\). Since
\(D(B_0)\equiv2^{p+1}\pmod p\), \(U_4=q^{p+1}\equiv1\pmod p\),
\(u\equiv1\pmod p\), and \(r\equiv-1\pmod p\), divide the full
equation by \(p^7\) and reduce modulo \(p\). The remaining terms
vanish modulo \(p\), giving
\[
12tD(B_0)\equiv-10U_4\pmod p.
\]
For \(p>5\), this determines a nonzero residue \(t_0\pmod p\).

Choose \(u\) prime with \(u\equiv1\pmod{p^3}\), then choose \(r\)
prime in the simultaneous reduced residue class
\[
r\equiv1\pmod4,\qquad
r\equiv-1+p^7t_0\pmod{p^8},\qquad
r\equiv-1\pmod u.
\]
The moduli \(4,p^8,u\) are pairwise coprime, and each residue is a unit
modulo its modulus. Dirichlet's theorem supplies infinitely many such
primes \(r\). This simultaneously gives \(u\mid D(B)\),
\(v_p(r+1)=7\), and the required leading p-adic congruence.

For this choice, all terms with \(s=1,2,3\) have valuation at least
\(8+s\), so they vanish modulo \(p^8\). Thus the full Frobenius
equation holds modulo \(p^8\). This still does not prove exact integer
equality; the residual equation must be solved by an attainable profile
pair.

## 7. A center-weight overflow obstruction: this Frobenius route is impossible

There is a stronger obstruction than the residual lattice problem. For every
admissible profile, \(c_1\geq1\), so
\[
U_0=(1+q)^{p+1}\geq U_4,\quad
U_2=(1+q)^{p+1-c_3}q^{c_3}\geq U_4,\quad
U_3=(1+q)^{c_1}q^{c_2+c_3}\geq U_4.
\]
The formula for \(T_3\) can therefore be rewritten as
\[
\begin{aligned}
T_3={}&(3p^4+p^3)U_4
 +2p(U_0-U_4)\\
& +(3p^2-2p)(U_2-U_4)
 +(4p^3-3p^2)(U_3-U_4).
\end{aligned}
\]
All correction terms are nonnegative, and \(3p^4+p^3>p^4\). Hence
\[
T_3>B_0=p^4U_4.
\]

For \(B=B_0\times C_r\times C_5\), the corrected center sum is
\[
T_3^B=6(r+1)T_3+(r+6)B_0,
\qquad |B|=5rB_0.
\]
It follows that
\[
\begin{aligned}
T_3^B-|B|
&=6(r+1)(T_3-B_0)+(2r+12)B_0\\
&>0.
\end{aligned}
\]
Thus \(T_3^B>|B|\) for every admissible profile and every positive \(r\).

But the exact Goursat formula for the proposed \(F=C_u\rtimes C_{p^3}\)
contains the positive summand
\[
u p^3(|B|+T_3^B)>2|B|up^3=2|B\times F|.
\]
The full normal-subgroup sum is at least this summand, so it is strictly
larger than \(2|B\times F|\). Therefore **no choice of profile, primes,
or lattice parameters can make this proposed Frobenius product a
Leinster group**.

The determinant and p-adic calculations above are valid arithmetic
observations, but they cannot rescue this construction. The obstruction
occurs before the residual equation is considered. The p^4-core /
p^3-Frobenius route must be abandoned or redesigned so that its relevant
center-weighted sum satisfies \(T_3^B\leq |B|\). The Lean file now
formalises \(T_3>B_0\), \(T_3^B>|B|\), and the top-term overshoot.


## 8. Remaining exact arithmetic

The determinant calculation only proves that the profile map has rank
two over the rationals. We still need a quantitative lattice-box theorem
for the attainable (S_B,L_B) values, and then must show that the residual
integer equation has a profile solution. The prime r can satisfy all
congruences above, but this alone does not solve that equation.

The Lean file Leinster/OddFrobeniusCorrection.lean checks the linear
rearrangement and the necessary divisibility by u. The center classification,
the T_s formulas, the p-adic alignment, and the lattice-box theorem are
not yet fully formalised. No infinitude theorem is claimed.
