# Scalar compatibility: finite relation tests, local fibers, and escaping Weyl conjugators

Continuation of the Chabauty frame and scalar compatibility note
`springer-1979-agent-literature4-chabauty-root-frame.md`.
Conditional full-commensurator B=G//L, G=PSL₂(Q), V compact open,
q_S:B→∏_{p∈S}PSL₂(Q_p), S nonempty, W=V∩ker q_S infinite rank.
The earlier large-arithmetic-stage density theorem holds. No
centrality or linearity of W is assumed.

## 1. The full root normalizer cannot be compactly generated or cocompact

N=N_B(U) has a continuous scalar homomorphism to discrete Q×:
evaluate conjugation at E(1), using U closed discrete, uniquely
additively Q. The image contains all rational squares via the
rational diagonals diag(t,t⁻¹). Since every finitely generated
subgroup of Q× has prime valuations supported on a finite set,
this image is not finitely generated. A compactly generated
locally compact group has finitely generated discrete continuous
images; thus N is not compactly generated.

A closed cocompact subgroup of a compactly generated locally
compact group is compactly generated (e.g. via the Cayley–Abels
graph/Milnor–Schwarz lemma). Hence N is not cocompact. In
particular the actual conjugation orbit B·U in the compact
Chabauty hull Y is NOT closed: if it were all Y, the continuous
transitive action of lcsc B on compact Hausdorff Y has an open
orbit map by the Baire compact-neighborhood proof already given.
Then B/N would be compact, contradiction. The hull contains
non-conjugate limit subgroups as well as the uncountable
conjugacy orbit; it is not a compact homogeneous root boundary.

## 2. Infinite local-boundary fibers are forced by the invisible compact kernel

The local projection of U has dense image in the product of the
local upper root groups (weak approximation for the additive
rationals). Thus q_S(N_B(U)) normalizes each corresponding local
root, giving a continuous map, for the homogeneous quotient topology,
   B/N_B(U) → ∏_{p∈S} P¹(Q_p).
On the Chabauty orbit of compact V this is continuous too:
V/(V∩N_B(U)) is compact, maps homeomorphically onto V·U, and
the local map descends from V. It is surjective on local projective
points because q_S(V)=∏ PSL₂(Z_p), each factor transitive
on its projective line.

W is compact normal in V and moves points only inside a fiber.
Its orbit of U is infinite. Indeed, if W∩N_B(U) had finite
index in W, it would be open (closed finite-index subgroup).
Every element there centralizes U, because its scalar action
on U would have to be identity upon projecting to any p∈S
(where U injects). Choose l∈L moving U: the rational point
stabilizer P intersects L trivially, since P elements are
unipotent or rational split semisimple, both excluded in L.
Normality of W in V gives another open subgroup
W∩N_B(lUl⁻¹) centralizing lUl⁻¹. Their intersection is open
in W and centralizes two distinct rational root groups,
hence G, hence B. But V∩Z(B)=1 in the faithful Schlichting
action (a central element of V belongs to the core of V).
Therefore W would be discrete compact, i.e. finite, a
contradiction.

The W-orbit of U is an infinite compact homogeneous space,
so uncountable (no isolated points, Baire). By normality of
W and transitivity of V on its orbit, each local-projective
fiber in V·U contains an uncountable W-orbit. Such fibers
contain at most one rational root, since its local line
determines its rational line. In particular the retained
finite-place local geometry can NEVER recover the root
Chabauty orbit injectively while the invisible W is present.
This conclusion is for the original faithful B, without
assuming infinite rank survives a radical quotient.

## 3. The scalar is pinned by the visible local coefficient

