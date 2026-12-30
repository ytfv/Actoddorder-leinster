# Compact-support Hecke eigenvectors and necessary support exchange

Status: new conditional obstruction for actual Z_c, not arbitrary smooth countermodels. Springer 19.79 unresolved.

Retain finite-adelically discrete NIU setup and notation of research/springer-1979-agent-rank-compact-chain-duality.md (f17de43): S minimal infinite support, A=H_S, complementary G=G^S, nontrivial V=Sym^n, W_c=Z_c^∨, and for p∈S the exact compact chain module

    Z_c ⊂ N_e=cInd_{L_e}^G V*,

where L_e=H-stabilizer of a p-tree edge and is discrete in G. Every vector in N_e is a locally constant equivariant function with compact support modulo L_e.

## 1. Canonical compact-chain module across choices of p

For U≤K^S compact open, D=H∩U, the established identification is

    Z_c^U = H₁(D,V*).

The transition under shrinking U is the normalized homology transfer. This follows by duality: inclusion of fixed spaces on Z_c is adjoint to averaging on W_c, which identifies with normalized corestriction H¹(D',V)→H¹(D,V). Corestriction is transpose of homology transfer. Thus Z_c can equivalently be defined as the colimit of these finite-support homology spaces under normalized transfer. In particular the smooth module and pairing with W_c are independent of the choice p∈S used to construct the compact-tree chain realization. One may use any such p when imposing the following condition.

## 2. Finite blocks at a complementary prime

Fix q∉S and a compact open U=K_q×C≤K^S, with C product compact open in the remaining factors. Put J=G_q×C, G_q=SL₂(Q_q), an open subgroup of G. Decompose N_e^U into finite-support double-coset blocks according to L_e\G/J. For each block choose h∈H representing it (density, since J open). The q-stabilizer is projection of

    Λ = h⁻¹ L_e h ∩ H ∩ J.

It is a discrete subgroup of G_q: the complementary other factors are compact, and L_e is closed discrete in G, so a convergent sequence in the q-projection admits a subsequence converging in the other compact factors, hence is eventually constant. Projection is faithful on rational matrices.

If H_{S∪{q}} is discrete in SL₂(Q_p), then Λ is finite: H∩J≤H_{S∪{q}}, while h⁻¹ L_e h is bounded at p. Their intersection is a compact intersection with a discrete group. In that case a block of N_e^U identifies with vector-valued functions on the type-zero q-tree vertices, equivariant under finite Λ and with finite support modulo Λ. Because Λ is finite, the lift to the whole q-tree has finite support.

The unramified spherical Hecke operator T_q corresponding to the Cartan double coset of distance two acts blockwise as the distance-two sphere sum, up to a nonzero normalization constant. There is no nonzero finitely supported eigenfunction of this operator on the full type-zero vertex set (with arbitrary vector-space coefficients). Indeed choose a support vertex v at maximal distance from a fixed basepoint. Take a vertex x two steps farther outward from v. The only support vertex at distance two from x is v, so T_q f(x)≠0 while f(x)=0, contradiction.

Therefore if H_{S∪{q}} is p-discrete, then **N_e^U has no nonzero T_q-eigenvector** for every such U. The same argument applies to vertex coinduction duals cInd_{L_v}V*.

A finer representation-theoretic observation: an irreducible admissible subrepresentation of N_e would at such a q have a supercuspidal local component. Its local restriction, after fixing suitable compact open outside q and projecting onto a nonzero block, embeds a copy of the local irreducible into compact induction from the finite Λ. Evaluation at a point gives a nonzero compactly supported smooth matrix coefficient, as Λ finite. For SL₂ with compact center this is the standard supercuspidality criterion. The elementary eigenfunction argument above suffices below and does not require that classification.

## 3. Conditional absence of admissible submodules and support exchanges

**Theorem.** If for some p∈S infinitely many q∉S satisfy p-discreteness of H_{S∪{q}}, then Z_c (indeed N_e for that p) has no nonzero admissible smooth submodule.

Proof. Suppose M≤N_e is a nonzero admissible smooth submodule. Choose a product compact open U≤K^S with M^U≠0. Outside finitely many q its component is K_q. Choose a p-discrete one-prime stage at such a q. T_q preserves M^U, which is finite-dimensional by admissibility, so it has a nonzero eigenvector there over C. This contradicts §2. ∎

All irreducible smooth representations of G are admissible by the argument in the compact-chain duality note. Thus under this condition Z_c has zero socle (no simple submodule), even though it has nonzero irreducible admissible SUBQUOTIENTS obtained by taking a simple quotient of one cyclic finite-support submodule.

The arithmetic support condition is explicit:

    H_{S∪{q}} is p-discrete
       iff H_{(S\{p})∪{q}} is finite.

The latter is exactly intersection with the compact p-vertex stabilizer SL₂(Z_p). If finite, the local projection is discrete; if infinite, it accumulates by compactness, and its Zariski-dense noncompact p-closure is full SL₂(Q_p) (A is already p-unbounded). In particular a nonzero admissible submodule of canonical Z_c would force, for EVERY p∈S, all but finitely q outside S to have infinite replacement support

    S−{p}+{q}.

If S is chosen of smallest cardinality among infinite supports, each such replacement is another minimal-cardinality support. For |S|=1 this would mean all but finitely singleton primes support infinite subgroups of H. No contradiction with NIU or full Springer has been derived from this necessary support-exchange property.

### Caution about quotient separation

The theorem does NOT show that W_c has no algebraic finite-length quotients. Its smooth dual is Z_c^{∨∨}, potentially larger than Z_c. An algebraic finite-length quotient of W_c dualizes into this bidual, not necessarily into Z_c.

What follows is absence of **finite-support-continuous** finite-length quotients: equip W_c with the weak linear topology from its pairing with Z_c. If a quotient to a finite-length smooth module M is continuous against every smooth functional on M (equivalently its dual image lies in canonical Z_c), then M^∨ embeds in Z_c, impossible when nonzero by admissibility of finite-length modules and their duals. Thus residual separation by such continuous finite-type quotients fails under the p-discrete support condition. General algebraic residual finite-length separation remains unproved.

## 4. Infinite-rank blocks and a quantitative necessary condition

For the actual blocks in §2, no finite-rank infinite intermediate case can be assumed. The rational subgroup hΛh⁻¹=L_e∩h(H∩J)h⁻¹ is commensurated by H (p-cell stabilizer and complementary full-q/compact-other preimage are both commensurated). Its q-projection is discrete. If it were infinite finitely generated, it would be a non-elementary discrete free/virtually free group acting cocompactly on its minimal q-tree, which is invariant under its dense commensurator H_q. The minimal tree would be full, making it a uniform lattice. Classical Margulis commensurator arithmeticity and the compact-archimedean rational-adjoint-trace contradiction of the earlier notes exclude that. Thus such a block group is either finite or infinite rank. An infinite-rank quotient graph of a tree can in principle have compactly supported eigenfunctions; no theorem here rules it out for the actual arithmetic groups.

There is nevertheless a useful orbit multiplicity test. Suppose an equivariant nonzero eigenfunction f for distance-two adjacency on a q-tree has support on s finite Λ-orbits. Fix a support lift v. For each of the q+1 outward branches from v, choose a distance-two vertex x in that branch. If f(x)≠0 we already have another support lift there. Otherwise the eigen-equation at x has the nonzero summand f(v); at least one other distance-two neighbor u must have nonzero value to cancel it. Every such u is in the same branch and at distance at most four from v. This gives at least q+1 distinct support lifts in the radius-four ball around v, one in each branch. By pigeonhole at least (q+1)/s belong to one Λ-orbit. Choosing one of them as u₀, there are at least (q+1)/s distinct elements of Λ moving u₀ by at most eight (send it to the other distinct lifts).

Thus a fixed finite-support Hecke eigenvector relevant to an admissible module requires multiplicities growing linearly in q within fixed-radius local orbit balls for almost all q (for some nonzero block at q). A uniform upper bound o(q) for these particular orbit balls would exclude it. No such bound follows from NIU alone: local q denominators are bounded here, but real and other S-place heights can escape. The known fixed-prime radius→∞ sparsity estimates do not give the required uniformity as primes vary at fixed radius.

## 5. A common algebraic Hecke eigenfield

Any actual nonzero admissible submodule of Z_c gives more than independent arbitrary complex eigenvalues. Choose product compact open U with finite-dimensional nonzero M^U. The spherical Hecke operators T_q at all standard primes commute there, hence admit a simultaneous nonzero eigenvector z (successively restrict to eigenspaces, dimension can drop only finitely many times).

Write its finitely many support coordinates in the rational coefficient basis of V*: z=(z₁,...,z_N). The Hecke operations on finite chains have rational coefficients, since transport uses rational H matrices and averaging uses rational finite-index weights. In particular restricting the output to the fixed support gives a rational N×N matrix T'_q with T'_q z=λ_q z for each standard q; off-support equations are also rational and must vanish. Therefore the finite-dimensional Q-space B=span_Q{z_i}⊂C is stable under multiplication by every λ_q. The Q-algebra generated by all λ_q embeds by multiplication into End_Q(B); it is a finite-dimensional commutative domain, hence a number field F, acting faithfully on B. In particular [F:Q]≤dim_Q B≤N.

All joint eigenvector equations on that fixed support, including off-support zero conditions, are linear over F. Their nonzero complex solution implies a nonzero F-valued solution (finite number of unknowns, row span finite even for infinitely many equations). Thus there exists a compactly supported joint Hecke eigenvector on the same marked finite support defined over a single number field, with all unramified eigenvalues in it. No uniform S-integrality or archimedean size bound for those eigenvalues is proved; rational transport matrices may involve large denominators/heights at other support primes. This arithmetic constraint by itself is not inconsistent (number fields of Hecke eigenvalues occur naturally in automorphic theory).

## Remaining gap

Actual compact-chain modules now have a precise necessary support-exchange condition for an admissible submodule, a short-orbit multiplicity criterion, and a bounded-degree common Hecke eigenfield. If infinitely many replacements of any one original prime are finite, they have no admissible submodules and no finite-support-continuous finite-length quotient detectors. The opposite case (almost all replacements infinite) is not excluded, and algebraic bidual quotients may still exist. No H¹/H² conclusion follows for the full module, so the Springer problem remains unresolved.
