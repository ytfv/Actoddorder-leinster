# Bending obstruction in the unipotent-free case (2026-12-30)

Precise alternative target: a Zariski-dense unipotent-free subgroup
\(H\leq\mathrm{SL}_2(\mathbb Q)\) with no nontrivial finite quotient
should admit an irreducible complex two-dimensional representation
inequivalent to the inclusion. This stronger statement is sufficient for
the unipotent step of Springer 19.79. It is not proved here. With the full
Springer hypothesis we can alternatively target UnitPair directly.

## A trace variation theorem for centralizer amalgams

**Lemma 1 (eigenline test).** Suppose \(H\leq\mathrm{SL}_2(\mathbb C)\)
contains no nonidentity unipotent, and \(c\in H\) has distinct eigenvalues.
In an eigenbasis of \(c\), any \(x\in H\) preserving either eigenspace of
\(c\) commutes with \(c\).

Indeed \(c,x\) are both triangular in a basis beginning with that line;
their commutator is triangular with both diagonal entries 1. It is
therefore the identity. Consequently each \(x\notin C_H(c)\) has
both off-diagonal entries nonzero in the chosen eigenbasis. Notice
that this does not exclude anti-diagonal matrices, nor require any
eigenvalue to be rational.

**Theorem.** Let a subgroup \(L\le H\) decompose as an amalgam
\(L=A*_{C}B\), where \(C\) contains such an element \(c\) and
\(C=C_L(c)\). Suppose \(w\in L\) is conjugate to a cyclically reduced
alternating word
\[
 w=a_1b_1\cdots a_kb_k,\qquad k\ge1,\qquad
 a_i\in A\setminus C,\ b_i\in B\setminus C.
\]
Then the trace of \(w\) varies among representations of \(L\) into
\(\mathrm{SL}_2(\mathbb C)\). If the inclusion of \(L\) is
irreducible, the varying representations may be taken irreducible.

Proof. Diagonalize \(c\). Its full matrix centralizer is diagonal, so
every element of \(C\) is diagonal. For \(z\in\mathbb C^\times\) put
\(D_z=\operatorname{diag}(z,z^{-1})\).
Keep the representation of \(A\) unchanged and conjugate that of \(B\)
by \(D_z\). They agree on \(C\), giving a representation \(\sigma_z\)
of the amalgam by its universal property. Since trace is conjugacy
invariant, it suffices to treat the displayed word. Write
\[
 D_z b_i D_z^{-1}
 =z^2(b_i)_{12}E_{12}
  +((b_i)_{11}E_{11}+(b_i)_{22}E_{22})
  +z^{-2}(b_i)_{21}E_{21}.
\]
The coefficient of \(z^{2k}\) in the Laurent polynomial
\(\operatorname{tr}(a_1D_zb_1D_z^{-1}\cdots a_kD_zb_kD_z^{-1})\)
comes only from selecting the first term in every factor. It is
\[
 \prod_{i=1}^{k}(b_i)_{12}\ 
 \operatorname{tr}(a_1E_{12}\cdots a_kE_{12})
 =\prod_{i=1}^{k}(b_i)_{12}(a_i)_{21}\ne0.
\]
The equality follows from \(E_{12}aE_{12}=a_{21}E_{12}\)
and \(\operatorname{tr}(aE_{12})=a_{21}\); nonvanishing is Lemma 1.
Thus the trace is nonconstant. If the initial inclusion is irreducible,
choose finitely many image elements spanning all of \(M_2(\mathbb C)\)
by Burnside. The nonzero determinant of their coordinate vectors remains
nonzero for all \(z\) in a nonempty Zariski-open neighborhood of 1,
so the same is true of irreducibility. A nonconstant Laurent polynomial
takes its original value only finitely often, giving irreducible bent
representations with unequal trace. \(\square\)

The condition \(C=C_L(c)\) is used to ensure the strict nonvanishing
for *all* the syllables, not merely generic ones. It can be weakened to
the condition that all selected syllables fail to commute with \(c\).
The theorem makes no assertion for non-split edge stabilizers that
are Zariski dense; their centralizer is just the center.

## Application to the finite-stage obstruction

The prior compactness reduction supplies a fixed hyperbolic \(h\in H\)
and some finitely generated \(K\le H\) containing \(h\) such that for
every \(K\le L\le H\) and every complex determinant-one representation
of \(L\), the trace of \(h\) is one of \(2,\operatorname{tr}(h)\).
Enlarge \(K\) to be Zariski dense.

If such an \(L\) admits an amalgam over the centralizer of a noncentral
semisimple element in which \(h\) is represented by a cyclically reduced
alternating word of positive length, the theorem gives a contradiction.
The trace polynomial has infinitely many values, not just the two
allowed by compactness. Hence a remaining counterexample must avoid
all such centralizer splittings with \(h\) acting hyperbolically.
This goes beyond the previous virtually-free obstruction: it treats
centralizer amalgams of infinite vertex groups, without assuming that
they have any finite-dimensional unitary representations.

**Missing bridge.** It is not known here that every finitely generated
unipotent-free rational subgroup admits such a splitting crossing
\(h\), nor that a finite extension of the pinning subgroup does.
The natural Bruhat–Tits tree splitting has edge stabilizers which may
be Zariski dense; one cannot bend it by a noncentral diagonal matrix.
The argument therefore does not prove the alternative target. It
identifies a precise geometric condition under which the desired
inequivalent representation would be forced.

Independent work on the branch now includes unconditional finite-image
exclusion, unbounded trace differences and an additive-span theorem.
Additive interpolation still does not assert existence of a single
group element value \(1\). The bending method seeks a genuine new
homomorphism rather than a linear combination of elements.
