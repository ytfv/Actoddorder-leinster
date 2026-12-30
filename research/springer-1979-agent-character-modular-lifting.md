# Nonintegral pinned traces: modular-lifting criterion and local Hall bound

These are additional sufficient criteria, not a proof of the central unipotent-existence gap.

## 1. Bounded-degree integral representations are eventually trivial on any fixed core

Assume the candidate rational H has the Springer irreducible uniqueness and consequent finite-stage character contraction. Fix h∈H and a prime p with v_p(tr(h))<0. Its eigenvalues λ,λ⁻¹ in an algebraic closure have opposite valuations, one negative: their product is one, and a negative valuation of their sum is impossible unless one valuation is negative and the other positive.

Fix degree d and any finite core F≤H. Choose a larger finitely generated core F₁ containing h and enough iterated commutator expressions to express all prescribed generators of F in the D-th derived subgroup F₁^{(D)}, with D≥d. Such finite expressions exist by perfectness of H (iterate finite products of commutators D times).

By finite-stage character contraction, for all sufficiently large stages K containing F₁, the restriction to F₁ of every d-dimensional characteristic-zero representation has the character of a sum of standard symmetric-power constituents. This statement also holds over any characteristic-zero field by the same finite algebraic equations/embedding of its countable coefficient subfield into C.

Suppose such a representation is integral at a place extending v_p, in the weak sense that the eigenvalues of the represented h all have nonnegative valuation (in particular if its matrix entries are integral). The characteristic polynomial of the represented h is the product from the prescribed symmetric powers, since the power traces of h determine it by Newton identities. Any nontrivial Sym^r constituent would supply eigenvalue λ^r or λ^{-r} of negative valuation. Therefore the only allowed semisimplification of the restriction to F₁ is d copies of the trivial representation. Over an algebraic closure, the represented F₁ is simultaneously conjugate into upper unitriangular matrices (a composition series with trivial one-dimensional quotients). This solvable group has derived length at most d, so the chosen F₁^{(D)} and hence each generator of F is killed.

Thus for every fixed d and F, at all sufficiently large stages every characteristic-zero representation with p-integral eigenvalues on h kills F. This uses pinning on a larger core and perfectness, not just equality of the character of h (which alone permits nontrivial unipotent image).

## 2. A concrete modular smooth-lifting sufficient condition

Suppose for arbitrarily large stages K there is a representation
[
 \barρ:K\to GL_d(\overline{\mathbb F}_p)
]
of uniformly bounded degree d, detecting the fixed h (or any fixed element of F). Since the stage is finitely generated, its matrix coefficients lie in a finite field F_q. Assume
[
 H^2(K,\operatorname{End}_{\mathbb F_q}(\mathbb F_q^d)_{\operatorname{Ad}\barρ})=0.
]
Then \barρ lifts to a characteristic-zero integral representation into GL_d(W(F_q)), where W is the unramified Witt ring. Standard obstruction recursion is elementary: given compatible representation modulo p^n, choose arbitrary lifts of its matrices modulo p^{n+1}. Their multiplicative defect lies in the square-zero kernel, an adjoint-module 2-cocycle. Vanishing H² supplies a 1-cochain correction, giving a representation modulo p^{n+1}. Iterate and take the complete inverse limit. More generally any actual integral lift suffices, so the vanishing assumption may be replaced by smoothness/formal liftability of that representation point.

The lift detects h (or the fixed core element) because its reduction does. Its h-eigenvalues are integral, contradicting §1. Therefore such uniformly bounded-degree liftable characteristic-p representations would settle the candidate's impossibility.

The caveats are substantive. The natural rank-two rational representation does not reduce at the prime where h has a trace pole. A vertical-only modular representation need not lift across characteristic p, even if it has finite degree; finite fields' natural two-dimensional modules of large SL₂(F_{p^n}) are not ordinary bounded-degree complex representations. Neither existence of modular representations detecting the fixed core nor the required liftability is currently established from unipotent-freeness. This criterion pinpoints the horizontal-versus-vertical scheme gap, rather than conflating them.

## 3. Uniform Hall-cover bound inside a free local vertex stabilizer

