# Actual residual A: exterior square commutator and marked-length cost

Status: new exact congruence alignment and local cancellation constraint in actual finite-adelically-discrete branch. Let S minimal nonempty denominator support with infinite A=H∩SL₂Z[1/S], individually discrete at each p∈S, commensurated and dense in K^S=∏_{q∉S}SL₂Z_q. H has full complementary density and exact support product law. No integral infinite-order element yet.

## 1. Exact exterior square commutator alignment

Let Q,R disjoint finite sets of outside primes. Let h=xy be any factorization with x∈H_{S∪Q}, y∈H_{S∪R} (exists by support law). For a∈A insert X=xa, Y=a⁻¹y, so XY=h and exterior supports unchanged. At q∈Q set L_q=K_q∩x_q⁻¹K_qx_q. At r∈R set L_r=K_r∩y_r⁻¹K_ry_r. Impose
    a_q ∈ L_q y_q   (q∈Q),
    a_r ∈ x_r⁻¹ L_r (r∈R).
These are nonempty compact-open cosets in respective K, since y_q and x_r integral; A-density in K^S supplies simultaneous a₀∈A.

At q∈Q, X Y X⁻¹=x y a⁻¹ x⁻¹ is integral because y a⁻¹∈L_q; Y itself integral. At r∈R, Y X Y⁻¹=a⁻¹ y x a y⁻¹ a is integral because x a∈L_r; X itself integral. All other outside primes already integral. Hence
    c=[X,Y]∈A.
This is exact arithmetic alignment of the elementary exterior square; no local approximation rate assumption.

All allowed a form a right coset a₀ B of finite-index subgroup B≤A:
    B_q=a₀,q⁻¹ L_q a₀,q  (q∈Q),
    B_r=L_r (r∈R),
    B=A∩these outside compact-open conditions.
By A density,
    [A:B]=∏_{q∈Q} [K_q:L_q] ·∏_{r∈R}[K_r:L_r]
           =∏_{active q} q^{2k_q−1}(q+1),
where k_q exterior Cartan depth of h_q (of x_q or y_q respectively), active means k_q≥1. Write this index N≤ D_out(h)^3 (each factor q^{2k−1}(q+1)≤q^{3k}). Thus [Xb,b⁻¹Y]∈A for every b∈B.

## 2. Force nontrivial commutator with logarithmic-length correction

Suppose h noncentral. Fix nonabelian free Schottky subgroup K≤A, with two chosen generators, possible from p-discrete nonelementary A via tree ping-pong. K∩B index≤N. A free word ball radius R₀=C log(2N) contains >N·C' R₀ words for sufficiently large fixed C. Pigeonhole one right coset of K∩B with >C'R₀ words and take differences using one fixed word in that coset to obtain >C'R₀ distinct elements of K∩B each length≤2R₀. If all commute, lie in cyclic subgroup, whose intersection with that ball has O(R₀) elements uniformly (cyclically reduced core length≥1). Choose noncommuting b₁,b₂ of length O(log(2N)).

At least one b∈{1,b₁,b₂} gives nonidentity [Xb,b⁻¹Y]. Indeed [Xb,b⁻¹Y]=1 iff Xb commutes with h=XY. If all three commute, b₁,b₂ both belong to abelian rational centralizer of noncentral semisimple h, contradiction. Therefore short congruence correction forces nontrivial commutator in A, with p-norm of b bounded by N^{C_p} (fixed Schottky generators, p∈S). This does not require an effective choice of the initial a₀.

## 3. Local near-identity cost

Now fix p∈S and suppose h_p∈I+p^M M₂(Z_p) (M≥1). Since A p-discrete there is fixed m₀ such that A∩(I+p^{m₀}M₂(Z_p))={I}. Let k=log_p||X_p||_max≥0. For corrected X'=Xb, k'≤ k+C log_p(2N). Using Y'=X'⁻¹h,
    [X',Y']=h X'⁻¹ h⁻¹ X'.
The difference X'⁻¹ h⁻¹ X'−I has entry valuations ≥M−2k' (norm X'=norm inverse for SL₂), and h near identity preserves this bound. If M−2k'≥m₀, the nonidentity commutator in A must equal I, impossible.

Consequently for ANY initial factorization h=xy and ANY exact alignment a₀ as in section1, a noncentral h with p-depth M must satisfy
    log_p||(x a₀)_p||_max ≥ (M−m₀)/2 − C log_p(2N).
