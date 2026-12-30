# Generic Nielsen commutator polygons with two anchors and arbitrary prior data

This extends the local fixed-commutator polygon technique of the growth2 agent to two anchored copies and arbitrary finite prior vertex data. It is an actual finite extension lemma in the centerless NIU branch, but does not establish extension across arbitrary reused-generator relator paths.

## 1. A generic torus-class avoidance lemma with left and right coefficients

Let H≤SL₂(Q) be centerless and NIU; thus −I∉H. Noncentral elements are semisimple, and sharing one complex eigenline implies commuting (triangular commutator has trace two). The normalizer in H of any nontrivial torus centralizer is that centralizer: swapping eigenlines gives an antidiagonal determinant-one matrix squaring to −I.

Fix an infinite-order B∈H, diagonalized over C. For fixed D,E,D',E'∈H consider the moving matrices D B^m E and D' B^m E'. If they commute for infinitely many integers m, they commute identically as Laurent polynomials in z=λ^m, where λ is an eigenvalue of B of infinite order. Let P_+,P_- be the two eigenprojections. The coefficient of z² in the commutation equation says the rank-one matrices D P_+ E and D'P_+E' commute.

Two nonzero rank-one commuting matrices are either proportional or have both products zero. The second alternative here would imply E D' maps the + eigenline of B to the − eigenline, hence normalizes and swaps B's torus, impossible in centerless NIU H. Thus the rank-one matrices are proportional. Their images/kernels give

  D'⁻¹D ∈ C_H(B),     E' E⁻¹ ∈ C_H(B),

using the shared-eigenline criterion.

In the application E,E' are either 1 or a fixed nonidentity anchor u, and [B,u]≠1, so E=E'. Write D=D'T with T centralizing B. Substituting into full commutation gives that E D' commutes T. If T is noncentral, this forces E D'∈C_H(B), and therefore E D∈C_H(B). If those latter coincidences are excluded, D=D', since the only scalar in H is I. Hence identically commuting moving labels in this situation are exactly identical labels.

Similarly, if D B^m E commutes with a fixed nonidentity label F for infinitely many m, comparison of two powers gives F∈E⁻¹C_H(B)E; the commutation equation then forces E D∈C_H(B). Thus when E D does not centralize B, collision with any given fixed torus class occurs at only finitely many m.

## 2. Two-anchor polygon labels over arbitrary old vertices

Fix nonidentity h=[a,b]∈H, prefix p, endpoint d=ph, and nonidentity anchor u. Let O be any finite set of prior distinct group labels containing p,pu,d,du. These four need not be distinct as labels, except each anchor pair has distinct entries.

We may arrange both a,b infinite order by Nielsen moves preserving h. If both were finite order, their projective orders are 3 in the centerless rational group (involutions would lift to square −I); if ab also finite order, the pair generates a finite or solvable triangle group, impossible for a noncommuting NIU centerless pair (it is Zariski dense). Thus replace a by ab if needed. Once one generator is infinite, multiplying the other by large powers of it gives infinite order: at a place where the infinite-order element is hyperbolic, a trace coefficient grows in at least one direction, since both leading diagonal coefficients could vanish only for a forbidden torus-normalizing swap.

First replace b by b a^l (preserves commutator) so that Y=p h b and Yu lie outside O, and b remains infinite order. Then choose A=a b^j (preserves h), X=pA. We can avoid finitely many j so that

* X,Xu lie outside O;
* A is infinite order, does not commute u, and avoids the finitely many elements 1,u,u⁻¹;
* for each old vertex o∈O and E∈{1,u}, the nonidentity element E o⁻¹Y does not commute A.

Indeed any fixed nonidentity C commuting two distinct a b^j would commute both a,b, contradicting CSA and [a,b]≠1. The elements E o⁻¹Y are nonidentity by choice of Y,Yu. Now choose B=b A^k and c=p h B=Y A^k, still h=[A,B]. The one-parameter lemma applied with A gives, outside finitely many k, that the new fixed vertices c,cu are distinct from O and new old→cE relative labels have distinct centralizer classes avoiding all old classes. Internal c→cu is the already-known u label.

Also choose k so B is infinite order, [B,u]≠1, and all E o⁻¹X (o∈O,E∈{1,u}) and all E E₀⁻¹ A (E,E₀∈{1,u}) fail to commute B. These are finitely many nonidentity matrices, each commuting at most one of b A^k by the same CSA argument.

Finally choose a' = A B^m, b'=B. The ordinary polygon vertices are

  p, x=X B^m, y=X B^{m+1}, c=p h B, d=ph.