In the minimal two-factor discrete branch (p,q), let K act discretely on T_p×T_q, and let A be the stabilizer of a chosen p-tree vertex. A acts discretely on T_q; after a torsionfree subgroup of bounded index it acts freely. In the torsionfree case its quotient graph X=A\T_q has fundamental group A, possibly infinite rank.

Fix a finitely generated nontrivial core F≤A, with fixed rational matrix generators f₁,...,f_r. Choose a base vertex o in T_q. In the graph Y=F\T_q covering X, the paths from o to f_i o project to loops generating F and have total length
[
 L=\sum_i d_{T_q}(o,f_i o),
]
independent of the varying vertex stabilizer A. Their union is a finite connected subgraph whose fundamental group is F: the inclusion is injective because it is a graph subgraph and surjective because the chosen loops generate. Its number of vertices is at most L+1. It immerses in X as a subgraph of the covering graph.

Hall's covering completion gives a finite cover X'→X of degree at most L+1 into which this finite core embeds. Explicitly, take n equal to the maximum number of existing core vertices over any base vertex, add isolated vertices over every base vertex to make n sheets, and for each oriented base edge complete its partial matching between the n fibers to a bijection; the opposite orientation is the inverse matching. This works for infinite X as well. The component containing the core is a connected cover of degree at most n. A spanning tree of the embedded core extends to a spanning tree of that component, proving its fundamental group F is a free factor and retract of the corresponding subgroup L_A≤A of index ≤n.

Consequently the virtual-retraction index of a fixed rational free core inside the varying local vertex stabilizer is uniformly bounded by its fixed local displacement, without any control on the rank of A. This supplies bounded-degree local representations detecting F (compose its nontrivial free-word representation with the retraction and induce). If A may have torsion, its finite stabilizers are cyclic of order 1,2,3,4,6; the finite-permutation construction in `springer-1979-agent-character-single-place-uniform.md` gives a free subgroup of index ≤12. Intersect F with it and use bounded Schreier word lengths for the resulting index≤12 subgroup to obtain a corresponding uniform local bound.

This does NOT give a representation of K. The vertex stabilizer has infinite index in the full product-only group, and the local cover must be compatible on the edge intersections of finite index p+1. Inductions from the edge to successive adjacent vertex groups can grow dimension without bound; no bounded virtual commensuration orbit or common covering completion is known. This isolates an exact global compatibility gap even though the local free-group retraction bound is uniform.

## 4. Finite-degree approximation by finite free amalgams

For a finitely generated amalgam K=A*_E B with possibly infinite-rank free vertices, choose finitely many K generators lying in A or B. In any fixed dimension d the representation scheme (use invertible matrices by adjoining determinant inverses) is defined by finitely many relations among those generators, by Noetherianity of the polynomial coordinate ring. Those relations are witnessed by finitely many Bass–Serre reductions in the original amalgam. Collect all vertex words and edge elements appearing in those reductions, and the chosen generators, into fg subgroups A₀≤A, B₀≤B and E₀≤E∩A₀∩B₀. The same reductions prove the selected defining relations in A₀*_{E₀}B₀. Thus every d-dimensional representation of this finite free amalgam, restricted to the chosen K generators, satisfies the K representation equations. It need not factor through K as a representation of the entire amalgam outside these prescribed generators.

If A₀,B₀ generate K (as they do by construction), in the genuine two-factor dense-projection nonlattice branch E₀ cannot have finite index in both. Otherwise A₀ and B₀ are commensurable, so A₀ is commensurated by K. Ensure A₀ contains a fixed nonabelian core. Its q-tree minimal subtree is invariant under K, since finite-index non-elementary subgroups share the same minimal subtree; dense q projection forces it to be the entire T_q. A₀ is fg and discrete with cocompact action on its minimal tree (finite generating paths), hence a q-tree lattice. The full vertex stabilizer A then also acts cocompactly, and similarly B, making K cocompact on the product (finite p-edge quotient and cocompact vertex actions), contrary to the nonlattice branch.

Accordingly finite-degree rigidity can be studied through fg free amalgams with at least one infinite-index edge inclusion. This alone supplies neither a bounded-degree exotic representation nor a bound on the index/complexity of a global virtual retract: the cyclic-edge trace gadget already warns that fixed-degree trace constraints can be rigid. No conclusion about Springer follows without a new global representation theorem.
