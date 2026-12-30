# Perfect rational stage obstructions and two-torsion-generator classification

## 1. No perfect p-discrete rational group, even without finite generation

**Proposition.** A nontrivial subgroup K≤SL₂(R) acting on a tree without inversion and with finite vertex stabilizers cannot be perfect. In particular this holds for any subgroup K≤SL₂(Q) discrete in SL₂(Q_p), for any prime p.

**Proof.** A finite subgroup of SL₂(R) preserves an averaged positive definite real form, so conjugating by an orientation-preserving real basis puts it in SO(2); hence it is cyclic. Every finite-order real determinant-one matrix A has a canonical oriented angle θ(A)∈R/Z: its rotation angle after conjugacy into SO(2) by an orientation-preserving basis. This is invariant under conjugation by SL₂(R). For noncentral A, trace fixes the cosine and the orientation sign of det(v,Av) for nonzero real v fixes the sine sign, so the angle is indeed independent of the positive-oriented conjugation. For ±I the angles are 0 and 1/2. On each finite subgroup this is an injective homomorphism to R/Z (in fact Q/Z).

By Bass–Serre theory the quotient graph of the tree describes K as the fundamental group of a graph of finite groups. On every vertex group use its angle homomorphism. The two copies of any edge element in adjacent vertex groups are conjugate in K by the graph-of-groups choices, so their angles agree. The vertex homomorphisms therefore extend to an abelian homomorphism K→R/Z by sending all stable letters to zero. If any vertex stabilizer is nontrivial, the homomorphism is nontrivial. If all are trivial, K is a free group, and if nontrivial it has nontrivial abelianization. Thus K is never nontrivial perfect. Infinite quotient graphs cause no problem: a graph-of-groups presentation uses all its stable letters and vertices, with the same compatible angle assignments.

For a p-discrete K the Bruhat–Tits tree action has finite vertex stabilizers, as these are intersections of a discrete subgroup with compact open local groups. SL₂ acts without inversions (or one can subdivide). This proves the asserted p-adic case. ∎

This is stronger than the usual argument that a discrete p-adic rational subgroup has a nontrivial finite quotient: even the abelianization must be nonzero.

## 2. Real-discrete perfect rational groups are impossible

Let K≤SL₂(Q) be finitely generated and real discrete. If elementary, it is virtually solvable and, in rank one here, has a nontrivial finite/abelian quotient unless trivial: finite subgroups are cyclic; infinite elementary discrete groups project to cyclic or dihedral groups (parabolic stabilizers cyclic as well), and central lifts cannot make a nontrivial solvable group perfect.

Otherwise project to PSL₂(R). The projective group is finitely generated Fuchsian. Its noncentral finite-order rational SL₂ lifts have eigenvalues of order 3,4,6, since their cyclotomic degrees are at most two; projective torsion orders are therefore only 2 or 3.

If the quotient orbifold is noncompact, its finitely generated group has the usual free product of cyclic finite cone groups and a free group presentation, hence nonzero abelianization unless trivial. If compact of genus ≥1, the surface-orbifold presentation gives an infinite cyclic quotient using a handle generator. If compact genus zero, hyperbolicity forces at least four cone points because every cone order is 2 or 3 and a triangle has reciprocal sum at least 1. Some cone order then repeats; sending those two cone generators to 1 and −1 in Z/m for their common order m, and all other generators to zero, respects the product relation and yields a nontrivial cyclic quotient. Thus in every nontrivial case the projective group's abelianization is nonzero; since it is a quotient of K, K cannot be perfect.

Consequently a nontrivial finitely generated perfect rational subgroup is **nondiscrete at every individual local place**, regardless of NIU. This does not itself contradict discreteness in the full denominator-support product; doing so would require the unresolved irreducible-subgroup arithmeticity step discussed previously.

## 3. Perfect rational groups must be unbounded at both 2 and 3

If a subgroup of SL₂(Q_p) is bounded, it preserves a Z_p-lattice: take the Z_p-span of its orbit of the standard lattice, which is bounded and contains that lattice. Conjugate the subgroup into SL₂(Z_p).

For p=2 or 3, each finite group SL₂(Z/p^nZ) is solvable: the mod-p base groups SL₂(F₂)≈S₃ and SL₂(F₃) (central extension of A₄) are solvable, and all principal congruence kernels in the further reductions are p-groups. The image of a perfect group in a solvable group is trivial. Hence a perfect subgroup of SL₂(Z_p) has trivial image mod p^n for every n and is itself trivial.

Thus any nontrivial perfect H≤SL₂(Q) must be unbounded at both p=2 and p=3. In particular no nontrivial perfect rational group is contained in any one-prime localization SL₂(Z[1/p]), even after rational conjugation. More generally its support of genuinely unbounded finite places must include 2 and 3. This is unconditional and does not require NIU.

## 4. Every rational subgroup generated by two torsion elements is virtually free