Include the two anchor copies x,xu,y,yu,c,cu. For a fixed vertex o in O∪{c,cu}, the fixed-to-moving relative labels have the form

  D_{o,ε} B^m E,   D_{o,ε}=o⁻¹ X B^ε,
  ε∈{0,1}, E∈{1,u}.

For o old, E D_{o,ε} does not centralize B by the k choice. For o=cE₀, D_{o,ε}=E₀⁻¹ A B^{ε−1}, so the same holds by the other k choice. Thus the one-parameter lemma excludes all identically commuting labels except equal ones.

Equality with the same E and same ε is just equality of fixed o. For different ε, equality of labels is equivalent (after ordering ε=0,δ=1) to

  o' = c p⁻¹ o.

If both o,o' are old, this excludes finitely many k since c varies. If both are of form cE₀,cE₁, it likewise fixes c in terms of old p,E₀,E₁ and excludes finitely many k. If o=cE₀ and o' old, the equation o'=c p⁻¹ c E₀ has finitely many k: in the A-eigenbasis, Y A^k p⁻¹ Y A^k has diagonal terms proportional to λ^{2k},λ^{−2k}, at least one nonzero since p⁻¹Y cannot be antidiagonal in centerless H. The only systematic remaining equality is o'=cE₀,o=pE₀. These are the intended duplicate commutator side labels.

Finally, the internal relative differences of the four moving vertices (x,xu,y,yu) are exactly the corresponding relative differences of the four fixed vertices (d,du,c,cu), in that order. Indeed x⁻¹y=B=d⁻¹c, and right multipliers by 1,u give the whole list.

All new vertices are distinct for generic m (equalities to fixed vertices are at most finite Laurent specializations; internal equalities would force B∈{1,u,u⁻¹}, excluded). Thus after these finite avoidances, the only repeated new torus labels are the intended exact relative differences (and their inverses):

* the internal Gram block on (x,xu,y,yu) repeats that on (d,du,c,cu);
* the cross Gram block from (p,pu) to (x,xu) repeats that from (c,cu) to (y,yu).

There are no accidental new centralizer-class coincidences with the old table or other new labels. Old-label overlaps among p,pu,d,du are allowed; they are simply the same labels in O.

## 3. Exact additive extension of the prior rank-two kernel

Suppose the prior table O carries an alternating rank-two kernel with all offdiagonal entries nonzero. Realize it by vectors, and fix a base anchor pair v,w of nonzero determinant κ, so that the vectors for p,pu and d,du have the same determinant κ (required by the already-known u label). Let M_p,M_d∈SL₂(C) be the unique matrices taking v,w to the two old pairs, and put H'=M_p⁻¹M_d. It is nonscalar, because p,d are distinct labels and their lines are distinct.

