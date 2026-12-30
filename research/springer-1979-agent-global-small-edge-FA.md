# Global relative fixed-point theorem: no splitting over virtually solvable subgroups

**Scope:** Direct consequence of full uniqueness in degree two (and projective lifting where indicated). Let \(H\le\mathrm{SL}_2(\mathbb Q)\) be the faithful Zariski-dense image in Springer 19.79, perfect and with no nontrivial finite quotient, and suppose it has no nonidentity unipotent (NIU). This establishes a global splitting prohibition, not yet a contradiction to its actual nonabelian-edge Bruhat–Tits tree actions.

Every noncentral element of \(H\) is semisimple with distinct eigenvalues: trace \(2\) is forbidden, and trace \(-2\) noncentral squares to a prohibited unipotent. If \(c\) is noncentral and \(h\in H\) preserves either eigenline of \(c\) over \(\mathbb C\), then \(h,c\) are simultaneously triangular, so their commutator is unipotent. NIU implies they commute. In particular, in a complex eigenbasis of \(c\), every element outside its centralizer has both off-diagonal entries nonzero.

Every nontrivial homomorphism \(H\to\mathrm{SL}_2(\mathbb C)\) is irreducible: a reducible image is solvable, so trivial by perfectness. Thus uniqueness forces it to be conjugate to the original inclusion. We use also the established projective lifting theorem: every \(H\to\mathrm{PGL}_2(\mathbb C)\) lifts to \(\mathrm{SL}_2(\mathbb C)\) (see normal-invisible-quotients note). Equivalently every nontrivial projective homomorphism is conjugate to projectivized inclusion. This projective version is decisive for dihedral edges.

## 1. No nontrivial reduced amalgam over an abelian group

Suppose \(H=A*_C B\), with \(C\) abelian and proper in both factors.

### Central edge

If \(C\subset\{\pm I\}\), neither entire vertex group can consist of central matrices: choose \(a\in A\setminus C\), \(b\in B\setminus C\); their commutator is nontrivial by the amalgam normal form, so both vertices must contain noncentral elements. Choose such \(a,b\). Leave \(A\) fixed and conjugate \(B\) by any \(P\in\mathrm{SL}_2(\mathbb C)\); this agrees on the scalar edge \(C\). The trace of \(aPbP^{-1}\) is nonconstant as \(P\) varies. In an eigenbasis of \(a\), with eigenvalues \(\lambda,\lambda^{-1}\) distinct,
\[
 \operatorname{tr}(aPbP^{-1})=(\lambda-\lambda^{-1})(PbP^{-1})_{11}
               +\lambda^{-1}\operatorname{tr}(b).
\]
The indicated diagonal entry varies on the conjugacy class of the noncentral semisimple matrix \(b\), e.g. after diagonalizing \(b\), conjugate it by upper and lower elementary factors with varying parameter. This gives nontrivial representations with different traces of \(ab\), contrary to uniqueness.

### Noncentral abelian edge, both vertices noncentralizing

Choose noncentral \(c\in C\) and use its eigenbasis. All of \(C\) is diagonal. If there are \(a\in A\), \(b\in B\) not commuting with \(c\), both off-diagonal entries of each are nonzero by NIU. Bend \(B\) by \(D(t)=\operatorname{diag}(t,t^{-1})\) in this basis, fixing \(A\). This preserves \(C\). In the Laurent polynomial
\[
 \operatorname{tr}(aD(t)bD(t)^{-1})
\]
the coefficient of \(t^2\) is \(a_{21}b_{12}\ne0\), so trace varies, contradiction.

### Noncentral abelian edge, one vertex wholly centralizing

