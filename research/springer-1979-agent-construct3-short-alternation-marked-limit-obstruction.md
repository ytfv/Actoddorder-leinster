# What maximal NIU and one-unipotent generation do not supply

This note does not modify Springer/ShortAlternation.lean. It uses its mathematical short-alternation criterion at height n−2, not a new projective estimate. The full Springer gap remains open.

Write V(n)=[[1,0],[n,1]], U(t)=[[1,t],[0,1]], u_n=V(n)U(1)V(−n). Let H≤SL₂(Q) be NIU (no nonidentity unipotent). Projectivize H to Ĥ≤PSL₂(Q) to remove its possible central scalar. The criterion under investigation says that for n sufficiently large, no nonempty alternating product of noncentral H elements of cleared height ≤n−2 with nonzero integral powers of u_n can be the identity. If that product were −I instead, its square would give the forbidden relation with the same height bound.

## 1. Marked-limit statement

Set P=Ĥ * <t>, the abstract free product with an infinite cyclic group. Define φ_n:P→PSL₂(Q) by identity on Ĥ and t↦u_n projectively.

For each fixed finite set E of nonidentity words in P, φ_n does not kill any member for all sufficiently large n. Indeed cyclically reduce each word using free-product normal forms. A pure H syllable is nontrivial by faithfulness of the underlying projective group, and a pure t power is nontrivial because u_n has infinite order. A mixed cyclically reduced word is an alternating product as above. All its finitely many H syllables have fixed finite cleared heights, so eventually they all satisfy the threshold. The same observation applied to pairwise differences proves eventual injectivity on any fixed finite subset of P.

If H satisfies the density/unboundedness hypotheses of the kernel-replayed Wang one-unipotent generation theorem, every φ_n is nevertheless surjective onto PSL₂(Q). Thus P is a pointwise marked limit of surjective maps to one and the same ambient rational group. The fact that the target is independent of n does not produce a bounded-height kernel witness; every fixed finite set of candidate nonidentity kernel words expressly escapes the kernel as n grows.

Equivalently P embeds into a nonprincipal ultrapower of the ambient rational group by these homomorphisms, with the given copy of H represented by the constant sequences. This supplies no exotic complex representation of H: the natural two-dimensional representation of the ultrapower restricts to the original rational matrices on H.

## 2. Maximality by itself cannot yield the height bound

Every NIU subgroup H₀ is contained in a maximal NIU subgroup of SL₂(Q), by Zorn's lemma: the union of an ascending chain cannot acquire a forbidden element, since each element already belongs to one member of the chain. In particular this applies to explicit Zariski-dense rational free NIU examples. It also preserves any local density or unboundedness properties already present in H₀.

For such a maximal NIU H, every element g outside H has the property that <H,g> contains a nonidentity unipotent. But this does not bound the coefficient heights of any resulting word. Indeed a maximal NIU H is itself unipotent-free, so the short-alternation criterion forbids the desired short relation for every sufficiently large n. Any proposed implication from maximal NIU alone to such a relation is therefore false (maximal NIU groups exist independently of the Springer hypothesis).

The same point holds for maximality plus any local hypotheses realized by an initial NIU example: these properties persist in the maximal extension. One-unipotent generation, when applicable, says that the kernel of φ_n is nontrivial and that its image is all the ambient rational group, but says nothing quantitative about the preimages of relations. In particular it is compatible with the marked-limit statement in §1.

## 3. Remaining mathematical demand

To use the proposed short-alternation bridge, one needs a new theorem genuinely using the no-finite-quotient/perfectness/full-irrep-uniqueness hypothesis of the hypothetical H, not merely maximality or one-unipotent generation. It must force an n-dependent relation all of whose H syllables have cleared height at most n−2 (or supply a different contradiction).

Finitely many fixed H syllables cannot give such a relation for arbitrarily large n, by §1. Relative group generation gives an existential relation separately at each n, but the syllable heights can exceed n−2. No uniform presentation bound, height bound or representation-theoretic argument removing this dependence is obtained here.
