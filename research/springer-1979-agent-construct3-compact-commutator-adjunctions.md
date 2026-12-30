# Compact-real density beyond root towers

## 1. Relative commutator adjunction theorem

Let L be finitely generated and D a geometric irreducible component of Hom(L,SL₂(C)) on which SU(2)-valued representations are Zariski dense. Set
    P = <L,x,y | [x,y]=w>,    w∈L arbitrary.
Restrict D to the open locus tr(w)^2−4≠0, assumed nonempty. Then the inverse image of this open under restriction Hom(P,SL₂)→Hom(L,SL₂) is irreducible, and its SU(2)-valued representations are Zariski dense.

In particular arbitrary finite sequences of mixed root adjunctions, free-generator steps, and relative commutator adjunctions transfer compact density through every component containing a natural representation for which the targets have distinct eigenvalues. The root-target hypotheses from the previous note are unchanged; no rational homology condition is needed.

### A. Geometry of the commutator fiber

Fix C∈SL₂(C) with tr(C)^2≠4. Let F_C={(A,B): ABA⁻¹B⁻¹=C}. Conjugate C to diag(λ,λ⁻¹), λ≠±1. The equation is equivalent to A B A⁻¹=CB.

Writing B=[[b,c],[d,e]], equality of traces gives e=λ b, and determinant gives λ b²−cd=1. This defines a smooth irreducible affine surface Q: smooth because the three partial derivatives cannot all vanish on it, irreducible because cd=λb²−1 defines a primitive irreducible polynomial linear in d over C[b,c]. Neither B nor CB can be central: otherwise equality of their traces would imply tr(C)=±2. Matrices B and CB with their same trace and neither central are conjugate in SL₂(C), including when their eigenvalues repeat.

Over the open Q° where tr(B)^2≠4, the choices of A form a torsor for the centralizer torus of B. This is a smooth family with irreducible one-dimensional fibers (after the étale eigenvalue cover, the eigenspaces can be framed locally and the centralizer is G_m). Its base is irreducible; a smooth open morphism with irreducible fibers over such a base has irreducible total space. To justify: any irreducible component must dominate the base since a nonempty open part maps to nonempty open; distinct components dominating the base would give distinct generic-fiber components. Thus the part of F_C over Q° is irreducible of dimension three.

The complementary subvariety where tr(B)=±2 has dimension at most two, since each such level in Q has dimension one (trace=(1+λ)b, λ≠−1) and centralizers of noncentral SL₂ matrices have dimension one. Every component of F_C has dimension at least three by the fiber dimension bound for a morphism SL₂²→SL₂ of dimensions 6→3, or the local three equations of a point in the smooth target. Hence no additional component is contained in the complement. The whole F_C is irreducible of dimension three.

### B. Smoothness

The differential of the commutator map f(A,B)=ABA⁻¹B⁻¹, in right-translated Lie-algebra coordinates, sends X,Y∈sl₂ to
    (1−Ad_{ABA⁻¹})X + (Ad_A−Ad_f)Y.
If Z∈sl₂ is trace-orthogonal to its image, then Z commutes with ABA⁻¹ and with f A⁻¹. Since f A⁻¹=(ABA⁻¹)(AB)⁻¹, Z commutes with AB, and then with A and B. If f≠I, the matrices A and B do not commute. The centralizer algebra of a nonzero traceless 2×2 matrix is commutative, so the only such Z is zero. The trace pairing on sl₂ in characteristic zero is nondegenerate; the differential is surjective. Thus the commutator morphism is smooth over the distinct-eigenvalue target locus (indeed over all C≠I).

### C. Compact points in every regular semisimple fiber

For C∈SU(2) with distinct eigenvalues, conjugate by a unitary determinant-one matrix to diag(λ,λ⁻¹). Take
    A=[[0,1],[-1,0]],    B=diag(t,t⁻¹),   t⁻²=λ, |t|=1.
Then [A,B]=C and A,B∈SU(2). At every such compact solution the real differential of the restricted commutator SU(2)²→SU(2) is surjective: its complexification is the surjective complex differential in B. The compact level set thus has a real-analytic manifold of real dimension three near that solution, and its tangent complexifies to the complex tangent of the smooth complex fiber. This is a maximally totally real submanifold of a complex dimension-three manifold; its complexification/holomorphic uniqueness principle implies it is Zariski dense in the irreducible complex fiber. More explicitly, local real analytic coordinates extend to local holomorphic coordinates by the nonsingular complex implicit function theorem, so a regular function vanishing on the compact neighborhood vanishes on a complex neighborhood and then on the full irreducible fiber.

### D. Pullback to the preceding component

The relative scheme over the open of D is the pullback of the smooth commutator morphism by evaluation of w. Therefore its projection is smooth, surjective, and has geometrically irreducible fibers F_C, hence its total space is irreducible by the same smooth-open argument. Given any nonempty open of that total space, its image is nonempty open of D. Choose a compact base point in the image by density. The nonempty open in the corresponding fiber meets its compact points by C. This proves the claimed density in the relative scheme. In a sequence from a free group the open stage schemes are smooth, so different components are disjoint and no component ambiguity occurs on the target opens. Taking closures gives density on the full components through the natural regular-target point. ∎

