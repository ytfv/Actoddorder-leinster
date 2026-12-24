# Center-chain obstruction to the odd Frobenius correction

This note checks the proposed Frobenius correction formula against a
short unavoidable chain of normal subgroups in the p^4 core.

## Setup

Let

    B0 = P ⋊ C_(p^4),

where p is an odd prime and P is an elementary abelian q-group of order
q^(p+1), with the cyclic complement acting through characters of
conductors p, p^2, and p^3 as in odd-frobenius-p3-correction.md.
Put

    |B0| = p^4 q^(p+1).

For k=0,1,2,3, the subgroups

    N_k = P ⋊ C_(p^k)

are proper normal subgroups of B0. Their quotients are cyclic:

    B0/N_k ≅ C_(p^(4-k)).

For s≥1, define

    T_s(B0) = Σ_(N ◁ B0, N≠B0) |N| · |Z(B0/N)[p^s]|,

where Z(B0/N)[p^s] denotes the subgroup of elements killed by p^s.
The four N_k alone give

    T_s(B0) ≥ q^(p+1) Σ_(k=0)^3 p^(k+min(s,4-k)).

Consequently,

    T_1(B0)/|B0| ≥ 1 + 1/p + 1/p² + 1/p³ > 1,
    T_2(B0)/|B0| ≥ 2 + 1/p + 1/p² > 2,
    T_3(B0)/|B0| ≥ 3 + 1/p > 3,
    T_s(B0)/|B0| ≥ 4                         (s≥4).

In particular T_s(B0)>|B0| for every s≥1.

## Contradiction with the proposed Frobenius equation

For F=C_u⋊C_(p^r), the proposed Goursat formula in
odd-frobenius-p3-correction.md gives, on writing
S=D(B)-|B|,

    D(B×F) = (u+1)(|B|+S)
             + u Σ_(s=1)^r p^s (|B|+T_s(B)).

If B×F were Leinster, rearrangement gives

    S + u(S + Σ_(s=1)^r p^s T_s(B))
      = u A_r |B| - |B|,

where

    A_r = 2p^r - 1 - Σ_(s=1)^r p^s
        = p^r - 1 - Σ_(s=1)^(r-1) p^s
        < p^r.

But T_r(B0)>|B0|, and hence the same lower bound applies to B=B0.
If B is enlarged by coprime cyclic factors C_a, then
T_r(B)/|B| is multiplied by D(C_a)/|C_a|>1, so it only increases.
Therefore

    S + Σ_(s=1)^r p^s T_s(B)
      ≥ p^r T_r(B)
      > p^r |B|
      > A_r |B|.

This contradicts the required equation, whose right-hand side after
division by u is A_r|B|-|B|/u, strictly smaller than A_r|B|.

Thus, conditional only on the displayed Goursat sum formula, the proposed
odd Frobenius correction with a p-power complement cannot produce a
Leinster group from this p^4 core, for any r≥1 or any correction prime u.
The obstruction is independent of the mixed profile parameters.

## Consequence

The two-dimensional determinant calculation in
Leinster/OddFrobeniusCorrection.lean is arithmetically correct, but it
does not rescue this construction: the target linear equation has no
solutions because the unavoidable normal-subgroup chain already makes
the weighted center sum too large.

A viable replacement must change the core's p-primary normal-quotient
center chain, not merely tune the mixed-conductor profiles or choose a
different correction prime.
