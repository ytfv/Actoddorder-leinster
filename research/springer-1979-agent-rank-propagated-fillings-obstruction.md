# Propagated powers in mixed-tree fillings

Status: follow-up to c3914125f41f16b677d01da82c59df94bf235cde. No compatible global filling or bounded-degree representation obtained. This note identifies why the finite transport lemma controls only a part of the problem, and a favorable local free-factor construction.

## 1. Finite-index edge groups force higher-power propagation

Let l be the primitive p-nonsplit/q-hyperbolic element of the actual free p-open core from the previous note. For m coprime p its direct conjugates l^m in either p-vertex stabilizer fall into finitely many conjugacy classes, with representatives independent of m up to powering (finite fixed p-subtree).

A global filling imposing l^m=1 must also kill l^{m p^k} for every k. The fixed trees of these higher powers grow without bound (l is in pro-p compact U, so these powers approach identity). Hence new conjugacy classes can be transported into every p-vertex at higher levels, even if not present among direct conjugates of l^m. The finite direct-class test is not a finite test for normal-closure intersection with all p-vertex groups.

Even at one edge, if C⊂A has finite index, killing a vertex word outside C necessarily kills a power inside C; thus one cannot apply a free-product Freiheitssatz preserving the other vertex group wholesale. When the relator moves the local star, its normal closure may collapse the coset index. Taking larger p-power exponents to avoid a particular boundary star merely enlarges the fixed tree and creates other boundary stars.

## 2. A genuine local spare free-factor construction

In the mixed-discrete branch the p-open L is a free group of infinite rank. Any finite set of transported relator representatives lying in L is contained in a finite-rank free factor F₀ of L. A fixed basis element g outside F₀ generates a distinct free factor. In every subgroup of L containing F₀ and g, Kurosh's theorem makes g's cyclic group a free factor (more precisely, the subgroup's intersection with each ambient free factor is a free factor up to the standard conjugation, and these particular intersections contain the prescribed generators). Thus one can kill all those local relator representatives and still represent g nontrivially in degree two using an arbitrary matrix on its cyclic factor.

This provides a genuine bounded-degree construction for any *finite local* family of transported relators, not a dimension-counting argument. But g would have to remain outside the support of all additional transported powers simultaneously, and a representation chosen at one vertex must agree across the entire finite-index edge group with the opposite vertex representation. Neither follows from Kurosh. Inducing from the common subgroup into a vertex increases degree by its index, but alternating the two induction/restriction steps can grow without bound unless a finite virtual orbit of classes is established (exactly the earlier obstruction).

## 3. Quantitative overlap does not yet give global small cancellation

The previous mixed-tree geometry bounds q-axis overlap for fixed p-transport radius by diagonal discreteness. One can give a coarse counting bound: align a long overlap via integer translations by the primitive l along the two axes. If distinct axes overlap for many translation lengths, these produce distinct centered representatives (otherwise the axes have a common invariant hyperbolic translation and coincide). All have bounded q-displacement and the same bounded p-displacement, because l fixes its finite p-subtree. Discreteness and the exponential vertex growth of T_p bound their number exponentially in the p-radius (with constants depending on a finite diagonal stabilizer and fixed q ball). Thus overlap length can be bounded by a constant multiple of p^R for p-transport radius R.

For distinct higher powers at levels k,j, the relative transporter radius can grow like k+j, while the shorter relator length is on the order of m p^{min(k,j)}. This coarse bound does not furnish a C'(λ) condition uniformly across all propagated powers, and mixed-product wall pieces parallel to the q-axis remain uncontrolled. Choosing m arbitrarily large handles any fixed finite list of p-levels, not infinitely many. No assertion of a uniform asymptotic bound sharper than this coarse estimate is made.

## 4. Finite relation systems do not automatically resolve matching

The one-bounded-element target can be phrased on finite multiplication relation systems from H, not necessarily full presentations of the infinite vertex groups. Given a finite list, Bass–Serre normal forms capture its validity using finitely many vertex elements and finitely many edge witnesses. Thus one can pass to finite-rank free subgroups of torsion-free vertex groups containing that data. However the fixed core itself may lie in the constrained edge subgroups of these finite approximations; adjoining unused free basis letters only gives variation on new words, not on the prescribed l or g. Finite-index compatible induction may also have increasing dimension with the finite relation list. The fixed-degree and fixed-word requirement therefore survives this truncation.

No global Dehn filling quotient with detectable fixed-dimensional representation has been constructed, nor any finite-stage character variation on the required fixed element. The favorable local free-factor and overlap properties are genuine, but do not bridge the infinite propagation and matching conditions.
