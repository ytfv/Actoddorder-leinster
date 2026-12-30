# Chabauty root-family and exact recoverable frame topology

Conditional full-commensurator branch. Let G=PSL₂(Q) dense in the
nondiscrete locally compact tdlc Schlichting completion B, let V₀ be
the compact open subgroup with V₀∩G=L=H_S NIU, and let U_x be the
rational root at x∈P¹(Q). All rational root groups are closed
discrete, each rational Borel P_x is closed discrete, and each
identity neighborhood in G is Zariski dense. We use U=E(Q),
F=F(Q), and W=E(1)FE(-1). For the injective frame assertions,
take the centerless tame quotient if necessary (the previous
reduction preserves closed discrete rational roots). The uniform
limit assertions below are for the original B, since they use
the fixed root-free compact open V₀.

## 1. Uniformly discrete torsion-free Chabauty hull

For every g∈G, gUg⁻¹∩V₀={1} by NIU of L. This holds for every
b∈B, because if b u b⁻¹∈V₀ for u≠1, openness of V₀ and density
give g u g⁻¹∈V₀ for some rational g, contradiction.

Let Y be the Chabauty closure of the rational conjugates of U;
equivalently of all B-conjugates, by continuity and density.
For any H∈Y, H∩V₀={1}: otherwise k≠1 in that intersection
would be approximated by elements k_i in the approaching conjugate
roots, eventually in V₀, which forces k_i=1. Thus every H∈Y
is uniformly discrete with the SAME V₀, and is abelian by
closedness of the commutator equation.

Moreover every H∈Y is torsion free. If k∈H has k^m=1, take
k_i in approaching roots with k_i→k. Then k_i^m→1 and eventually
k_i^m∈V₀, so k_i^m=1. The approximating roots are torsion free
and hence k_i=1 eventually, giving k=1. In particular any compact
H∈Y must be trivial, and no nonidentity element of H is periodic
in B (its cyclic closure would be a compact subgroup of the
closed discrete group H).

Compact subsets of B meet any H∈Y in a uniformly bounded number
of points: cover the compact subset by finitely many left cosets
of V₀; each such coset contains at most one element of H. The
same is true for conjugate compact open subgroups by invariance
of Y. We do NOT infer divisibility of H: roots of approximating
elements may escape; nor do we infer rank one (rational dependence
relations may have unbounded exponents). A nontrivial URS in Y
would be amenable, torsion free and uniformly discrete, but no
invariant probability or theorem forcing it into the amenable
radical is established. The compact-URS theorem cannot apply
to these noncompact discrete subgroups.

## 2. The line topology is nondiscrete although the root topology is discrete

Let R={U_x:x∈P¹(Q)}⊂Sub(B), with its induced Chabauty topology.
For each x choose nonidentity rational g_i→1 not in P_x.
This is possible since P_x is closed discrete and G nondiscrete.
Then g_i U_x g_i⁻¹→U_x, with different root lines. They can be
chosen distinct: a fixed other root preimage under conjugation
is one coset of P_x, closed discrete, and cannot accumulate at 1.
Thus R has no isolated points. Since R is countable, it is
meagre in itself; its compact closure Y has no isolated point
(every isolated point of a closure belongs to its dense subset).
In particular Y is uncountable.

The algebraic Moufang chart U_x→R\{U_x} (action on another
rational root) is a bijection and continuous from discrete U_x,
but its inverse is not continuous: the target is crowded.
This is precisely why a topological Moufang set cannot be
declared from the induced Chabauty topology.

More generally N_B(U_x) is closed and N_B(U_x)∩G=P_x, so it is
not open. The homogeneous quotient B/N_B(U_x) is uncountable:
a countable cover of the lc B by closed translates of the
normalizer would give it interior by Baire. The actual B-conjugacy
orbit is in bijection with that quotient (continuous orbit map;
not assumed a homeomorphism onto its Chabauty subspace).
Hence the same countable U_x cannot act transitively on the
complement of its point in the actual B-orbit, much less in Y.
Also there can be no continuous B-action extending the rational
G-action on ANY Hausdorff topology of the same countable set
P¹(Q). Such an action would be transitive already under G, and
a closed countable-index point stabilizer in B would be open.
Its intersection with G would be P_x, contradicting discreteness
of P_x in nondiscrete G.

