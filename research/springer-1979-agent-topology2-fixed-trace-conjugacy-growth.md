# Fixed nonsplit trace conjugacy: exact counts and compulsory real/inside escape

This note tests the direct fixed-trace counting route in the mixed discrete residual branch. It uses the NIU global height bound

    # {g∈H : ht(g)≤T} = O_H(T²),

for ht(g)=max(D,max|A_ij|) with g=A/D minimally cleared, from the research checkpoint e011b1f111a0b3a8ccd4223e6b357be3a3c0db13. We work with SL₂ lifts, using projective tree geometry when appropriate. Constants depend on H, a fixed selected element, or a fixed real compact set, not on the growing denominator parameter.

The conclusions give exact lower counts and sharpened escape, but do not control the missing inside/real cost.

## 1. Choose a fixed trace with exact local displacement geometry

By joint density in every finite set of local factors, choose h₀∈H such that:
- its real trace lies in (0,1/2), so it is a noncentral elliptic of infinite order and its characteristic discriminant is negative, hence nonsplit over Q;
- at every prime in the finite minimal residual support S, h₀ is integral and its reduction has irreducible characteristic polynomial (choose a norm-one element of the quadratic residue-field extension outside the base residue field and lift its determinant-one multiplication matrix).

At all but finitely many primes outside S, h₀ is integral and its discriminant is a unit. These are the good primes, split into split/inert according to the fixed imaginary quadratic eigenfield. Write D₀ for the fixed common denominator of h₀. Its good primes and all primes of S do not divide D₀.

At a good inert prime q, the fixed set of h₀ on the Bruhat–Tits tree is exactly the base vertex o_q. The integral matrix fixes o_q, and fixes no neighbor because no line modulo q is invariant under irreducible reduction; any other fixed vertex would give a fixed neighbor along the path. At a good split prime q, integral diagonalization gives two unit eigenvalues distinct modulo q. Its fixed set is exactly their apartment axis: each vertex of the axis is fixed, and reduction there fixes its two axis-neighbor directions and no other neighbor, so no vertex off the axis can be fixed.

For x=g h₀ g⁻¹, these fixed sets are transported by g. For an elliptic tree isometry without inversions, displacement of o is twice its distance to the fixed subtree: if y is the nearest point of that subtree, the two paths from y to o and to x o cannot share their first edge beyond y, since it would be fixed. Thus

    d(o_q,x o_q)=2r_q,
    r_q=dist(o_q,Fix_q(x)).

In SL₂, the max-norm is related to tree displacement by d(o,go)=2 log_q||g||_q. Therefore the local denominator exponent of x is **exactly r_q**. At an inert prime this is the even distance d(o,g o), so ||x||_q=||g||_q². At split primes r_q can be any nonnegative integer, since the nearest vertex of an axis can have either type.

## 2. Exact lower counts in the complementary conjugacy projection

Let J be a finite set of good outside primes. Prescribe a radius r_q at each q∈J, even for inert q, arbitrary for split q. At an inert prime, every vertex y of radius r_q and type of o_q can be the unique fixed vertex of g h₀g⁻¹. At a split prime, every vertex y of radius r_q can be the nearest vertex of a chosen apartment to o_q: for r_q>0 choose two distinct outgoing directions at y different from the one to o_q, and extend to ends; for radius zero take any axis through o_q. Local PSL₂ is transitive on ordered distinct boundary pairs (scale the two representing columns to obtain determinant one), and on vertices of each type, so these configurations are realizable by local conjugators.

The chosen nearest fixed point is a locally constant condition on the conjugator: one can prescribe the image x o of the base vertex, whose midpoint with o along the geodesic segment is that nearest point. At inert primes one can equivalently prescribe g o directly. Complementary density of H allows these finitely many open prescriptions and requires g to be in the integral compact open at every remaining outside prime. Conjugation by integral matrices there preserves the max-norm of h₀ (both the conjugator and its inverse preserve the sup norm). Thus every resulting x has complementary common denominator precisely

    D_out(x) = D₀ ∏_{q∈J} q^(r_q),