If both vertices centralize \(c\), \(H\) is contained in its abelian torus centralizer, impossible by Zariski density. Thus we may assume \(A\) centralizes \(c\) and \(B\) does not. The group \(A\) is diagonal abelian in the eigenbasis. Since \(C<A\), choose a nontrivial character \(\theta:A/C\to\mathbb C^\times\); one exists for any nontrivial abelian group, as characters into the divisible group \(\mathbb C^\times\) separate points. Modify the embedding of \(A\) by
\[
 \operatorname{diag}(\lambda(a),\lambda(a)^{-1})
 \longmapsto
 \operatorname{diag}(\lambda(a)\theta(a),\lambda(a)^{-1}\theta(a)^{-1})
\]
and keep \(B\) unchanged. The edge embeddings still agree. The resulting homomorphism is nontrivial and changes some matrix in \(A\).

Crucially \(B\) acts irreducibly on \(\mathbb C^2\), even if not Zariski dense: if it had an invariant line, this would be one of the eigenlines of \(c\in B\), and every element of \(B\) would commute with \(c\) by NIU, contradiction. Thus any conjugator from the new representation to the original one that fixes \(B\) pointwise is scalar by Schur's lemma, impossible since some matrix of \(A\) changed. This handles arbitrary index \(C<A\), nonmaximal centralizers, finite quotient \(A/C\), and the possibility that some changed traces are coincident. It also covers an irreducible but dihedral \(B\).

All cases contradict uniqueness.

## 2. Extension to every virtually solvable edge (projective bending closes the dihedral gap)

First classify the virtually solvable edge possibilities inside NIU \(H\). Any finite subgroup of \(\mathrm{SL}_2(\mathbb R)\) is conjugate into the rotation group (average a positive definite form), hence cyclic. If an infinite virtually solvable subgroup \(C\) is given, take a finite-index subgroup whose algebraic closure is connected solvable; it preserves a complex line by Lie–Kolchin. Its commutators are upper triangular unipotents in a suitable basis, so NIU makes it abelian. Thus \(C\) is virtually abelian. Its infinite abelian core has connected Zariski closure a torus \(T\) (a noncentral element is semisimple; its centralizer is a torus, and an infinite subgroup of that one-dimensional torus is Zariski dense). Finite-index commensuration implies that \(C\) normalizes \(T\).

If \(C\) is nonabelian, it has an infinite abelian torus subgroup \(C_T=C\cap T\) of index two and contains a matrix \(w\) exchanging the two eigenlines of \(T\), satisfying \(w^2=-I\). In particular this case is impossible when \(-I\notin H\). Finite nonabelian edges are impossible over the reals. It remains to consider a reduced amalgam over such an infinite nonabelian torus-normalizer subgroup \(C\).

### A vertex contained in the normalizer

Suppose \(A\subset N(T)\). It contains \(C\), hence contains \(w\). Write \(A_T=A\cap T\); then \(A=A_T\sqcup A_Tw\). Properness \(C<A\) implies \(C_T<A_T\). Choose a nontrivial character \(\theta:A_T/C_T\to\mathbb C^\times\). Modify the diagonal character of \(A_T\) as above and keep \(w\) fixed. This defines a homomorphism of \(A\) because
\[
 w a w^{-1}=a^{-1}\quad(a\in A_T),\qquad w^2=-I\in C_T,
\]
and both relations remain valid, with \(\theta(-I)=1\). It fixes all of \(C=C_T\sqcup C_Tw\), so glues with the unchanged representation of \(B\). Since \(B\) contains the irreducible subgroup \(C\) (an infinite-order element of the torus and an exchanger of its two lines), a common conjugator must be scalar, which is impossible. The same holds if \(B\subset N(T)\).

### Both vertices outside the normalizer: nontrivial projective bend

Work in a complex eigenbasis of \(T\), and choose an infinite-order \(c\in C_T\). The **projective** centralizer of \(C\) in \(\mathrm{PGL}_2(\mathbb C)\) is exactly
\[
 \{1,[D(i)]\},\qquad D(i)=\operatorname{diag}(i,i^{-1}).
\]
Indeed a projective centralizer of \(c\) lifts to conjugation of \(c\) to \(\pm c\); its trace is nonzero (infinite order), so the sign is positive and the conjugator is diagonal. A diagonal projective matrix centralizes the anti-diagonal exchanger \(w\) precisely if its diagonal ratio is \(1\) or \(-1\), giving the displayed group. The projective centralizer of the nontrivial involution \([D(i)]\) itself is the full torus normalizer \(N(T)\) projectively: a representative may either preserve or exchange its eigenspaces.

