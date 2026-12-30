# Actual Springer group: exact finite-stage cohomology test and limits of tree-index dimension estimates

No full rational commensurator assumption in this note. Let H be
a countable hypothetical rational Springer image with the unique
irreducible characters, no finite quotient and no nonidentity
unipotent. The new topology2 sufficient criterion uses an even
symmetric power V and W=so(1⊕V): a nonzero first-order tangent
space exceeding dim H²(H,W)<∞ would produce nontrivial deformations
in the classical group and contradict uniqueness. Here are precise
homological reductions and obstacles to the needed dimension bound.

## 1. Exact stage intersection for every finite-dimensional coefficient module

Work over C, let M be any finite-dimensional H-module, and write
M* for its contragredient. Choose an ascending exhaustion
K₁≤K₂≤… of H by finitely generated subgroups. Group bar chains
commute with this directed union, so
 H_j(H,M*) = colim_i H_j(K_i,M*).
The linear dual of the chain complex with M* coefficients identifies
with the cochain complex with M coefficients (finite-dimensional
M, contragredient action). Over a field linear duality is exact,
giving the natural identification
 H^j(H,M) = Hom_C(H_j(H,M*),C).

For each fixed i, the image of restriction H^j(H,M)→H^j(K_i,M)
is EXACTLY
   ⋂_{m≥i} im(H^j(K_m,M)→H^j(K_i,M)).
Indeed the kernel of H_j(K_i,M*)→colim H_j(K_m,M*)
is the union of the later-stage kernels. A functional on
H_j(K_i,M*) restricts from the colimit if and only if it
annihilates that union, by extension of linear functionals
from a subspace. Annihilation of the union is precisely
membership in all the displayed images. No finite-presentation
or Mittag-Leffler assumption is needed. If H^j(K_i,M) is
finite dimensional (always in degree one for fg K_i; in
degree two under FP2), the descending image sequence stabilizes.

Since H is countable, each bar chain space over C with M*
coefficients has at most countable dimension. Thus each
H_j(H,M*) has at most countable dimension, and its dual
H^j(H,M) is either finite dimensional or has dimension
continuum. For the latter assertion, an infinite countable
basis gives dual C^N, which has dimension continuum: the
sequences (1,z,z²,…) for distinct complex z are linearly
independent by Vandermonde, and cardinality is continuum.
Thus the topology2 dimension criterion becomes exactly
the inequality of homological ranks
   rank H₁(H,V*) > rank H₂(H,W*)   with finite right rank.
If the left rank is countably infinite and the right finite,
the cohomological inequality follows automatically.
If the right rank is infinite, both corresponding infinite
cohomology dimensions are continuum, and this dimension
comparison cannot separate them.

In particular, for each i the rank of the surviving degree-j
classes from K_i equals the dimension of the stage restriction
intersection above. The global rank is the supremum of those
surviving stage ranks (the images exhaust the direct limit).
One may certify the desired inequality by a finite surviving
degree-one family larger than a uniform bound on surviving
degree-two ranks, or by arbitrarily large surviving degree-one
families and any finite degree-two bound. None is currently
established for these coefficients.

## 2. Finite-rank tree amalgam gives the wrong dimension sign

In the single-prime case, the dense projection to PSL₂(Q_p)
gives a type-preserving tree action whose quotient is an edge,
with vertex and edge stabilizers A,B,C and finite indices
i=[A:C], j=[B:C] (both p+1 for the full local pattern).
For this calculation assume the stabilizers are free of finite
rank, and Zariski dense, so M^A=M^B=M^C=0 for a nontrivial simple
algebraic coefficient M. They have no higher cohomology.
The Mayer–Vietoris sequence becomes
  0 → H¹(H,M) → H¹(A,M)⊕H¹(B,M)
    → H¹(C,M) → H²(H,M) → 0.
For a free group of rank r with no M-invariants,
dim H¹=(r−1)dim M by the cellular resolution of its rose.
Schreier's formula gives r_C−1=i(r_A−1)=j(r_B−1).
Hence
 dim H¹(H,M)−dim H²(H,M)
 = (r_C−1)dim M (1/i+1/j−1) ≤ 0
