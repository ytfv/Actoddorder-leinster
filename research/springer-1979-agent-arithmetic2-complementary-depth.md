# Finite-adelically discrete branch: complementary density and commensurator depth

2026-12-30. This is a conditional structural/quantitative lemma in the NIU branch of Springer 19.79, not a proof of unipotent existence.

Let H ≤ SL₂(Q) be Zariski dense, have dense image in each SL₂(Q_p), and suppose Γ=H∩SL₂(Z) is finite (the finite-adelically discrete branch). Assume no nonidentity unipotent (NIU). Let S be a finite set of primes of minimal cardinality such that

A = H∩SL₂(Z[1/S])

is infinite. Such an S exists: the directed union of H_S over finite S equals H, and finite rational SL₂-subgroups have uniformly bounded cardinality. Also S≠∅.

## 1. Complementary restricted-product density

Write G^S = ∏'_{q∉S} SL₂(Q_q) with its restricted-product topology, K^S = ∏_{q∉S} SL₂(Z_q), and π^S the complementary projection. Then A=H∩(π^S)^(-1)(K^S).

For g∈H the compact opens K^S and π^S(g)K^Sπ^S(g)^(-1) are commensurable, since π^S(g) is integral except at finitely many primes. Hence A is commensurated by H. The identity component of the Zariski closure of A is invariant under H, by equality of identity components of Zariski closures of finite-index subgroups. Since A is infinite and H Zariski dense in the connected almost-simple SL₂, A is Zariski dense.

Choose a finitely generated Zariski-dense subgroup A₀ of A and let C₀ be its closure in K^S. By Matthews–Vaserstein–Weisfeiler strong approximation, there is a finite set E disjoint from S such that the projection of C₀ onto ∏_{q∉S∪E}SL₂(Z_q) is surjective. The openness version outside a finite set suffices: enlarge E to absorb the finitely many factors in a basic open neighbourhood. See Rapinchuk, *On strong approximation for algebraic groups*, https://uva.theopenscholar.com/files/andrei-rapinchuk/files/lyon.pdf, the paragraph stating the Matthews–Vaserstein–Weisfeiler openness theorem (part (2)).

Here is a direct argument explaining why the finite exceptional factors can be recovered without assuming that C₀ is open on all of K^S. Let C=closure(π^S(H)). For q∉S∪E take U_q a nontrivial compact open pro-q subgroup of SL₂(Z_q). The inverse image in C₀ of U_q supported at q (and identity at other outside-E factors) is a compact subgroup of K_E×U_q surjecting onto U_q, where K_E=∏_{r∈E}SL₂(Z_r). Intersect it with U_E×U_q, with U_E a product of principal pro-r groups for r∈E. This has finite index and has therefore infinite projection to U_q. A closed subgroup of a finite product of pro-r groups for pairwise distinct primes splits as the product of its projections: pass to finite quotient products of finite prime-power groups, whose subgroups split by coprimality, and take inverse limits. Hence C₀ contains an infinite supported subgroup in G_q=SL₂(Q_q).

The supported factor C∩G_q is closed and normal under the dense q-projection of C, hence normal in G_q. By topological simplicity of PSL₂(Q_q) and perfection of SL₂(Q_q), this noncentral normal subgroup is G_q. Thus C contains every factor outside S∪E, and by closure their entire restricted product. Cancelling these coordinates for any π^S(h), h∈H, shows that C contains the embedded closure of the E-projection of H.

Finally the closure of the E-projection of H contains the full E product. Indeed its intersection with ∏_{r∈E}K_r(1) contains the projection of a finite-index subgroup of A (A is integral at every r∈E); this subgroup is infinite and each of its local rational projections is infinite. The pro-prime splitting argument produces a noncentral supported subgroup in every E factor. Normality under the dense r-projection of H then gives the entire factor, as before.

Consequently

closure(π^S H)=G^S,   closure(π^S A)=K^S.

The second equality follows because K^S is open and A is exactly its preimage in H.