Define a projective representation of \(H=A*_C B\) keeping projectivized \(A\) unchanged and conjugating projectivized \(B\) by \([D(i)]\). This agrees on all of \(C\), since \([D(i)]\) projectively centralizes \(C\). No extension of a sign character from \(C\) to a vertex is needed. It is nontrivial, and projective lifting plus uniqueness therefore forces it to be projectively conjugate to the original inclusion.

But any such conjugator must centralize projectivized \(A\), and that projective centralizer is trivial: it is contained in the two-element projective centralizer of \(C\), and \([D(i)]\) does not centralize \(A\) since \(A\not\subset N(T)\). Therefore the prescribed conjugator is identity. This too is impossible because \([D(i)]\) does not centralize \(B\not\subset N(T)\), so the bend changes some element. Contradiction.

**Conclusion:** there is no reduced nontrivial amalgam of \(H\) over any virtually solvable subgroup, including all abelian, virtually abelian and virtually cyclic subgroups, whether or not \(-I\in H\).

Every genuine HNN extension, regardless of the edge subgroup or vertex, has a quotient \(\mathbb Z\) by sending the stable letter to \(1\) and the base group to \(0\). It is therefore excluded already by perfection; no stable-letter bending is needed for a global HNN. This concerns actual nontrivial Bass–Serre decompositions, not redundant presentations of the same group.

## 3. Exact global relative fixed-point theorem (no finite generation needed)

**Theorem.** Under the full Springer uniqueness and NIU hypotheses, every action of \(H\) on a simplicial tree with virtually solvable edge stabilizers has a global fixed point (allow a fixed midpoint if there are inversions).

Proof: barycentrically subdivide to remove inversions. If the action has a hyperbolic element, pass to its group's minimal invariant subtree (the union of axes). The underlying quotient graph cannot contain a cycle: its fundamental group is a free quotient of \(H\) by the Bass–Serre presentation, impossible by perfection. So the quotient graph is a tree, possibly infinite. Keep the orbit of one edge on a hyperbolic element's axis, and collapse all other edges. The quotient is a one-edge tree of groups and the hyperbolic element remains hyperbolic, since retained edges occur infinitely along its axis and contraction of connected subtrees cannot backtrack retained edges. Hence the resulting amalgam is reduced and nontrivial (both inclusions proper), over the stabilizer of a retained edge. That edge group is virtually solvable, contradicting §2.

If every group element is elliptic, any two fixed-point subtrees intersect (otherwise their product is hyperbolic), and finite intersections are nonempty by the Helly property of trees. Enumerate the countable \(H\) and let \(X_n\) be the nested fixed subtrees of its first \(n\) elements. If their intersection is empty, choose a base vertex and project to \(X_n\); the projection segments are nested and their integer distances must tend to infinity, otherwise the projections stabilize to a common fixed vertex. They define a ray whose tail is pointwise fixed by each finite subset of \(H\). Every finitely generated subgroup would then lie in a virtually solvable edge stabilizer. This is impossible: the Zariski-dense H contains a finitely generated Zariski-dense subgroup (or a nonabelian free subgroup), not virtually solvable. Thus the common intersection is nonempty. \(\square\)

This argument applies to the countable, infinitely generated hypothetical \(H\); it does not assume a finite graph of groups, finite generation, finite presentation, or an accessibility theorem.

**Limitation for the residual arithmetic graph:** its nontrivial Bruhat–Tits splittings have nonabelian virtually free edge stabilizers of finite index in the integral vertex stabilizers. Those edge groups are Zariski dense, not virtually solvable; their projective centralizers are trivial and the bending above does not apply. The theorem would eliminate the NIU case if a nontrivial virtually-solvable-edge splitting of the actual global \(H\) were constructed, but does not produce such a splitting.

**Status:** exact global relative fixed-point theorem achieved under NIU and full uniqueness. No contradiction to the remaining known nonabelian-edge actions; no NIU proof yet.


