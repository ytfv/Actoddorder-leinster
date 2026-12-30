# Missing characteristic-p fiber holds for every p-dense rational subgroup, even cusp-free ones

30 December 2026. Hostile obstruction for the recent scheme-theoretic monomorphism of representations restricted to a profinitely dense integral vertex. This does not solve Springer 19.79.

## Universal two-element obstruction

Let K≤SL₂(Q) be dense in SL₂(Q_p) and A=K∩SL₂(Z_p). Then the natural residual representation A→SL₂(F_p) has no extension to a homomorphism K→GL₂(F_p) (even up to conjugacy on A).

Choose g∈K with Cartan decomposition g=k₁ diag(p^n,p^{-n}) k₂ for k_i∈SL₂(Z_p), n>0, possible by density. Set a₀=k₂^{-1} L(p^{2n}) k₂, where L(t)=[[1,0],[t,1]]. Then a₀∈SL₂(Z_p), a₀≡I mod p, and

    g a₀ g^{-1}=k₁ L(1) k₁^{-1}

is integral with nonidentity reduction modulo p. These conditions on a₀ define an open neighborhood in SL₂(Q_p): membership and specified reductions in compact-open congruence cosets are open, and conjugation by g is continuous. Density of K provides a∈K in that neighborhood, so a and b=gag^{-1} belong to A, with a reducing to identity and b reducing to a nonidentity matrix.

If s:K→GL₂(F_p) restricted to A as natural reduction (or any conjugate), then s(a)=I while s(b)≠I. This contradicts b=gag^{-1}. Notice that neither a nor b is assumed to be unipotent. The relation alone produces the missing residual fiber, independent of cusp-freeness. The same contradiction persists over any coefficient ring mapping to a field of characteristic p when the restriction reduces to the natural A representation there.

More generally, any representation K→D into a discrete group D whose restriction to A is locally continuous for the p-adic topology of A is trivial. The kernel then contains K intersected with some compact-open identity neighborhood V in SL₂(Q_p). Its closure in SL₂(Q_p) is normal by density of K and contains V, so is all of SL₂(Q_p) by simplicity modulo center and perfectness. The kernel is open and closed in K since it contains an identity neighborhood, so is all of K. Thus merely trying other continuous representations of the compact vertex cannot supply an extension.

## An explicit cusp-free finite-stage model

For any p one can find a two-generated free subgroup K≤SL₂(Z[1/p]), with full closure in SL₂(Q_p), whose nonidentity elements are all real hyperbolic. In this case A=K∩SL₂(Z), a free (possibly infinite rank) integral section, and the preceding obstruction applies. This supplies a cusp-free version of the localized-modular-group missing-fiber counterexample (where the latter used power-conjugation of actual unipotents).

Choose open neighborhoods O₁,O₂ in SL₂(Q_p) as follows. For g near diag(p,p^{-1}), its trace valuation is negative. For h near exp(p^k X), k sufficiently large and X=[[1,1],[1,-1]], its logarithm is defined in a deep principal congruence subgroup and log h, Ad(g) log h, Ad(g)^2 log h are linearly independent. At the indicated targets this follows from Vandermonde independence with distinct weights 1,p²,p^{-2}; the conditions persist on small open neighborhoods. For any pair in O₁×O₂, the p-adic subgroup closure has in its Lie algebra these three independent vectors (use the powers of h and their conjugates), so is open, and is unbounded by the trace condition on g. Every closed open unbounded subgroup of SL₂(Q_p) is the full group: it contains a deep principal congruence subgroup and, by Cartan decomposition of an unbounded sequence, conjugates of that subgroup contain arbitrary root elements in the limit along a subsequence of the compact Cartan directions. These supply a full root group and a nonzero opposite root element; a three-shear Weyl product exchanges the directions and generates the other full root group. Thus such pairs generate a p-dense group. This is also proved in the earlier finite-place hostile density note.

Approximate each neighborhood by a rational matrix g₀ in SL₂(Z[1/p]) (density follows from the density of Z[1/p] in Q_p and elementary-matrix decompositions). To arrange archimedean ping-pong without changing these local neighborhoods, pick four disjoint real intervals A₁,R₁,A₂,R₂. For the i-th generator choose rational lines a∈int A_i, r∈int R_i with g₀ r≠a. For each line ℓ choose an integral nilpotent N_ℓ with image=kernel ℓ as in the full finite-adelic low-growth hostile note. Then

    g_i(n)=(I+p^m n N_a) g₀ (I+p^m n N_r)

lies in O_i for all integers n once m is large enough (both multipliers preserve the chosen local neighborhood by continuity). It lies in SL₂(Z[1/p]). As n→∞, n^{-2}g_i(n) tends to the nonzero rank-one matrix p^{2m}N_a g₀ N_r, with image a and kernel r; the inverse has the opposite rank-one limit by the adjugate. Hence choose n large so g_i(n) and its inverse map the respective complements of R_i and A_i strictly into the attracting intervals. Ping-pong proves freeness and the two fixed points of each cyclically reduced nontrivial word imply real hyperbolicity. The local neighborhoods ensure p-density.

For this K the universal two-element obstruction gives a,b∈A both nontrivial hyperbolics, because b has nontrivial residue. In particular the relation b=gag^{-1} obstructing the residual fiber can occur with no nonidentity unipotents anywhere in K. Both traces remain equal as rational integers; their different *Jordan reductions* at p are compatible with this trace equality. The obstruction is therefore not a consequence of unipotent power-rescaling.

## Consequence for the current proof strategy

The scheme-theoretic restriction monomorphism from the recent quotient branch, and freeness of the detecting core, cannot be upgraded to automatic mod-p extension just by imposing no unipotents. The obstruction above is automatic for any genuinely p-dense K. The two-generator model lacks real density and global representation rigidity; it does not settle whether one can derive a different (necessarily discontinuous at the compact vertex) representation under the full Springer hypothesis. The remaining actual gap is still obtaining a unipotent witness or another sufficient arithmetic criterion.