A Moufang set requires sharp transitivity of each root group on
the complement of its fixed point. Caprace–De Medts
([arXiv:1201.3734](https://arxiv.org/abs/1201.3734)) classify
boundary-Moufang locally finite tree actions with torsion-free
root groups, but their hypotheses require a genuine tree boundary
action with the Moufang structure (or the appropriate closed
contraction groups). Neither is supplied by the Chabauty hull.
In our case root groups are closed discrete, and the usual
rational little projective group is dense rather than a
topologically completed rank-one structure.

## 3. Pair and triple normalizer, compact frame topology

If b∈B normalizes both U and F, it acts on each discrete additive
Q by multiplication by a rational scalar a,b'∈Q×. The image
of the Weyl element E(1)F(-1)E(1) must swap U and F, since
its original conjugation does and the pair is normalized.
Its rational image is E(a)F(-b')E(a); its diagonal entries
are 1-ab', so the swapping condition forces ab'=1.
Thus on G=<U,F> conjugation is exactly the automorphism given
by diag(a,1) in PGL₂(Q). Conversely the kernel of a on
the pair stabilizer centralizes U and F, hence dense G and all B.
In the centerless tame quotient it is trivial. The scalar
homomorphism is continuous into discrete Q×, by evaluation at
E(1) in closed discrete U. Its compact-subgroup image has order
at most two (±1). Normalizing the third root W at line 1 forces
a=1, since diag(a,1) preserves that line only if a=1.

Therefore the simultaneous frame map
   b ↦ (bUb⁻¹,bFb⁻¹,bWb⁻¹)
is continuous and injective in centerless B. On every compact
subset C⊂B (in particular any compact open subgroup) it is a
homeomorphism onto its image, by compact-to-Hausdorff. Thus
within a compact set, convergence of these three Chabauty
coordinates really does recover the original topology of B.
For the pair alone the compact subgroup stabilizer has order
at most two. Globally the injective orbit map need not be
proper or a homeomorphism to its image; no local-closedness
theorem is available.

If U_i→U in the uniformly discrete family, choose u_i∈U_i
with u_i→E(1). For any fixed t=a/m∈Q, m>0, choose v_i∈U_i
tending to E(t). Then v_i^m u_i^{-a}→1, within U_i, and so
eventually equals 1 by uniform V₀-trivial intersections.
Unique divisibility identifies v_i=u_i^t eventually. In a
metrizable setting this proves pointwise convergence of the
normalized rational root embeddings t↦u_i^t to E(t).
This recovers the additive rational coordinates along a
Chabauty-convergent root sequence. It does not identify the
relative scalar between two independent converging root families,
or justify continuity of the reciprocal parameter in the
Moufang µ-map. The exact equation lies across two distinct
moving root groups, where uniform discreteness gives no
relation from convergence alone.

## 4. Incidence of rational copies inside the full orbit

For b∈B write R_b=bRb⁻¹. If two such copies have TWO distinct
common points, they are equal. The two root groups generating
those points generate each of the corresponding dense groups
bGb⁻¹ and cGc⁻¹ (any two distinct rational roots generate G).
Thus b⁻¹c normalizes G. It also conjugates a rational root to
a rational root (one of the common points gives this), hence
preserves the full rational conjugacy class R. Therefore
R_b=R_c. Distinct rational Moufang copies in the full orbit
have at most one point in common. Within each one the usual
rational projective structure, cross-ratios and root
transitivity are defined by conjugating the rational structure.

There is no given cross-ratio between arbitrary points of the
full orbit lying in different copies, and it is not proved
that every pair lies in a common rational copy. Treating
the whole Chabauty orbit as one rank-one Moufang boundary with
the old roots is false by §2. A theorem supplying a compatible
larger root group or proper simultaneous frame map would be
additional substance, not a consequence of the rational
relations already checked.

No proof of the tame SW7.7 gap or Springer 19.79 follows.

## 5. The full conjugacy orbit cannot even be doubly transitive

Write C_U=C_B(U), C_F=C_B(F), N_U=N_B(U), N_F=N_B(F).
Here the rational centralizer identity C_G(U)=U, C_G(F)=F
follows from direct matrix multiplication.

**Exact product intersection:** C_U C_F∩G=UF. If g=c d∈G with
c∈C_U,d∈C_F, then cUc⁻¹=U, cFc⁻¹=gFg⁻¹ are distinct rational
root groups. They generate G, so c normalizes G. Choose the
unique u∈U moving F to gFg⁻¹ in the rational Moufang action.
Then u⁻¹c normalizes both U,F and centralizes U; the pair-normalizer
scalar calculation in §3 shows it centralizes G. Thus u⁻¹c lies
in Z(B); in the centerless case it is 1, and in general the central
factor can be absorbed into d. Consequently u⁻¹g is rational and
centralizes F, hence belongs to F. The converse inclusion is clear.

C_U C_F cannot have interior: translate any interior point c d
on left by c⁻¹ and right by d⁻¹, yielding an open identity
neighborhood inside the product. Its rational intersection would
be contained in UF, closed discrete by the two-root properness
theorem, impossible in nondiscrete G.

In fact N_U N_F also has empty interior. Otherwise it is open
(the same left/right argument). The lcsc group N_U×N_F acts
continuously transitively on that open lc subset by left and
inverse-right multiplication. Its orbit map is open by the
standard Baire open mapping argument: a small compact identity
neighborhood C with C⁻¹C inside any prescribed neighborhood
has countably many translates covering the acting group; their
compact orbit images cover the Baire target, so one has
interior, whence the image of C⁻¹C is a neighborhood at the
basepoint. The centralizers are open in their respective
normalizers, since the scalar action on discrete Q is continuous
into discrete Q×. Openness of the orbit map makes C_U C_F
an identity neighborhood, contradiction. Since the normalizers
are σ-compact, their product is a countable union of compact
sets with empty interior, hence meagre in B.

Let w∈G interchange U,F. The N_U-orbit of F in the full root
orbit has inverse image N_U w N_U under the orbit map
b↦bUb⁻¹; right translating by w⁻¹ gives N_U N_F. It is NOT open.
If B acted doubly transitively on the full root orbit, this
orbit of F would be the complement of U, whose inverse image
B\N_U is open. Contradiction. Thus not only sharp transitivity
by the old rational root groups but also ordinary double
transitivity of the completed group on its actual root orbit
fails.

## 6. Generic pairs do not share even a rational Moufang copy

The points sharing some rational copy R_b with U are exactly
{U}∪N_U·F. Indeed if U∈bR, replace b by b r∈N_U for suitable
r∈G. Every other point in R is in U·F by rational root
transitivity, and U≤N_U.

This set is meagre in the entire compact Chabauty hull Y:
N_U·F is σ-compact, and any compact piece with nonempty
interior in Y would pull back under the B-orbit map to an
open nonempty subset of N_U w N_U, ruled out in §5.
The singleton U has no interior by §2. The same reasoning
works in the homogeneous quotient B/N_U with its quotient
topology, without asserting it equals the Chabauty topology.

The ordered distinct pairs of points in any common rational
copy form exactly B·(U,F), since the rational action is
doubly transitive. This orbit is σ-compact and has empty
interior in Y×Y: translate a putative interior point to
(U,F), then slice the open product neighborhood at U,
contradicting the preceding result. Thus it is meagre.
Generic pairs of points in the compact hull do not even have
common rational Moufang coordinates.

## 7. Closed relation-compatibility loci

There is a stronger closed nowhere-dense obstruction than
the centralizer product itself. For β∈Q× let X_β consist of
g∈B for which there exists an abstract homomorphism
φ:G→B satisfying
  φ(E(t))=E(t), φ(F(t))=gF(βt)g⁻¹ for every t∈Q.
Since G is generated by U,F, this is exactly the intersection
of all relation equalities obtained by substituting these
images for the rational root generators; each relation is
a continuous word equation in g. Thus X_β is closed.

For rational g∈X_β, φ has rational image and is nontrivial
(simple G implies injective). Its root images must be distinct
(same root would give abelian image) and generate G; hence
φ is an automorphism. Choose the unique u∈U sending F to
gFg⁻¹. Ad(u⁻¹)φ preserves the pair and fixes U pointwise.
The same Weyl calculation as in §3 (it uses only the
automorphism, not innerness) forces both root scalars to be 1.
Thus φ=Ad(u). It follows that u⁻¹g normalizes F and its
action on F is multiplication by β⁻¹. A rational element
normalizing F scales it by a rational square, so if β⁻¹ is
not a square then X_β∩G is empty. Otherwise choose one fixed
rational diagonal d_β giving that scale on F. Then
u⁻¹g=d_β f for f∈F, and conversely every such u d_β f
gives the requisite homomorphism. In symbols,
  X_β∩G = U d_β F  if β⁻¹ is a rational square,
  X_β∩G = ∅        otherwise.
The nonempty case is a translate of UF, closed discrete.
Thus every X_β is nowhere dense (interior would force an
open set of rational points inside a discrete subset).
For β=1 this also proves closure(C_U C_F) is nowhere dense,
since the centralizer product is in X_1.

The union over all rational β is meagre. Consequently generic
relative conjugators in B cannot even parameterize the two
old rational Q root groups compatibly with ALL abstract
SL₂(Q) relations, allowing an arbitrary rational rescaling
between their coordinate identifications. This is an exact
algebraic/topological obstruction to making the old root
groups into one global completed rank-one object. It does
not exclude a wholly different boundary with larger root
groups and nonrational parameters, and does not make B
discrete or settle the NIU conjecture.

The loci X_β are pairwise disjoint even for nonrational g:
two such maps have the same image subgroup <U,gFg⁻¹>
and are injective, so composing one inverse with the other
gives an automorphism of G fixing U pointwise and scaling F
by β₂/β₁. The Weyl condition forces that ratio to be 1.
The union X=⋃_β X_β is therefore a well-defined locus of
relative rational scalar compatibility. It is DENSE as well
as MEAGRE: the rational opposite big cell U D F (D the
rational diagonal group) lies in X by the explicit formula
for X_β∩G. Its rational complement consists of g mapping F
to U, a translate of the rational Borel P, closed discrete
in B. Thus X cannot itself be closed, by Baire.

For rational g in this big cell, the scalar β is (g̃₂₂)⁻²,
independent of the sign of lift. A sequence of nonidentity
rational g_n→1 can be chosen with g_n in the big cell but
outside UF (both exceptions closed discrete). Then its β_n
necessarily escapes every finite set of Q×: a subsequence
with fixed β≠1 would imply 1∈X_β by closedness, contradicting
1∈X_1 and pairwise disjointness; β=1 was already excluded.
This is an exact breakdown of relative scalar compatibility
in a convergent frame sequence, not a failure of the additive
coordinate recovery in §3. The frame topology therefore
does not itself supply continuity of the rational torus
scale or the inversion/reciprocal operation of the Moufang set.