## 4. More precise hypotheses for projective uniqueness in §2

Full all-degree projective lifting is available, but in rank two the dihedral bend needs only the original perfectness/no-finite-quotient conditions and degree-three irreducible uniqueness, in addition to degree two for the ordinary bends. Indeed a nontrivial projective homomorphism \(\eta:H\to\mathrm{PGL}_2(\mathbb C)\) is Zariski dense: the closure is connected because its component group is finite, and if proper its connected part is solvable, contradicting perfection unless trivial. Hence \(\operatorname{Ad}\eta\) is irreducible of degree three. It is equivalent to the adjoint of the original inclusion by uniqueness. Its intertwining matrix normalizes the Zariski-dense algebraic adjoint \(\mathrm{PSL}_2\), inducing an algebraic automorphism of that type-\(A_1\) group. All such algebraic automorphisms are inner, so \(\eta\) is conjugate projectively to the original inclusion. This is an alternative short justification of the projective bend; no weaker uniqueness assumption is invoked elsewhere.

## 5. Small real-tree actions: exact reductions valid even without finite generation

Here small arc stabilizers means no nonabelian free subgroup, equivalently virtually solvable for the rational NIU subgroups considered here. Indeed a Zariski-dense subgroup of \(\mathrm{SL}_2(\mathbb Q)\) contains a finitely generated Zariski-dense subgroup and hence \(F_2\) by Tits. For a direct elementary reduction: a torsion subgroup is finite (every finitely generated torsion linear subgroup is finite and rational torsion orders are bounded); otherwise choose an infinite-order semisimple element and, if the subgroup is dense, a second element outside the finitely many proper algebraic groups preserving its eigenlines. This generates a Zariski-dense subgroup. Thus a small subgroup has proper Zariski closure, hence is virtually solvable, with the NIU classification of §2.

### 5a. Elliptic case and commensurated core

Suppose \(H\) acts isometrically on a complete real tree \(T\) with small arc stabilizers. If all elements are elliptic, the nested fixed subtrees of finite subsets are nonempty by the same Helly argument as in §3. Project onto them from a basepoint. The projection segments are nested; if lengths bounded their endpoints converge by completeness to a global fixed point. If lengths unbounded they define a ray whose tail is fixed by every finite subset, forcing every finitely generated subgroup to be virtually solvable, impossible. Thus a nontrivial such action has a hyperbolic element and a minimal invariant subtree.

If any nonvirtually-solvable commensurated subgroup \(A\le H\) fixes a point \(x\), then \(H\) fixes \(x\). Indeed \(A\cap hAh^{-1}\) has finite index in \(A\) and fixes both \(x,hx\); a nondegenerate arc between them cannot have that large a stabilizer. Hence \(hx=x\) for every \(h\). In particular, the residual integral subgroup \(A=H\cap\mathrm{SL}_2(\mathbb Z)\) when infinite and Zariski dense must act nontrivially in any nontrivial small real-tree action. One cannot apply relative finite-generation versions of Rips theory on the assumption that this core is elliptic: that assumption itself would already force a global fixed point.

### 5b. Piecewise-stable actions have central arc stabilizers only

Suppose the small action on the minimal \(T\) is **piecewise stable**: every segment is covered by finitely many stable arcs, in the sense that a stable arc has the same stabilizer as each of its nondegenerate subarcs. Guirardel's Lemma 4.3 (explicitly requiring no finite generation of the acting group) gives a transverse covering by maximal stable subtrees, and a simplicial skeleton whose subtree vertices correspond to these stable pieces, with point vertices for intersections. Reference: V. Guirardel, [Actions of finitely generated groups on R-trees](https://www.numdam.org/article/AIF_2008__58_1_159_0.pdf), Ann. Inst. Fourier 58 (2008), 159–211, Lemmas 1.5, 4.3 and its remark.