In particular H/A identifies as a set with G^S/K^S (right cosets gA ↦ π^S(g)K^S). This holds even though H itself is discrete in the *full* finite adeles and need not be jointly dense in any finite product containing S.

## 2. Local discreteness, two axes, and a commensuration index

For every p∈S, A∩SL₂(Z_p)=H_{S\{p}} is finite by minimality of S. Since SL₂(Z_p) is compact open and the finite intersection has isolated identity, A is discrete in SL₂(Q_p). Fix p∈S and an integer r≥1 with

A∩K_p(r)={I},  K_p(r)={g∈SL₂(Z_p): ||g−I||_p≤p^(−r)},

where ||·||_p is the matrix max norm. By Zariski density choose noncommuting infinite-order elements a,b∈A. Every infinite-order element of A is hyperbolic at p: an element with integral trace has relatively compact cyclic closure in SL₂(Q_p), incompatible with p-discreteness unless finite order. Hence a,b are semisimple with distinct eigenvalues, and their nonzero powers have the same centralizers. The joint centralizer is ±I: a noncentral matrix has commutative matrix centralizer over Q, so cannot commute with both a,b.

Set M=max(log_p||a||_p,log_p||b||_p), a positive integer. Since determinant-one 2×2 matrices have inverse of the same max norm, ||a^(±m)||_p≤p^(Mm), and likewise for b.

For g∈H put I(g)=[A:A∩g^(-1)Ag]. Since A projects densely in K^S, the index is **exactly**

I(g)=[K^S:K^S∩π^S(g)^(-1)K^Sπ^S(g)]
    = D_out(g)^2 ∏_{q|D_out(g)}(1+1/q),

where D_out(g)=∏_{q∉S} q^{k_q}, k_q=max(0,−min_{ij}v_q(g_ij)), is the common denominator supported outside S. The formula is the local Cartan double-coset cardinality (sphere at distance 2k_q in the q-adic Bruhat–Tits tree), equal to (q+1)q^(2k_q−1) if k_q≥1 and 1 otherwise.

Indeed, the finite coset space of the complementary K-intersection is entirely met by the dense π^S A. Commensuration also gives a direct elementary bound without complementary density: the H index is at most the corresponding compact-open index; equality then follows from the density lemma.

## 3. Escape of complementary denominator for p-small noncentral commensurators

For any noncentral g∈H∩K_p(N), one has

**N < r+2 M I(g)**

(with an inconsequential change to ≤ if using strict congruence-ball definitions). Proof: right multiplication by a on the finite set (A∩g^(-1)Ag)\A has a finite orbit of the base class. Thus some m with 1≤m≤I(g) satisfies a^m∈A∩g^(-1)Ag. Its commutator with g is in A, and

||[a^m,g]−I||_p
 = ||(a^m g a^(−m)−g)g^(-1)||_p
 ≤ p^(2Mm−N).

If N≥r+2MI(g), then [a^m,g]∈A∩K_p(r)={I}, so g commutes with a. Repeat the argument for b, forcing g central, contrary to our choice.

In terms of actual rational denominator:

N < r+2 M D_out(g)^2 ∏_{q|D_out(g)}(1+1/q)
  ≤ r+2 M D_out(g)^2 (1+log D_out(g)).

The last inequality expands the Euler product into a sum over squarefree divisors, bounded by the harmonic sum through D_out. Consequently, any sequence of noncentral g∈H tending to I in SL₂(Q_p) with congruence depths tending to infinity must use complementary denominator at least on the order of √(N/log(2+N)). In particular the denominator outside S cannot be bounded along such a sequence. This is **not** the usual archimedean height escape: it compares depth at a prime in the minimal infinite support to arithmetic complexity *outside* that support, and uses actual commensuration index rather than trace alone.

A slightly sharper trace-sensitive formulation uses the exact eigenvalue valuations of a and b instead of M, or optimizes the pair of fixed noncommuting axes. No uniform upper bound on I(g) in terms of N follows from the hypotheses. Thus the inequality is compatible with dense local projections and does not produce a unipotent.

