# Exterior cube: p-dense support subgroups and free-factor obstruction

Status: actual structural facts in the exterior-cube branch and conditional consequences if its p-open core is free. None proves local freeness, peelability or the missing unipotent.

Notation: retain the setup of f86cd7e263df0bcc38d73f7462a185f00bb4de71. H≤SL₂(Q) is the hypothetical full-Springer NIU image. Choose finite denominator support S and p∈S with H_S p-discrete, where H_R=H∩SL₂(Z[1/R]). Let U be a sufficiently small torsion-free compact open p-group so L=H∩U has L∩H_S=1. L is commensurated, p-dense in U, and acts freely on the exterior restricted product of trees. Assume as established in this branch joint density of H at pairs of local factors; thus L is q-dense for each q≠p. Let a∈H_S be p-hyperbolic, so H=<L,a>.

## 1. Finite exterior supports include a p-dense one

For finite T disjoint from S define
  B_T = L∩H_{S∪T}.
These form a directed family whose union is L. Each H_R is commensurated in H: conjugation by a rational matrix alters integrality outside R only at finitely many primes, and at each such prime the compact opens K and gKg⁻¹ have finite-index intersection; all intersections with H_R retain finite index. Since L is also commensurated, B_T is commensurated in H and in L. For a∈H_S, conjugation is even simpler: it preserves H_{S∪T}, so virtual conjugation by a restricts to the finite-index overlaps of B_T with its conjugate.

B_T has infinite index in L. Choose q outside S∪T. Then B_T lies in SL₂(Z_q), while L is dense in SL₂(Q_q); if B_T had finite index L would be contained in a finite union of translates of this compact group, contradiction.

Some B_T is dense in U. Indeed U can be taken uniform pro-p (in particular topologically finitely generated), and its Frattini subgroup Φ(U) is open. Since L is dense, choose finitely many elements of L whose images generate U/Φ(U). The Frattini generation criterion says their closed subgroup is U. The union of their finite exterior denominator supports is a finite T; all chosen elements belong to B_T. No assertion is made that H_{S∪T}=H: B_T p-density concerns only one local factor and does not provide rational words absorbing new exterior denominators.

## 2. If L is free, every nontrivial B_T is infinite-rank and fills L

A nontrivial finitely generated commensurated subgroup B of a free group F is of finite index. Here is a proof valid even if F has infinite rank. Choose a finite basis subset containing the supports of a finite generating set of B. Its free factor F₀ contains B and is malnormal if proper. For g outside F₀, B∩gBg⁻¹=1, impossible for an infinite commensurated B. Hence F is finitely generated. In the Cayley tree, the minimal B-subtree has finite quotient. Commensurability with each conjugate implies equality of their minimal subtrees, so it is F-invariant and equals the entire Cayley tree. The finite vertex quotient then means finite index. Applying this to section 1 proves that if free L, every nontrivial B_T has infinite free rank.

More generally B_T is not contained in ANY proper free factor P of L: malnormality of P and commensuration of infinite B_T give the same contradiction. Thus B_T fills L in the free-factor sense. This is compatible with individual finite subsets lying in finite-rank free factors, but rules out applying a free-basis forest argument to the whole support subgroup.

Moreover B_T cannot be a virtual retract of L. For completeness let L₀≤L finite index and suppose there is a retraction r:L₀→D, D=B_T∩L₀. For k∈ker r and c∈D∩k⁻¹Dk, applying r gives kck⁻¹=c. The overlap has finite index in D by commensuration and is nonabelian Zariski dense (any nontrivial B_T in free L is infinite-rank/nonabelian). Thus k=1 by the trivial centralizer in centerless H. A retraction with trivial kernel forces D=L₀, contrary to infinite index. The same argument applies if a retraction onto some finite-index subgroup of B_T was asserted.

This supplies a specific actual obstruction to extending Hall/free-factor separability from a finite core to finite-exterior-support subgroups. Hall's theorem gives virtual retracts for finitely generated subgroups of free groups, not the filling commensurated infinite-rank subgroups B_T.

## 3. Congruence-open covers are not interchangeable with abstract Hall covers

The finite set generating U/Φ(U) in section 1 generates a finitely generated p-dense subgroup K≤L. If L is free it lies in a finitely generated free factor F≤L, also p-dense. F is proper because L cannot be finitely generated (otherwise H=<L,a> contradicts no finite quotient by residual finiteness of finitely generated rational linear groups).

There is no p-continuous retraction r:L→F: as maps into Hausdorff U, r and inclusion agree on dense F and would agree everywhere, forcing F=L. Nor can any proper p-congruence-open subgroup of L contain F, by density. This remains true after passing to deep congruence intersections: K∩L' is dense in L' whenever L'=H∩U' with U' open in U. Thus arbitrary abstract finite-index covers and retractions used in Hall's theorem cannot simply be promoted to p-congruence-open covers. This is a direct obstruction from actual topology, not merely an abstract counterexample.

## 4. An equivariant free quotient is impossible even for infinite-order automorphism

The periodic inner-power hypothesis of the preceding matching note can be dropped if the induced quotient commensuration is represented by a genuine automorphism. Suppose π:L→Q surjects onto a nonabelian free group and β∈Aut(Q) satisfies
  π(a c a⁻¹)=β(π(c))
on a finite-index subgroup C of L contained in the virtual conjugation domain.

Define candidate maps L→Inn(Q), l↦conj(π(l)), and a↦β. Any word in L,a equal to 1 in H has composition of these automorphisms acting trivially on π(D) for some finite-index subgroup D of L: refine the virtual domain finitely often so every conjugation step is defined, then apply the displayed equation (and its inverse) successively. The quotient π(D) has finite index in Q; an automorphism trivial on it is trivial on all Q by unique roots in a free group. Hence the candidate maps descend to a homomorphism H→Aut(Q).

Its image contains Inn(Q)≈Q and is generated by Inn(Q) and β. The quotient by Inn(Q) is cyclic (Inn(Q) is normal in Aut(Q)). Perfectness of H forces that quotient trivial, leaving image Inn(Q)≈Q, not perfect. Contradiction. This argument does not assume β has finite order in Out(Q), nor construct a fixed projective representation.

Thus any prospective compatible quotient must have genuinely virtual quotient action, not a genuine automorphism (up to refinement). This does not rule out an induced commensuration of Q not extendible to Aut(Q): Inn(Q) need not be normalized by arbitrary elements of Comm(Q), so the cyclic quotient argument cannot be applied there.

## Conclusion

The exterior-cube core supplies a finite denominator support with a p-dense subgroup, but if L is free, that support subgroup is necessarily infinite-rank and free-factor filling, and no virtual retract exists. Abstract Hall separability of finite cores is therefore insufficient, even before the matching equations are considered. Any free quotient equivariant under an actual automorphism is also excluded by perfectness, not just periodic quotient actions. No forest matching or compatible nonstandard quotient has been constructed; the required structural bridge remains open.
