# Fresh-prime obstruction for dense overgroups of rational cocompact Fuchsian lattices

**Partial no-go theorem, not a proof or counterexample to Springer 19.79.** This follows the explicit finite-stage pinning construction in `springer-1979-explicit-torsion-component-pinning.md`. The goal was to extend its cocompact rational Fuchsian stage to a real-dense NIU overgroup; no such extension has been certified.

## Theorem

Let Γ≤SL₂(Q) be a cocompact Fuchsian lattice in SL₂(R). Let J≤SL₂(Q) contain Γ and be real-dense. Suppose Γ is bounded in SL₂(Q_p), for a finite prime p. There exists a real-dense subgroup J₀≤J, containing Γ, which is bounded at p. If J₀ began as an arbitrary countable subgroup, we can choose such a J₀ finitely generated.

Proof: the bounded Γ action on the locally finite p-adic Bruhat–Tits tree fixes a vertex v (SL₂ acts without edge inversions). Put A=J∩Stab(v). For any j∈J, A∩jAj⁻¹ is finite index in both groups: its index in A is the size of the A-orbit of jv, bounded by the size of the sphere of radius d(v,jv), and the reverse assertion is the same with v,jv exchanged. Thus J commensurates A. If A were real-discrete, it would be a cocompact lattice containing Γ with finite index, so J≤Comm_{SL₂(R)}(A)=Comm_{SL₂(R)}(Γ). But a cocompact lattice contained in SL₂(Q) is nonarithmetic: its invariant trace field is Q, and its invariant quaternion algebra is the split algebra M₂(Q), which for arithmetic Fuchsian lattices corresponds to the noncocompact case. (Equivalently use Takeuchi's arithmeticity criterion and the impossibility of realizing a rational division quaternion algebra in M₂(Q).) By Margulis' commensurator dichotomy, the real commensurator is discrete. This contradicts real-density of J.

Hence A is real-indiscrete. Since it contains the Zariski-dense lattice Γ, it is real-dense (the Lie algebra of its closure is nonzero and Ad(Γ)-invariant, hence all sl₂). A is p-bounded and contains Γ. To pick a finitely generated real-dense subgroup, choose a rational real elliptic element in A with trace in an open subinterval of (-2,2) avoiding the finitely many integer traces. Its powers generate a dense circle. Together with Γ the closure is all SL₂(R), since Γ does not normalize that circle. Γ itself is finitely generated, proving the assertion. ∎

## Eliminate all fresh unbounded primes simultaneously

Any finitely generated rational candidate J uses only finitely many denominator primes. For each such p outside the unbounded-prime support of Γ, intersect with the appropriate p-vertex stabilizer and take the finitely generated real-dense intermediate subgroup found above. This never loses Γ, never introduces new denominator primes and preserves boundedness at places already treated. The resulting real-dense extension is bounded at all primes outside Γ's unbounded-prime support.

If the candidate was NIU, so is the resulting subgroup. The character-component exclusion and commutator absorption already enforced inside Γ remain true. Additional pinning relations involving deleted generators of J need not remain.

This reduction is in terms of boundedness, not literally integer matrix entries outside support; a p-bounded subgroup fixes a lattice which may differ from the standard one. For a finitely generated group only finitely many primes require a basis adjustment. No arithmeticity classification is inferred.

Thus introducing new denominator primes alone is never necessary to create real-density above a fixed cocompact Fuchsian Γ. In particular an approach relying on a fresh prime to provide a free-product or HNN ping-pong certificate faces a genuine obstruction: its p-vertex subgroup containing Γ must already be a dense rational overgroup.

## Single-prime support case: exact local construction target

For illustration suppose Γ≤SL₂(Z[1/p]) is cocompact real. It must be p-unbounded, since otherwise it is discrete in SL₂(Q_p) only if finite, and boundedness would force a finite-index modular subgroup after lattice conjugation, impossible for a closed surface lattice. More directly, a bounded p-adic subgroup of SL₂(Z[1/p]) has a finite-index subgroup in SL₂(Z) by intersection with the standard compact open. Γ cannot be p-discrete, since a subgroup discrete at p is virtually free (or acts on a tree with finite stabilizers); a cocompact Fuchsian lattice is not virtually free. Its p-adic closure is therefore SL₂(Q_p), by the classification of unbounded nondiscrete Zariski-dense subgroups.

Let v,w be the adjacent standard vertices for the two SL₂(Q_p)-orbits. The rational S-arithmetic vertex groups are `M=SL₂(Z)` and `M'=g M g⁻¹` with `g=diag(p,1)` in GL₂(Q), up to orientation convention. Put A=Γ∩M and B=Γ∩M'. Since Γ is p-dense, it acts transitively on each vertex type and on edges; the edge quotient gives Γ=A*_{A∩B}B. The edge index in each factor is p+1.

To construct an NIU overgroup inside SL₂(Z[1/p]), it is enough to find parabolic-free subgroups A'≤M, B'≤M' containing A,B such that C'=A'∩B' has index p+1 in both. Because these groups already contain the original factors, they act transitively on the relevant local directions. The normal-form tree argument yields J=<A',B'>=A'*_{C'}B', with vertex stabilizers A',B'. Every rational unipotent fixes some vertex of the tree, so NIU of A',B' implies NIU of J. Conversely, an NIU J containing Γ has these properties for its actual vertex groups.

Since Γ acts transitively on each vertex type, J=Γ A'=Γ B' (setwise); hence [J:Γ]=[A':A]=[B':B'] (cardinal dimensions of coset sets). Finite-index vertex enlargement gives merely a finite-index real-discrete extension of Γ. Infinite-index enlargement yields real-dense J: a real-discrete supergroup of the cocompact lattice would have finite index. This describes exactly the compatible simultaneous infinite-index enlargement needed, not its existence. A choice of A' that is parabolic-free in the modular group by itself is insufficient, because enlargement transfers through B' and can create cusp cycles.

For proposals based on no unipotents in the modular vertex slices, this is a concrete finite-stage challenge.

## Literature audit

- Takeuchi's 1971 primary paper, theorem §2, provides the cocompact rational lattices broadly; it does not supply real-dense extensions. Citation: https://www.jstage.jst.go.jp/article/jmath1948/23/1/23_1_82/_pdf.
- Nic Brody's 2025 *An improper surface group action*, https://arxiv.org/abs/2512.19760, proves the Long–Reid candidate action on the T₂×T₃ product is NOT proper by exhibiting an infinite-order integral matrix in the group. Therefore that candidate is not a nonarchimedean-only proper certificate. The group itself is a parabolic-free cocompact rational Fuchsian group. The broader problem of proper surface-group actions on locally finite tree products is still open in that paper.
- Brody's November 2024 UCSD seminar abstract (https://www.math.ucsd.edu/seminar/rational-fuchsian-groups) announces closed surface groups in PSL₂(Z[1/p]) for every prime; the abstract is not a proof, and I have not located a detailed written argument. The single-prime criterion above is conditional on an actual cocompact lattice Γ in that arithmetic group.
- Known generic parabolic-free amalgam constructions over real fields via topological Baumslag lemmas or Baire category use a very general real parameter. Rational parameters form a countable set, and avoidance of countably many proper algebraic trace equations has no automatic rational specialization. No such specialization has been established for our construction.

No actual dense non-virtually-free NIU extension, and no full impossibility result, is claimed.