If a stable arc had noncentral stabilizer \(N\), its maximal stable subtree \(Y\) would have the same pointwise kernel \(N\). Its setwise stabilizer normalizes \(N\) and is virtually solvable. Indeed an infinite virtually solvable \(N\) has a connected torus as the positive-dimensional component of its closure, normalized by that stabilizer; a finite noncentral cyclic \(N\) has a characteristic eigenline pair likewise normalized by its normalizer. Both normalizers are contained in torus normalizers in the rational NIU group. Thus each skeleton edge incident on the piece \(Y\) has virtually solvable stabilizer.

The skeleton is minimal because the original action is minimal: a proper invariant subtree of the skeleton would give a proper invariant subtree of \(T\) by the union of its pieces and intersection points. (If it contains all piece vertices, it contains their connecting paths and is the whole skeleton.) If the skeleton is nontrivial, keep one orbit of an edge incident on \(Y\) and collapse all others. A nontrivial minimal simplicial tree remains (minimality passes to collapse), with virtually solvable edge groups. This contradicts §3, even if its action had all elements elliptic. If the skeleton consists of one vertex, \(T=Y\) is globally stable and its noncentral virtually solvable pointwise kernel \(N\) is normal in \(H\), impossible since its algebraic torus component would be normalized by the Zariski-dense \(H\) (or its noncentral finite subgroup would be normal and central).

Consequently every stable arc has central stabilizer. Piecewise stability now makes every nondegenerate arc stabilizer central, since it contains a stable subarc. The finite center of \(H\) fixes the minimal tree pointwise (its fixed set is invariant, and a finite-order tree isometry of a complete tree has a fixed point; for order 2 the midpoint suffices). Thus the projective quotient of \(H\) acts with **trivial arc stabilizers**.

This proves a global reduction for piecewise-stable small actions without invoking the finitely generated hypothesis of the full Rips decomposition theorem. Trivial arc stabilizers do not themselves mean the action is free; a nontrivial element can still fix exactly a point, so the remaining case below is significant.

## 6. Free real-tree actions of the entire projective image are impossible

