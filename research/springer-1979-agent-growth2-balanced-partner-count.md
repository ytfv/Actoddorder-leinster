# Exact balanced-adelic partner counting and rational geodesic escape

2026-12-30. This note strengthens the rational partner-graph obstruction (358d00b) in the **finite-adelically dense branch**. It also gives explicit limitations of partner density alone. Nothing here proves that full Springer uniqueness forces the missing real nonescape.

Let H≤SL₂(Q) be NIU, and assume H is dense in SL₂(A_f). Put K=∏_p SL₂(Z_p), Γ=H∩SL₂(Z). Choose a rational line x₀ and a distinct partner y₀ such that Stab_H(x₀)=Stab_H(y₀), projectively. This is always possible: if any projective stabilizer is nontrivial, take an eigenline of its split semisimple element and its other eigenline, as in 358d00b; otherwise every stabilizer is trivial projectively and any distinct pair works. Then

F:H x₀→H y₀, F(hx₀)=hy₀

is a bijection. Let B∈SL₂(Q) carry the two standard coordinate lines to x₀,y₀ (choose representatives of x₀,y₀ and scale one by reciprocal determinant). The right translate HB is dense in SL₂(A_f).

For a rational projective point x write U(x) for the sup norm of a primitive integer column representing it. For an ordered distinct pair (x,y), let D(x,y)=|det(u,v)|, positive integer for primitive u,v. This is invariant under Γ and SL₂(Z).

## 1. Balanced local cosets: exact count

For a prime p and k≥1, consider matrices g_p∈SL₂(Q_p) of max norm p^k such that **both columns** of p^k g_p are primitive over Z_p (each has at least one unit coordinate). The number of left SL₂(Z_p)-cosets meeting this set is exactly

p^(2k−1)(p−1).

Proof: A=p^k g_p is an integral primitive matrix of determinant p^(2k). Left multiplication by SL₂(Z_p) preserves its row lattice. Conversely equality of row lattices means two such A differ by left multiplication by an integral invertible matrix, necessarily of determinant one. Its row lattice has elementary divisors (1,p^(2k)), so is the kernel of a surjective Z_p-linear map Z_p²→Z/p^(2k) up to multiplication of that map by a unit. There are p^(2k−1)(p+1) such lattices, each mod-p row-line direction occurring p^(2k−1) times (equivalently, count primitive pairs modulo p^(2k) up to units). Mod-p A has rank one. Both its columns are nonzero iff its kernel line is not either coordinate axis. Hence p−1 of the p+1 possible reduction directions are allowed, proving the formula. At k=0 the unique integral coset qualifies.

For d≥1 define a **balanced coset of denominator d** of K\SL₂(A_f) by this condition at every p^k||d, and the integral coset outside d. Since the local conditions are left-K invariant, this is well-defined. Their exact number is

**b(d)=∏_{p^k||d} p^(2k−1)(p−1)=d φ(d)**,

where φ is Euler's totient. There are

**∑_{d≤T} b(d)=T³/(3ζ(2))+O(T² log(2T))**

balanced cosets up to denominator T. Indeed dφ(d)=d²∑_{e|d} μ(e)/e, and sum using ∑_{j≤u} j²=u³/3+O(u²+1) and the absolutely convergent Möbius series for 1/ζ(2).

## 2. Balanced cosets inject into the rational partner graph

Each such left coset is open and meets HB by density. Choose g=hB in it. Its rational common denominator is d, and the two columns of A=d g are primitive integer columns globally: at p|d by balance, at p∤d because g integral determinant one and d a unit. We thus have

x=h x₀, y=h y₀=F(x), D(x,y)=d².

Moreover, **different balanced cosets give different x, and different y**. If x repeats, then y repeats by the partner map. Their determinant D fixes d. The two integer primitive column representatives are then fixed up to individual signs; determinant positive forces the signs to agree, so the matrices g agree up to −I and have the same left K-coset. Bijectivity of F gives the same statement for a repeating y.

