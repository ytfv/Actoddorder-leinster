# Center-chain obstruction to odd Frobenius corrections

This note gives the corrected Goursat count and a short no-go theorem for
attaching an odd Frobenius group to the p^4 mixed-conductor core.

## Setup

Let

    B0 = P ⋊ C_(p^4),

where p is an odd prime and P is an elementary abelian q-group of order
q^(p+1), with the cyclic complement acting through characters of conductors
p, p^2, and p^3 as in odd-frobenius-p3-correction.md. Put

    |B0| = p^4 q^(p+1).

For every normal subgroup N of B0, the quotient center is a cyclic p-group.
In particular, the two normal subgroups

    N0 = P,              B0/N0 ≅ C_(p^4),
    N3 = P ⋊ C_(p^3),    B0/N3 ≅ C_p

are proper.

For r≥1 define

    S = Σ_(N ◁ B, N≠B) |N|,
    T_r = Σ_(N ◁ B, N≠B) |N| |Z(B/N)[p^r]|.

The two displayed normal subgroups alone contribute

    |N0| |Z(B0/N0)[p^r]| = q^(p+1) p^min(r,4),
    |N3| |Z(B0/N3)[p^r]| = p^4 q^(p+1) = |B0|.

Therefore

    T_r(B0) > |B0|.

If B is enlarged by a coprime cyclic factor C_a, the proper-normal
sum S and the full weighted sum T_r each acquire an extra contribution
from N₀=B₀ with a proper subgroup in C_a. Writing S₀=D(B₀)-|B₀| and
T₀=T_r(B₀), the exact formulas are

    S(B)   = σ(a) S₀ + (σ(a)-a)|B₀|,
    T_r(B) = σ(a) T₀ + (σ(a)-a)|B₀|.

Thus the graph excess scales cleanly:

    T_r(B)-S(B) = σ(a)(T₀-S₀).

Also, since σ(a)>a and T₀>|B₀|, we still have
T_r(B)>σ(a)|B₀|>a|B₀|=|B|. The strict center-chain obstruction therefore
survives adjoining the coprime cyclic factors.

## Correct Goursat formula

Let F=C_u⋊C_(p^r), where u is prime and p^r divides u-1, with faithful
fixed-point-free action. Its normal subgroups are

    1, C_u, C_u⋊C_p, ..., C_u⋊C_(p^r).

For each N◁B, write Z=Z(B/N), a cyclic p-group. For a common central
quotient C_(p^t), with 1≤t≤min(r, log_p |Z|), there are φ(p^t)
isomorphisms to the unique subgroup of order p^t in Z. Each corresponding
Goursat graph has order |N|·|F|=|N|u p^r. Since

    Σ_(t=1)^m φ(p^t) = p^m-1,

the total graph contribution for N is

    |N| u p^r (|Z[p^r]|-1).

The product subgroups N×J, with J normal in F, contribute
|N|(1+u(1+p+...+p^r)). Summing over N gives the corrected formula

    D(B×F) = (1+u(1+p+...+p^r))D(B) + u p^r(T_r-S).

This is the formula to use; the earlier expression with a separate
u p^s(|B|+T_s) term for every s was an overcount for r>1.

## No-go theorem

Put

    σ_r = 1+p+...+p^r,
    A_r = 2p^r-σ_r = p^r-(1+p+...+p^(r-1)).

If B×F were Leinster, substituting D(B)=|B|+S into the corrected formula
and rearranging gives

    (1+u(1+p+...+p^(r-1)))S + u p^r T_r
       = (u A_r-1)|B|.

Equivalently,

    (1+u(1+p+...+p^(r-1)))S + u p^r T_r + |B|
       = u A_r |B|.

But A_r<p^r, while T_r>|B|. The left side is therefore strictly greater
than u p^r |B|, and the right side is strictly smaller than u p^r |B|.
Contradiction.

Thus, conditional on the stated cyclic-center quotient classification,
no correction C_u⋊C_(p^r) can produce a Leinster group from this p^4 core,
for any r≥1 or any correction prime u. The obstruction is independent of
the mixed profile parameters and of all CRT choices.

## Consequence

The determinant calculations for mixed profiles are valid arithmetic, but
they cannot rescue this correction: the exact Goursat sum is already too
large. A viable replacement must change the core's p-primary normal-quotient
center chain, not merely tune the module profiles or the correction prime.