Since Y=(X⁻¹h) and h integral, ||Y_p||=||X_p||, so both adjusted factors must pay the same p-norm cost. This is a local exterior-square cancellation obstruction, no real growth input. It applies separately at every p∈S where h is sufficiently close to identity. If M not larger than log exterior index it may be vacuous.

For outside primes away from fixed bad set of a finitely generated ZD core of A, one can also choose initial a₀ in that core with p-norm polynomial in D_out(h), **conditional on uniform congruence diameter of its actual images and full product surjectivity at the required moduli** (as in the earlier superapprox note): the compact coset conditions only depend on modulus dividing product q^{2k_q} and words of O(log modulus) suffice by expander diameter. This still leaves ||x_p|| uncontrolled. The support product law gives existence of x,y, not upper bounds on their inside norms (and sparsity countermodels already show why no such bound follows from support law alone). Thus the exact lower bound does not yet contradict p-density or produce commutator with integral S traces.

## 4. Local axis alignment and the overlap-period barrier

For h∈H commensurating A, b∈A, the orbit of A coset under b in finite double coset gives some m≤[A:A∩h⁻¹Ah] with h b^m h⁻¹∈A. Then [h,b^m]∈A. At p∈S, if h_p elliptic and fixes both a vertex v and b^m v, then h and b^m h^-1 b^-m have common fixed vertex b^m v, hence [h,b^m] elliptic in T_p. In a discrete A this means finite order (finite vertex stabilizer). If b chosen in sufficiently deep fixed congruence torsionfree core and h-conjugate also in that core, commutator must be identity. In particular the axis of b, if contained in fixed apartment/subtree of h_p along a full translation segment of b^m, would force exact commutation.

But density of periodic endpoints of A or alignment over any fixed segment does not ensure overlap length ≥mℓ_p(b); m may grow with exterior denominator. This is the same moving-period obstruction in an exact tree formulation. If h has infinite order and is p-elliptic, while a∈A noncommuting with h, any minimal exponent m_n with h^n a^{m_n}h^-n∈A tends to infinity as |n|→∞: otherwise bounded m gives infinitely many distinct such conjugates in a compact subset of G_p (powers h^n bounded), impossible p-discreteness. Distinctness follows since equality across n would give h^k centralizing a^m for k≠0, and noncentral infinite-order rational semisimple powers have same centralizer torus. Thus even for a fixed cyclic commensuration sequence, bounded periods cannot be assumed.

## 5. Multiple marked lengths: incompatibility but no forced proportionality

For distinct p,p'∈S the minimal A-invariant trees are the full Bruhat–Tits trees: nonempty limit sets of A are preserved by commensuration, hence by dense H projection in each local group after closure, so full boundary; convex hull full tree. Every infinite-order a∈A hyperbolic at both (p-discrete, finite compact stabilizers). Its translation lengths ℓ_p(a), ℓ_p'(a) are homogeneous and invariant under partial H-conjugation; power passage gives exact commensuration invariance.

These marked length functions cannot be proportional: minimal irreducible tree actions with proportional marked translation lengths are equivariantly isometric after scaling (Culler–Morgan marked-length rigidity, or reconstruction of branch-point distances from lengths of products of hyperbolics). Full regular trees have different valences p+1 and p'+1, which a scaled isometry preserves as branching degree. In particular for any putative constant c, a uniform additive bound |ℓ_p'(a)−cℓ_p(a)|≤C would imply exact proportionality by powers, impossible. There must be elements with distinct ratios.

One can identify dense subsets of periodic attracting endpoints across the two trees: if two elements of discrete A share a boundary endpoint, they lie in common cyclic-up-to-finite stabilizer (kernel of Busemann translation bounded finite; torsionfree finite index if desired), hence determine the same endpoint on the other tree with compatible sign. This gives a marked equivariant correspondence of periodic endpoints, compatible with H partial conjugation via powers. If H projections jointly dense in the two local factors, the graph of that correspondence is dense (orbit of one periodic pair dense), so no continuous extension. Without joint density or finite-rank cocompactness, commensuration supplies only this periodic correspondence, not a continuous boundary map nor proportional lengths. The distinct marked-length ratios are not by themselves an algebraic contradiction.

**Remaining gap:** upper bound on adjusted inside factor norms, or alignment over an entire moving translation period, or forced marked-length proportionality. No such bound has been derived from actual H perfectness/full irreducible uniqueness. All exact square commutator and marked-length constraints above are compatible with current unresolved finite-adelic discrete branch.