when i,j≥2. This is stated only for free stabilizers;
for virtually free stabilizers with torsion, dimensions of
invariants under the finite vertex groups enter the twisted
Euler characteristic, and ordinary index scaling alone does
not suffice. For even V, W contains the
cross-block module V as a direct summand, so in this
finite-rank model dim H²(H,W)≥dim H²(H,V)≥dim H¹(H,V).
Thus the suggested sufficient criterion does NOT hold in this
standard finite-rank tree model. This is not the actual
infinitely generated H, whose relevant real-discrete cores
can have infinite rank.

## 3. Infinite-rank warning: no formal Schreier-density dimension calculation

The finite rank computation cannot be extrapolated by treating
countably infinite vector spaces as if their "density" were
controlled by the finite subgroup indices. Here is an exact
abstract countermodel.

Let A=F(a,x₁,x₂,…) be the free group of countably infinite rank.
For any i≥2 let C=ker(A→C_i, a↦1 mod i, x_n↦0).
Schreier generators are a^i and a^j x_n a^(-j)
(0≤j<i,n≥1). By Nielsen basis changes replace each j≥1
generator by a^j x_n a^(-j)x_n⁻¹, retaining a^i and x_n.
On complex abelianization C has a direct-sum basis split into
a countably infinite good block (a^i,x_n), whose images form
a basis of A_ab⊗C, and a countably infinite kernel block
(the remaining modified generators).

Take B a copy of A. Glue C to B by its existing embedding
precomposed with a free-basis permutation interchanging these
two blocks by a bijection. In the Mayer–Vietoris homology
sequence of J=A*_C B, the map
 H₁(C,C) → H₁(A,C)⊕H₁(B,C)
is an isomorphism: the first component identifies the good
block and kills the other; the second identifies the kernel
block and kills the good block (the possible conventional
minus sign is harmless). Since all three groups are free
and H₀(C)→H₀(A)⊕H₀(B) is injective,
       H₁(J,C)=H₂(J,C)=0.
Thus even tree amalgams with arbitrarily large equal finite
indices can have no degree-two trivial-coefficient cohomology
in infinite rank. J is NOT a rational linear or Springer
group (it even maps onto C_i by killing B). This countermodel
only shows that a formal infinite-rank index/dimension
argument is invalid; geometric constraints on the actual
rational embeddings could still force a different outcome.

## 4. Primary literature audit, exact limitation

- Alexander Margolis, *Groups of cohomological codimension
  one* ([arXiv:1908.08826](https://arxiv.org/abs/1908.08826),
  [published paper](https://aif.centre-mersenne.org/articles/10.5802/aif.3766/)),
  derives graph-of-groups splittings from commensurated VFP
  subgroups of VFP groups with virtual cohomological
  codimension one, and related duality results. The VFP
  hypotheses do not hold for the entire infinitely generated
  H; real-discrete infinite-rank cores also do not satisfy
  them. A splitting is already available from the local
  tree action and would not itself give the rank inequality.
- Creutz/Shalom reduced-cohomology superrigidity concerns
  unitary modules and integrable irreducible lattices, or
  reduced cohomology of dense finitely generated subgroups
  in tdlc groups; the finite-dimensional symmetric powers
  of the natural rational representation are nonunitary
  on dense real H. H is not a lattice in the generally
  considered mixed product. No such theorem gives the
  desired ordinary first/second cohomology bounds.
- Borel–Wallach automorphic cohomology and L² multiplicity
  theorems require lattice/automorphic hypotheses for their
  finite-dimensional ordinary cohomology conclusions.
  A discrete infinite-covolume mixed-product H cannot be
  substituted directly. Discrete-series cohomology classes
  also need not inject into ordinary cohomology in infinite
  volume without a separate argument.
- Bieri–Eckmann finite-type duality and rational cd theorems
  constrain cohomological dimension for all modules, not
  the specific finite-dimensional coefficients V,W. Nonzero
  H² for some unrestricted module does not give nonzero
  H² for these symmetric powers; nor does cd≥2 show H²(V)
  finite.

No theorem was located proving the required surviving-rank
inequality for the actual H. The exact finite-stage criterion
in §1 is available even without finite presentation, and
the two index calculations identify why ordinary
Mayer–Vietoris plus density alone cannot settle it.
Springer 19.79 remains unresolved.
