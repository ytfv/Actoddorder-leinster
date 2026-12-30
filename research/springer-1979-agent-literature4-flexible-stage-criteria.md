# Actual H: primary flexibility theorem and bounded-degree virtual stage tests

No full rational commensurator assumption. H is the hypothetical
rational Springer image with unique irreducible complex representations
in every dimension, no finite quotients, and no nonidentity unipotents.
Let K_i be an ascending exhaustion by finitely generated subgroups,
fix an infinite-order g∈K₁. The desired finite-stage result is that
cofinally there is a representation of some uniformly bounded degree
on K_i with an eigenvalue of g outside the finite list allowed by
the global symmetric powers. It need not deform the natural inclusion:
an entirely different component or a reducible representation can
suffice if its eigenvalue violates that list.

## 1. Primary theorem directly giving specified-element variation

Kim–Koberda–Mj, *Flexibility of Group Actions on the Circle*,
[arXiv:1610.04098](https://arxiv.org/abs/1610.04098),
Definitions 1.3/5.1, Theorem 4.12, Theorem 5.5 and Corollaries
5.9/5.15, establish a group-theoretic flexibility class.
A flexible finitely generated group admits uncountably many
faithful indiscrete parabolic-free PSL₂(R) representations
whose squared-trace sets on infinite-order elements are
pairwise disjoint. Consequently the squared trace of EVERY
specified infinite-order element varies, not just some trace
among the generators, and one can avoid any prescribed
countable trace set.

Their precise sufficient classes include nontrivial limit
groups; splittable finite-type Fuchsian groups; the stated
free-product and malnormal abelian-edge generalized-double
constructions over flexible groups (see Theorem 5.5 and
Lemma 5.14 for all assumptions). Theorem 4.12 even gives
arbitrarily small tracially disjoint deformations of faithful
parabolic-free projective representations of splittable
Fuchsian groups. These are primary positive results, not a
theorem asserting every parabolic-free linear group flexible.

For a non-virtually-solvable projective stage
K_i/(K_i∩{±I}) satisfying flexibility, compose the resulting
representations with the three-dimensional adjoint
representation of PSL₂(R) and pull back to K_i. Faithful
non-virtually-solvable rank-one images are Zariski dense,
so Ad is irreducible. Its trace is the squared projective
trace minus 1. Thus the theorem gives the exact
specified-core trace mismatch in degree three; no lifting
to SL₂ is required. Infinite-order elements stay infinite
order under the projective quotient.

The same test works if the projective stage merely maps into
a flexible group, sending the specified element to infinite
order. The resulting image need not itself be indiscrete or
faithful: its varying eigenvalues still give a bounded-degree
matrix representation. Likewise a subgroup of a flexible
group inherits the trace variation by restriction, though
this alone does not imply flexibility as defined by the
authors (indiscreteness of the restricted action may fail).

Hence cofinal stages in any of these classes would resolve
the NIU contradiction by character pinning. No proof that
arbitrary rational NIU stages fall into these classes was
found; in particular the actual p-tree decompositions have
Zariski-dense nonabelian edge stabilizers, not the malnormal
abelian edges in the combination theorem. A cofinal family
consisting only of abstract Fuchsian groups is itself
implausible: a non-virtually-free finite-type Fuchsian group
contains a closed surface group of finite index, which
inside any larger Fuchsian group must again be finite index.
An increasing chain of such finite-type hyperbolic
orbifold groups then cannot run forever with rational torsion
orders bounded (their nonzero negative Euler characteristics
scale by indices and are bounded away from zero). This does
not exclude generalized double/other flexible classes.

## 2. Uniform bounded-index detection via eigenvalues, not induced trace

For fixed d, Springer uniqueness specifies a FINITE set of
possible eigenvalues of any fixed h∈H in any representation
of degree at most d: semisimplify into the unique symmetric
powers (extensions do not change characteristic polynomials).
This eigenvalue version of character pinning is equivalent to
pinning the finite set of characteristic polynomials.

Fix a bound M on cover index. Suppose cofinally there exists
A_i≤K_i of index at most M such that A_i admits representations
of a FIXED bounded degree d with infinitely many eigenvalue
values on h=g^{M!}. The element h lies in core_{K_i}(A_i)
because every coset permutation has order dividing M!.
Induce the representation to K_i. Its degree is ≤dM and
the matrix of h is block diagonal along cosets, with one block
equal to the original representation of h on A_i. Thus its
eigenvalue set includes the varying eigenvalue. There is no
need for induced traces to vary (which can suffer cancellation),
nor for the induced representation to be irreducible.
A uniform forbidden finite eigenvalue list in all degrees
≤dM is contradicted. This is an exact sufficient condition.
In particular bounded-index flexibility of A_i, using Ad
degree 3, would suffice. It is strictly weaker than requiring
the natural K_i character to deform along the same component.

For virtual homology detection alone, no representation
uniqueness is even needed. Fix g=∏[x_j,y_j] in perfect H and
a bound M. Since H has no finite quotients, there is a later
stage K_N such that every homomorphism K_N→Sym_M kills the
fixed finite witness set {x_j,y_j}. Otherwise the finite
restriction sets of maps on the finitely generated stages
would give, by König's lemma, a compatible map of H to Sym_M
nontrivial on a witness (pass to a fixed witness/permutation
subsequence). Thus every subgroup A of index ≤M in any
later K_i contains the witnesses (indeed in its normal
core), and hence g∈[A,A]. So uniform bounded-index virtual
homology detection of this fixed element already contradicts
the no-finite-quotient reduction, without bounds on word
length/finite quotient orders. Such detection is NOT given
by ordinary virtual retract theorems: the index of their
cover can grow with the group/stage.

The primary literature on property (VRC) confirms the
distinction: Long–Reid, *Subgroup separability and virtual
retractions of groups* ([author PDF](https://web.math.ucsb.edu/~long/pubpdf/newretractions3.pdf)),
and Merladet Uriguen–Minasyan, *Virtual retractions in free
constructions* ([author PDF](https://www.personal.soton.ac.uk/am4x07/rs/VR_and_free_constr.pdf)),
Theorem 1.5, provide virtual cyclic retractions in suitable
graph-of-groups settings. The latter criterion requires a
homomorphism to a VRC group injective on vertex groups and
separable edge images. It gives no automatic uniformly
bounded index, and its target hypothesis is not supplied
by rational linearity. Strong approximation gives finite
quotients, not virtual cyclic retractions or noncongruence
low-rank trace variation.

## 3. Primary rigidity audit

- Kapovich–Millson's universality of representation schemes
  ([arXiv:1303.2347](https://arxiv.org/abs/1303.2347))
  realizes arbitrary local singularities at dense SU(2)
  representations, including isolated/nonreduced phenomena.
  This does not provide faithful rational **split** NIU
  subgroups, and it cautions against inferring deformation
  from a tangent alone. Their earlier Artin/Shephard group
  universality is similarly not a theorem about the faithful
  rational matrices of the actual stages.
- Bridson–McReynolds–Reid–Spitler, *On the profinite rigidity
  of triangle groups* ([primary PDF](https://math.rice.edu/~ar99/TrianglePublished.pdf)),
  §5 Lemma 5.4, translates a positive-dimensional character
  component with irreducible point into infinitely many
  irreducible modular characters. It takes positive-dimensionality
  as a hypothesis, not a conclusion from thinness. The
  separate modular specialization work by the rank track
  gives the converse finite-stage tests; we do not repeat them.
- Bass, *Groups of integral representation type*
  ([primary PDF](https://msp.org/pjm/1980/86-1/pjm-v86-n1-p02-s.pdf)),
  Theorem 6.5, forces an irreducible rank-two group into
  algebraic-integer matrices if its quotient by the
  unipotent-generated subgroup has no infinite cyclic
  quotient and the group is not a nontrivial amalgam.
  The actual H is an amalgam via its dense p-adic tree
  action, so the hypothesis fails; likewise fg stages need
  not avoid amalgams. Bass's arithmetic/intimate-embedding
  questions are explicitly questions, not a classification
  of all rational rigid/thin stage groups.
- Noncongruence quotient and congruence kernel results for
  SL₂(Z), where virtual freeness supplies flexibility, or
  CSP for the whole S-arithmetic lattice SL₂(Z[1/T]),
  do not say arbitrary infinite-index rational subgroups
  possess alternative low-rank representations. Even
  nontrivial congruence kernel would not imply the required
  core trace mismatch in a fixed dimension.

No primary theorem was located that gives specified-core
trace variation for EVERY unipotent-free fg rational SL₂
subgroup, or places the actual H's stages cofinally in a
known flexible class. The criteria in §§1–2 are exact and
avoid assumptions of local natural deformation, but their
structural hypotheses remain open. Springer 19.79 is not solved.