This works for *every* choice of representatives, not merely some optimally chosen family. It directly counts distinct line pairs rather than matrices; the bound cannot be evaded by many representatives having the same rational pair and differing by split scalar factors.

In particular, the number of H-orbit rational lines with partner determinant a perfect square ≤T² is at least T³/(3ζ(2))+O(T² log T). This lower count places no archimedean height bound on the lines.

## 3. Strong archimedean escape: partner geodesics, not just matrices

There are O(R²) primitive rational lines of height ≤R. For any selection of one balanced-coset representative for each d≤T, at most O(T^(3−2ε)) of them can have either endpoint of height ≤T^(3/2−ε), since both endpoint projections are injective.

Since D=d²≤T², for all remaining pairs the real chordal separation satisfies

δ_∞(x,y)=D/(U(x)U(y))≤T^(−1+2ε).

One can strengthen this to a uniform statement over all possible representatives and Γ-left translates. Fix r≥0. If a balanced coset d≤T has *any* HB representative with real chordal gap ≥c exp(−r), choose one such representative. Then

U(x)U(y) ≤ c⁻¹ d² exp(r) ≤ c⁻¹ T² exp(r),

so at least one endpoint has height ≤c^(−1/2) T exp(r/2). The injectivity just proved implies

**# {balanced cosets d≤T admitting a representative with δ_∞≥c exp(−r)} ≪_c T² exp(r).**

In particular this bounds the number with *any* Γ-left translate attaining that gap because Γ≤K fixes the left adelic coset and acts on the partner graph. This is stronger than bounding the number for an arbitrarily chosen real representative.

Geometric formulation: let L(x,y) be the real hyperbolic geodesic with the two endpoints. For the chordal metric using Euclidean vector norms, δ_e=1/cosh dist(i,L(x,y)). This follows by real compact rotations preserving i and the chordal metric, reducing to a vertical line with endpoints at a and ∞, for which distance=asinh|a|. Sup-norm and Euclidean chordal metrics are equivalent up to numerical factors. If the image geodesic in Γ\H² meets the projection of the radius-r ball about i, a Γ-translate has δ_e≥1/cosh r. Thus

**# balanced cosets d≤T whose partner geodesic can meet that radius-r region ≪ T² exp(r).**

For r=(1−ε)log T the proportion is O(T^(-ε)). Since for any fixed compact region of Γ\H² one can choose a finite radius about i whose projection covers it, almost all balanced cosets have every partner geodesic representative avoiding that compact. The quantitative statement is independent of optimizing the archimedean size of rational matrix representatives.

This provides a concrete sufficient route to contradiction: prove from Springer that at least a positive fraction of balanced partner Hecke cosets have geodesics returning to one fixed compact real region. Neither finite-adelic density nor commensuration by itself has been shown to imply such a recurrence or nonescape. One must not infer joint density in the full product of real and finite adeles: the rational diagonal is discrete there.

## 4. Full determinant surjectivity with controlled *denominator*, but not height

Still in the full finite-adelic density branch, every positive integer D occurs as the determinant of a partner pair, and it can be realized with an explicit denominator bound for h. Write m_p=v_p(D), a_p=ceil(m_p/2), b_p=floor(m_p/2). In local standard-line coordinates take, at p|D,

g_p = [[p^(−a_p), c_p p^(−b_p)], [0, p^(a_p)]],

where c_p is any unit. This determinant-one matrix has column norms p^(a_p) and p^(b_p), so its pair chordal depth is exactly m_p and max matrix norm p^(a_p). Set g_p=I at other primes. The set where each prescribed column norm and each relevant local pair type persists is open in the finite adeles (use K outside a finite set). Density of HB supplies g=hB in it. Consequently

D(hx₀,hy₀)=D,  common denominator(h)≤common denominator(B)·∏_p p^ceil(m_p/2)
 = common denominator(B)·sqrt(D·squarefreePart(D)).

