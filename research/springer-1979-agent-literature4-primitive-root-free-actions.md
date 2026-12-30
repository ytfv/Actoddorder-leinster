# Primitive root-free rational actions and the local-compactness obstruction

Scope: projective G=PSL₂(Q), hypothetical Springer image H, proper NIU maximal overgroup M if available; Ω=G/M. Assume the previously established sole finite H-orbit condition when using it. No conclusion about existence of H is claimed.

## 1. Exact primary-source countermodel on the SAME rational ambient group

Fima–Le Maître–Moon–Stalder, *A characterization of high transitivity for groups acting on trees*, Discrete Analysis 2022:8, [arXiv:2003.11116v4](https://arxiv.org/pdf/2003.11116), §6.2, Theorem 6.4 (and the definition of the action space preceding it), establishes that a countable nondegenerate amalgam with topologically free boundary action has highly transitive, highly faithful permutation actions **whose restrictions to both vertex factors are free**. This stronger statement, rather than just Theorem A, matters here.

Fix any prime p. G is dense in PSL₂(Q_p) and acts on its Bruhat–Tits tree. The quotient is one edge with two vertex types. Thus Bass–Serre gives G=G₁ *_I G₂ for rational vertex stabilizers G₁,G₂ and edge stabilizer I. Both indices [G_i:I]=p+1≥3, so the amalgam is nondegenerate. Every nonidentity projective rational matrix fixes at most two points of P¹(Q_p), hence cannot fix a boundary open set. All hypotheses of §6.2 hold. Choose countably many copies of the regular action of each G_i as in that section. Theorem 6.4 supplies a faithful highly transitive action G↷Ω₀ with both G_i acting freely.

Let M₀ be a point stabilizer. It is maximal proper by 2-transitivity, and its intersections with every conjugate of G_i are trivial. Hence M₀ acts freely on the p-tree and is a free group. Every rational unipotent is p-elliptic, so M₀ is NIU. For the primitive action G/M₀:
- every nonidentity rational root element acts without fixed points;
- every non-base M₀ suborbit is infinite (indeed the complement is a single orbit);
- the sole finite M₀-orbit is the basepoint.

Thus a putative theorem saying primitivity, root semiregularity and absence of finite nontrivial stabilizer suborbits force a unipotent in the point stabilizer is false even for precisely G=PSL₂(Q). The missing features of this countermodel are critical: M₀ is free, not a nontrivial perfect group with no finite quotients, and M₀∩PSL₂(Z)=1 because integral elements fix a p-vertex. It does not model the full Springer hypotheses, nor nontrivial integral Λ finite suborbits. It is a robust warning against a purely permutation-theoretic contradiction.

## 2. Compact-open primitive classification cannot apply directly

Smith, *The structure of primitive permutation groups with finite suborbits and t.d.l.c. groups admitting a compact open subgroup that is maximal*, [arXiv:1910.13624](https://arxiv.org/abs/1910.13624), requires ALL point-stabilizer suborbits finite (equivalently compact point stabilizers in the closed permutation topology). In the current Ω, if H has its sole finite orbit at the basepoint, then M≥H also has no finite non-base suborbit. The closure P of G in Sym(Ω) has identical finite-tuple orbits to G, in particular identical suborbits, and the stabilizer P_o is the closure of M. P_o is not compact. One cannot invoke the compact-open-maximal classification by replacing M with a smaller compact subgroup, since maximality is then lost.

Gelander–Glasner's countable linear primitive group classification [arXiv:math/0503001](https://arxiv.org/abs/math/0503001) concerns existence of primitive actions (and later abundance results), not classification of each maximal point stabilizer. The concrete example above makes that limitation explicit.

## 3. New exact local-compactness dichotomy using Λ finite orbits

Let Λ≤M be infinite and assume Λ has finite orbits on all Ω (e.g. full rational commensuration of Λ implies this). This condition must not be inferred merely from commensuration by H. The closure L of Λ in P is compact: Λ preserves its finite orbit partition, and its closure embeds as a closed subset of the product of the finite permutation groups. In particular P is not discrete.

If P is locally compact, van Dantzig plus the finite-point-stabilizer neighborhood basis gives a finite tuple F containing o with P_(F) compact open. Set
J = G ∩ P_(F) = ⋂_{x∈F} G_x.
Then J is commensurated by the FULL rational group G: any conjugate of P_(F) is compact open, so intersections have finite indices, which descend to the rational subgroup. Furthermore J⊆M is NIU and J∩Λ has finite index in Λ, since Λ has finite orbit on the tuple F. Thus J is infinite, and if Λ is an integral subgroup then J∩PSL₂(Z) is infinite. This obtains a full-rationally-commensurated NIU subgroup directly from local compactness of the primitive permutation closure, even if Λ was originally only known to have finite suborbits, not itself fully commensurated. It does not establish existence of an actual unipotent or that P is locally compact.

For reference the elementary equivalence between local compactness of a closed permutation group and existence of a finite-set pointwise stabilizer with all finite orbits is also stated in Reid–Smith, *Groups acting on trees with Tits' independence property (P)*, [PMC primary article](https://pmc.ncbi.nlm.nih.gov/articles/PMC13152943/), §2 topological preliminaries. The direct argument above does not require their tree hypotheses.

The local-compactness premise is substantial: in §1's example P=Sym(Ω₀) by high transitivity, hence not locally compact (no finite tuple stabilizer has finite remaining orbit). On the other hand, a continuous action of a locally compact completion need not be a closed permutation realization. For illustration, partition X=Z×{0,1} into pairs and take K=∏_{n∈Z} C₂ acting by independent flips. Let D=Alt_fin(X)K, a group since K normalizes the finitary alternating group. K is commensurated by Alt_fin because only finitely many pairs meet any finite support; equip D with the group topology with K compact open (the conjugations restrict to continuous virtual automorphisms of K, since finite-index subgroups fixing affected pairs commute with finitary permutations). D acts continuously and faithfully on X, and its image is dense in Sym(X) because it contains Alt_fin. D is nondiscrete and locally compact, with all K-orbits finite; nevertheless point stabilizers have infinite suborbits. D is locally elliptic (any finite set is contained in a compact subgroup obtained by enlarging K on finitely many affected pairs), so not compactly generated. Indeed D is topologically simple: Alt_fin is dense in D (even finite flips approximate K), and any closed normal subgroup with trivial intersection with this simple dense group centralizes it, whose centralizer in Sym(X) is trivial. This auxiliary example does not have the rational linear structure or compact generation of the actual full-Comm branch. It shows why existence of a locally compact completion with continuous action is not enough to infer local compactness of the primitive permutation closure.

## Remaining gap

A new theorem would need to use the actual full Springer representation constraints together with Λ's commensurated structure to force either a finite nontrivial H-orbit or an actual unipotent. The verified highly transitive source rules out weaker classification shortcuts; the local-compactness implication reduces a possible approach to the already unresolved full-rational commensuration branch. No such new theorem identified in this pass.
