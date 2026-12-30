# Projective representation rigidity and central-extension obstruction

Partial result, 30 Dec 2026. Assume the 19.79 rational-image reduction: H ≤ SL₂(Q) is Zariski dense, perfect, and the only complex irreducibles are Sym^j of the natural representation.

## 1. Every finite-dimensional complex projective representation of H lifts uniquely

First suppose p:H→PGL(V) is projectively irreducible (no nonzero proper invariant projective linear subspace). Its algebraic Zariski closure L is connected, because H has no finite quotient. The connected unipotent radical of the full inverse image of L in GL(V) fixes a nonzero vector by the usual fixed-vector theorem; its fixed space is invariant under the full inverse image by normality. Irreducibility forces the radical trivial, so this inverse image is reductive. Therefore the conjugation action of L on End(V) is completely reducible.

The induced H-representation on End(V) is then a direct sum of standard symmetric powers, and hence extends uniquely to an algebraic action A:SL₂(C)→GL(End(V)) by density. Every A(h) for h∈H preserves the multiplication and identity of End(V). These conditions are polynomial in the matrix entries, so A(s) preserves them for all s∈SL₂(C). By Skolem–Noether, the algebraic group of automorphisms of End(V) is PGL(V). We obtain an algebraic map P:SL₂(C)→PGL(V) with P|H=p. This map lifts to SL(V): the pullback of SL(V)→PGL(V) is a central finite cover of SL₂; the identity component maps surjectively and this isogeny is an isomorphism by algebraic simple connectedness of SL₂. Its resulting lift restricted to H is a lift of p. It is irreducible and thus the standard Sym^(dim V−1) up to conjugation.

For arbitrary p of positive dimension, take a minimal nonzero invariant subspace W of V. Choose arbitrary representatives R_h∈GL(V) and write R_hR_g=c(h,g)R_hg. The restricted representatives on W have exactly the same scalar cocycle. The projective action on W is irreducible, so by the preceding proof there are scalars a_h∈C* for which a_h R_h|W form a genuine representation. The scalar multiplication identities on W force a_h a_g c(h,g)=a_hg, so the same a_h R_h on V form a genuine representation. Finally two lifts of a fixed projective map differ by a character H→C*, and perfection makes this character trivial. Thus every projective representation lifts uniquely, without semisimplicity assumptions in this last statement.

## 2. No hidden finite-dimensional projective representations through central extensions

Let E→H be any perfect central extension, kernel Z. For an irreducible complex representation r:E→GL(V), Schur's lemma implies that each z∈Z acts as a scalar. The induced map H→PGL(V) thus lifts to a genuine representation s of H by §1. The matrices r(e) and s(image(e)) differ by scalars, defining a character E→C*. Perfection forces this scalar character trivial. Thus Z acts trivially, and r factors through H. For an arbitrary finite-dimensional complex representation, all composition factors kill Z and hence every z acts unipotently.

A refinement for torsion: if z has finite order then it is diagonalizable, and unipotence forces identity. No such conclusion for infinite-order z is asserted. In particular every representation of any perfect central extension with torsion kernel kills the kernel. This narrows central extension routes to disproof, but does not establish triviality of the Schur multiplier.

## 3. What remains

A representation built by gluing projective actions across a tree amalgam, or through a finite central extension, cannot provide novel irreducibles purely by a scalar lifting obstruction: any resulting finite-dimensional projective representation is already forced to lift, and its irreducible factors are standard. To contradict uniqueness one needs a genuinely nonstandard projective irreducible action, not merely a nontrivial multiplier abstractly. The argument neither forces a trace-two element nor constructs such an action. It is a new obstruction, not closure of 19.79.
