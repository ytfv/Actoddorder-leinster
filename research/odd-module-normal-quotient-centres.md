# Normal subgroups and quotient centres of the parameterised odd-module core

Let q be a prime with q≡1 (mod 7), and choose λ∈F_q^× of exact
order 7. Let V=F_q^3 and define
\[
A=\operatorname{diag}(\lambda,\lambda^2,\lambda^4),
\]
with B the coordinate 3-cycle satisfying
\[
BAB^{-1}=A^2.
\]
Then A and B define a faithful representation of
\[
F=C_7\rtimes C_3
\]
on V. Set E_q=V⋊F, so |E_q|=21q^3.

## The module is irreducible and has no fixed vectors

The three eigenvalues λ, λ², λ⁴ are pairwise distinct. Since A is
diagonal with distinct eigenvalues, every A-invariant subspace is a
sum of coordinate eigenspaces. The matrix B permutes the three
coordinate axes transitively. Hence a subspace invariant under both A
and B is either 0 or V. Thus V is an irreducible F-module.

Also A−I is invertible, since none of λ, λ², λ⁴ equals 1. Therefore
V^F⊆V^A=0.

The representation is faithful: its kernel is normal in F. The only
normal subgroups of F are 1, C7, and F. The kernel contains neither
C7 (A is nontrivial) nor F (B is nontrivial), so it is trivial.

## Complete normal-subgroup classification

Let N◁E_q and put W=N∩V. Since N is normal, W is F-invariant.
Irreducibility gives W=0 or W=V.

If W=0, take (v,f)∈N and x∈V. The commutator of (v,f) with (x,1)
lies in N∩V=0. Thus f fixes every x∈V. Faithfulness gives f=1.
Consequently N⊆V, and W=N∩V=0 forces N=1.

If W=V, then V⊆N and N/V is a normal subgroup of
E_q/V≅F. The normal subgroups of F are exactly 1, C7, and F.
Therefore N is respectively V, V⋊C7, or E_q.

So the complete list is
\[
\boxed{1,\quad V,\quad V\rtimes C_7,\quad E_q.}
\]
In particular,
\[
D(E_q)=1+q^3+7q^3+21q^3=1+29q^3.
\]

## Centres of all normal quotients

The quotient by V is F=C7⋊C3, whose centre is trivial. The quotient
by V⋊C7 is C3, whose centre is C3. The quotient by E_q is trivial.

It remains to check Z(E_q)=1. If (v,f) is central, commuting with V
forces f to act trivially on V, hence f=1 by faithfulness. Then v is
fixed by F, and V^F=0 gives v=0.

Thus for every normal subgroup N◁E_q,
\[
\boxed{|Z(E_q/N)|\in\{1,3\}.}
\]
This supplies the centre hypothesis needed in the coprime-prime ZM
correction note: if the correction group has order coprime to 3, every
Goursat common quotient is trivial, even if the two factor orders
share primes other than 3.

## Formalisation boundary

The argument above is a mathematical classification, conditional on
the standard facts that F=C7⋊C3 has normal-subgroup lattice
{1,C7,F}, that F_q^× is cyclic, and that the displayed matrices give
the stated representation. The current Lean module checks the
concrete matrix identities for q=29. A parameterised Lean development
still needs to construct λ for arbitrary q≡1 (mod7), formalise the
irreducibility argument, and prove the semidirect-product normal
subgroup classification.