**Theorem.** Let A,B∈SL₂(Q) each have finite order, and K=<A,B>. Then K is virtually free. Consequently if nontrivial it cannot be perfect. Moreover when tr(AB) is nonintegral, K is NIU by an all-word tree certificate.

**Proof.** A central generator reduces the question to a finite cyclic group with possibly an additional central sign, which is finite. Otherwise the two projective matrices have orders r,s∈{2,3}; finite-order rational determinant-one matrices have cyclotomic eigenvalues of degree at most two, namely orders 1,2,3,4,6, and quotienting the central signs gives the asserted projective orders. Their traces x=tr A, y=tr B are integers. Put z=tr(AB)∈Q.

### Case z is integral

The Z-module R=Z I+Z A+Z B+Z AB is stable under multiplication by A and B and their inverses. This follows from A²=xA−I, B²=yB−I, A⁻¹=xI−A, B⁻¹=yI−B, and the trace identity
    BA = −AB + x B + y A + (z−xy)I.
For example BA and the squares suffice to rewrite any word in A,B in the indicated four basis elements with integer coefficients; alternatively directly multiply each of the four expressions by either generator using these identities. Hence all matrices in K belong to R, whose rational matrix entries have one uniform denominator bound D. The Z-span L of all K translates of Z² lies between Z² and D⁻¹Z², so is a free rank-two Z-lattice preserved by K. A rational basis of L conjugates K into SL₂(Z), which is virtually free. Subgroups of virtually free groups are virtually free.

### Case z is nonintegral

Choose p with v_p(z)<0. Then AB is hyperbolic on the p-adic Bruhat–Tits tree: its characteristic eigenvalues have different absolute values (the trace has absolute value >1 and determinant 1). The individual projective finite-order elements α,β act elliptically, fixing nonempty convex subtrees X,Y. If X and Y intersect then αβ fixes a vertex, contradictory to hyperbolicity. So X,Y are disjoint.

Every nontrivial power of α has exactly X as its fixed set, since its projective order is the prime r and that power generates the same cyclic group. Likewise each nontrivial power of β has fixed set Y. This observation holds also at the wild primes 2 and 3; no tame finite-order hypothesis is needed.

Let [x₀,y₀] be the bridge between X,Y (nearest points). For every nontrivial α-power, the first bridge edge at x₀ is moved to another outgoing edge: otherwise its adjacent vertex would be fixed and lie in X, contradicting the nearest-point property. Distinct α-powers give distinct outgoing bridge edges by applying the same argument to their quotient. Similarly distinct β-powers give distinct edges at y₀.

The Bass–Serre tree of the abstract free product C_r*C_s maps equivariantly to the Bruhat–Tits tree, by mapping the fundamental edge to the bridge and extending by the proposed homomorphism. Subdivide that fundamental edge to the bridge length. The outgoing-edge observation makes this map locally injective at all vertices (and trivially so at subdivision vertices). A locally injective map of trees that is isometric on edges is globally an isometric embedding: a reduced path maps to a reduced path, hence to a geodesic. Thus the natural projective homomorphism C_r*C_s→PGL₂(Q_p) is injective, and every cyclically reduced mixed word translates along the embedded Bass–Serre tree and is hyperbolic in the full tree. One can equivalently use ordinary bridge ping-pong for injectivity; the tree map also gives all-word hyperbolicity.

It follows that the projective image of K is C_r*C_s. Its central kernel in SL₂ is at most {±I}, so K is virtually free (lift a finite-index free subgroup; its central extension splits, or use projective tree action with finite stabilizers). All projectively infinite-order elements are conjugate to mixed cyclically reduced words and hyperbolic at p; finite-order lifts are semisimple or central in characteristic zero. Therefore no nonidentity unipotent occurs in K. This proves the theorem. ∎

Combining with §1, any nontrivial perfect rational subgroup generated by torsion elements must require more than two such generators. The theorem covers all possible rational finite projective orders, including the wild local primes.

## 5. Residual obstacle

These are unconditional class exclusions, not a general proof that finitely generated perfect Zariski-dense rational NIU groups cannot exist. Any such hypothetical group must have at least two genuinely unbounded finite places (2 and 3), be nondiscrete at every individual place, be not virtually free, and if torsion-generated cannot be generated by just two torsion elements. In a minimal denominator-product action it would be a genuinely irreducible discrete subgroup of a product with a finite-place factor, so its existence would refute Greenberg–Shalom (the *conditional* argument from the preceding note), but no unconditional argument eliminates that general class. No explicit perfect Zariski-dense rational NIU example has been found.

## 6. A general length-two trace criterion for boundedness

Let K be generated by finitely many matrices A₁,...,A_r∈SL₂(Q_p), or by their rational analogues evaluated at p. Then K is bounded if and only if all tr(A_i) and tr(A_iA_j) are p-integral.

