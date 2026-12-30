# Torsion, parity, and rational group-ring limitations

**Scope:** Remaining NIU (nontrivial-unipotent existence) gap for a Zariski-dense faithful rational image \(H\leq\mathrm{SL}_2(\mathbb Q)\) with the unique complex irreducible representation in each positive dimension. This note does not establish NIU.

## 1. An abstract torsion-free group with EXACT Springer uniqueness

Here is a concrete warning against obtaining an actual finite-order element from the representation count alone.

Let \(S=\mathrm{SL}_2(\mathbb Q)\), \(P=\mathrm{PSL}_2(\mathbb Q)\), and let \(E\) be the inverse image of \(P\) under the universal covering group of \(\mathrm{PSL}_2(\mathbb R)\). Equivalently, \(E\) is the group of increasing homeomorphisms of \(\mathbb R\) lifting the natural projective action of \(P\) on \(\mathbb{RP}^1\simeq\mathbb R/\mathbb Z\). Its covering kernel \(Z\) consists of the integer translations. Reduction modulo twice the covering lattice gives a surjection \(\eta:E\to S\): this is the double cover of the projective action, realized by the normalized action of determinant-one real matrices on the circle of oriented rays. The corresponding central kernel is \(2Z\).

Set \(D=[E,E]\). Then:

- \(D\) is torsion-free, because any nonidentity increasing homeomorphism of \(\mathbb R\) moves some point strictly and its iterates move the point strictly monotonically.
- \(S\) is perfect. For instance \(\operatorname{diag}(2,1/2)\) conjugates \(E(t/3)\) to \(E(4t/3)\), so their commutator is \(E(t)\). The lower elementary matrices are conjugates, and upper and lower elementary matrices generate \(S\).
- Consequently \(\eta(D)=S\). Hence \(D\) also surjects to \(P\), so \(E=DZ\). Since \(Z\) is central, \([E,E]=[D,D]\), proving that \(D\) is perfect.
- Every finite-dimensional irreducible complex representation of \(D\) factors through \(\eta|_D:D\to S\), and its irreducible classes are exactly the pullbacks of \(\mathrm{Sym}^{d-1}\) of the standard representation, one for every \(d\ge1\).

The last assertion is proved below without needing a projective version of Borel–Tits.

### Lemma: every finite-dimensional complex representation of \(S\) is algebraic

Write \(E(t)=\left(\begin{smallmatrix}1&t\\0&1\end{smallmatrix}\right)\), \(F(t)=E(t)^{\mathsf T}\), and \(T(a)=\operatorname{diag}(a,a^{-1})\). Let \(\rho:S\to\mathrm{GL}_d(\mathbb C)\) be any homomorphism, even reducible.

Since \(\rho(E(t))\) is conjugate to \(\rho(E(4t))=\rho(E(t))^4\) by \(\rho(T(2))\), the finite set of its eigenvalues is permuted by fourth powering. Every eigenvalue has order dividing
\[
 M=\operatorname{lcm}_{j=1,\ldots,d}(4^j-1).
\]
Apply this to \(t/M\). Since \(E(t)=E(t/M)^M\), all eigenvalues of \(\rho(E(t))\) equal 1. The same argument using \(T(2)^{-1}\) gives unipotence of every \(\rho(F(t))\).

The logarithms of these commuting unipotent matrices are additive in \(t\in\mathbb Q\), hence
\[
 \rho(E(t))=\exp(tX),\qquad
 \rho(F(t))=\exp(tY)
\]
for fixed nilpotent complex matrices \(X,Y\), with polynomial exponentials. These formulas give regular maps over all complex \(t\).

On the big cell \(B\subset\mathrm{SL}_2(\mathbb C)\) consisting of matrices \(g=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\) with \(a\ne0\), use
\[
 g=F(c/a)T(a)E(b/a),\qquad
 T(a)=w(a)w(-1),\qquad
 w(a)=E(a)F(-1/a)E(a).
\]
Substituting the polynomial exponentials defines a regular map \(R:B\to\mathrm{GL}_d(\mathbb C)\) agreeing with \(\rho\) on rational points. The multiplication law \(R(g)R(h)=R(gh)\), whenever \(g,h,gh\in B\), holds by Zariski density of rational points in the relevant open subset of the rational variety \(\mathrm{SL}_2^2\).

For completeness, extend globally as follows. For any \(g\), choose \(b\in B\cap g^{-1}B\), and set \(\bar R(g)=R(gb)R(b)^{-1}\). If \(b'\) is another choice, choose \(c\) in the nonempty intersection of the open sets requiring \(c,gc,b^{-1}c,b'^{-1}c\in B\). The multiplication law shows
\[
 R(gb)R(b)^{-1}=R(gc)R(c)^{-1}=R(gb')R(b')^{-1}.
\]
The extension is regular on an open cover of the group by keeping an admissible \(b\) fixed locally, and is multiplicative by choosing \(b,hb,ghb\in B\) and cancelling. It agrees with \(\rho\) on rational points (one may select \(b\) rational when \(g\) is rational). Thus \(\rho\) is the restriction of an algebraic representation of \(\mathrm{SL}_2(\mathbb C)\).

