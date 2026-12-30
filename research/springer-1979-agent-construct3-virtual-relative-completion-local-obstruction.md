# Relative profinite completion and local-continuous representations

This is an additional rigorous obstruction to completion-based constructions. It does not apply to arbitrary abstract PSL₂(C) representations or to finite-stage approximate maps of the discrete core.

Use the full relative profinite completion H_rel with compact open L_hat and surjection π:H_rel→SL₂(Q_p), compact normal kernel K, as established in springer-1979-agent-construct3-virtual-ultraproduct-fixed-core-obstruction.md. Let σ be a Zariski-dense virtual representation of a finite-index core L₀ of L into PGL₂(Q_q), where q is any finite rational prime. Suppose its virtual class is invariant under H commensuration and σ is continuous for the relative full profinite topology on L₀ (not necessarily the original p-congruence topology).

**Claim.** Such a class must be standard if p=q and is impossible if p≠q.

## Extension to the relative completion

The projective virtual-extension lemma in the topology note gives an abstract homomorphism ρ:H→PSL₂(C) extending σ after embedding Q_q in C. Its intertwiners actually lie in PGL₂(Q_q): on each dense common core the projective conjugator is the unique solution of conjugacy equations defined over Q_q; a unique algebraic solution is Q_q-rational in characteristic zero. Equivalently use the simultaneous adjoint matrix algebra and solve for the inner automorphism over Q_q. Since H has no finite quotients, the finite determinant-squareclass character of PGL₂(Q_q) vanishes on the image, so ρ takes values in PSL₂(Q_q).

Continuity on open L₀ gives continuity on H for the relative topology, and completeness of the target gives a continuous extension rho_rel:H_rel→PSL₂(Q_q).

## The local image is dense

The nontrivial image ρ(H), being a quotient of H, has no nontrivial finite quotients. It cannot be bounded (then the compact p-adic matrix subgroup is residually finite). It cannot be discrete either, even though its elements are not assumed rational matrices in the target field. Here is a useful general tree argument.

A discrete subgroup of PSL₂(Q_q) acts on its locally finite tree without inversions, with finite vertex groups of uniformly bounded order: every finite stabilizer conjugates into a maximal compact and embeds into a single finite quotient by a sufficiently deep torsion-free congruence subgroup. Choose an integer N divisible by orders of all such finite groups (possible by the uniform bound). In the quotient graph-of-groups presentation, represent every vertex group faithfully in Sym_N using N/|V| copies of its regular permutation action. Restrictions along each edge group E are both N/|E| copies of the regular E-action, so are conjugate. Choose a maximal tree and adjust vertex representations recursively along it to make edge identifications agree, then choose the appropriate conjugating permutation for each stable letter outside the tree. This gives a finite permutation representation of the entire graph-of-groups fundamental group faithful on each vertex group, also for an infinite quotient graph. If the group has no nontrivial finite quotient all vertex groups must therefore be trivial, and the group is then free, so trivial as well. This excludes discreteness for a nontrivial image with no finite quotients.

The closure of ρ(H) is consequently a nondiscrete unbounded closed q-adic subgroup, with Zariski-dense projective image. Its nonzero Lie algebra is invariant under that Zariski-dense image, hence the whole simple Lie algebra; it is open. Unbounded openness implies full PSL₂(Q_q) (or use a hyperbolic element to expand both small root groups). Thus the image is dense.

## Compact-kernel elimination

The compact normal K=ker π maps by rho_rel into a compact closed subgroup normalized by the dense ρ(H). Its image is therefore normal in full PSL₂(Q_q), and must be trivial (topologically simple noncompact). So rho_rel factors continuously through π:H_rel→SL₂(Q_p), which is an open quotient.

On a compact open of SL₂(Q_p) the resulting representation is Zariski dense since it contains the image of a finite-index rational core. Apply the abstract compact-open rigidity theorem of springer-1979-agent-construct3-virtual-trace-completion-rigidity.md: on a deeper open it is conjugate to a field embedding Q_p→C. Because the projective trace-square values lie in Q_q, the embedding actually has image in Q_q: subtract the trace squares of E(x)F(y) and E(-x)F(y) to obtain 8φ(xy), and extend by rational scaling. If p≠q such a field embedding is impossible (a rational square in Q_p can be chosen nonsquare in Q_q by CRT/Hensel). If p=q, entrywise φ fixes the rational core, giving its standard virtual projective representation. This establishes the claim.

## Connection to the finite-reduction ultraproduct attempt

A varying-prime characteristic-zero ultraproduct of finite maps need not be continuous in any local target topology, so this claim does not exclude it directly. The separate fixed-core ultraproduct theorem handles the case of exact equivariance on a fixed finite-index overlap, by using the finite residual kernel images instead of compactness of the target. Its remaining possible escape is approximate equivariance on increasing finite subsets, or domains whose overlap indices diverge too quickly; finite-stage maps need not extend to the full relative completion.

No actual nonstandard a-fixed class has been constructed. A positive ultraproduct argument must exhibit different traces on a fixed rational witness while solving all increasing finite constraints, and cannot simply use the larger profinite completion as a source of local-continuous rank-two maps.