Necessity follows from conjugation into SL₂(Z_p) via an invariant lattice. For sufficiency, put x_i=tr(A_i), z_ij=tr(A_iA_j). The identities
    A_i²=x_i A_i−I,   A_i⁻¹=x_i I−A_i,
    A_j A_i = −A_i A_j + x_i A_j + x_j A_i + (z_ij−x_i x_j)I
hold over any characteristic-zero coefficient field (and the relevant polynomial identities need no division by 2). The last follows by subtracting the Cayley–Hamilton identities for A_i,A_j from that for A_i+A_j, using det(A_i+A_j)=2+x_ix_j−z_ij. Any group word is therefore a Z_p-linear combination of the finitely many squarefree ordered monomials A_{i1}...A_{ik}, i₁<...<i_k: first eliminate inverses, then swap out-of-order adjacent factors (leading swap lowers inversion count, remaining terms have shorter word length) and eliminate repeated adjacent indices by the square identity. Induction on word length and inversions proves the claim. That finite span is bounded in M₂(Q_p), so all group matrices are bounded; the orbit-lattice argument of §3 follows.

The same proof over Z shows that if A_i∈SL₂(Q) and all singleton and pair traces are integers, the group preserves a rational rank-two Z-lattice and is conjugate into SL₂(Z), hence virtually free. No irreducibility hypothesis is needed for these boundedness statements.

Consequences for a hypothetical perfect rational group K generated by finitely many torsion elements: all singleton traces are integral. Since K must be unbounded at both 2 and 3 by §3, at each of those primes there must be at least one pair of generators whose product trace is nonintegral. Each such pair itself generates the exact projective free product of its finite cyclic factors described in §4, with an all-word NIU certificate. The two pairs need not be the same. In particular if all pair traces were integral, K could not be nontrivial perfect, regardless of the number of torsion generators. This gives a finite, exact trace test detecting necessary local phenomena, not a sufficient NIU or perfectness test for the full multi-generator group.

### Uniform word bound and direct trace-integrality proof (no lattice patch needed)

The squarefree-monomial rewriting gives a uniform explicit p-adic matrix norm bound. For the max-entry norm let M=max(1,||A_1||_p,...,||A_r||_p). Every ordered squarefree monomial has matrix norm at most M^r by nonarchimedean submultiplicativity, and each word is an integral coefficient combination of these monomials, so every group matrix has norm ≤M^r. This bound also holds for every positive power of every word. For a word g of trace t, Cayley-Hamilton gives the recurrence t_{n+1}=t t_n−t_{n−1} for t_n=tr(g^n), t_0=2, t_1=t. If |t|_p>1, induction by the strict ultrametric inequality gives |t_n|_p=|t|_p^n (at the first step |t²|_p>|2|_p). This contradicts the uniform bound |t_n|_p≤M^r. Thus every word trace has |t|_p≤1, with no word-length dependence. The proof requires only the generator and pair-product trace conditions already stated.

### Derived subgroup is itself unbounded wherever a Zariski-dense image is unbounded

Let H≤SL₂(Q) be Zariski dense and unbounded at p. Choose h∈H with p-nonintegral trace: if H is finitely generated this follows from the length-two criterion; in general some such h exists because if all traces were p-integral, a basis of four group matrices and their trace pairing would bound all group matrices. The two eigenvalues of h lie in Q_p and have unequal absolute values, say |λ|_p>1 (the characteristic discriminant t²−4 has square root locally by the usual large-trace/Newton argument; alternatively use the eigenvalue extension, with the same valuation bounds). In an eigenbasis h=diag(λ,λ⁻¹), choose g∈H whose offdiagonal entries b,c are both nonzero, possible by Zariski density. The elementary commutator computation gives
    tr([h^n,g]) = 2 − bc (λ^n−λ⁻ⁿ)².
Thus |tr([h^n,g])|_p grows without bound as n tends to infinity. In particular [H,H] is unbounded at p. The same calculation also explains a limitation: for infinite-order h and b,c≠0 this family cannot have trace exactly 2; the gap is a fixed nonzero coefficient times the square of an eigenvalue difference. Large negative valuations of genuine commutator traces therefore do not themselves produce a unipotent.

### Lean verification record

The standalone file `Springer/LocalTraceIdentities.lean` at commit `feb3e407b02a987c3814c100cd535d38bb6dd130` passed GitHub Actions run [52724115740](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52724115740), job 163176951990, using the locked Lean 4.38.0-rc2 Mathlib toolchain on the research branch. All seven printed declarations depended on exactly `[propext, Classical.choice, Quot.sound]`: anticommutator, cayley_hamilton, upper_trace_delta, upper_commutator_trace, traceless_commutator_trace, nilpotent_commutator_trace, and trace_two_commutator_scaling. No sorryAx or Lean error was reported; only unused-tactic linter warnings. The earlier failed run's residual vecMul expansion was fixed in feb3e407. The formal file checks the elementary identities, not the full word-integrality module argument or the existence of a trace-two element. The latter remains unresolved.
