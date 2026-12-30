# Single-place cusp target: finite-generation special cases and literature audit

## Status

The proposed single-place rational cusp lemma remains unproved in its
infinitely generated generality. This note establishes its finitely
generated special cases, using the standard arithmetic commensurator
criterion for lattices. It does not show that the actual compact-open
slice is finitely generated.

Let Λ ≤ SL₂(Q) be Zariski dense, discrete at a place v of Q, and let its
rational commensurator be dense at v.

### Finite generation at a finite place

Suppose v=p and Λ is finitely generated.

1. Let T be the Bruhat–Tits tree of SL₂(Q_p). Its boundary is
   P¹(Q_p). The limit set L(Λ) of the orbit of a vertex is nonempty:
   an infinite discrete subgroup has an unbounded vertex orbit
   (otherwise it is contained in finitely many cosets of a compact
   vertex stabilizer). Compactness of the tree and its boundary then
   supplies a boundary accumulation point.
2. Passing to a finite-index subgroup does not change the limit set.
   Indeed, every orbit is at finite Hausdorff distance from the orbit
   of a finite-index subgroup: take a finite set of coset representatives
   and compare each g r x with g x. Thus the commensurator preserves
   L(Λ). Since it is dense and L(Λ) is closed, L(Λ) is invariant
   under SL₂(Q_p); transitivity on P¹(Q_p) gives the full boundary.
3. Fix a vertex x and a finite symmetric generating set F for Λ.
   The subtree Y formed by the union of λ[x,sx] over λ∈Λ and s∈F
   is connected (use a word in F), invariant, and has finitely many
   edge orbits. It contains the orbit of x and hence all geodesics
   between its boundary accumulation points. Since every edge of T
   lies on a geodesic between two ends, Y=T. Therefore Λ acts
   cocompactly on T. Together with discreteness and compactness of
   vertex stabilizers this makes Λ a uniform lattice in SL₂(Q_p).
4. The arithmetic commensurator criterion for lattices now makes
   Λ arithmetic. This is impossible for a Zariski-dense rational
   subgroup in SL₂(Q_p) alone; see the trace argument below.

The full-boundary step (1–2) does not need finite generation. Finite
generation is used precisely in (3) and cannot be dropped: an
infinite-index normal subgroup of a nonabelian free uniform tree
lattice has full limit set but its quotient graph is infinite.

### Arithmetic single-place rational groups

The standard classification of arithmetic type-A₁ lattices over
characteristic-zero local fields realizes, up to conjugacy and
commensurability in the projective group, the lattice from a
quaternion algebra D over a number field k, split at the distinguished
place, with compact archimedean factors elsewhere. Passing to finite
index allows us to work with norm-one elements of D(k); the square of
their reduced trace then equals tr(g)² for the corresponding rational
matrix (there is no ambiguity from projective signs).

At a finite distinguished place every archimedean factor is compact.
Consequently the squared reduced traces have absolute value at most
4 under such an embedding. These squared traces are rational: the
distinguished embedding sends them to tr(g)²∈Q, and an embedding of k
fixes Q and is injective. Hence |tr(g)|≤2 in the real numbers for every
g in the finite-index subgroup Λ₀. Zariski density persists after
finite index and supplies four elements aᵢ∈Λ₀ spanning M₂(Q) over Q
because SL₂ spans the full matrix algebra. The map
g ↦ (tr(a₁g),...,tr(a₄g)) is an invertible linear map on M₂(R) by
nondegeneracy of the trace pairing. Since aᵢg∈Λ₀, all four coordinates
are bounded. Therefore Λ₀ is a bounded real subgroup. Its compact
closure preserves a positive-definite form by averaging, making it
non-Zariski-dense—a contradiction.

At a real distinguished place the same trace argument excludes every
additional archimedean place, so k=Q. A complex place is impossible
here because a quaternion algebra at a complex place is split, hence
would contribute an unwanted noncompact factor. Now the image of
D(Q) in M₂(R) contains a finite-index Zariski-dense rational subgroup
of Λ up to signs, hence four Q-linearly independent rational matrices.
Dimension four then forces the image algebra itself to equal M₂(Q).
Thus D is split. The arithmetic lattice is commensurable with the
image of an order-unit group of M₂(Q), hence with SL₂(Z) projectively.
It contains a power of a nontrivial upper unipotent, and squaring its
lift if needed gives a nonidentity trace-2 element in Λ.

### Finite generation at the real place

Greenberg's finitely generated Fuchsian commensurator theorem (1974),
together with the arithmetic commensurator criterion, already gives
the arithmetic lattice conclusion, so the real argument above gives
a cusp. The finite-place argument above is an elementary tree reduction
to the lattice criterion.

## Actual compact-open slice: why the known theorem is insufficient

Fisher, Mj and van Limbeek, *Commensurators of normal subgroups of
lattices*, J. Éc. polytech. Math. 11 (2024), 1099–1122,
https://doi.org/10.5802/jep.274
(https://www.numdam.org/item/10.5802/jep.274.pdf), Question 1.2 and
Theorem 1.3, settle the normal-subgroup-of-a-lattice case. Proposition
1.7 (p.1103) explicitly uses the same compact-open slicing trick on a
discrete subgroup of a product with dense projections. The authors
warn that the resulting discrete slice is likely infinitely generated
and not normal in an appropriate lattice; the known normal-subgroup
theorem therefore does not directly apply.

Brody–Fisher–Mj–van Limbeek, *Greenberg–Shalom’s commensurator hypothesis
and applications*, arXiv:2308.07785, gives the general conjecture as
Hypothesis 1.1 and states the limited known cases in its introduction.
See https://homepages.math.uic.edu/~vanlimbeek/papers/commensurator-hypothesis.pdf.

The stronger actual H assumptions (perfect, no finite quotients, dense
at every place, unique rational irreducibles Symⁿ) are not used in the
finite-generation special cases. None of the cited results establishes
finite generation from those assumptions. Thus the infinitely generated
case, or a method forcing the actual slice to be finitely generated,
remains the precise gap; no proof of the Springer quotient follows
from this audit.