and different tuples of nearest vertices give different rational conjugates (the fixed sets determine the tuples).

The number of vertices in radius-r sphere is (q+1)q^(r−1) for r>0 and one for r=0, so

    **# distinct conjugates at this complementary shell
         ≥ ∏_{q∈J,r_q>0}(q+1)q^(r_q−1) ≥ ∏_{q∈J}q^(r_q).**

This does not count all points of the local conjugacy orbit; it is a deliberately injective finite subset.

By the prime number theorem for arithmetic progressions applied to the nontrivial quadratic splitting character, there are ≫T/log T good split primes in [T/2,T] and similarly many inert primes in that interval. Taking single split primes q≈T, radius r=1, gives ≫T²/log T distinct fixed-trace conjugates with complementary denominator ≤D₀T. Taking single inert primes q≈sqrt(T), radius r=2, gives ≫T^(3/2)/log T distinct conjugates with complementary denominator ≤D₀T. Different primes produce distinct denominators and hence distinct elements; no assertion on the inside denominators or real matrix sizes has been made yet.

Observe the exact spectral cost: the displacement of x itself at these outside primes is 2r, so the product-shadow upper exponent on such a shell is Σ_q 2s_q r_q, always at least Σ_q(log q)r_q because s_q≥(log q)/2. Thus this fixed-trace lower count fits the joint shadow upper bound even at the *minimum* critical exponents. Conjugation doubling the displacement removes the apparent exponent deficit. There is no contradiction of the two shell counts.

## 3. A clean dichotomy for imposing a simultaneous REAL bound

The real closure of the residual A is either discrete or the full real projective group. Indeed the identity component of that closure is unchanged by finite-index passage, so commensuration by dense H makes it normal in PSL₂(R). If nontrivial it is the full simple real group; otherwise the closed real Lie subgroup is discrete.

In the real-dense A case, H is jointly dense in the real factor and its full complementary restricted product. To prove this, given a real open set and a complementary open neighborhood, first choose h with the complementary coordinate in the latter. Right multiply by a∈A lying in a sufficiently small complementary compact-open subgroup U of K to remain in the chosen neighborhood. A∩U has finite index in A, hence is still real-dense: its real closure is a closed finite-index subgroup of the connected PSL₂(R), necessarily all. Thus this right multiplication can achieve any prescribed real neighborhood simultaneously.

Consequently all the finite lower counts of §2 in this case can be obtained with g_R in one fixed relatively compact real neighborhood of identity, so the conjugates x_R have uniformly bounded norms. In fact at the *fixed* complementary shell D₀ (take all conjugators in K), there are infinitely many distinct rational fixed-trace conjugates with real norm bounded by the same constant: A is jointly dense in real×K by the same argument, and the local conjugacy orbit of h₀ under K_q at any good prime is infinite (its torus centralizer is a proper subgroup with empty interior in K_q). Prescribe arbitrarily many distinct local conjugates in disjoint neighborhoods, and choose rational approximants in A with real part in the fixed compact neighborhood. Complementary integrality of g keeps D_out(x)=D₀ exactly. By mixed inside-p/complement discreteness all these points must escape in the inside denominator.

In the real-discrete A case one instead has diagonal discreteness of H in PSL₂(R)×G_A by the same compact-open argument as for the inside p: a real identity neighborhood meeting A discretely times K meets H only in the identity. Thus the intersection with every fixed real+complement compact is finite. The simultaneous real-bounded lower construction above cannot be assumed in this branch.

This provides a conditional genuine answer to the joint real/complement counting question, not just a restatement of weak approximation. It does not give a bound on the missing inside-prime cost.

## 4. Exact quadratic full-height relation gives a stronger escape theorem

Restrict conjugators to the subset C_inert of H integral outside S and the good inert primes (allow any of those inert primes to have nontrivial denominator). For every g in this subset, the fixed-vertex geometry of §1 at all primes where g is nonintegral, and norm preservation at every other prime, gives the exact full denominator relation

    D(g h₀ g⁻¹) = D₀ · D(g)².

