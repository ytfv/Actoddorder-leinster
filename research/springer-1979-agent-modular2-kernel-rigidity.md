# Modular quotient kernel rigidity and limits of lifting

**Scope:** Springer 19.79, remaining nontrivial-unipotent gap. Assume \(H\leq\mathrm{SL}_2(\mathbb Q)\) is Zariski dense, perfect, has no nontrivial finite quotient, and its only complex irreducible degree-\(d\) representation is \(\mathrm{Sym}^{d-1}\) of the standard inclusion. Suppose provisionally there is a nontrivial \(\pi:H\to\mathrm{GL}_2(\overline{\mathbb F}_p)\). The preceding modular note gives, up to conjugacy, image \(L=\mathrm{SL}_2(k)\) for an infinite algebraic field \(k/\mathbb F_p\). Write \(N=\ker\pi\).

## 1. Kernel representation rigidity for finite conjugacy orbits

**Proposition.** For every \(d\), the only complex irreducible representation class of \(N\) with a finite orbit under conjugation by \(H\) is the restriction of \(\mathrm{Sym}^{d-1}\) (if its dimension is \(d\)).

**Proof.** The action on a finite orbit gives a homomorphism from \(H\) to a finite symmetric group and hence is trivial. Let \(\sigma:N\to\mathrm{GL}_d(\mathbb C)\) be an irreducible with invariant equivalence class. Its intertwiner group is
\[
 E=\{(h,A):h\in H,\ A\in\mathrm{GL}_d(\mathbb C),\
 A\sigma(n)A^{-1}=\sigma(hnh^{-1})\ \forall n\in N\}.
\]
Projection to \(H\) is surjective, with kernel the scalar matrices by Schur's lemma. The embedding \(n\mapsto(n,\sigma(n))\) identifies \(N\) with a normal subgroup \(\widetilde N\) of \(E\). Thus \(E/\widetilde N\to H/N=L\) is a central extension with kernel \(\mathbb C^\times\).

The group \(L\) is centrally closed. Indeed, \(k\) is a directed union of finite fields \(\mathbb F_q\) and the subfamily with \(q>9\) is cofinal. The finite groups \(\mathrm{SL}_2(\mathbb F_q)\), \(q>9\), are perfect and have trivial Schur multiplier (Steinberg). Each restriction of any central extension to such a subgroup admits a section; any two sections differ by a homomorphism to the abelian kernel and hence coincide. The sections are compatible, so they assemble to a section \(s:L\to E/\widetilde N\).

The inverse image of \(s(L)\) in \(E\) maps isomorphically to \(H\): injectivity follows because the scalar kernel intersects this inverse image trivially; for surjectivity choose an intertwiner over \(h\) and multiply it by an appropriate scalar so its class is \(s(hN)\). Projecting to the matrix factor gives an extension \(\widehat\sigma:H\to\mathrm{GL}_d(\mathbb C)\) of \(\sigma\). It remains irreducible since restriction to \(N\) is irreducible. Uniqueness on \(H\) gives \(\widehat\sigma\simeq\mathrm{Sym}^{d-1}\).

To check the converse, \(N\) is Zariski dense. Its Zariski closure is normal in \(\mathrm{SL}_2\) and would be central if proper. In that case \(N\) would be finite, and since the quotient \(L\) is locally finite, every finitely generated subgroup of \(H\) would be finite. This contradicts the existence in \(H\) of a matrix with nonintegral trace at a prime, hence of infinite order. By Zariski density, all symmetric powers restrict irreducibly to \(N\), and their equivalence classes are invariant by construction. \(\square\)