Let \(P_H\) be the projective image of \(H\). Suppose \(P_H\) acts freely on a real tree (no nonidentity element fixes a point). Restrict to the image of any finitely generated subgroup \(K\le H\). Its projective group \(\bar K\) is finitely generated and acts freely on that tree. The Rips classification applies **to this finitely generated subgroup**, not to the total infinitely generated group: it is a finite free product of finite-rank free abelian groups and nonexceptional surface groups. The excluded closed nonorientable surface types are genera \(1,2,3\). All the allowed factors are residually free, and finite free products of residually free groups are residually free. See Gaboriau–Levitt–Paulin, [Pseudogroups of isometries of R](https://perso.ens-lyon.fr/gaboriau/Travaux-Publi/GLP1/GLP1.pdf), for the Rips classification and surface restriction; the same classification is used by Guirardel, *Limit groups and groups acting freely on R^n-trees*, [§1](https://arxiv.org/pdf/math/0306306).

If \(-I\notin K\), \(K\simeq\bar K\) is residually free, contradicting the prior cofinal-stage pinning exclusion. If \(-I\in K\), the central extension of \(\bar K\) by \(C_2\) splits over each free abelian factor. Indeed for such a torsion-free factor, lifts of commuting nontrivial projective elements actually commute: conjugacy of a lift to its negative would force trace zero and finite projective order, impossible. The preimage is an abelian extension of a free abelian group and splits.

For any closed surface factor, restriction of its mod-2 central extension class to an index-two cover is zero: \(H^2(\Sigma,\mathbb Z/2)\cong\mathbb Z/2\), and evaluation of the pullback on the mod-2 fundamental class of a degree-two cover is zero. This includes nonorientable allowed surfaces; for a free surface factor the extension already splits. Choose one homomorphism \(\bar K\to C_2\) nontrivial on each nonsplit closed surface factor (choose on the individual factors and extend by free product), taking the trivial map if none needs it. Its kernel \(J_0\) has index at most 2. By the Kurosh subgroup theorem, \(J_0\) is a free product of a free group with subgroups of conjugates of the original factors; the central extension splits on every such subgroup, because intersections with the nonsplit surface factors have index two. It splits on their free product by gluing the sections. Hence \(K\) has a residually free subgroup isomorphic to \(J_0\) of index at most 4 (factor 2 for the possible central extension, factor 2 for the cover).

Thus a freely acting projective \(H\) would make every finitely generated stage virtually residually free with uniformly bounded index 4. This contradicts the proved bounded-index finite-stage character pinning obstruction in the CSA/free-residual note. Therefore \(P_H\) cannot act freely on any real tree; no global finite-generation assumption was needed.

## 7. Stability and the limitation of applying Rips theory to the actual countable group

Every virtually solvable subgroup of rational NIU \(H\) is virtually abelian as in §2. It has the following useful ascending-conjugation property:
\[
 gCg^{-1}\subset C\quad\Longrightarrow\quad gCg^{-1}=C.
\]
For finite \(C\) this is by cardinality. For infinite \(C\), its connected torus closure \(T\) is normalized by \(g\), so \(g\) acts by identity or inversion on \(C\cap T\), preserving it exactly. If \(C\) also contains the exchanger coset, the inclusion on that one coset is equality too. This proves the assertion.

Moreover every ascending chain of virtually cyclic subgroups stabilizes. If all finite, orders are uniformly bounded by the rational torsion restriction and cyclicity of finite subgroups. Otherwise the chain eventually contains a common infinite-order element; its connected torus closure is shared by all later subgroups. Their torus intersections are rank-one abelian subgroups of a finite torsion group times free abelian group (the latter description follows from the rational or quadratic field multiplicative group, units and fractional principal ideals; see the Euler/K2 note). Their union has rank one and is again finitely generated, so the ascending chain stabilizes on the torus. The exchanger coset gives at most one further step. More generally the same proof works for chains of virtually solvable subgroups whose torus-intersection ranks are uniformly bounded.

In particular an action with virtually cyclic arc stabilizers satisfies the ascending chain condition and is **stable**: otherwise successively choosing an unstable subarc would construct an infinite strictly increasing chain. This does not by itself establish *piecewise* stability (a segment may have infinitely many unrelated stable pieces), so §5b cannot be applied without further input.

For each finitely generated rational NIU subgroup \(K\), every small subgroup of \(K\) is finitely generated. Indeed \(K\subseteq\mathrm{SL}_2(\mathbb Z[1/S])\) for a finite set of primes. The torus subgroup of any small subgroup diagonalizes over \(\mathbb Q\) or a quadratic field, and its eigenvalues and inverses are \(S'\)-integer units in that field for a finite enlargement \(S'\) accounting for the fixed eigenbasis. The \(S'\)-unit group is finitely generated by Dirichlet's theorem; its subgroups are finitely generated, and the normalizer adds at most index two. Therefore Guirardel's [Corollary 5.3](https://www.numdam.org/article/AIF_2008__58_1_159_0.pdf) applies to small actions of each nontrivial finitely generated stage (with the stated minimization and line alternatives), yielding a small splitting or its graph-of-actions description.

It would be invalid to apply that theorem directly to all of \(H\). Its main global theorem requires finite generation (or finite generation relative to a finite collection of elliptic subgroups). Its Extended Scott Lemma 2.1 requires a direct system of **epimorphisms** of finitely generated groups and compatible equivariant maps not increasing edge stabilizers; the actual exhaustion of \(H\) is by injections. Nor does the existence of a small splitting at each stage ensure that one fixed core element is moved in a compatible splitting. The free-action case in §6 was excluded precisely because the local classification yields residual freeness, to which the independently proved fixed-core pinning obstruction applies.

**Additional status:** global small simplicial actions and free projective real-tree actions are excluded; piecewise-stable small actions reduce to trivial arc stabilizers. A general nonfree small real-tree action with trivial arc stabilizers, or a merely stable but not known piecewise-stable action of the infinitely generated group, is not excluded by these arguments.


## 8. Finite-stage root-adjunction detector, beyond maximal cyclic edges

One further trace-variation criterion addresses a nonmaximal edge embedding in finite stages, relevant to free higher-rank tree hierarchies.

**Proposition.** Suppose
\[
 K=F_r*_{\langle u\rangle=\langle z^m\rangle}\langle z\rangle,
 \qquad 1\ne u\in F_r,\quad m\ge2,
\]
admits a faithful rational torsion-free NIU representation in \(\mathrm{SL}_2(\mathbb Q)\). Then the trace of every nonidentity \(h\in K\) is nonconstant on some irreducible component of \(\operatorname{Hom}(K,\mathrm{SL}_2(\mathbb C))\). In particular full-Springer stage pinning excludes a cofinal family of such stages.

**Proof.** The representation variety consists of pairs \((\sigma,Z)\) with \(\sigma:F_r\to\mathrm{SL}_2(\mathbb C)\) and \(Z^m=\sigma(u)\). Over the Zariski-open subset \(X\subset\mathrm{SL}_2(\mathbb C)^r\) where \(\sigma(u)\) is regular semisimple (trace not \(\pm2\)), projection to \(X\) is a finite étale cover of degree \(m\). To verify this, pass to the finite étale cover ordering the two eigenvalues \(\lambda,\lambda^{-1}\) of \(\sigma(u)\). Every root commutes with \(\sigma(u)\) and is diagonal in its eigenspaces; let its eigenvalues be \(\mu,\mu^{-1}\) with \(\mu^m=\lambda\). The equation for \(\mu\) is finite étale in characteristic zero, and the root matrix is recovered algebraically by
\[
 Z=\mu\frac{\sigma(u)-\lambda^{-1}I}{\lambda-\lambda^{-1}}
   +\mu^{-1}\frac{\sigma(u)-\lambda I}{\lambda^{-1}-\lambda}.
\]
The ordered-eigenvalue description descends, yielding the assertion. Since \(X\) is smooth and irreducible, each irreducible component of this finite étale cover is open and closed and maps surjectively to \(X\). The component containing the faithful rational NIU inclusion is among them, because \(u\) has infinite order and is semisimple with distinct eigenvalues.

Choose representations of \(F_r\) into \(\mathrm{SU}(2)\) tending to the trivial representation, with \(\sigma(u)\ne\pm I\). Such representations exist arbitrarily close to trivial: if the nontrivial word \(u\) were identically identity in an open \(\mathrm{SU}(2)^r\)-neighborhood, real analytic continuation on this connected compact group would force the word map to be identically identity on \(\mathrm{SU}(2)^r\), hence on the complex algebraic group by Zariski density, contrary to a Schottky specialization. Shrinking around trivial also excludes \(-I\).

Over each chosen representation select a root on the specified surjective irreducible component. Every such root lies in \(\mathrm{SU}(2)\), because it commutes with the regular unitary \(\sigma(u)\), is diagonalizable in its unitary eigenbasis, and its two eigenvalues have absolute value 1. Compactness yields a subsequence of roots converging to \(Z_*\), with \(Z_*^m=I\). The resulting limiting representation kills \(F_r\) and sends \(z\) to a finite-order matrix, so sends every group element to a finite-order matrix. In contrast the original faithful torsion-free NIU representation takes any \(h\ne1\) to a semisimple infinite-order matrix, whose trace cannot be the trace of a determinant-one finite-order matrix (the trace determines the unordered pair of eigenvalues). Thus the trace of \(h\) differs between the faithful representation and this limit in the closure of the same irreducible component; a regular function constant on a component is constant on its closure. \(\square\)

This includes the nonorientable genus-three surface presentation \(\langle a,b,z\mid[a,b]=z^2\rangle\), if a faithful rational torsion-free NIU realization of it were available (none has been constructed in this investigation). It improves the maximal-cyclic bending criterion for this root-adjunction class: no maximality on the cyclic vertex side, no free-residual assumption, and no restriction on the chosen nonidentity core element. It does not automatically extend to iterated root adjunctions over arbitrary bases (in particular, a limit of several torsion roots need not have finite group image), nor does it construct such a hierarchy for the actual arithmetic stages.