There is a matching uniform quadratic real-norm comparison. Conjugate the fixed real elliptic h₀ to a rotation R_θ by a fixed real change of basis C; sin θ≠0. Apply a real singular-value decomposition to g C, with singular values σ,σ⁻¹ (normalize C to determinant one, up to the harmless choice of sign of the rotation). The remaining compact rotation factor commutes with R_θ. Conjugating R_θ by diag(σ,σ⁻¹) has off-diagonal magnitude |sin θ|σ² and norm bounded above by σ². Since C is fixed, the Euclidean operator norm comparison is

    ||g h₀g⁻¹||∞ ≍_{h₀} ||g||∞².

Sup-norm and Euclidean norm are comparable, and ht(g) is comparable to D(g)||g||∞. Consequently

    **ht(g h₀ g⁻¹) ≍_{h₀} ht(g)²  for all g∈C_inert.**

Apply the global NIU O_H(T²) height estimate to these *conjugators*: the number of distinct conjugates from C_inert of full height ≤T is at most the number of conjugators of height ≤C sqrt(T), hence

    **# {g h₀ g⁻¹ : g∈C_inert, ht(g h₀g⁻¹)≤T} = O_{H,h₀}(T).**

This is much stronger than simply counting all rational matrices of that fixed trace. By §2 the same family contains ≫T^(3/2)/log T distinct conjugates with complementary denominator ≤D₀ T (use a single good inert prime q≈sqrt(T), radius two). Hence for any ε>0, the fraction of this selected complementary-low family whose full height is ≤T^(3/2−ε) is O(T^(−ε)log T). Almost all must escape to substantially larger full height. If A is real-dense, the family can be chosen real-bounded by §3; then the *inside-S denominator of x itself* must exceed a constant times T^(1/2−ε) for almost all selected conjugates. This is a quantitative forced inside escape independent of any p-adic trace cancellation, because conjugation at these primes squares the denominator exactly.

One can equivalently count the conjugators at single inert primes q≈T: there are ≫T³/log T distinct selected vertex cosets; if real-bounded, those with D_S(g)≤T^(1/2−ε) have height O(T^(3/2−ε)) and count O(T^(3−2ε)), forcing the stated escape after squaring.