Here squarefreePart(D) means the squarefree parity part, product of primes with odd exponent. The bound uses denominator submultiplicativity and determinant-one inverse denominator equality. For g itself the bound ∏p^ceil(m_p/2) is optimal from the relation between its two column norms. This proves a genuine upper cost on realizing all determinant strata, but excludes no possibility of huge real height.

The local pair type can be refined beyond depth. The action of SL₂(Z_p) on ordered rational local pairs is transitive on the first point. Normalize first point to [1:0] and the second (when depth m≥1) to [1:t] with v_p(t)=m. The first-point stabilizer acts on t by t→t/[a²(1+bt/a)] with a unit and b integral. Thus the orbit at depth m is specified precisely by the unit t/p^m modulo (Z_p^×)²(1+p^m Z_p). Depth zero is one orbit. For odd p there are two unit classes at every m≥1; for p=2 there are one, two, or four classes according as m=1, m=2, or m≥3 (elementary unit-square structure mod 2^m). The matrices just displayed realize each unit class by choice of c_p. Full adelic density therefore realizes all combinations at each exact D with the same denominator upper bound. Distinct combinations give distinct integral orbits (hence distinct Γ-orbits). This local refinement is weaker in total count than the balanced-coset formula but applies to nonsquare D too.

## 5. Exact limitations of pair density

Even a fixed-point-free involution of the whole rational projective line, with graph dense in every finite local product of ordered-pair spaces and also in the real factor jointly with any finite list, can have arbitrarily sparse rational height count. Enumerate all rational lines and a countable basis of such finite-product nonempty pair open sets. At stage i pair the next still-unpaired rational line (if any) with a fresh line of height >2^(i²). Also meet the next basis open set by taking two fresh rational lines satisfying its coordinate restrictions, both of height >2^(i²), and pair them. Weak approximation for rational points gives infinitely many choices in each product of nonempty local neighborhoods; shrink the prescribed pair set to a product of coordinate neighborhoods ensuring distinct points. Thus all lines are eventually paired, the graph is jointly locally dense, and the number of graph pairs with both heights ≤T is O(sqrt(log(2T))). This example does not assert rational Möbius equivariance or produce a Springer group. It shows exactly why graph density alone cannot supply positive lower height growth.

A genuine group-equivariant cofinite-density example follows from the earlier free construction c09e287. There F_q is a free NIU subgroup of SL₂(Q) dense jointly in the real place and all finite places except a reserved q, with disjoint q-ping-pong balls and generator weights L_i satisfying 2Σq^(−εL_i)≤1/2. Choose distinct rational lines x₀,y₀ outside every ping-pong ball (there are infinitely many in an omitted clopen region). Their orbits are free and disjoint because every nonidentity reduced word sends either outside direction into one of those balls. Hence the corresponding equivariant map is a bijection. Starting from primitive integer vectors v,w of q-norm one, every reduced word of weighted length L expands both by q^L. Its output pair δ_q is at most q^(−2L), using determinant-one and |det(v,w)|_q≤1. Thus the primitive integer output pair has determinant at least q^(2L), forcing maximum rational line height ≥q^L/sqrt(2). The weighted word count in c09e287 now gives O_ε(T^ε) partner pairs with both heights ≤T. Their graph is jointly dense at all the nonreserved local factors by free-group density there. This is a true all-word-equivariant sparse graph, but omits q-density and has nontrivial finite quotients, neither of which may be overlooked.

## Status

The balanced adelic count is a substantial strengthening of the earlier overall matrix-height obstruction: its cubic count descends injectively to each endpoint coordinate, and yields quantitative escape of partner geodesics even after optimizing every permissible integral left translate. It applies only in the full finite-adelic-density branch. The finite-adelically-discrete branch has no such balanced-coset surjection. In neither branch has representation uniqueness been shown to contradict the resulting escape.
