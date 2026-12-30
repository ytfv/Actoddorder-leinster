# Integral intersections and product-tree restrictions for torsion-free rational NIU groups

**Scope:** Follow-up to the CSA/free-residual note. Seek a faithful rational rank-two torsion-free NIU group that fails residual freeness, or rigorous restrictions on relevant possible counterexamples. No such explicit torsion-free counterexample is constructed. The results below exclude several natural graph-of-groups and lattice constructions.

Let \(K\le\mathrm{SL}_2(\mathbb Q)\) be torsion-free and contain no nonidentity unipotent (NIU). Put \(A=K\cap\mathrm{SL}_2(\mathbb Z)\). Since \(K\) is torsion-free and NIU, it has no \(-I\), and it is CSA as established in the Frobenius note.

## 1. Integral subgroup finite generation is a decisive special case

**Proposition.** If \(A\ne1\) and \(A\) is finitely generated, then \(K\) is abelian or finitely generated free. In particular, if \(K\) is finitely generated it is residually free.

**Proof.** The group \(\mathrm{SL}_2(\mathbb Z)\) is virtually free; hence its torsion-free subgroup \(A\) is free. Every rational determinant-one matrix commensurates \(\mathrm{SL}_2(\mathbb Z)\): clear denominators to see a sufficiently deep principal congruence subgroup is mapped integrally under conjugation, and do the same for the inverse matrix. For \(k\in K\) this implies \(A\) and \(kAk^{-1}\) are commensurable, by intersecting with \(K\).

If \(A\) is nontrivial cyclic, then every \(kAk^{-1}\) meets \(A\) nontrivially. In a centerless NIU group distinct maximal abelian subgroups are disjoint except identity, and each is malnormal. Let \(B\) be the maximal abelian subgroup containing \(A\). The intersection condition forces \(kBk^{-1}=B\) and then \(k\in B\) for every \(k\), hence \(K=B\) is abelian. A finitely generated torsion-free abelian group is residually free.

If \(A\) is nonabelian and finitely generated, it is a non-elementary discrete Fuchsian group without parabolics. Here NIU also excludes noncentral trace \(-2\), since squaring one gives a nonidentity unipotent. It follows from the standard geometric-finiteness theory of finitely generated Fuchsian groups that \(A\) is convex cocompact. It has infinite index in \(\mathrm{SL}_2(\mathbb Z)\), since a finite-index subgroup contains a nonzero power of every fixed unipotent. In particular, its limit set \(\Lambda\subsetneq\mathbb{RP}^1\) is proper: a convex-cocompact Fuchsian group with full boundary limit set is a cocompact lattice; here that would imply finite index in the modular lattice.

The full stabilizer \(C=\operatorname{Stab}_{\mathrm{PSL}_2(\mathbb R)}(\Lambda)\) is discrete. Indeed, if \(c_i\to1\) preserves \(\Lambda\), choose two distinct complementary open intervals of \(\Lambda\). For each interval an interior point stays in the same interval under all sufficiently large \(i\), so \(c_i\) preserves that interval as a set and fixes its endpoints individually (orientation preservation). The two intervals supply at least three distinct fixed points. Thus \(c_i=1\) eventually. There exist two or more intervals because a non-elementary convex-cocompact infinite-covolume Fuchsian group has Cantor limit set.

Every element commensurating \(A\) preserves its limit set, so the image of \(K\) in \(\mathrm{PSL}_2(\mathbb R)\) is contained in \(C\). Moreover \(A\) has finite index in \(C\): it acts cocompactly on the convex hull of \(\Lambda\), so fix \(x\) there and a compact subset meeting every \(A\)-orbit of that hull. Each \(cx,\ c\in C\), can be moved into this compact by some \(a\in A\). Proper discontinuity of \(C\) gives only finitely many elements with \(cx\) in the compact, hence finitely many \(A\)-cosets. As the central projection kernel \(\{\pm I\}\) meets \(K\) trivially, this proves \([K:A]<\infty\). A torsion-free virtually free group is free, and the finite index also gives finite generation. \(\square\)

The needed Fuchsian fact is classical: a finitely generated Fuchsian group is geometrically finite (e.g. Beardon–Maskit), and absence of parabolics yields a compact convex core. The discreteness and finite-index commensurator arguments themselves are included above, rather than presuming them for infinitely generated groups.

## 2. Single-prime consequence and the core of a commensurated subgroup

Suppose \(K\le\mathrm{SL}_2(\mathbb Z[1/p])\). If \(A=1\), then \(K\) acts freely on the Bruhat–Tits tree of \(\mathrm{SL}_2(\mathbb Q_p)\): the stabilizer of the standard vertex is \(A\); any other vertex stabilizer in \(K\) is commensurable with it, since the intersection of two ambient compact-open vertex stabilizers has finite index in each. It is therefore finite, and torsion-freeness makes it trivial. The action has no edge inversions (the action of \(\mathrm{SL}_2\) preserves types), so Bass–Serre theory makes \(K\) free.

Combining with §1 gives the exact necessary condition
\[
 \boxed{\text{A finitely generated torsion-free NIU }K\le\mathrm{SL}_2(\mathbb Z[1/p])
        \text{ that is not residually free has infinitely generated }A.}
\]
In that case \(K\) must also be nondiscrete in both the real and the \(p\)-adic topology. Indeed a torsion-free finitely generated discrete subgroup of \(\mathrm{SL}_2(\mathbb R)\) is free or an orientable surface group, both residually free (the elementary cases are cyclic or trivial), and a torsion-free discrete subgroup of \(\mathrm{SL}_2(\mathbb Q_p)\) acts freely on the tree and is free.

