# Automorphism rigidity of adelic commensurating pairs and virtual-twist obstruction

**Scope:** Residual branch of Springer 19.79 in which the rational image \(H\le\mathrm{SL}_2(\mathbb Q)\) is finite-adelically dense and \(A=H\cap\mathrm{SL}_2(\mathbb Z)\) is an infinite commensurated, virtually free integral subgroup. The suggested route was to obtain an exotic endomorphism by compatible virtual twists of \(A\) or independent prime modifications. There is instead a strong topological obstruction, even without the full representation uniqueness hypothesis.

Write
\[
 G_f=\mathrm{SL}_2(\mathbb A_f)=\prod_p'\mathrm{SL}_2(\mathbb Q_p),\quad
 K_f=\prod_p\mathrm{SL}_2(\mathbb Z_p),\quad
 P_f=G_f/Z_f=\prod_p'\mathrm{PSL}_2(\mathbb Q_p),
\]
where \(Z_f=\prod_p\{\pm I\}\) and restricted products use integral vertex stabilizers. Let \(\bar H\) and \(\bar A\) be the projective images of \(H,A\). They are respectively dense in \(P_f\) and in its integral compact-open subgroup.

## 1. No independent twist fixing the common integral group

Let \(A\le H\le\mathrm{SL}_2(\mathbb Q)\) be Zariski dense and commensurated, and let \(\phi:H\to\mathrm{SL}_2(\mathbb Q)\) be a homomorphism fixing \(A\) pointwise. For any \(h\in H\), the subgroup \(B=A\cap h^{-1}Ah\) is finite index in \(A\), so is Zariski dense. For \(b\in B\),
\[
 \phi(h)b\phi(h)^{-1}=\phi(hbh^{-1})=hbh^{-1}.
\]
Hence \(h^{-1}\phi(h)\) centralizes a Zariski-dense subgroup, so is \(\pm I\). The signs form a homomorphism \(H\to\{\pm I\}\), trivial under perfectness. Thus \(\phi\) is the original inclusion.

The same calculation works if \(\phi\) fixes a finite-index subgroup of \(A\): replace \(A\) on both sides by that subgroup. More generally, two projective homomorphisms agreeing on such a subgroup, with Zariski-dense image there, agree globally. In graph-of-groups language, any proposed twisting element centralizing a finite-index integral edge group has only scalar centralizer. So a nontrivial prime-local twist cannot be obtained while fixing (even virtually) the common integral core.

## 2. Adelic Schlichting completion and commensurable-subgroup automorphisms

