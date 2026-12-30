# Twisted coboundary surjectivity excludes all abstract finite-dimensional linear detectors of the simple-product kernel

30 Dec 2026. Strengthens parallel 7512b5d/944d5fa no-continuous-detector and ultrafilter obstructions. No continuity assumption and arbitrary coefficient characteristic, but representations must be defined on the actual full product extension.

Let B=∏_(i∈I) S_i with each S_i isomorphic to a fixed finite nonabelian simple group S. Suppose B⊲E and g∈E conjugates B by a coordinate-permuting automorphism (including arbitrary coordinate isomorphism twists); every coordinate orbit of g is infinite. In the parallel setup I=G_p/C, C compact open, a p-hyperbolic g has this property: no nonzero power can lie in a conjugate of compact C.

## Exact coboundary statement

For every k≠0, the map
 B→B, c↦c^-1 g^k c g^-k
is surjective as a SET map. Write α=Ad(g^k) and its action as (α(c))_i=σ_i(c_(π^-1(i))), with σ_i coordinate isomorphism. Given desired b=(b_i), solve c_i^-1 σ_i(c_(π^-1(i)))=b_i, equivalently c_i=σ_i(c_(π^-1(i))) b_i^-1. Every π-orbit is indexed by Z; choose c at one index arbitrarily, e.g. identity, and recursively solve forward and backward via the isomorphisms. No cycle-consistency constraint exists. This works even for infinitely many coordinate orbits and unrestricted b.

Thus if any homomorphism ρ:E→Q into an arbitrary group has Ad(ρ(g)) of finite order on ρ(B), it must kill B: choose nonzero k centralizing ρ(B), all above coboundaries have identity image, and exhaust B. In particular every homomorphism with finite image of B kills B, regardless of continuity or ultrafilter behavior.

## All linear targets, including positive characteristic

In fact EVERY abstract representation ρ:E→GL_d(F) over ANY field F kills B. Extend scalars to algebraic closure. B has exponent dividing e=exponent(S), and B is abstractly perfect: because finite simple S is perfect, it has a uniform finite commutator word length bound m, and coordinate decompositions with identity padding give every b as a product of ≤m commutators in B.

Let A be the finite-dimensional unital subalgebra of M_d(Fbar) spanned by ρ(B) (span is closed under products and contains identity). Let J=Jac(A), a nilpotent ideal. Ad(ρ(g)) preserves A and J by normality and characteristicity. The finite-dimensional semisimple quotient A/J is a product of full matrix algebras M_(d_i)(Fbar). In each such factor, the projected ρ(B) spans the full algebra and has exponent dividing e. Its trace set is finite since eigenvalues satisfy z^e=1; even in positive characteristic distinct roots form a finite set, and trace is their sum with multiplicities, independent of Jordan block structure. Choose a vector-space basis of the matrix algebra consisting of projected image matrices M_j. Each projected image element M is determined by the tuple tr(M M_j), by nondegenerate matrix trace pairing (valid in all characteristics via matrix units). Each M M_j is again in projected image, so this tuple lies in a finite set. Therefore each factor image is finite, hence the full semisimple image B_bar is finite.

Conjugation by ρ(g) induces an automorphism of B_bar; some positive k acts trivially there. Apply twisted coboundary surjectivity to the map B→B_bar, with this intertwining automorphism: all coboundaries have trivial semisimple image. Hence B_bar=1. The original image ρ(B) is contained in 1+J, a nilpotent group (commutators respect powers of the nilpotent ideal). A perfect subgroup of a nilpotent group is trivial, as it lies in all derived terms. Thus ρ(B)=1.

This proof requires neither a finite factor support classification nor ultrafilters, nor any char-zero torsion-free-open-subgroup theorem. It rules out discontinuous finite-dimensional detector representations of E just as strongly as continuous ones.

## Exact limitation

This addresses actual representations extending from the dense rational H to the full abstract completion extension E (or defined directly on the product B with the equivariance for g). It does NOT force arbitrary representations of H or of a merely abstract overlap L∩g^-1Lg to extend to B: B lives in a profinite/tdlc completion and most elements of its unrestricted product are absent from H. Surjectivity uses completely unrestricted coordinates, and may fail on a dense subgroup or an algebraic restricted product. Thus there is still no construction of a forbidden representation of H and no general U∈H.