Moreover, for any nondiscrete Zariski-dense rational \(K\) its real closure is all of \(\mathrm{SL}_2(\mathbb R)\): the positive-dimensional Lie algebra of the closure is normalized by the Zariski-dense subgroup and hence is a nonzero ideal in \(\mathfrak{sl}_2\). Simplicity and connectedness give the claim. It follows that the normal core of \(A\) in \(K\) is trivial. Indeed
\[
 N=\bigcap_{k\in K}kAk^{-1}
\]
is a discrete closed normal subgroup of \(K\) (as a subset of the discrete closed \(A\)). Normality extends by continuity to the real closure, so \(N\) is central in \(\mathrm{SL}_2(\mathbb R)\); torsion-freeness kills it. Thus normal-kernel constructions such as semidirect products of an infinite-rank free kernel by a free or virtually cyclic quotient cannot realize the integral stabilizer in a nondiscrete rational example if that kernel is nontrivial.

One should not infer finite generation of the commensurated free vertex groups from finite generation of the total graph group: for instance the free group \(F_2\) surjects onto \(C_2*C_2\), and its action on the quotient's Bass–Serre tree has infinitely generated vertex stabilizers and an infinite-rank common normal edge kernel, despite finite edge indices. The additional core-triviality requirement is substantive in the rational nondiscrete setting. No theorem was found forcing finite generation of the actual integral subgroup \(A\) in the remaining case.

## 3. Zero integral intersection: product-tree lattices are not viable rational countermodels

For \(K\le\mathrm{SL}_2(\mathbb Z[1/S])\) with finite \(S\), if \(A=1\) then the diagonal image in
\[
 G_S=\prod_{p\in S}\mathrm{SL}_2(\mathbb Q_p)
\]
is discrete, since its intersection with the identity neighborhood \(\prod_{p\in S}\mathrm{SL}_2(\mathbb Z_p)\) is exactly \(A\). It acts freely on tuples of vertices of the product of Bruhat–Tits trees, because stabilizers of any such tuple are commensurable with \(A\), hence finite and trivial by torsion-freeness. If \(|S|=1\) this already gives freeness, as above. For larger \(S\) it does not.

**Additional lattice obstruction.** Let \(|S|\ge2\). Suppose the diagonal image of the Zariski-dense \(K\) is an irreducible lattice in \(G_S\) (in the algebraic sense, projection to every proper subproduct is dense). This is impossible.

Indeed the rational embedding defines a homomorphism of this lattice into \(\mathrm{PSL}_2(\mathbb R)\) with Zariski-dense, unbounded image: a bounded real subgroup lies in a conjugate of a compact rotation group, not Zariski dense. Margulis superrigidity then extends that homomorphism continuously to \(G_S\). The theorem in exactly this generality (finitely many factors over arbitrary local fields, at least two factors, connected simply connected semisimple factors with no anisotropic factors, connected adjoint simple target over a local field) is stated e.g. as Theorem 1.1 in N. Monod, [Superrigidity for irreducible lattices and geometric splitting](https://www.numdam.org/item/10.1016/j.crma.2004.12.023.pdf), C.R. Acad. Sci. Paris 340 (2005), 185–190.

But every continuous homomorphism \(\mathrm{SL}_2(\mathbb Q_p)\to\mathrm{PSL}_2(\mathbb R)\) is trivial. A compact-open subgroup of the source is profinite; its continuous image in the real Lie group is compact profinite, hence a zero-dimensional compact Lie group and finite. The kernel is therefore open, so contains noncentral elements. Simplicity of \(\mathrm{PSL}_2(\mathbb Q_p)\) implies any such normal kernel is the whole source (using perfectness of \(\mathrm{SL}_2(\mathbb Q_p)\)). The factors generate their product, so the claimed extended homomorphism is trivial, a contradiction.

This rules out, in particular, constructing a faithful rational NIU counterexample by a torsion-free irreducible **cocompact lattice in a product of its p-adic tree factors**. Such a construction would have to be thin/nonlattice in that product, or fail the irreducibility premise, not a straightforward arithmetic product-tree lattice. No inference that an arbitrary discrete \(K\) is a lattice is made here.

## 4. Rational representations that do not provide the required example

The nonorientable closed surface group of genus 3 is a well-known torsion-free CSA group which is not residually free. It has the presentation \(\langle a,b,c\mid [a,b]=c^2\rangle\), and in free groups a commutator which is a proper power must be trivial. Thus any homomorphism to a free group kills its nontrivial commutator. But using this abstract group as a counterexample in the project requires a faithful rational representation without unipotents, or at least a nonabelian rational NIU image of it. An arbitrary discrete faithful uniformization in \(\mathrm{PGL}_2(\mathbb R)\) includes orientation-reversing elements, and is not a faithful embedding into the determinant-one real projective group. Its oriented double cover is an orientable surface group, which is residually free and does not provide the needed obstruction.

One can seek rational matrices \(a,b\) for which \([a,b]\) has a rational square root \(c\). For a semisimple determinant-one matrix \(M\ne-I\), the formula \(c=(M+I)/\sqrt{\operatorname{tr}(M)+2}\) gives a rational candidate when the denominator is a nonzero rational number. But the matrix relation alone is not a certificate that the generated subgroup avoids all nontrivial unipotents. Likewise a generic real representation or a representation into nonsplit quaternion algebras does not establish the required rational split NIU property. I found no source giving the missing rational NIU certificate for such a group.

**Status:** the single-prime, finitely generated integral-intersection and product-tree lattice constructions are ruled out as specified. A torsion-free faithful rational CSA NIU non-residually-free example, if it exists, requires more than these special classes. Conversely the exclusions do not prove such examples impossible. The earlier finite-stage-pinning obstruction remains conditional on a new theorem forcing local residual freeness in those remaining infinite-rank or thin-product cases.