For a commensurated subgroup \(B\) of a countable group \(J\), write \(J//B\) for the closure of the permutation action of \(J\) on \(J/B\), with the pointwise-convergence topology (Schlichting completion). Its point stabilizer is compact: the action of \(B\) has finite orbits by commensuration, and its closure embeds in the product of the finite permutation groups on those orbits.

### 2a. Adelic identification

The action of \(H\) on \(H/A\) is the same as the restriction of the \(G_f\)-action on \(G_f/K_f\): equality of these coset spaces follows from density and openness of \(K_f\). The kernel of the latter action is \(Z_f\). Indeed the core of \(K_f\) is compact normal; its projection to each factor is compact normal in \(\mathrm{SL}_2(\mathbb Q_p)\), hence central by simplicity modulo center. Conversely all central elements are in \(K_f\).

The image of \(P_f\) in the coset permutation group is topologically closed. If a net of action permutations converges, it eventually sends the base coset to one fixed coset. After multiplying by one element of \(P_f\), the net is in the compact basepoint stabilizer. A convergent subnet shows the limit comes from \(P_f\). The same compactness argument shows that the faithful continuous action map is a topological isomorphism onto its image (inverses continuous on the base stabilizer and its open cosets). Therefore
\[
 H//A\cong \bar H//\bar A\cong P_f.
\]
There is no nontrivial compact normal subgroup of \(P_f\): any such subgroup projects to a compact normal subgroup of each noncompact topologically simple factor, hence projects trivially to all factors.

### 2b. Commensurable changes of the integral subgroup

**Lemma.** Suppose \(B\subset A\) has finite index and both are commensurated in \(J\). The natural finite-fiber coset map \(J/B\to J/A\) induces a continuous surjective homomorphism \(J//B\to J//A\) with compact kernel.

Indeed any pointwise limit of \(J\)-permutations continues to preserve the equivalence relation defined by fibers, and the induced permutation map on the quotient is continuous. Its image contains the dense copy of \(J\). The preimage of the basepoint stabilizer consists of permutations taking \(B\) into one of finitely many fiber cosets, so is a finite union of cosets of the compact \(B\)-stabilizer. A convergent net in the image eventually sends the basepoint to a fixed coset; moving that coset back by an element of \(J\) reduces to this compact preimage and yields a convergent subnet. The image is therefore closed and surjective, and the kernel is compact.

**Proposition.** Any automorphism \(\alpha\) of \(H\) with \(\alpha(A)\) commensurable with \(A\) extends projectively to a continuous automorphism of \(P_f\).

Let \(A'=\alpha(A)\), \(B=A\cap A'\). The two maps
\[
 H//B\twoheadrightarrow H//A,\qquad H//B\twoheadrightarrow H//A'
\]
have compact normal kernels by the lemma. Since \(\alpha\) induces an isomorphism \(H//A\cong H//A'\), both targets are isomorphic to \(P_f\). Each kernel maps to a compact normal subgroup under the other map, hence trivially. Thus the kernels coincide, and the resulting canonical isomorphism of the two targets intertwines their natural maps from \(H\). Composing its inverse with the isomorphism induced by \(\alpha\) extends \(\alpha\) to \(P_f\). The same proof applies directly to automorphisms of \(\bar H\) taking \(\bar A\) to a commensurable subgroup.

The compact-kernel comparison is important: replacing a commensurated subgroup by a finite-index subgroup can in general refine its permutation topology because finite-index subgroups need not be congruence-open. We did not assume these topologies were equal; we proved that their maximal compact-normal-free quotients coincide.

## 3. Every such automorphism is rational conjugation (elementary local proof)

A continuous automorphism of \(P_f\) fixes each local simple factor. Indeed the minimal nontrivial closed normal subgroups are exactly the individual \(\mathrm{PSL}_2(\mathbb Q_p)\): if a closed normal subgroup has an element with nontrivial \(p\)-coordinate, commute it with an element supported in the \(p\)-factor to obtain a nontrivial intersection with that factor, then use simplicity. Two factors for distinct primes cannot be topologically isomorphic: an open compact pro-\(p\) subgroup, transported into a \(q\)-factor, would have an open compact intersection with a pro-\(q\) subgroup, both pro-\(p\) and pro-\(q\), hence trivial, making the nondiscrete \(q\)-factor discrete.

For completeness, the requisite local automorphism classification in this case has a direct short proof. In \(\mathrm{PSL}_2(\mathbb Q_p)\), the nonidentity projective unipotents are exactly the infinite-order elements conjugate to their fourth powers. A nontrivial unipotent has this property by diagonal scaling; an infinite-order semisimple element cannot, since projective eigenvalue ratio \(r\) would satisfy \(r^4=r^{\pm1}\), forcing finite projective order. Thus any automorphism preserves projective unipotents and their centralizers, which are the root groups (upper/lower or their conjugates). Conjugate a given continuous automorphism \(\beta\) by an element of \(\mathrm{PGL}_2(\mathbb Q_p)\) so it fixes the two distinct standard root groups. Then
\[
 \beta(E(t))=E(at),\qquad \beta(F(t))=F(bt),\qquad
 a,b\in\mathbb Q_p^\times,
\]
because continuous additive endomorphisms of \(\mathbb Q_p\) are scalar multiplication (rational linearity and continuity). The Weyl element \(w=E(1)F(-1)E(1)\) interchanges the two root groups, so \(\beta(w)=E(a)F(-b)E(a)\) is anti-diagonal projectively. Its two diagonal entries equal \(1-ab\), so \(ab=1\). It follows that \(\beta\) is conjugation by \(\operatorname{diag}(a,1)\), since the root groups generate the whole projective group. Undo the first conjugation. This proves the local automorphism classification used here without an abstract field-automorphism theorem.

Consequently a commensurable-integral-subgroup automorphism of \(\bar H\) is induced simultaneously by a tuple of local conjugations \(P_p\in\mathrm{PGL}_2(\mathbb Q_p)\).

**Proposition.** Such an automorphism is in fact induced by a single \(P\in\mathrm{PGL}_2(\mathbb Q)\).

Pick one prime and lift the local conjugator to an invertible \(P_p\in\mathrm{GL}_2(\mathbb Q_p)\). Choose \(h_1,\dots,h_4\in H\) linearly spanning \(M_2(\mathbb Q)\) (possible by Zariski density), and rational determinant-one lifts \(h_i'\) of their projective automorphism images. Then for some fixed signs \(\epsilon_i=\pm1\),
\[
 P_p h_i=\epsilon_i h_i' P_p.
\]
These are rational linear equations in the four entries of an unknown matrix \(X\). Their solution space over \(\mathbb Q_p\) is one-dimensional: divide by the invertible solution \(P_p\), and use that the simultaneous commutant of a matrix basis is the scalars. The rational linear equation system therefore has a nonzero rational solution \(P\), which is invertible since locally it is a nonzero scalar multiple of \(P_p\). For every \(h\) the projective relation thus coincides with rational conjugation by \(P\) at this one prime, and hence over \(\mathbb Q\). This proves the proposition.

For an actual automorphism of \(H\), the remaining signs form a character \(H\to\{\pm1\}\), trivial if \(H\) is perfect. Likewise a projective automorphism induced by rational conjugation lifts to \(H\): if \(-I\in H\), \(H\) contains both rational determinant-one lifts of its projective image; if \(-I\notin H\), projection is bijective and comparison with the rational conjugation gives a sign character, again trivial by perfection.

**Integral refinement.** If the original automorphism preserves \(A\) setwise, this rational conjugator can be scaled into \(\mathrm{GL}_2(\mathbb Z)\). The closure of \(A\) is \(K_f\), so \(P\) normalizes \(K_f\) and each \(\mathrm{SL}_2(\mathbb Z_p)\). Its action on the Bruhat–Tits tree must preserve the unique vertex fixed by the latter group (uniqueness follows from transitivity on the \(p+1\) adjacent vertices). Therefore \(P\in\mathbb Q_p^\times\mathrm{GL}_2(\mathbb Z_p)\) for every prime. Scale \(P\) by the rational scalar whose valuations are the minimum valuations of its entries at each prime (only finitely many nonzero). The resulting matrix has integral entries and determinant a unit at every prime, hence determinant \(\pm1\).

Thus integral-subgroup-preserving automorphisms, and even automorphisms preserving its commensurability class, are spatial independently of representation uniqueness. An independent prime modification acting trivially at even one local factor is projectively trivial on \(H\), not an exotic automorphism.

## 4. Virtual twists via the abstract commensurator also cannot work

The projective group \(\bar H\) embeds into \(\operatorname{Comm}(\bar A)\) by virtual conjugation. The map is injective because an element acting trivially on a finite-index subgroup of the Zariski-dense \(\bar A\) is projectively central, hence identity.

Suppose a virtual automorphism \(\gamma\in\operatorname{Comm}(\bar A)\) normalizes this embedded copy of \(\bar H\). Conjugation by \(\gamma\) induces an automorphism of \(\bar H\). Represent \(\gamma\) by an isomorphism \(A_0\to A_1\) of finite-index subgroups of \(\bar A\). For every \(a\in A_0\), virtual conjugation by \(a\) is carried to conjugation by \(\gamma(a)\), so the induced automorphism of \(\bar H\) maps \(A_0\) onto \(A_1\). Hence it commensurates \(\bar A\).

By §§2–3 it is rational conjugation. Its restriction to \(A_0\) is the original virtual twist, so that twist itself is rational on its domain. Therefore an abstract free-group automorphism of the integral core can be exotic, but if it normalizes the whole system of virtual conjugations of the faithful rational dense \(H\), it cannot produce a nonrational automorphism of \(H\). This does not rely on finite generation of \(A\) or of \(H\).

An automorphism of \(H\) sending \(A\) outside its commensurability class would escape the above topological theorem, but under the full Springer hypothesis it is already excluded by the representation argument in §5. No abstract construction producing such an automorphism of the hypothetical group has been found.

## 5. Endomorphisms and a sharp remaining co-Hopfian condition

Under the full Springer hypothesis any nontrivial endomorphism \(\phi:H\to H\) is rational conjugation: composed with the inclusion it gives a 2-dimensional representation; if reducible its image is solvable, hence trivial by perfection. Thus it is irreducible and is conjugate to the inclusion by uniqueness. The conjugator can be taken rational by the rational linear-system argument on a matrix basis. In particular every nontrivial endomorphism is injective.

If additionally \(\phi(A)\) is commensurable with \(A\), it must be surjective. In fact \(\phi(H)\) is a rational conjugate of a finite-adelically dense subgroup, hence dense too. Consequently \(H=\phi(H)A\) by intersecting every coset \(hK_f\) with \(\phi(H)\). Its index in \(H\) equals
\[
 [H:\phi(H)]=[A:A\cap\phi(H)].
\]
The intersection contains \(A\cap\phi(A)\), of finite index in \(A\) by the additional assumption. Thus the image has finite index, and the no-finite-quotient hypothesis forces equality. This leaves a precise potential obstruction to co-Hopfian conclusions: a proper endomorphism would have to move the integral subgroup to one whose intersection with the old integral subgroup has infinite index in the old one. Rational conjugation alone does not imply that such index is finite.

### Explicit rational proper conjugation endomorphism even with adelic density

Here is a countermodel to that inference without the full perfect/no-finite-quotient and uniqueness hypotheses.

Choose a rational Schottky free group on generators \(P,g_0,g_p\) (one \(g_p\) for each prime). Arrange \(P,g_0\in\mathrm{SL}_2(\mathbb Z)\) as large powers of
\[
 \begin{pmatrix}2&1\\1&1\end{pmatrix},\qquad
 \begin{pmatrix}2&-1\\-1&1\end{pmatrix}
\]
respectively; their four projective fixed points are distinct. Reserve disjoint attracting/repelling intervals for these and for all rational conjugates \(g_p\) of \(D(p^{n_p})\), taking powers \(n_p\) sufficiently large for ping-pong. All closures can avoid a fixed real open interval, giving real discreteness, and all nonidentity words are hyperbolic. Define
\[
 H_0=\langle P^n g_iP^{-n}:n\ge0,\ i=0\text{ or a prime}\rangle.
\]
The kernel of the free group homomorphism sending \(P\mapsto1\in\mathbb Z\) and \(g_i\mapsto0\) has Schreier basis \(P^n g_iP^{-n}\) for \(n\in\mathbb Z\). Thus \(H_0\) is free on the indicated half-basis, and conjugation by \(P\) maps it injectively onto the proper subgroup generated by the same elements with \(n\ge1\). It is torsion-free, NIU and Zariski dense.

It is also finite-adelically dense. Indeed it contains the integral nonabelian finitely generated subgroup \(A_0=\langle g_0,Pg_0P^{-1}\rangle\), which is Zariski dense. Its closure at every prime is infinite compact, hence has nonzero \(p\)-adic Lie algebra (closed subgroup theorem); that Lie algebra is normalized by the Zariski-dense \(A_0\), so it is all of \(\mathfrak{sl}_2(\mathbb Q_p)\), and the closure is open. The closure of \(H_0\) therefore contains small upper and lower root groups in an eigenbasis of \(g_p\). Conjugation by powers of \(g_p\), a rational conjugate of \(D(p^{n_p})\), expands those root groups to all parameters in \(\mathbb Q_p\); both root groups generate the entire local group. Strong approximation applied to \(A_0\) gives an open integral-adelic subgroup in the closure of \(H_0\); combining this with local density shows its finite-adelic closure contains each entire factor and is the full restricted product. (The strong approximation step is the same as in the normal-quotient note.)

It also has full integral matrix span: \(g_p+g_p^{-1}=(p^{n_p}+p^{-n_p})I\) supplies \(p^{-1}I\) in its integral algebra at each prime, and Zariski density then gives \(\mathbb Z[H_0]=M_2(\mathbb Q)\). Its integral intersection is commensurated and infinite rank: if finitely generated, its nonabelian NIU convex-cocompact property would put \(H_0\) in its discrete finite-index commensurator (as established in the integral-tree note), contrary to the infinite rank of \(H_0\) itself.

This is an explicit example of a torsion-free NIU rational Zariski-dense finite-adelically dense group with full integral matrix span and a non-surjective rational conjugation endomorphism. Its real image is discrete and it is a free group with many finite quotients and representations, so it is **not** a Springer counterexample. It prevents inferring surjectivity from rational conjugation or adelic density alone; the finite-index condition above or stronger use of the full group hypothesis is essential.

**Status:** commensurable-integral-subgroup-preserving virtual twists and independent prime automorphisms are impossible as exotic endomorphism constructions. The conditional co-Hopfian criterion isolates an infinite-index integral-intersection gap for proper conjugation endomorphisms. No new automorphism violating Springer uniqueness, or proof of NIU, is obtained.


## 6. Same obstruction for compatible one-prime stage automorphisms

Let \(H_p=H\cap\mathrm{SL}_2(\mathbb Z[1/p])\) and retain \(A=H\cap\mathrm{SL}_2(\mathbb Z)\). If \(H_p\) is dense in \(\mathrm{SL}_2(\mathbb Q_p)\), then the Schlichting completion of \((H_p,A)\) is the single projective factor \(\mathrm{PSL}_2(\mathbb Q_p)\): the intersection of \(H_p\) with the standard compact open is exactly \(A\). The same compact-kernel comparison and elementary local automorphism argument applies to this pair. Thus every automorphism of \(H_p\) commensurating \(A\) is projectively induced by a rational conjugator, without assuming Springer uniqueness for \(H_p\).

Suppose \(H\) is generated by such one-prime stages and a family of automorphisms of these stages commensurates \(A\) and agrees on their common Zariski-dense \(A\). The rational conjugators then agree projectively, since the relative conjugator between any two centralizes the dense projective image of \(A\). If they glue to an endomorphism of \(H\), any scalar sign discrepancies from that single rational conjugation form a character of \(H\) into \(\{\pm1\}\); perfection eliminates them. Hence even allowing nontrivial compatible automorphisms of the integral core, not just twists fixing it pointwise, the resulting global endomorphism would still be rational conjugation. This uses density of the stages and commensuration of the core, not their finite generation.
