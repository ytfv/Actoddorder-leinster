# Status of the p^4 mixed-conductor core and odd Frobenius correction

The mixed-conductor p^4 core has a valid normal-subgroup sum formula and a
two-parameter profile map. However, the proposed correction by
F=C_u⋊C_(p^r) is now ruled out by the center-chain obstruction in
research/odd-frobenius-center-obstruction.md. The earlier p-adic CRT
alignment and lattice plan for this correction should not be pursued.

## The core

Let p be an odd prime, q a prime with q ≡ 1 (mod p^3), and K=C_(p^4).
Let P be the direct sum of p+1 pairwise nonisomorphic one-dimensional
F_q[K]-modules, with c1 characters of conductor p, c2 of conductor p^2,
and c3 of conductor p^3, where

    c1+c2+c3=p+1,   1 ≤ c1 ≤ p-1,   c2+c3 ≥ 2.

Put B0=P⋊K and write

    U0=(1+q)^(p+1),
    U2=(1+q)^(p+1-c3) q^c3,
    U3=(1+q)^c1 q^(c2+c3),
    U4=q^(p+1).

The normal-subgroup classification by the image D≤K gives

    D(B0)=(1+p)U0+p^2 U2+p^3 U3+p^4 U4,
    |B0|=p^4 U4.

The first three terms in D(B0) are even and the last is odd, so D(B0) is
odd. Since q≥p^3+1, D(B0)/|B0| tends to 1 as p grows.

## Center thresholds and the profile map

For j=1,2,3 let Θ_j be the sum of |N| over proper normal subgroups N of
B0 for which the p-primary center of B0/N has order at least p^j.
The quotient-center classification gives

    Θ1=U0+p U2+p^2 U3+p^3 U4,
    Θ2=U2+p U3+p^2 U4,
    Θ3=U3+p U4.

Set

    M=p^3 Θ1+p^4 Θ2+p^5 Θ3,
    H=(1+p+p^2+p^3)D(B0)+(p-1)M.

The coefficient matrix from (U2,U3) to (D(B0),H) is

    [ p^2                         p^3 ]
    [ p^2(3p^3-p^2+p+1)          p^3(4p^3-2p^2+p+1) ].

Its determinant is p^7(p-1), so the two profile parameters are genuinely
independent over the rationals. The exact expansions are formalised in
Leinster/OddFrobeniusCorrection.lean.

## Why the proposed correction fails

For F=C_u⋊C_(p^r), the corrected Goursat formula is

    D(B×F)=(1+u(1+p+...+p^r))D(B)+u p^r(T_r-S),

where S is the proper-normal-subgroup order sum and

    T_r=Σ_(N◁B, N≠B) |N| |Z(B/N)[p^r]|.

The normal subgroups P and P⋊C_(p^3) alone imply T_r(B0)>|B0| for every
r≥1. This remains true after adjoining coprime cyclic factors. Any
additional Goursat subgroups with proper second projection only increase
the normal-subgroup sum.

The Leinster equation would then imply

    (1+u(1+p+...+p^(r-1)))S + u p^r T_r + |B|
      = u A_r |B|,

where A_r=p^r-(1+p+...+p^(r-1))<p^r. The left side is strictly greater
than u p^r|B|, while the right side is strictly smaller. No solution exists.

Thus the odd Frobenius correction route is closed for this core, regardless
of the correction prime, its congruence class, or the mixed profile choices.
The determinant is still correct, but it is not a route to infinitude.

## Next target

A successful odd-order adaptation of Gu's method must use a core whose
normal-quotient center chain is substantially shorter or whose center
weights are smaller. The current p^4 core has too much central p-torsion:
the two normal subgroups above already force the overshoot.