For comparison, even the unrestricted rational fixed-trace class has elementary upper exponent compatible with the lower counts of §2 if real and full denominator bounds could be met. Write τ=tr h₀ and x=[[a,b],[c,a']]/D, so a'=Dτ−a and bc=a(Dτ−a)−D²≠0 (nonsplit discriminant). At fixed denominator D and bounded real norm R there are O_R(D) possible a, and each nonzero integer right-hand side has O_ε(D^ε) divisors, by the elementary divisor bound. Thus O_{R,ε}(D^(1+ε)) rational matrices at fixed D, O(T^(2+ε)) over all D≤T, and O(T^(3/2+ε)) over square D up to a fixed multiplier. The inert-only lower count matches this general exponent; the sharper O(T) above is a restriction of actual H-conjugators, not a dimension argument for all rational fixed-trace matrices.

## 5. Why the deep-congruence width does not control these fixed-trace representatives

For any b∈B(M), det b=1 gives tr(b)−2=−det(b−I), hence divisibility by M² outside S. For any fixed trace τ≠2, this excludes b with trace τ for sufficiently deep M. Thus one fixed nonidentity conjugacy class cannot provide the inner factors of uniform normal-width decompositions at arbitrary depths, irrespective of conjugation.

Our selected h₀ is even more strongly separated: τ∈(0,1/2) is rational nonintegral, integral at every prime in S, hence has a denominator at some outside prime q. At that q it is hyperbolic (|τ|_q>1). Every nonzero power of h₀ and every conjugate of that power is hyperbolic there, so none can belong to A, let alone B(M), which is integral there. Thus normal generation by B(M) does not directly control this fixed elliptic-real trace orbit.

Even if one instead starts with an infinite-order h₁∈A, taking its powers to reach deep congruences changes the trace and the fixed translation lengths. At a good odd prime q where its eigenvalues λ,λ⁻¹ are distinct modulo q, integral diagonalization over the unramified splitting extension identifies h₁^n∈K_q(k) with λ^n≡1 mod q^k. Write r for the order of λ modulo q and c=v_q(λ^r−1), finite since h₁ has infinite order. The elementary odd-prime lifting-the-exponent identity gives v_q(λ^(r m)−1)=c+v_q(m). Hence n must be divisible by r q^max(0,k−c). For increasing depths the powers, trace data, and inside/real lengths cannot be held fixed.

These observations explain why the fixed-class count cannot automatically import the width≤5 theorem as an upper-cost approximation scheme: that theorem allows entirely varying inner trace data and conjugators with uncontrolled inside/real size. No finite normal width by the conjugates of one fixed rational semisimple element has been deduced.

## Status

The sharp new constraint is the O(T) full-height count for the inert-supported conjugacy family, versus ≫T^(3/2)/log T complementary-bounded lower count (and in the real-dense A case genuinely real-bounded lower count). Thus there is compulsory polynomial escape, even in a fixed nonsplit elliptic-real conjugacy class with exact quadratic height distortion. The joint spectral shadow exponent is consistent with this because local conjugation doubles displacement. A contradiction would require a Springer-specific upper bound or nonescape mechanism for these fixed-class representatives, not just density of their local orbit or bounded normal width of unrelated deep congruence subgroups. No such mechanism is established.


## 6. All good square shells remove the prime-counting loss

The inert-only exact square family is not maximal. At a good **split** prime where the prescribed distance r from the base vertex to the target axis is even, its closest vertex y has the same type as o_q. Start with any conjugator mapping the ordered original axis to the target axis. Its image of o_q lies on that axis, of the same vertex type. Right multiplication by an element of the original split diagonal centralizer moves that image along the axis by any even number of edges, without changing the conjugate. Thus we may arrange **g o_q=y**, the closest vertex. In this position:

    d(o_q,g o_q)=r,    d(o_q,x o_q)=2r,

so ||x||_q=||g||_q² also at these split configurations. The condition is open in g (both its image vertex and the image vertex of x are discrete), hence density realizes it exactly. No rational centralizer adjustment inside H is required: this is a choice of local target before approximation.

Define the efficient conjugator family to allow nonintegral components only at S and good outside primes, with the above closest-axis-vertex condition at every nonintegral good split component. At integral good split components the condition is automatic since the original axis goes through the base vertex. At all inside-S and good inert components the square relation already holds; at the remaining primes the conjugator is integral. Hence the global exact relation D(x)=D₀D(g)² continues to hold throughout this family, as does the real quadratic norm relation of §4. The O(T) full-height bound applies unchanged.

For **every** positive d coprime to the fixed bad-prime set and supported outside S, prescribe r_q=2v_q(d) at every q|d, whether split or inert. For each q use all q-sphere vertices of radius r_q as the fixed/closest vertex and at split q take the efficient choice just explained. The complementary coset condition is open; density gives at least d² distinct conjugates of complementary denominator exactly D₀ d², all from efficient conjugators. If A is real-dense they can all be chosen with a fixed real conjugator bound as before. Summing over d≤sqrt(T) coprime to the fixed excluded finite prime set yields

    **≫_{h₀,S} T^(3/2) distinct efficient conjugates with D_out(x)≤D₀T,**

without any logarithmic loss or prime-distribution theorem (ordinary inclusion-exclusion for integers coprime to a fixed modulus). Compared to the O(T) count at full height T, this makes the fraction with ht(x)≤T^(3/2−ε) tend to zero as O(T^(−ε)). In the real-dense A branch their inside denominator again supplies the entire polynomial escape.

The separate split-odd-radius lower count ≫T²/log T of §2 is not an exact square family: at odd closest-vertex radius a type-preserving conjugator must land at some vertex at least one edge farther along the axis, so the corresponding conjugate denominator can be smaller than the square by a local prime factor. No improvement of the decisive upper-cost gap follows from that extra family.