## 4. Endpoint correspondence for two primes in the minimal support

Suppose p,q∈S, p≠q. Let E_p be the set of attracting fixed points in P¹(Q_p) of infinite-order elements of A, and similarly E_q. Both are dense: each contains the orbit of a fixed axis endpoint under the dense p- (respectively q-) projection of the commensurator H, since some positive power of every H-conjugate of an infinite-order element of A lies in A.

There is an H-equivariant bijection E_p→E_q sending a's attracting endpoint at p to its attracting endpoint at q. To prove well-definedness, suppose infinite-order a,b∈A share their attracting p-endpoint. They are rational matrices triangular in a suitable p-adic basis, so their commutator has trace 2; by NIU they commute. They generate an abelian subgroup discrete in SL₂(Q_p), contained in a split p-adic torus, whose valuation image is discrete cyclic and whose unit subgroup is finite. The signs of their valuations agree (common attracting endpoint). Hence positive powers coincide, possibly after removing finite torsion; equivalently a^m=b^n for positive m,n. Therefore their attracting q-endpoints agree. The inverse uses the same argument with p and q reversed. H-equivariance uses commensuration and positive powers.

If the projection H→SL₂(Q_p)×SL₂(Q_q) is jointly dense, the graph of this correspondence is dense in the full product of the two boundaries (the orbit of a single pair is dense). In particular it admits **no continuous extension**, and indeed is discontinuous at every point of E_p. This rules out, conditionally, any uniform orbit-comparison argument that would yield such a continuous extension. It does not rule out a discontinuous correspondence, and joint density is not available when the two factors themselves are a minimal discrete projection.

When there are at least two primes in S, this endpoint correspondence is an intrinsic structural feature of the minimal support group A, not a pairing of rational eigenlines of H. It can pair endpoints that are only quadratic algebraic over Q and split locally, and needs only discreteness of A at the two places. It also shows precisely why finite generation of A would be powerful (both full minimal trees would be coarsely covered by A-orbits, producing continuous boundary conjugacy via quasi-isometry), whereas infinite rank allows nonproper boundary behavior.

## Status

These lemmas are unconditional under the stated finite-adelically discrete NIU assumptions, using standard strong approximation/topological simplicity. They do not prove character variation or unipotent existence. Specifically: no contradiction follows from unbounded complementary commensuration index, and no continuous boundary comparison has been derived from full Springer uniqueness. Wang's independently verified single-U bridge is unaffected.

## 5. Uniform p-orbit sparsity on every complementary Cartan coset

An independent strengthening ignores *all* archimedean size bounds. Suppose A\T_p is infinite (as in the minimal-support branch once the rank-one arithmetic-lattice obstruction has excluded finite quotient; see `springer-1979-agent-literature2-padic-gs.md`, 82fcf351fde315ac516fa0481572a61c6f4fa8ad). Then for a fixed base vertex o in T_p,

sup over w∈T_p of |Ao∩B(w,R)| / |B(w,R)| → 0 as R→∞.

Proof works for every discrete group of tree automorphisms with uniformly bounded finite vertex stabilizers and infinite quotient. Let p+1 be the regular tree degree, Y=A\T_p its quotient vertex set, and μ(y)=1/|Stab_A(ỹ)| (well-defined on orbit representatives). In our rational determinant-one group, finite stabilizers have order ≤6, so 1/6≤μ(y)≤1. Define the normalized adjacency operator P on ℓ²(Y,μ) by averaging the p+1 neighbors in the tree, counted with multiplicity in the quotient. Orbit-edge counting gives detailed balance μ(y)P(y,z)=μ(z)P(z,y); P is a selfadjoint Markov contraction.

For n≥0 let S_n be spherical averaging over all vertices exactly distance n from a lift. These bounded operators on ℓ²(Y,μ) satisfy the exact tree relation