For X_β as in the earlier note (φ:G→B fixes U pointwise and
φ(F(t))=gF(β t)g⁻¹), compose with q_p for p∈S. The image
of rational U is dense in U_p and nontrivial. The image
of F must have a distinct local root line (otherwise a
nontrivial simple G maps to an abelian group). Choose the
unique local upper root element a moving the local lower
root to that image line. Conjugating the map by a⁻¹ fixes
rational U and scales rational F via a local scalar equal
to the scale of a⁻¹ q_p(g) on F_p times β. The Weyl relation
forces that scalar to be 1: its image must swap the two
local root groups (by density of the rational subgroups),
so its diagonal entries vanish. Hence
     (q_p(g)̃₂₂)⁻² = β for every p∈S.
Equivalently the scale β agrees in all the retained local
fields with their continuous opposite-big-cell coefficient.
In particular local-field continuity allows β_n→1
simultaneously p-adically while β_n escapes every finite
subset of rational numbers. Rational discreteness of the
root groups does not make this coefficient discrete.

## 4. Just two finite relations already pin the rational scalar fiber

Define h=g F(-β) g⁻¹ and M=E(1) h E(1) in B. Consider the set
Y_β given by the TWO equations
      M E(1) M⁻¹ = h,       M²=1 (projectively).
This is closed and contains X_β.

For rational g with determinant-one lift [[a,b],[c,d]],
h has trace +2 lift I−β [[bd,-b²],[d²,-bd]].
The lower-left entry of M is −β d². The lower-left entry
of the trace +2 lift of M E(1) M⁻¹ is the negative square
of the lower-left entry of M. Comparing with h gives
      −β² d⁴=−β d².
There is no sign ambiguity in this equality: both unipotent
lifts have trace +2. If d≠0, it forces β d²=1. If d=0,
h=E(β b²), the first equation gives h=E(1) (M is upper
unipotent and commutes with E(1)), then M=E(3) and violates
the second equation. Thus β d²=1 necessarily.

Conversely β d²=1 gives the unique opposite big-cell
factorization g=E(x) diag(t,t⁻¹) F(y), with t=d⁻¹ and β=t².
Then
  h=E(x)F(-1)E(-x),  M=E(x) w E(-x),
where w=E(1)F(-1)E(1) is the rational Weyl involution.
Both equations hold. Consequently Y_β∩G=X_β∩G exactly,
either empty or a closed discrete rational pair translate
U d_β F. Every Y_β is therefore nowhere dense. The same
matrix calculation after q_p holds over Q_p, so if g
lies in Y_β then its retained (2,2) coefficient pins β
as in §3. Since S≠∅, the Y_β are pairwise disjoint even
in B. Their union contains the dense rational opposite
big cell and is a dense meagre subset. Thus reducing
compatibility to FINITELY MANY relation tests per scalar
does not yield an open scalar stratum by Baire: the
parameter still ranges over a countable dense meagre union.

## 5. Escaping Weyl involutions along convergent rational frames

For a rational big-cell sequence g_n→1 with factorization
g_n=E(x_n) d(t_n) F(y_n), put β_n=t_n².
The involution implementing the rational solution of §4 is
M_n=E(x_n)wE(-x_n). It swaps U with g_n Fg_n⁻¹
(as a statement on root groups). Nevertheless it can
escape every compact set: M_n w⁻¹ is exactly a product
of one upper and one lower root with parameters ±x_n.
This pair product is closed discrete and proper in its
parameters. Choose g_n approaching 1 with x_n escaping
by excluding a finite increasing collection of rational
Borel translates at each stage. Such translates are closed
discrete; alternatively the rational dense neighborhood and
algebraic finite-avoidance argument gives the same result.
Then M_n escapes every compact subset while swapping two
root groups converging to the original pair U,F. In
particular one cannot obtain compactness of the rational
Weyl/µ conjugator merely from convergence of the two root
groups, even with the order-two relation imposed.

These results identify concrete necessary pathologies of B:
noncompactly generated root normalizer, uncountable fibers
over visible projective boundary, dense meagre finite
relation loci, and escaping involutions. No theorem making
one of these impossible in this specific compact-open
completion has been located. In particular they neither
justify replacing the Chabauty hull by a locally compact
topological Moufang set nor imply that H contains a
nonidentity unipotent. Springer 19.79 remains unresolved.
