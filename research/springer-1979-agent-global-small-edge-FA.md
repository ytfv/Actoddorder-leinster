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