The usual algebraic representation theory of \(\mathrm{SL}_2\) now gives the unique degree-\(d\) irreducible, the symmetric power of degree \(d-1\). Irreducibility in either direction is preserved by the Zariski density of \(S\) in \(\mathrm{SL}_2(\mathbb C)\).

### Proof of the assertion about \(D\)

Let \(\sigma:D\to\mathrm{GL}(V)\) be irreducible. The central kernel of \(D\to S\) acts by scalars (Schur), so conjugation on \(\operatorname{End}_{\mathbb C}(V)\) factors through a linear representation \(\tau\) of \(S\). By the lemma, \(\tau\) extends algebraically to \(\mathrm{SL}_2(\mathbb C)\). Its image preserves the multiplication and identity of the matrix algebra, because this holds on the Zariski-dense rational points and is a polynomial condition. Therefore it defines an algebraic projective representation \(\mathrm{SL}_2(\mathbb C)\to\mathrm{Aut}_{\rm alg}(\operatorname{End}(V))=\mathrm{PGL}(V)\).

This homomorphism lifts algebraically to \(\widetilde\tau:\mathrm{SL}_2(\mathbb C)\to\mathrm{SL}(V)\). Indeed, pull back the central isogeny \(\mathrm{SL}(V)\to\mathrm{PGL}(V)\); its identity component is a connected central isogeny onto \(\mathrm{SL}_2(\mathbb C)\) and must be an isomorphism by simple connectedness of the latter. Dimension 1 is immediate from perfectness. The homomorphisms \(\sigma\) and \(\widetilde\tau\circ\eta|_D\) have equal projectivizations and differ by a scalar character of \(D\). Perfectness makes this character trivial. The lift is irreducible since \(\sigma\) is, and so is one of the symmetric powers in the lemma.

Conversely, their pullbacks to \(D\) are irreducible since \(\eta(D)=S\). This proves exact uniqueness.

**Interpretation.** This is a torsion-free, perfect, countable group having exactly the same irreducible complex representation classes in every dimension as \(S\), and no nontrivial finite quotient. (A finite quotient would have a nontrivial irreducible of finite image, whereas all nontrivial symmetric powers have infinite image.) Yet it has no element of order 2, 3, 4, 6 or any other finite order. Its faithful rational image under the unique 2-dimensional representation is still \(S\), so it does NOT counterexample the desired conclusion about that image. The example only rules out deducing actual torsion of the abstract input group by counting irreducible representations or their tensor products. It makes no assertion that all nonsemisimple representations of \(D\) factor through \(S\).

In particular, any inference of torsion of \(H\) must use that its own standard representation is faithful. The nonfaithful example above cannot answer that question directly.

## 2. Faithful rational torsion-free NIU subgroup with full integral matrix span

The group-ring equality \(\mathbb Z[H]=M_2(\mathbb Q)\), even alongside rationality, Zariski density and nonintegral traces at every prime, does not imply torsion or unipotents.

Choose pairwise disjoint attracting and repelling intervals \(A_p,B_p\) on \(\mathbb{RP}^1\), two for each prime \(p\), all avoiding a fixed basepoint. Choose rational points inside each, and a rational matrix \(C_p\in\mathrm{SL}_2(\mathbb Q)\) mapping \(\infty,0\) respectively to those points. (Scale one of the rational column vectors by the reciprocal of their nonzero determinant.) For each prime take a sufficiently large positive integer \(n_p\), and put
\[
 g_p=C_p\operatorname{diag}(p^{n_p},p^{-n_p})C_p^{-1}.
\]
The integer \(n_p\) can be chosen so each positive power of \(g_p\) maps the complement of \(B_p\) into \(A_p\), and each negative power maps the complement of \(A_p\) into \(B_p\). This follows from uniform convergence of iterates away from the repelling point; after the first iterate the contained interval stays inside itself. Take the closures of the intervals pairwise disjoint, still avoiding the basepoint.

By the ping-pong lemma, \(F=\langle g_p:p\text{ prime}\rangle\leq\mathrm{SL}_2(\mathbb Q)\) is free on these generators. Every nonidentity element is hyperbolic: a cyclically reduced word maps the closure of its first-letter attracting interval into the interior of that interval and its inverse maps another disjoint closed interval into its interior. These give two distinct real projective fixed points (by the intermediate value theorem), and the strict containment makes the word nonidentity in projective space. The single-generator case is immediate. Thus no nonidentity unipotents, and the subgroup has no nonidentity torsion. Its Zariski closure is all of \(\mathrm{SL}_2\): a proper algebraic subgroup over \(\mathbb C\) is virtually solvable, whereas this free group is not virtually solvable.

