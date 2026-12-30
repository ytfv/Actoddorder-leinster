# Rational projective orbits and finite-dimensional modules

Status: actual orbit structure and representation restriction under full Springer; no invariant mean, finite orbit count, or collision is produced. Relates construct3 fa0f8935 and literature4 c533fc0.

Assume centerless NIU hypothetical H≤SL₂(Q), Zariski dense, all irreducible complex finite-dimensional representations the natural symmetric powers. Let X=P¹(Q). For x∈X, H_x is abelian: simultaneous upper triangular form at x, and any commutator would be unipotent. If H_x nontrivial it is a maximal abelian split torus subgroup of H: pick nonidentity h∈H_x, rational line implies rational eigenvalue, its second eigenvalue distinct by NIU, and its centralizer preserves both eigenlines. Any H element fixing x shares the first eigline and commutes, hence fixes the other; conversely centralizer fixes x. Denote second rational line by x*.

## 1. Paired, distinct rational-line orbits

The assignment x↦x* is H-equivariant and involutive on the nontrivial-stabilizer locus. Moreover x and x* cannot lie in the same H orbit. Indeed H_x=H_(x*); if g x=x*, then g H_x g⁻¹=H_(x*)=H_x. CSA malnormality of this maximal abelian subgroup forces g∈H_x, contradictory to g moving x.

Thus orbits either have trivial stabilizers, or occur in distinct paired orbits with the same stabilizer torus. Within one orbit, stabilizers of any two distinct points intersect trivially: a nontrivial common element would have exactly those two eiglines, but its other eigline lies in the paired distinct orbit. This is a Frobenius-like action on each orbit and complements the infinite suborbit/squareclass rank result. It does not imply finite rank or transitivity.

For a paired orbit O define P_x∈M₂(Q) to be the rank-one projector onto x along x*. It satisfies
  P_(h x)=h P_x h⁻¹,   P_(x*)=I−P_x.
Its traceless entries furnish a finite-dimensional H-submodule of scalar functions on O, isomorphic to the natural adjoint module (nonzero equivariant map from the irreducible adjoint, hence injective). This module is permitted by the Springer representation hypothesis, not a new irreducible. The projector entries cannot remain uniformly bounded on the orbit: otherwise the conjugation action on their finite-dimensional span would be bounded, contrary to real density and nontriviality of the adjoint action. Equivalently the two paired lines approach coincidence in some sequences; a bounded-angle pairing is impossible.

## 2. Exact finite-dimensional simple parts of the scalar permutation functions

Let Fun(O,C) be all functions on one H orbit, with the natural pullback action. For any finite-dimensional representation V, Frobenius reciprocity gives
  Hom_H(V,Fun(H/H_x,C)) ≅ (V*)^{H_x},
by evaluation at x (the inverse sends a stabilizer-fixed linear functional ℓ to the matrix coefficient hH_x↦ℓ(h⁻¹v)). This holds without finiteness assumptions on H or H_x.

Under full Springer uniqueness every simple finite-dimensional submodule is a Sym^d of the natural V. Its possible multiplicities in Fun(O,C) are completely determined:
- If H_x=1, multiplicity d+1, via all matrix-coefficient functionals.
- Otherwise H_x is an infinite split torus subgroup. A nontrivial element has infinite order (a noncentral finite-order rational split eigenvalue would be ±1); its eigenvalues λ,λ⁻¹ with λ not root of unity. Hence Sym^d has no stabilizer-fixed vectors for odd d and exactly the zero-weight line for even d. Multiplicity 0 or1 respectively.

Here multiplicity means dimension of the Hom space, not an assertion that the full locally finite permutation function space is semisimple. In the nontrivial-stabilizer case these even modules match the polynomial matrix coefficients of the algebraic SL₂/T homogeneous space of ordered distinct lines; degree two is the projector construction above. Thus uniqueness constrains the finite-dimensional part of an infinite permutation-function module, but does not imply finite permutation rank or finiteness of Λ-orbits. Infinite-dimensional submodules/quotients are not controlled by the Springer hypothesis.

In particular if a finite-dimensional H-submodule of *bounded scalar functions* exists, its sup norm makes the representation uniformly bounded. It is then unitarizable (close the bounded image to a compact group and average a Hermitian form). Since every nontrivial Sym^d is unbounded on real-dense H, all composition factors must be trivial and the unitary representation is trivial. The same holds for finite-dimensional quotients carrying an invariant definite norm. This is a possible target for a sign-kernel finite-rank construction, not an existence claim.

## 3. Primitive multiplier and determinant-sign cocycles

Choose primitive integral column v_x spanning each rational line (choose a sign). Define α(h,x)∈Q× by h v_x=α(h,x) v_(hx). Then α satisfies the multiplicative cocycle relation. Its q-valuation c_q(h,x) is additive and bounded as a function of x for each fixed h: writing h=M/D with integer M and det M=D², the gcd of Mv_x divides D² (multiply by adjugate), so |α| and denominators are controlled by D. The q-valuation depends locally constantly on the q-adic projective point (use primitive q-adic vectors); it vanishes for all λ∈Λ=H∩SL₂(Z). Thus these cocycles take values in the virtual Λ-invariant function space of construct3, but do not furnish an invariant mean on it.

For a quadratic character θ:Q×→{±1}, the determinant-sign kernel on distinct points,
  B_θ(x,y)=θ(det(v_x,v_y)),
transforms as
  B_θ(hx,hy)=θ(α(h,x) α(h,y)) B_θ(x,y).
Hence it is an equivariant signed kernel for the monomial action with weights θ(α). The signs have modulus one, so this monomial action preserves the sup norm on bounded functions (with squareclass/choice-of-sign convention adjusted as needed). A finite-rank kernel would yield a finite-dimensional bounded row module; by the preceding argument any such H module is trivial. Nontrivial row variation would then contradict the Springer hypotheses. However the local θ-kernels from quadratic valuation residues depend on arbitrarily fine projective congruence levels near determinant zero, and no finite-rank kernel with the needed variation has been found. Restricting to a fixed congruence partition loses H equivariance because H is unbounded at that prime. The Frobenius double-orbit squareclass labels likewise are stabilizer invariants rather than a global H-homomorphism.

## 4. Relation to the finite-orbit averaging criterion

Construct3's averaging theorem applies if a p-bounded commensurated subgroup acts freely on rational lines with finitely many orbits: uniform finite-orbit averages on virtual invariant functions would yield an H-invariant probability on the p-adic boundary, impossible. In particular NIU Λ does not have finitely many rational-line orbits. Neither the projector module nor the exact scalar-function multiplicity computation implies such finiteness: finite-dimensional uniqueness leaves the infinite-dimensional permutation module uncontrolled. A positive route would need a new implication forcing an invariant average, a nontrivial finite-dimensional bounded kernel, or actual short-word line equality. No such implication is established here.