S_0=I, S_1=P,  S_(n+1)=((p+1)/p)P S_n−(1/p)S_(n−1)  (n≥1).

They are polynomials s_n(P), selfadjoint and Markov (row sums 1, reversible); hence contractions. The characteristic roots for the scalar recurrence satisfy p r²−(p+1)t r+1=0. For every |t|<1 both have modulus strictly less than 1 (for nonreal roots modulus p^(−1/2); for real roots this also follows from the boundary values at t=±1). Thus s_n(t)→0 for |t|<1, including repeated-root cases. On the spectrum of P, |s_n|≤1 by the operator contraction property.

The eigenspaces of P at ±1 vanish in ℓ²(Y,μ). Indeed the usual Dirichlet forms for I±P force f(y)=∓f(z) (with the corresponding sign) along each edge when the form is zero, so |f| constant on connected Y. Since μ(Y)=∞, f=0. By spectral theorem and dominated convergence S_n→0 strongly. Take f=1 at the fixed orbit Ao and 0 elsewhere. For every y,

|S_n f(y)|≤μ(y)^(−1/2)||S_n f||₂≤√6||S_n f||₂→0

uniformly in y, proving uniform sphere sparsity. Averaging spheres to balls gives uniform ball sparsity (bounded finite initial radii contribute a vanishing fraction as the ball grows).

Since A has uniformly bounded vertex stabilizers, this is also a counting estimate for group elements: uniformly in h∈H,

|{a∈A : ||h a||_p≤p^n}| = o(p^(2n)).

Indeed ||h a||_p≤p^n means the vertex a o belongs to B(h^(-1)o,2n), and each visited orbit point has at most 6 preimages. The little-o is independent of the moving center h.

By complementary density, H/A is all complementary adelic cosets. There are exactly

N(d)=d² ∏_{q|d}(1+1/q)

with a given complementary denominator d coprime to the primes in S (section 2). Their number for d≤T is O(T³) by expansion over squarefree divisors. Consequently

**|{h∈H : D_out(h)≤T, ||h||_p≤p^n}| = o(p^(2n)) O(T³)**

as n→∞, with the little-o independent of T≥1.

This imposes uniform tree-orbit sparsity in every complementary Cartan coset, not just sparsity on an average or a fixed archimedean compact. It is consistent with the hypothesized density of each local projection: extreme escape through the other denominators can supply every real or p-adic neighborhood without a positive proportion of this box. No lower bound contradicting it has been derived from Springer uniqueness. In particular this is not a replacement for rank-one p-adic Greenberg–Shalom. Note also that the projection of H to the restricted product containing p and all primes outside S is discrete: the preimage of its complementary standard compact is A, which is p-discrete. Thus all but one of the primes in the minimal support may be deleted without losing finite-adelic discreteness, but the remaining restricted product can still involve arbitrarily many primes.



## 6. Quantitative improvement: O(R^(-1/2)) uniform sparsity

In fact section 5 admits a uniform rate, using only the regular tree degree and the uniform bound on finite stabilizers, not any spectral-gap estimate:

sup over w of |Ao∩B(w,R)| / |B(w,R)| = O_p((R+1)^(-1/2)).

Here is a self-contained argument (the standard one-dimensional Nash inequality in this graph setting).