For each prime \(p\),
\[
 g_p+g_p^{-1}=\big(p^{n_p}+p^{-n_p}\big)I.
\]
Subtracting the integral scalar \(p^{n_p}I\) gives \(p^{-n_p}I\in\mathbb Z[F]\). Hence also \(p^{-1}I\in\mathbb Z[F]\). Since this holds for every prime, \(\mathbb Q I\subset \mathbb Z[F]\), so \(\mathbb Z[F]=\mathbb Q[F]=M_2(\mathbb Q)\) by Zariski density. Its generator trace at \(p\) is nonintegral.

It follows that ring-span and denominator arguments cannot force \(-I\), order 4 or 6, or nonidentity unipotent elements. The missing hypotheses in this example are precisely the group-level ones: \(F\) has many finite quotients and complex irreducibles. It is not a Springer counterexample. Its real ping-pong action also prevents the complete local-density hypotheses of the project.

## 3. Precise parity restrictions for a faithful NIU subgroup

For the original faithful \(H\), assume no nontrivial unipotents. If \(\operatorname{tr}(h)=2\), Cayley–Hamilton gives \(h=I\). If \(\operatorname{tr}(h)=-2\), write \(h=-I+N\), \(N^2=0\). Then \(h^2=I-2N\in H\), so \(N=0\). Thus trace \(-2\) occurs exactly when \(-I\in H\).

For a noncentral finite-order rational determinant-one matrix, its eigenvalues are inverse roots of unity and their sum is a rational algebraic integer in \([-2,2]\). The possibilities are:
- trace \(-1\), order 3;
- trace 0, order 4 (square \(-I\));
- trace 1, order 6 (cube \(-I\)).

Thus if \(H\) has no \(-I\), there can be no even-order elements at all and its only possible nontrivial torsion has order 3. None of these trace values is forced by local density, which gives approximation but not equality.

Let \(A\) be the projective image of \(H\) in \(\mathrm{PSL}_2(\mathbb Q)\). If \(-I\notin H\), \(H\cong A\), and the double covering class of \(\mathrm{SL}_2(\mathbb Q)\) restricts trivially to \(A\) in \(H^2(A,\mathbb Z/2)\) (the given inclusion is a section). If \(-I\in H\), the resulting central extension is not split: a split extension would give a nontrivial character \(H\to\mathbb Z/2\), incompatible with perfectness. The parity problem is exactly the distinction between these two cohomological possibilities. The irreducible count by itself does not compute this integral/mod-2 second cohomology class.

The grading of irreducibles by parity of the highest weight in the semisimple tensor category defines a central involution of its algebraic completion, not necessarily a point of \(H\). The example in section 1, and the ring-span example in section 2, are distinct cautions about replacing completion points by actual elements.

**Overall limitation:** I found no theorem forcing central torsion or NIU from the *full faithful rational* Springer hypothesis. The abstract uniqueness example and the faithful rational ring-span example rigorously separate two otherwise plausible but insufficient arguments.


## 4. The two faithful representations need not tensor-generate one another

If a hypothetical \(H\) lacks \(-I\), both its 2-dimensional standard representation and its 3-dimensional adjoint representation are faithful as abstract group representations. Nevertheless no tensor product of adjoint representations and their duals contains the standard representation as a subquotient. Indeed every such tensor product is the restriction of an algebraic representation of \(\mathrm{SL}_2(\mathbb C)\) on which \(-I\) acts trivially. Intertwining and invariant-subspace conditions on \(H\) extend to the full algebraic group by Zariski density. In contrast \(-I\) acts on the algebraic standard representation by \(-1\).

Faithfulness-tensor-generation theorems for finite groups and for rational representations of algebraic groups therefore cannot be applied to \(H\) with both notions of faithfulness silently interchanged. The group \(F\) in section 2 already displays this precise phenomenon for a faithful rational Zariski-dense NIU subgroup: its adjoint is faithful on \(F\) but not on the algebraic completion, and its tensor powers omit the standard. The rigid-group proalgebraic completion literature, e.g. Bass–Lubotzky–Magid–Mozes, [The proalgebraic completion of rigid groups](https://math.ou.edu/~amagid/blmm.pdf), discusses finitely generated groups; the finite-generation hypothesis is unavailable for nontrivial \(H\) without finite quotients.

This does not disprove a more specialized statement that a faithful representation tensor-generates the representation category under the full Springer uniqueness hypothesis. It identifies exactly what would have to be proved afresh to turn such an argument into a torsion theorem.
