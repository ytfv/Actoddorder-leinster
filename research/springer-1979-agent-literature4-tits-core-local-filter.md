# Tits core, rational normalizers, and a filter of local classes

Continue the full-rational-commensurator branch with \(G=PSL_2(\mathbb Q)\), \(H\) the hypothetical Springer image (real dense, no finite quotients), \(L=H_S=H\cap\prod_{p\in S}^{-1}K_p\) the fully rationally commensurated real-discrete NIU subgroup, and \(B=G//L\). Let \(V=\overline L^B\) be its compact open point stabilizer. Ascertain from ac672fa that every contraction closure in B has trivial intersection with rational G; rational split semisimple elements have nontrivial scale and hence nontrivial noncompact contraction closures.

## 1. Rational contraction elements cannot normalize rational G

Write \(K_g=\overline{\operatorname{con}_B(g)}\) for \(g\in G\). Suppose \(b\in K_g\cap N_B(G)\). Then
\[
 [b,g]\in K_g\cap G=\{1\},
\]
because \(g\) normalizes \(K_g\), and b normalizes rational G. Consequently
\[
 \boxed{\operatorname{con}_B(g)\cap N_B(G)=\{1\}\quad(g\in G).}
\]
Indeed a contracting element centralizing g must itself equal identity.

There is also the refined inclusion \(K_g\cap N_B(G)\le\operatorname{nub}_B(g)\): the standard contraction decomposition \(K_g=\operatorname{con}_B(g)\operatorname{nub}_B(g)\) writes b as cn, and if b centralizes g, then \(g^kng^{-k}\to b\), since \(g^kcg^{-k}\to1\). The nub is compact and g-invariant, hence closed, so b belongs to it. See Caprace–Reid–Willis, https://arxiv.org/pdf/1304.6246 , Theorem 2.2 and related contraction/nub formulas.

Thus every nonidentity element of a rational contraction group actually fails to normalize dense rational G. This is not merely absence of rational points in the contraction group.

## 2. Exact Tits-core implications and their boundary

Let \(B^\dagger=\langle\overline{\operatorname{con}_B(b)}:b\in B\rangle\) be the abstract Tits core. Caprace–Reid–Willis, *Limits of contraction groups and the Tits core*, https://arxiv.org/pdf/1304.6246 , Theorem 1.1 proves:

> For a dense subgroup D of a tdlc group, if its normalizer contains the Tits core, then D contains the Tits core.

Their Corollary 1.2 supplies this hypothesis if D is dense **subnormal**. The hypothesis is not mere density, abstract simplicity, or commensuration of a compact-open preimage by elements of D. In our setting some rational g has nontrivial contraction group, and Section 1 explicitly shows its nonidentity contraction elements do not normalize G. Thus dense rational G cannot be subnormal in B and the cited Tits-core containment theorem is not applicable.

The rational contraction closures do generate the *topological closure* of the Tits core:
\[
 R:=\overline{B^\dagger}=
 \overline{\langle K_g:g\in G\rangle}.
\]
Indeed their Theorem 1.6 says that contraction groups of sufficiently close elements are conjugate by elements tending to identity; the same holds for their closures. Approximate every b by rational \(g_i\), and each element of \(K_b\) is then a limit of elements of \(K_{g_i}\). This proves the displayed equality without asserting that the abstract generated subgroup is closed.

Since \(B^\dagger\) is normal, its intersection with the simple rational G is either trivial or all G. The fact that each individual generating contraction closure avoids G does not resolve that dichotomy: products of subgroups disjoint from G can contain rational elements.

A smaller conditional boundary is \(B/R\). By CRW Proposition 1.5 this quotient is anisotropic (all contraction groups trivial). If R is proper, then G maps faithfully and densely to \(B/R\) by abstract simplicity. The quotient is compactly generated, admits no nontrivial discrete quotient, and is noncompact: a nontrivial compact tdlc quotient would be profinite and would give a nontrivial finite quotient of dense simple rational G. Thus a proper R would furnish a noncompact compactly generated anisotropic tdlc group without infinite discrete quotients, the kind explicitly posed as an open existence problem in CRW following Corollary 1.4. A current literature search did not locate a theorem eliminating this possibility. Alternatively R may be all B; that does not put rational G in the abstract core.

## 3. Rational intersections of compact locally normal subgroups

A compact subgroup K of B is called locally normal if its normalizer is open. Then:

**Lemma.** If \(D=K\cap G\) is nontrivial, it is Zariski dense and real discrete. Its rational normalizer is real discrete.

Indeed the open normalizer contains a rational subgroup commensurable with L: intersect it with the canonical compact open stabilizer V, whose rational preimage is L. The resulting rational group \(L_0\) has finite index in L, hence is Zariski dense, and normalizes D. The Zariski closure of D is therefore normal under the full connected adjoint algebraic group. It is either finite or the full group. In the finite case the conjugation action of \(L_0\) on D has finite image; its kernel has finite index and is still Zariski dense, centralizing all D. The centralizer is trivial, so D must be trivial, excluded. Thus D is Zariski dense.

Since K is compact, \(K\cap V\) has finite index in K. Therefore \(D\cap L\) has finite index in D and is real discrete; D, a finite union of its translates, is real discrete. The real normalizer of a Zariski-dense discrete group is discrete: any normalizing sequence tending to identity eventually centralizes two noncommuting elements, and their common centralizer is trivial. \(\square\)

In particular no compact solvable locally normal subgroup meets rational G nontrivially (its rational intersection is solvable, impossible if Zariski dense).

A second consequence uses original H, not just G: such K with nontrivial rational D cannot have a finite H-orbit under conjugation. A finite orbit would be fixed pointwise because H has no nontrivial finite quotient, hence H would normalize D. Its real density contradicts discreteness of the real normalizer of D. In fact this implication for an H-normalized compact K does not require local normality: D is then normal in H, so the same Zariski-closure and real-discreteness argument applies.

## 4. A B-invariant filter on the local structure lattice

Let \(\mathcal{LN}(B)\) be the structure lattice of equivalence classes of compact locally normal subgroups (equivalence is commensurability), with the order by local inclusion and meet represented by intersection. Define
\[
 \mathcal F=\{[K]\in\mathcal{LN}(B):K\cap G\ne1\}.
\]

This gives a proper B-invariant filter:

* **Well-defined.** Nontrivial rational intersections are infinite by Section 3. On taking a compact commensurable representative, intersection with the old subgroup only costs finite index, also on rational points, so nontriviality persists.
* **Upward closure.** Local inclusion means a finite-index subgroup of the smaller representative lies in the larger; use the same finite-index argument.
* **Meet closure.** For \([K_1],[K_2]\in\mathcal F\), choose a common compact open subgroup W normalizing both. The rational intersections \(D_i'=G\cap K_i\cap W\) retain finite index in \(K_i\cap G\), hence are Zariski dense. They cannot commute elementwise (a nonidentity element cannot centralize a Zariski-dense group). Since \(K_1\cap W,K_2\cap W\) are normal in W, a nontrivial commutator of such rational elements lies in \(K_1\cap K_2\cap G\). Thus the meet lies in \(\mathcal F\).
* **Proper and invariant.** The top class lies in the filter because V contains infinite L, and the trivial class does not. Rational G preserves the filter by conjugation. A class stabilizer is open by local normality, so for any \(b\in B\) and class \(\alpha\) one can choose a rational element in the same stabilizer coset, giving the same image of \(\alpha\). Hence \(\mathcal F\) is B-invariant.

Two nontrivial locally normal classes with commuting representatives cannot both belong to \(\mathcal F\), by the same centralizer argument (and local commensurability preserves membership). This does not imply the filter is an ultrafilter: a dense rational subgroup of a compact product need not meet either individual closed direct factor nontrivially.

**Conditional application to a centralizer lattice.** If the centralizer lattice \(\mathcal{LC}(B)\) is Boolean and its Stone-space B-action is minimal, then \(\mathcal F\cap\mathcal{LC}(B)\) consists only of the top element. Indeed the set of ultrafilters extending this proper filter is a nonempty closed invariant subset of the Stone space. Minimality makes it the whole space, and the only Boolean element in every ultrafilter is top. Thus every proper nonzero centralizer class must avoid rational G. This is not a contradiction to density, because class representatives are closed locally normal but need not be open.

The relevant primary source Caprace–Reid–Willis, *Locally normal subgroups of totally disconnected groups, Part II*, https://arxiv.org/pdf/1401.3142 , Theorems B and I, gives Boolean centralizer lattice and minimal strongly proximal Stone action for groups in the class \(\mathscr S\). Our B is not known topologically simple; indeed it has nontrivial adelic quotient. One must not apply Theorem I to B unconditionally. The simple quotients of \(\operatorname{Res}(N)\) established in d4a60dd1 are in \(\mathscr S\), but a rational-intersection filter on those quotients does not automatically exist because quotienting the kernel changes which rational elements are present. Hence this conditional argument does not eliminate those canonical nonlinear simple quotients either.

## 5. Why micro-support and rational dense images must not be conflated

There is an elementary constraint on faithful actions of rational G on Hausdorff spaces: it cannot itself act micro-supported on a space with two disjoint nonempty open sets. In a micro-supported action, each such open set contains noncommuting supported elements: choose a nontrivial supported element a, a small open set moved disjointly by a, and a nontrivial element supported in that small set. Their commutator is nontrivial. Thus in one open set there is a supported element whose order is not two (a nonabelian group cannot have exponent two); its centralizer must contain the nonabelian supported subgroup in the disjoint open set. But in rational projective rank one the centralizer of any nonidentity element not of order two is abelian (unipotent root group or semisimple torus). Contradiction.

CRW Theorem I gives a micro-supported action of a simple tdlc group on its nontrivial centralizer Stone space. However a dense subgroup need not meet any particular closed nonopen rigid stabilizer, and density of a rational automorphism image does not inherit micro-support. If those supported groups were open in a convenient completion action with faithful rational restriction and rational intersection nontrivial in each open support, the preceding argument would give an obstruction. Those hypotheses have not been obtained.

**Conclusion.** The Tits-core theorem cannot force rational contraction points without an actual normalization or subnormality hypothesis, which our Section 1 shows fails for rational nontrivial contractions. The rational local-intersection filter is a new necessary structure constraint, but neither the filter nor density implies nontrivial rational intersections with small locally normal subgroups. No proof of the NIU gap results.