Choose B'∈SL₂(C) with

  tr((H'−I)B')=0.

The matrices B' and H'B' then have equal trace. Generically this trace is not ±2, so they are conjugate in SL₂(C). Choose A' so A'B'A'⁻¹=H'B', that is [A',B']=H'. Assign the new pairs of vectors by

  (x,xu): M_p A'(v,w),
  (y,yu): M_p A'B'(v,w),
  (c,cu): M_p H'B'(v,w).

Here each matrix is applied to both vectors.

One can choose B',A' so all new lines are distinct from each other and the old lines. If H'−I is invertible, its trace hyperplane intersects det=1 in an irreducible quadric spanning the hyperplane; no rank-one linear condition B'v lying in a prescribed line can hold on it identically, since the defining trace form has rank two. If H' is nonidentity unipotent, the same section is the Borel preserving its fixed line, and neither v nor w is on that line (else the corresponding old p and d anchor lines coincide); the Borel orbit of either other line varies. Thus choose B' avoiding all finite conditions that v,w,B'v,B'w share lines, that H'B'(v,w) hit old lines, or that trace is ±2. The possible A' then form a centralizer-torus coset. All four input lines v,w,B'v,B'w are distinct and not eigenlines of B', so their images under this coset vary nontrivially and can avoid the finitely many old and c-pair lines.

The forced Gram repeats from §2 now hold exactly. The internal block equality follows by simultaneous left multiplication M_p A' H'⁻¹ M_p⁻¹ taking (d,du,c,cu) to (x,xu,y,yu). For the cross block, A'B'=H'B'A' yields

  det(v_i,A'v_j)=det(H'B'v_i,A'B'v_j)

for each choice of anchor v_i,v_j∈{v,w}.

Thus the old rank-two kernel extends to the enlarged polygon table preserving exactly the actual repeated determinant labels, with no zero entries. For the other new labels, the generic avoidance in §2 provides separate centralizer variables. The prior private-prime CRT mechanism can prescribe these new values while retaining coefficient-prime choices and old table values (at a possibly new slope, chosen for the enlarged finite set).

### Scope and remaining obstruction

This proves a real finite extension for commutator polygons even with two independent anchors and arbitrary prescribed endpoint matrices. Successive polygons of a perfectness product can be treated this way *provided their old endpoints and anchor pair values have already been assigned compatibly*. It does not prove that arbitrary finite relator paths admit such an extension: if a generator occurs in two polygons with prescribed translated anchor pairs, the two reconstructed matrices must agree. Cycles of such overlaps carry actual multiplication constraints, and changing Nielsen words introduces fresh elements but does not remove their definitions if those definitions are also required in the finite table.

In particular, this lemma is not a solution of the finite trace-pinning table from full Springer uniqueness. No theorem extending these local polygon choices through all reused-generator relator paths has been obtained.


## 4. Generic anchors chosen after a bare marker boundary

There is a simpler exact generic-avoidance device when the second anchor is not already prescribed. Let X⊂H be any finite bare vertex set (for instance the product-marker boundary of growth2), and append Xu for an element u∈H to be chosen generically. Put g=x⁻¹y for bare differences. Relative labels on the enlarged set are of the three types

  g,   u⁻¹ g u,   g u

and inverses of the last type. Choose u outside the finitely many algebraic exceptional sets below (and avoid vertex coincidences); this is possible by Zariski density.

Two cross labels gu,fu commute identically as functions of u∈SL₂ only if g=f (up to scalar): commuting gives g u f=f u g, hence f⁻¹g u=u g f⁻¹ for all u. Substituting I first gives f⁻¹g=g f⁻¹, then centrality. A cross label gu cannot commute identically with a fixed noncentral label h because gu ranges over SL₂. Nor can it commute identically with u⁻¹ h u, since conjugation by u reduces this to [ug,h]=1 for all u. Finally two fixed old/conjugated noncentral torus classes cannot commute identically as u varies (vary the eigenlines by conjugation).

Thus generic late anchoring creates no additional centralizer-class coincidences beyond:

* the old within-copy torus ratios, repeated in conjugated form inside Xu;
* exact repeated bare relative elements in cross labels gu (including g=1, which gives the common anchor label u);
* reversals.

In the centerless branch, the scalar ambiguity is trivial. This generic lemma does not require estimating marker powers or their heights.

To realize the resulting labels additively, assign a matrix M_x to each bare vertex, v_x=M_x v, and its anchor-copy vector M_x w for one fixed pair v,w. Old exact repeated relative words g=x⁻¹y=z⁻¹w require the **matrix** equality M_x⁻¹M_y=M_z⁻¹M_w to preserve the induced cross labels, not merely equality of the single bare determinant. Old torus ratio conditions within the copy must also preserve the appropriate scalar trace coefficients. Thus generic late anchors solve label avoidance, not the previously omitted multiplication constraints. A fixed prior anchor can instead use §§1–3 for local commutator polygons.

## 5. Exact holonomy remaining in an arbitrary masked relator path

For a fixed actual relator s₁···s_m=1, let p_i=s₁···s_i. Introduce arbitrary markers k_i∈H with k₀=k_m=1 and replace the path by p_i k_i. Its edge labels are

  r_i=k_{i−1}⁻¹ s_i k_i.

Independent commutator polygon extensions may realize representations of the edge factors R_i with product I by prescribing endpoint anchor matrices and gluing. But to encode the actual original s_i path, the finite table must also include their defining translated-anchor paths. Those impose

  R_i=K_{i−1}⁻¹ S_i K_i,

where K_i are the marker matrices and every occurrence of a given original generator uses the same S_i. Multiplication telescopes to

  I=R₁···R_m=S₁···S_m.

Thus arbitrary marker changes do not alter the relator holonomy once the shared generator definitions are included. Likewise a Nielsen replacement a'=a b^m must have matrix image A B^m in any table containing the defining paths and their second anchors.

More abstractly, adjoining truly independent commutator pairs with relators [A_i,B_i]=h_i, where h_i already belong to the base group, does not pin new base traces: every complex determinant-one representation of the base extends locally by solving each commutator equation (the explicit construction in §3, and scalar cases directly). Hence fresh independent commutator polygons can model perfectness decompositions but cannot by themselves impose arbitrary additional relators that pin a base character.

The exact open issue is a compatible assignment on the reused-generator paths after all these definitions are enforced. No argument shows these cycles admit the independent local polygon choices. Dropping their definitions would solve a different finite presentation, not the actual pinning table of H.