## 2. Consequences for non-power graph-of-groups embeddings

The above operation, together with the arbitrary mixed root-adjunction theorem, covers finite trees of free groups in which, after choosing a root vertex and free bases at child vertices, each edge basis element maps into the child as one of:
- a power of one free basis member;
- a commutator of two free basis members;
- a product of powers and/or commutators using disjoint basis members, with at least one final root or commutator block.

Require distinct edge basis elements to use disjoint blocks of the child's free basis; the parent images may be arbitrary words, including previous root and commutator generators. For a product block equation, add all but one of the constituent generators first as free, and solve the remaining root/commutator equation with modified target in the preceding group. Any unused free basis members are introduced freely. Each nontrivial final block of a faithful free child vertex NIU image has infinite order and hence distinct eigenvalues. This gives finite towers of the allowed operations even for nonabelian edges and for edge embeddings not given by powers.

A related broad class is attaching a compact orientable surface of genus ≥1 with boundary curves glued to arbitrary elements of the previous group (allow independent stable letters for additional boundary identifications). The surface relation is a product of handle commutators equal to a product of conjugated boundary targets. Adjoin all boundary-conjugation letters and all handle pairs but one freely, then solve the last commutator equation. Nonorientable surface attachments with a square block similarly use the root construction. Genus-zero attachments without handle or square blocks are not covered.

The pinning contradiction from the previous compact root-tower note applies unchanged: choose h∈H with |tr(h)|>2 and a finite pinning core K₀, then any compatible finite truncation P→K≥K₀ with regular-target root/commutator structure supplies a compact representation evaluating to a K representation, contradicting the pinned hyperbolic trace. Thus cofinal such non-power truncations are excluded.

## 3. Trace-equivalent conjugacy adjunctions

A further operation that preserves compact density under a checkable hypothesis is adjoining a conjugator
    P=<L,t | t u t⁻¹=v>.
Suppose tr(u)=tr(v) identically on the chosen preceding component D, and both matrices have distinct eigenvalues on a nonempty open. Over this open every pair is conjugate and choices of t are a torsor under the torus centralizer of u. The projection is smooth with irreducible fibers. For compact base representations, u and v have the same unitary eigenvalues and are conjugate by an SU(2) matrix. The compact solutions for t form a circle coset Zariski dense in the complex torus coset. The same fiberwise argument proves dense compact points on the extended component. This covers HNN relations identifying trace-equivalent words, not just conjugate words.

There is a nonabelian version: if two embedded edge representations are absolutely irreducible on an open and their characters agree identically on D for every edge word, the choices of t are a torsor for {±I}, finite étale. At a compact base point every determinant-one conjugator is unitary: t* t commutes with the irreducible unitary source image, so equals a positive scalar matrix by Schur, and determinant one makes that scalar 1. Thus compact density transfers on every branch. The identity of traces on D is essential; generally an HNN edge equation restricts the base to a proper compatibility subvariety, on which compact points of D need not remain dense.

## 4. Why Borel dominance alone does not suffice

For a general relative word relation W(x₁,...,x_k)=w, it is enough that the word morphism on the appropriate target open be smooth with geometrically irreducible fibers and that for every compact target in that open the compact fiber have a smooth compact point. Then the proof in §1 applies verbatim. Finite étale maps with all roots over compact points compact also suffice (the root theorem). But a general word map's complex dominance alone proves none of the required compact-fiber condition.

Concrete abstract countermodel: the almost-law results of Elkasapy–Thom (see [Klyachko–Thom, arXiv:1509.01376, introduction](https://arxiv.org/pdf/1509.01376)) give a nontrivial two-variable word W whose image on SU(2) lies as close to I as desired, in particular avoids trace 0. Consider P=<x,y,t | W(x,y)=t, t⁴=1>. By Borel dominance the complex trace map tr(W):SL₂(C)²→C is nonconstant, and it attains trace 0. Indeed compose with the standard dominant rational matrix charts, giving a nonconstant regular function on SL₂²; to see it attains 0 specifically, one may use the standard Fricke trace polynomial in three freely achievable traces tr x,tr y,tr xy: the polynomial is nonconstant, therefore surjective over C. Consequently a complex representation exists with tr(t)=0, and then t²=−I,t⁴=I. On every irreducible component through such a representation, tr(t) is constantly 0 because t⁴=I allows only the finitely many traces −2,0,2. But no SU(2) representation on that component can exist, since W is an almost law avoiding trace 0.

This is an abstract characteristic-zero relative word countermodel, not a faithful rational NIU subgroup example. In particular it does not settle whether the natural components of *all faithful rational NIU* groups meet the compact locus. It shows precisely why extending the theorem to arbitrary words by Borel dominance alone would be invalid.

## Status

These are new broad construction exclusions, not a full proof of Springer 19.79. Arbitrary nonabelian edge compatibility and the existence of a faithful rational NIU subgroup with a noncompact natural component remain unresolved.