Reference for the finite Schur multipliers: R. Steinberg, *Lectures on Chevalley groups*, section 7, theorem 10 and remarks following its corollaries; [online transcription](https://math.soimeme.org/~arunram/Resources/LOCGS7CentralExtensions.html).

**Consequences.**

- Every nontrivial finite quotient of \(N\) has a kernel with infinite orbit under \(H\). If a finite-index normal subgroup \(M\triangleleft N\) had finite orbit, \(H\) could act only trivially on it. Then \(H\) acts on the finite group \(N/M\) by conjugation, also trivially. A nontrivial irreducible complex representation of \(N/M\) would therefore be an \(H\)-invariant irreducible of \(N\) with finite image, impossible by the proposition.
- If \(N\) itself is complex representation-rigid (finitely many irreducible classes in every dimension), it satisfies the same Springer uniqueness hypothesis as \(H\). This is conditional: rigidity of an infinite-index normal subgroup is not a consequence of the usual finite-index induction argument.
- If \(N\) has extra irreducible classes, their \(H\)-orbits are infinite. Since conjugation by \(N\) preserves equivalence classes, their action factors through \(L\), but infinite locally finite groups can have infinite orbits.

None of these consequences excludes \(\pi\). In particular it would be unjustified to assume the finite-index kernels of \(N\) have finite \(H\)-orbit.

## 2. The Brauer transformation is not a characteristic-zero pseudocharacter

There is an elementary obstruction to transferring the defining representation of \(L\) by replacing each eigenvalue with its root-of-unity lift. Fix any embedding of the prime-to-\(p\) roots of unity in \(\overline{\mathbb F}_p\) into the complex roots of unity, preserving multiplication. For any \(x\in L\) its eigenvalues are \(\lambda,\lambda^{-1}\), with \(\lambda\) of order prime to \(p\). Set \(B(x)=\widetilde\lambda+\widetilde\lambda^{-1}\in[-2,2]\). This is the natural semisimple-part extension to all elements of the usual Brauer character.

Put \(u=\begin{pmatrix}1&1\\0&1\end{pmatrix}\) and \(v=\begin{pmatrix}1&0\\1&1\end{pmatrix}\) in \(L\). Then \(B(u)=B(v)=2\). The group identity on traces of determinant-one complex \(2\)-dimensional representations would require
\[
 B(uv)+B(uv^{-1})=B(u)B(v)=4.
\]
But \(\operatorname{tr}_k(uv)=3\ne2\) in every characteristic, so at least one eigenvalue of \(uv\) differs from \(1\); \(B(uv)<2\). Also \(B(uv^{-1})\leq2\). Thus the equality fails. This applies equally to pullback along the surjective map \(\pi\), and is an explicit obstruction independent of the depth-lifting argument. The usual Brauer character is only defined on \(p\)-regular elements, so the attempted extension on the \(p\)-singular elements cannot be asserted to have the trace laws.

## 3. Finite-stage quotient lifts cannot yield bounded ordinary degrees

For \(q=p^r>9\) consider any nontrivial complex representation of \(\mathrm{SL}_2(\mathbb F_q)\). Restrict to the additive root group \(U=\{E(t):t\in\mathbb F_q\}\). It is diagonalizable over \(\mathbb C\), with weights additive characters of \(\mathbb F_q\). At least one nontrivial weight occurs, because \(U\) and its conjugates generate the group. A diagonal torus matrix acts by multiplication by \(a^2\) on \(U\), so all translates of this weight under nonzero squares must occur. The action of nonzero scalars on nontrivial additive characters is free: if \(\chi(at)=\chi(t)\) for all \(t\) and \(a\ne1\), then \(\chi((a-1)t)=1\) for all \(t\), hence \(\chi=1\). Thus degree is at least \((q-1)/\gcd(2,q-1)\). As \(\pi\) has infinite image, larger finite stages can be found mapping onto arbitrarily large \(\mathrm{SL}_2(\mathbb F_q)\). Ordinary representations factoring through these quotients necessarily have unbounded degree. Since characteristic-zero uniqueness is degree-by-degree, this gives no contradiction via finite-stage compactness.

Likewise, induction from the preimage in \(H\) of an individual finite subgroup of \(L\) gives infinite-dimensional induced representations, since its index is infinite. Induction from a finite-index subgroup of a finite stage has a degree cost which must be controlled uniformly and no such control follows from the quotient.

## 4. Separation of the horizontal and modular group rings

The joint representation \(H\to\mathrm{SL}_2(\mathbb Q)\times\mathrm{SL}_2(k)\) generates the full product as a unital integral algebra:
\[
 \mathbb Z[(h,\pi(h)):h\in H]=M_2(\mathbb Q)\times M_2(k).
\]
Indeed its projections are surjective: the first by the previously established integral span equality, the second because the image contains all elementary matrices \(E(t),F(t)\), whose differences from identity and products generate every matrix unit over \(k\). The ring version of Goursat's lemma identifies a subdirect product with equal quotients of the two factor rings. Both factors are simple rings and they are not isomorphic (different characteristics), so their only common quotient is zero. Therefore the subdirect product is full.

This makes explicit the limitation of the integral-span argument: even the full product ring could coexist with the diagonal subgroup. The characteristic-zero and modular components split *additively and as rings*, which provides no splitting of the group \(H\). In particular rational pseudocharacter values on the horizontal component don't determine the modular representation on the other factor.

## 5. Relevant literature and status

B. Klingler, [Character varieties over prime fields and representation rigidity](https://www2.mathematik.hu-berlin.de/~klingleb/papiers/char1.pdf), Theorem 1.1 characterizes bounded complex representation counts for **finitely generated** groups by uniform boundedness of absolutely irreducible representations over varying **prime fields**. It does not rule out infinitely many Frobenius twists of an irreducible over one infinite algebraic extension of a fixed prime field for an infinitely generated group. Indeed the trace field of \(L\) is infinite and its nonnegative Frobenius twists have pairwise distinct traces. This doesn't contradict complex uniqueness.

No faithful rational rank-two example with the complete Springer hypothesis and an infinite rank-two modular quotient has been constructed here. Such an example would necessarily be a proper subgroup of \(\mathrm{SL}_2(\mathbb Q)\), since \(\mathrm{PSL}_2(\mathbb Q)\) is simple and an infinite locally finite quotient of \(\mathrm{SL}_2(\mathbb Q)\) cannot exist. Constructing one would itself disprove the quotient conclusion. The direct-product example with a locally finite factor lacks faithful characteristic-zero linearity and isn't a counterexample.

**Remaining gap:** establish a globally nontrivial modular representation with a lift not factoring through its locally finite quotient, or exclude the quotient through new structural information about its dense kernel. The statements above give no such existence or exclusion. The nontrivial-unipotent problem remains open in this investigation.


## 6. Necessary condition for the first unramified Witt lift (\(p\ge5\))

A hypothetical lift \(\widehat\pi:H\to\mathrm{GL}_2(W_2(k))\) of \(\pi\) has determinant 1 by perfectness of \(H\). On \(N\), it defines an additive homomorphism
\[
 \alpha:N\to\mathfrak{sl}_2(k),\qquad \widehat\pi(n)=I+p[\alpha(n)]
\]
where brackets indicate any entrywise Witt lifts. This homomorphism factors through \(N/[N,N]N^p\), and is equivariant for conjugation by \(H\), with the target action \(\operatorname{Ad}\pi(h)\). Moreover, it must be nonzero. Otherwise the lift factors through \(L\), splitting the reduction map \(\mathrm{SL}_2(W_2(k))\to L\). This map does not split for \(p\ge5\): the order-\(p\) element \(u=I+e_{12}\) has only lifts of order \(p^2\). Set \(U=I+e_{12}\) over \(W_2(k)\) and write any lift as \(A=U+pB\). Then
\[
 A^p = U^p+p\sum_{i=0}^{p-1}U^i B U^{p-1-i}
      = I+p e_{12}\ne I.
\]
For the sum modulo \(p\), use \(U^i=I+i e_{12}\) and \(U^{p-1-i}=I+(p-1-i)e_{12}\). Every coefficient sum is a sum of a polynomial in \(i\) of degree at most 2, all of which vanish in characteristic \(p\ge5\).

In fact \(\alpha\) would have to be surjective. The adjoint module \(\mathfrak{sl}_2(k)\) is irreducible even as an \(\mathbb F_p[L]\)-module. To see this, let \(V\) be a nonzero invariant additive subgroup, and write \(X=\begin{pmatrix}a&b\\c&-a\end{pmatrix}\in V\setminus\{0\}\). Conjugate by the Weyl element or by \(F(1)\) if necessary to arrange \(c\ne0\). For each \(t\in k\),
\[
 (\mathrm{Ad}E(t)+\mathrm{Ad}E(-t)-2)X=-2c t^2 e_{12}\in V.
\]
Every element of \(k\) is a difference of two squares (characteristic odd), so \(k e_{12}\subset V\). Weyl conjugation gives \(k e_{21}\subset V\), and conjugation by \(E(1)\) then yields all traceless diagonal matrices. Therefore \(V=\mathfrak{sl}_2(k)\).

Consequently, a first Witt lift would require a surjective \(L\)-equivariant map \(N/[N,N]N^p\to\mathfrak{sl}_2(k)\) and would be onto the full \(\mathrm{SL}_2(W_2(k))\). In particular, if \(N\) were perfect, it could never lift even to depth 2. This is a necessary condition rather than sufficient: the equivariant map must also have the transgression class of the Witt extension in group cohomology. Neither the complex rigidity of \(H\) nor the finite-orbit result above proves \(N\) perfect or forces or excludes the required equivariant elementary abelian quotient. This identifies an exact additional obstruction to modular lifting without presuming that the original rational representation is integral at \(p\).
