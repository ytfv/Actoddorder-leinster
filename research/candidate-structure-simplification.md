# A shorter structural route for the 38,886,939 candidate

This note records a useful simplification of the normal-subgroup argument
for the core
\[
H=C_{1729}\rtimes C_{27},
\]
where the action has kernel of order 9 and image of order 3, acting
fixed-point-freely on C_1729.

## 1. The action kernel is a cyclic subgroup of index three

Let L be the kernel of C_27 -> Aut(C_1729), and let
\[
H_0=\pi^{-1}(L)\leq H.
\]
The existing Lean file `Leinster/CandidateZMStructure.lean` proves that
H_0 is normal, cyclic, and has order
\[
1729\cdot9=15561.
\]
Since |H|=46683=3*15561, H_0 has index three.

## 2. Every normal subgroup is either contained in H_0 or is H

Let N be normal in H and suppose N is not contained in H_0. Choose
x in N whose complement coordinate is outside L. The induced
automorphism of C_1729 is a nonidentity element of the order-three
action image. Both nonidentity elements act fixed-point-freely, since
653-1 and 653^2-1 are units modulo 1729.

For every v in C_1729, the commutator [x,v] belongs to N intersect
C_1729 by normality. The map v -> [x,v] is an automorphism of C_1729:
its kernel is exactly the fixed-point subgroup of the nontrivial
action, which is trivial; finiteness then gives surjectivity. Hence
C_1729 is contained in N.

The image of N in C_27 is a subgroup not contained in L. Since C_27
is cyclic and L is its unique subgroup of order 9, this image is all
of C_27. Since N contains C_1729 and surjects onto C_27, N=H.

Thus
\[
N\triangleleft H\quad\Longrightarrow\quad
N\leq H_0\ \text{or}\ N=H.
\]

Conversely, every subgroup of H_0 is normal in H: H_0 is cyclic, so
it has a unique subgroup of each order; conjugation by H induces an
automorphism of H_0 and therefore preserves every subgroup.

This gives a particularly short description of the entire normal
subgroup lattice: all subgroups of the cyclic H_0, together with H.

## 3. The normal-subgroup order sum

Because H_0 is cyclic of order 15561,
\[
\sum_{J\leq H_0}|J|=\sigma(15561).
\]
The factorisation is
\[
15561=3^2\cdot7\cdot13\cdot19,
\]
so
\[
\sigma(15561)=13\cdot8\cdot14\cdot20=29120.
\]
Adding H itself gives
\[
D(H)=29120+46683=75803.
\]

This recovers the same value as the earlier W×D enumeration, but the
cyclic-index-three formulation is simpler and is a better target for
formalisation.

## 4. Quotient-center bound needed for the Goursat argument

For any normal K≤H, the classification gives either K=H or K≤H_0.
If K≤H_0, then H/K has a cyclic normal subgroup H_0/K of index three.
The action of a representative outside H_0 on the C_1729-part of
H_0/K is fixed-point-free on every nontrivial surviving quotient.
Consequently the center of H/K intersects H_0/K inside the image of L,
which has order dividing 9. The quotient of the center by this
intersection embeds into H/H_0, of order 3. Therefore
\[
|Z(H/K)|\mid27.
\]
The K=H case is trivial.

This is stronger than merely saying that the center has 3-power order,
and it gives the exact exponent bound needed by
`Leinster/GoursatKernel.lean`: every central class is annihilated by
27. Since gcd(27,833)=1, the common Goursat quotient with C_833 is
trivial.

The remaining formalisation tasks are now sharply isolated:
1. prove the dichotomy for normal N using the existing surjective
   commutator map in `CandidateZMStructure.lean`;
2. prove the center exponent bound 27 for every normal quotient;
3. feed that bound into
   `normalSubgroupOrderSum_mul_of_coprime_exponents`;
4. compute the cyclic normal-subgroup sum of H_0.

No infinitude claim follows from this one candidate. The pair problem
still reduces, because u=1 is allowed, to constructing infinitely many
odd-order nonabelian Leinster groups.
