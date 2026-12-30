# Rank-two Frobenius actions, regular subsets, and character invisibility

**Scope:** The remaining NIU gap for \(H\leq\mathrm{SL}_2(\mathbb Q)\) with exactly one finite-dimensional irreducible complex representation in every positive dimension. Assume provisionally that \(H\) contains no nonidentity unipotent. Then \(h-I\) is invertible for \(h\ne1\), so \(H\) is semiregular on \(V^\#=\mathbb Q^2\setminus\{0\}\). The distinction between semiregularity, sharp transitivity of a subset, and sharp transitivity of an actual subgroup is essential.

## 1. Exact infinite Frobenius group and its finite-dimensional irreducibles

Define \(G=V\rtimes H\), where \(V=\mathbb Q^2\) is additive, with action on \(V\) by \((b,h)x=hx+b\). It is a transitive Frobenius permutation group: any nonidentity element with \(h=I\) has no fixed point, and if \(h\ne I\) it has the unique fixed point \(x=(I-h)^{-1}b\). Thus point stabilizers intersect trivially and each nontranslation is conjugate by a unique translation to a member of \(H\). No finiteness of the kernel or complement is present.

**Proposition.** If an infinite group \(H\) acts on a finite-dimensional rational vector space \(V\) such that \(h-I\) is invertible for all \(h\ne1\), every finite-dimensional irreducible complex representation of \(V\rtimes H\) factors through \(H\). Conversely every irreducible of \(H\) pulls back irreducibly.

**Proof.** In any finite-dimensional representation, the commuting matrices representing \(V\) admit a simultaneous generalized weight decomposition. The weights are finitely many additive-group characters \(\alpha:V\to\mathbb C^\times\), and \(H\) permutes them. The stabilizer of each has finite index in the infinite group \(H\), so contains some \(h\ne1\). Weight invariance gives \(\alpha(hv)=\alpha(v)\) for every \(v\), hence \(\alpha((h-I)v)=1\). Surjectivity of \(h-I\) forces \(\alpha=1\). Therefore every matrix representing \(V\) is unipotent. A commuting unipotent family has a common fixed vector (simultaneous triangularization over \(\mathbb C\)); the subspace fixed by \(V\) is invariant under the entire group, since \(V\) is normal. Irreducibility forces that subspace to be the whole space. The converse is immediate from surjectivity onto \(H\). \(\square\)

Consequences for the hypothetical Springer NIU group:
- \(G\) has exactly the same irreducible count and irreducible tensor products as \(H\); in particular it satisfies the exact Springer representation hypothesis.
- \(G\) is perfect because \(H\) is perfect and \([H,V]=V\), using any invertible \(h-I\). Also \(G\) has no nontrivial finite quotient: the image of divisible abelian \(V\) in a finite group is trivial, and \(H\) has no finite quotient.
- The faithful rational affine representation of \(G\) in dimension \(3\),
  \(\left(\begin{smallmatrix}h&b\\0&1\end{smallmatrix}\right)\),
  is not semisimple. Exact uniqueness of irreducibles does not prohibit these affine structures.
- Every finite-dimensional irreducible character of \(G\) takes its identity value on every translation. Yet the distinct nonzero translation conjugacy classes are indexed exactly by the \(H\)-orbits on \(V^\#\). Hence counting finite-dimensional irreducibles or their characters cannot distinguish these kernel conjugacy classes or determine whether the complement has one orbit or many.
- For \(0\ne b\in V\), the centralizer of \((b,I)\) in \(G\) is \(V\) because \(H\) acts freely. For a nontranslation, conjugate it by its unique fixed-point translation to \((0,h)\); its centralizer is then conjugate to \(C_H(h)\). The kernel versus complement conjugacy structure is explicit, regardless of the finite-dimensional character count.

The argument specializes to any infinite semiregular rational rank-two complement, including the torsion-free free group of the torsion-parity note (which has many irreducibles). For actual \(H=\mathrm{SL}_2(\mathbb Q)\), which is not semiregular, the same irreducible-factorization conclusion for \(V\rtimes H\) still follows because \(H\) has no finite quotient (all the weights are globally invariant) and contains a single hyperbolic \(h\) with \(h-I\) invertible. Thus there is also an actual affine group with precisely Springer uniqueness. Neither observation constructs the missing NIU complement under the full hypothesis.

## 2. Infinite sharply transitive subsets of \(\mathrm{SL}_2(\mathbb Q)\) exist abundantly

Recent finite work makes the contrast especially sharp. J. Bamberg and S. Mattheus, [There are no sharply transitive subsets of SL(2,q) for q≥13](https://arxiv.org/abs/2608.17371), Theorem 1.1, prove the result for prime \(q\ge13\), and combining known results for nonprime orders obtain exactly the exceptional orders \(2,3,5,7,11\). Their proof exploits finite counts and modular representation congruences. It cannot be transferred as a purely determinant-one combinatorial prohibition to characteristic zero, where the following is true.

**Proposition.** Every finite subset \(S_0\subset\mathrm{SL}_2(\mathbb Q)\) whose distinct members never agree on a nonzero rational vector extends to a sharply transitive subset \(S_\infty\subset\mathrm{SL}_2(\mathbb Q)\) on \(V^\#\). The set need not be a subgroup.

**Proof.** Enumerate all ordered pairs \((v,w)\in V^\#\times V^\#\). At a finite stage \(S\), if the pair is already realized leave \(S\) unchanged. Otherwise choose \(g_0\in\mathrm{SL}_2(\mathbb Q)\) with \(g_0v=w\). All matrices mapping \(v\) to \(w\) are
\[
 g_t=g_0(I+tN),\qquad t\in\mathbb Q,
\]
with a fixed nonzero nilpotent rank-one matrix \(N\) of kernel and image \(\mathbb Qv\). For a previous \(s\in S\), the bad condition that \(g_t\) and \(s\) agree on some nonzero vector is
\[
 \det(s^{-1}g_t-I)=0,\quad\text{equivalently}\quad
 \operatorname{tr}(s^{-1}g_t)=2.
\]
This is an affine linear equation in \(t\), and cannot hold identically. To check that, take coordinates with first vector \(v\), so \(N\) is a nonzero scalar multiple of \(e_{12}\). Vanishing slope means the lower-left entry of \(s^{-1}g_0\) is zero. If its trace is then 2, its determinant-one diagonal entries are both 1, so \(s^{-1}g_0v=v\), implying \(sv=w\) contrary to the pair being uncovered. Thus each previous \(s\) forbids at most one parameter. Choose any rational \(t\) outside this finite set and add \(g_t\). The countable union is sharply transitive. \(\square\)

### Strengthening: inverse symmetry, central signs, and density

Start with \(S_0=\{I,-I\}\). Maintain closure under \(s\mapsto s^{-1}\), \(s\mapsto-s\) at each finite stage. For any uncovered pair \((v,w)\), one has \(w\ne\pm v\). Choose \(g_t\) as above, avoiding all previous collision parameters and also traces \(0,1,-1,2,-2\). The trace restriction forbids at most five more parameters unless the trace is constant. If constant, \(v,w\) are rational-collinear (check the lower-left entry of \(g_0\) in the same basis) and \(w=qv\) with rational \(q\ne0,\pm1\), so fixed trace \(q+q^{-1}\) is none of those five real values.

Adjoin the four matrices \(g,-g,g^{-1},-g^{-1}\). Their mutual differences are nonsingular by the trace restrictions: \(g^2\) has trace \(\operatorname{tr}(g)^2-2\), and a collision between \(g\) and \(\pm g^{-1}\) would require this trace to be \(\pm2\); the difference between a matrix and its negative is invertible. Collisions with old matrices are excluded by the old sign and inverse closure, since \(\det(g^{-1}-s)=\det(g-s^{-1})\). All four matrices can therefore be added safely.

One can interleave extra stages requiring intersection with each member of a countable base of nonempty opens of each finite product of the real and \(p\)-adic factors. At such a stage choose a rational matrix in the target open avoiding all the old collision hypersurfaces and the five trace levels. Rational points of \(\mathrm{SL}_2\) satisfy weak approximation, directly from the rational big-cell parametrization \(a\ne0\) and weak approximation of rational numbers. The excluded hypersurfaces have empty interior and their finite union can be avoided. Adjoin the same four matrices. Then \(S_\infty\) is sharply transitive, invariant under inverse and sign, and dense in every finite product of local factors. Its only finite-order elements are \(I,-I\), by the rational trace classification, since every subsequently added element avoids the five trace levels. Density refers to the subset, not a locally closed group.

This is a strong warning: neither the finite sharp-transitivity obstruction, nor exact sharp transitivity and rational local density, nor closure under inversion and central negation suffice to rule out such a **set** over \(\mathbb Q\). Group multiplication closure is the missing condition. The greedy selection does not preserve closure under multiplication by an infinite previously generated subgroup, since infinitely many additional word constraints would have to be met.

## 3. What a regular subgroup, rather than a set, would entail

If the NIU subgroup \(H\) itself were transitive on \(V^\#\), it would be sharply transitive and yield a nearfield multiplication on \(V\): choose an identity vector \(e\), assign \(h_x\in H\) uniquely by \(h_xe=x\), and define \(x*y=h_xy\) for \(x\ne0\), with the zero convention. Associativity follows from uniqueness of \(h_xh_y=h_{x*y}\); left distributivity follows from rational linearity. This is an actual nearfield structure, unlike the greedy subsets in §2.

In this case the rational line stabilizer \(H_{\mathbb Qe}\) maps isomorphically onto \(\mathbb Q^\times\) by its eigenvalue on \(e\): surjectivity follows by mapping \(e\) to every \(qe\), injectivity by semiregularity. In particular the line stabilizer is abelian, and the element for \(q=2\) has distinct eigenvalues \(2,1/2\), so the whole stabilizer is contained in its rational split torus. In the eigenbasis it is exactly the full diagonal torus.

Thus a transitive NIU subgroup would contain the full rational split torus, which is already excluded by the project's proved split-torus criterion (or by the verified Wang theorem after establishing a unipotent). That is a group-theoretic obstruction, not the combinatorial obstruction of §2. The full Springer hypothesis has not supplied transitivity, or even finitely many \(H\)-orbits on \(V^\#\).

For completeness, transitivity also forces \(-I\) and an element of order four without any arithmetic theorem. The map taking \(e\) to \(-e\) has trace \(-2\). Its square is unipotent and NIU forces the square to be identity, hence the map is \(-I\). In the split eigenbasis above, a map carrying the first vector to the second conjugates the full first-line stabilizer to the second-line stabilizer, which is the same full diagonal torus by injectivity of that line's eigenvalue map. Hence the matrix normalizes the torus and exchanges its two eigenspaces, has trace zero and square \(-I\). These are conditional torsion results only.

## 4. A useful structural restriction without transitivity

Suppose \(-I\notin H\), still under NIU. Every nonidentity element of \(H\) is semisimple and noncentral in \(\mathrm{SL}_2(\mathbb Q)\). Its rational centralizer algebra is the commutative two-dimensional algebra \(\mathbb Q[h]\), either split or a quadratic field. Thus its centralizer in \(H\) is abelian and maximal abelian. Distinct maximal abelian subgroups intersect trivially: if their intersection contains \(h\ne1\), both lie in its abelian centralizer.

Moreover each maximal abelian subgroup \(A\) is malnormal. If \(xAx^{-1}\cap A\) contains a nonidentity, these two maximal abelian subgroups coincide, so \(x\) normalizes \(A\). Pick \(h\in A\setminus\{1\}\); its eigenspaces are the two common eigenspaces of \(A\) over the quadratic splitting field. Any normalizing matrix preserves or exchanges this pair. Preserving it implies \(x\) commutes with \(h\), so lies in \(A\). Exchanging it makes \(x\) anti-diagonal over that field, of determinant 1, hence \(x^2=-I\), impossible by assumption. Therefore \(A\) is equal to its normalizer and is malnormal. This gives the exact CSA property (maximal abelian subgroups malnormal) for a centerless NIU rational image.

In particular the hypothetical centerless \(H\) is commutativity-transitive and has highly restricted centralizers. If \(-I\) is present, the analogous maximal-abelian intersection statement is only modulo the center, and Weyl involutions may occur projectively. Neither malnormality nor perfectness alone gives a finite quotient or rules out such a group. Finite Frobenius complement classifications (e.g. the exceptional perfect finite complement \(\mathrm{SL}_2(\mathbb F_5)\)) do not apply to an infinite group with this CSA structure.

**Status:** the affine character argument and the existence of inverse/sign-symmetric, locally dense sharply transitive rational subsets are rigorous limitations on Frobenius/nearfield arguments. The group-level regularity of \(H\), or a new theorem imposing severe restrictions on its CSA structure together with faithful rational rank two and full uniqueness, remains unproved. No NIU resolution is obtained here.
