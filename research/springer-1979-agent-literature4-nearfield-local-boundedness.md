# Local wild-nearfield obstruction in the projectively regular branch

This sharpens the conditional nearfield reduction in 3054a7b. Still assume the actual hypothetical Springer image H is perfect, has no finite quotients, and is dense in every SL2(Q_p) and in SL2(R). Only in this note's conditional case assume every noncentral element is nonsplit and H acts transitively on P¹(Q), so C=Q×H acts regularly on Q²\{0}. For e=e1, let A_x be the unique C element with A_x e=x; left nearfield multiplication is x*y=A_x y.

## Non-scalar right multipliers are nowhere locally bounded

For y outside Q e, define R_y(x)=x*y. Associativity implies R_y(c x)=c R_y(x) for every c in C. For each nonzero x, the vectors x and R_y(x) are rationally independent, since A_x is invertible and e,y independent.

Fix any local place v (real or p-adic), any nonzero rational x, any neighborhood N of x in Q_v², and any bound B. Write z=R_y(x). In the local basis x,z there are determinant-one unipotents u_s fixing x and sending z to z+s x, for arbitrary s in Q_v. Choose s with ||u_s z||>B. By individual-place density pick h in H close enough to u_s that h x belongs to N and ||h z||>B. Then R_y(hx)=hz. This proves that R_y is unbounded on every such rational-point neighborhood at every local place, and in particular not continuous anywhere outside zero. Graphically, for fixed y independent of e, the graph restricted to H.x is dense in the local determinant hypersurface det(a,b)=det(x,z), since SL2 acts transitively on ordered bases with the same determinant.

A positive approach would be to derive even one local boundedness point of a nonscalar right multiplier from full representation uniqueness. The density proof then contradicts it. No such theorem was found. Usual topological nearfield classifications assume that multiplication is continuous on a non-discrete locally compact field/nearfield, not merely that its left multiplications are linear matrices. Here even local boundedness of the other multiplication fails; completing the additive group does not supply a topological nearfield.

## Why a finite-dimensional representation from right multipliers is not automatic

The functions R_y are H-equivariant, not additive linear maps in their argument. Left distributivity does imply R_{y+z}=R_y+R_z as functions (and Q-homogeneity in the parameter y). Thus their span is a 2-dimensional space of H-equivariant vector-valued functions, with the natural conjugation action of H on such functions trivial. This does not give inequivalent 2-dimensional irreducibles. Identifying each regular orbit point with h.e by different cyclic vectors likewise gives equivariant bijections of orbit sets but need not preserve their rational linear relations. Representation uniqueness only identifies quotient modules up to isomorphism, not the particular kernels of different cyclic-vector quotient maps from a permutation module.

## Primary literature and remaining condition

* T. Grundhöfer, *On p-adic near-fields*, North-Holland Mathematics Studies (1987), and *Sharply transitive linear groups and near-fields over p-adic fields*, Forum Math. 1 (1989), 81–101, concern topological nearfields and local classification. The available abstract describes the characteristic-zero nondiscrete locally compact case as Dickson. The hypotheses do not apply to the rational regular action above, as proved by the unboundedness lemma.
* T. Grundhöfer, *Free products and wild nearfields à la B. H. Neumann and Hans Zassenhaus*, Forum Math. 26 (2014), 1919–1931, https://doi.org/10.1515/forum-2012-0065, constructs sharply transitive projective subgroups already in PSL2(Z). Thus rational degree-two sharp transitivity alone does not impose solvability.
* T. Grundhöfer and M. Grüninger, *Wild nearfields of dimension 2 over rational function fields*, J. Geometry 107 (2016), 317–328, https://doi.org/10.1007/s00022-015-0306-y, treats regular matrix groups over F(t), not a classification over Q with perfect multiplicative derived group.
* Y. Glasner and D. Gulko, *Sharply 2-transitive linear groups*, https://arxiv.org/abs/1208.2427, establishes splitting under its characteristic restrictions for linear sharply doubly transitive groups. The affine group Q²⋊C in our conditional case is already split by construction. This theorem does not force its point stabilizer C to be solvable.
 
No primary classification excluding a wild rational degree-two nearfield with the stipulated dense perfect multiplicative derived subgroup was located. No argument deriving transitivity or a finite number of paired rational-line orbits from abstract representation uniqueness was found. The local obstruction is conditional on the regular action and does not establish NIU impossibility.