Write the Dirichlet form E(f)=⟨f,(I−P)f⟩ on ℓ²(Y,μ). Every unoriented quotient edge has conductance at least 1/[6(p+1)], by the detailed balance formula and μ≥1/6. Y is connected, locally finite and infinite. For finite-support f, choose a vertex y where |f| attains its maximum and a simple infinite ray y=v₀,v₁,... (König's lemma). Telescoping squared absolute values along the ray, then Cauchy–Schwarz, gives

||f||_∞² ≤ Σ_i |f(v_i)−f(v_(i+1))| (|f(v_i)|+|f(v_(i+1))|)
          ≤ C_p E(f)^(1/2) ||f||₂.

The first factor is controlled by the edge conductance lower bound, and the second by μ≥1/6 and all ray vertices distinct. Since ||f||₂²≤||f||_∞||f||₁, this implies

||f||₂^6 ≤ C_p E(f) ||f||₁^4.

It extends by density to ℓ¹∩ℓ². Let Q_+=(I+P)/2 be the lazy Markov operator. It is positive semidefinite, reversible and a contraction on ℓ¹ and ℓ². For normalized point mass f=1_x/μ(x), put u_j=||Q_+^j f||₂². Then ||Q_+^j f||₁=1, initial u₀≤6, and

u_j−u_(j+1)=⟨Q_+^j f,(I−Q_+²) Q_+^j f⟩
           ≥ ⟨Q_+^j f,(I−Q_+) Q_+^j f⟩
           = E(Q_+^j f)/2
           ≥ c_p u_j³.

The positive scalar sequence therefore satisfies u_j≤C_p (j+1)^(-1/2): when u_(j+1)>0, convexity of s↦s^(-2) gives u_(j+1)^(-2)−u_j^(-2)≥2c_p; if it becomes zero the bound is immediate. This gives the uniform diagonal estimate ⟨1_x,Q_+^m1_x⟩=O_p((m+1)^(-1/2)), first for m even and then all m by spectral monotonicity. The same holds for Q_-=(I−P)/2, because SL₂ preserves tree vertex parity, so Y is bipartite and multiplying by the parity sign conjugates P to −P.

Now the spherical recurrence in section 5 implies for all t∈[−1,1] and n≥1

|s_n(t)|≤C_p exp(−c_p n(1−|t|)).

For completeness: the scalar roots are those of p r²−(p+1)t r+1=0. By parity it is enough to treat t≥0. Let ρ=2√p/(p+1)<1 and choose t₀=(1+ρ)/2. For t≥t₀ the two roots are uniformly separated and the larger positive root r₊(t) satisfies r₊(1)=1, r₊'(t)≥(p+1)/(2p), so r₊(t)≤1−c(1−t). The recurrence solutions with s₀=1,s₁=t are then bounded by a constant times r₊(t)^n. For t≤t₀ both root moduli ≤R_p<1, and the divided-difference solution to the recurrence (also at a repeated root) is bounded by C_p(n+1)R_p^(n−1), hence exponentially decaying uniformly there. This proves the displayed estimate.

With m=⌊c'_p n⌋ for sufficiently small c'_p>0, use log((1+t)/2)≥−(1−t) for 0≤t≤1 and parity to obtain the scalar domination

|s_n(t)|≤C_p [((1+t)/2)^m+((1−t)/2)^m].

Functional calculus yields |S_n|≤C_p(Q_+^m+Q_-^m). By the diagonal bound and the spectral Cauchy–Schwarz inequality (factor S_n as sign(S_n)|S_n|),

|⟨1_y,S_n1_x⟩|≤[⟨1_y,|S_n|1_y⟩⟨1_x,|S_n|1_x⟩]^(1/2)
               =O_p((n+1)^(-1/2))

uniformly over both x,y. Division by μ(y)≥1/6 gives exactly the same uniform O_p((n+1)^(-1/2)) for the fraction of a radius-n sphere lying in any specified A-vertex orbit. Splitting ball sums at radius R/2 and using geometric sphere growth proves the ball claim.

The complementary box estimate thus sharpens, for all T≥1 and n≥0, to

**|{h∈H : D_out(h)≤T, ||h||_p≤p^n}| ≪_p T³ p^(2n)/√(n+1).**

No archimedean bound on the counted elements is imposed. The rate is universal over all such infinite A quotient graphs because unit lower vertex/edge weights and the existence of an infinite ray give Nash's inequality. There is still no contradiction: the hypotheses only guarantee individual local density/full complementary adelic density, not any positive fraction with bounded p-size in these boxes. In particular one cannot use lattice equidistribution to supply the missing lower bound.

