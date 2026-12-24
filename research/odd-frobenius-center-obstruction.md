# Center-chain obstruction to odd Frobenius corrections

This note gives the Goursat graph count and a short no-go theorem for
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

## Goursat graph count and the useful lower bound

Let F=C_u⋊C_(p^r), where u is prime and p^r divides u-1, with faithful
fixed-point-free action. Its normal subgroups include

    1, C_u, C_u⋊C_p, ..., C_u⋊C_(p^r).

For each N◁B, write Z=Z(B/N), a cyclic p-group. Fix
s∈{1,…,r}. For each t≤min(s,log_p|Z|), there is a common quotient
C_(p^t), and there are φ(p^t) isomorphisms to the unique subgroup of
order p^t in Z.

The second projection need not be all of F. For every s≥t, the subgroup
Q_s=C_u⋊C_(p^s) is normal in F, and
K_F=C_u⋊C_(p^(s-t)) is normal in F. The quotient Q_s/K_F is C_(p^t).
Each corresponding Goursat graph has order |N|u p^s. Since
Σ_(t=1)^m φ(p^t)=p^m-1=|Z[p^s]|-1, the graph contribution for fixed
N and s is

    |N|u p^s(|Z[p^s]|-1).

Summing over N and s, and adding the direct-product subgroups, gives

\[
D(B×F)=D(B)D(F)+u\sum_{s=1}^r p^s(T_s-S),
\]

where

\[
T_s=\sum_{N\triangleleft B,\,N\ne B}|N|\,|Z(B/N)[p^s]|,
\qquad
S=\sum_{N\triangleleft B,\,N\ne B}|N|.
\]

Equivalently,

\[
D(B×F)=(u+1)D(B)+u\sum_{s=1}^r p^s(|B|+T_s).
\]

In particular, retaining only the graphs with full second projection
Q_r=F gives the sufficient lower bound

\[
D(B×F)\ge D(B)D(F)+u p^r(T_r-S).
\]

This lower bound is enough for the no-go argument. It is not correct to
discard the proper projections Q_s for s<r when claiming an exact count;
they give additional positive graph subgroups.

## No-go theorem

Put

    σ_r = 1+p+...+p^r,
    A_r = 2p^r-σ_r = p^r-(1+p+...+p^(r-1)).

If B×F were Leinster, its normal-subgroup sum would be
\(2u p^r|B|\). Using only the direct-product subgroups and the graphs
with full second projection gives

\[
2u p^r|B|\ge (|B|+S)(1+u\sigma_r)+u p^r(T_r-S).
\]

Rearranging,

\[
(1+u\sigma_{r-1})S+u p^rT_r+|B|
\le uA_r|B|,
\]

where

\[
\sigma_r=1+p+\cdots+p^r,\qquad
A_r=2p^r-\sigma_r=p^r-\sigma_{r-1}<p^r.
\]

But S≥0 and T_r>|B|, so the left side is strictly greater than
\(u p^r|B|\), while the right side is strictly smaller than
\(u p^r|B|\). Contradiction.

Thus, conditional on the stated cyclic-center quotient classification,
no correction C_u⋊C_(p^r) can produce a Leinster group from this p^4 core,
for any r≥1 or any correction prime u. The obstruction is independent of
the mixed profile parameters and of all CRT choices.

## Consequence

The determinant calculations for mixed profiles are valid arithmetic, but
they cannot rescue this correction: the exact Goursat sum is already too
large. A viable replacement must change the core's p-primary normal-quotient
center chain, not merely tune the module profiles or the correction prime.
