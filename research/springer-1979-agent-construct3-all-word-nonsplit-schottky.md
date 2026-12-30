# Explicit all-word nonsplit rational free groups with prescribed trace denominator primes

## Theorem

For every finite set S of rational primes, there is an explicit two-generated free Zariski-dense subgroup F≤SL₂(Q) such that:

1. every nonidentity element has two distinct irrational real eigenvalues (in particular no nonidentity unipotent and no nontrivial rational-split torus element);
2. for every p∈S there is an element with p-nonintegral trace, so F is unbounded in SL₂(Q_p);
3. all entries lie in Z[1/S], and the real projection is discrete.

This is a rigorous all-word countermodel to any proposed implication from Zariski density and finite prescribed trace-denominator support to the existence of rational-split elements. It does not satisfy the full Springer uniqueness/perfectness hypotheses.

## Construction

Set D=∏_{p∈S}p (D=1 if S empty). Choose a positive integer M coprime to D, arbitrarily large, and put T=M/D. Let
    A(T)=[[T,−1],[1,0]],     P=[[1,1],[1,2]],     B(T)=P A(T) P⁻¹.
All four matrices A,A⁻¹,B,B⁻¹ have determinant one and entries in (1/D)Z. As T→+∞,
    A/T → E_11,            A⁻¹/T → E_22,
    B/T → P E_11 P⁻¹,      B⁻¹/T → P E_22 P⁻¹.
Each limit is rank one, with image line the corresponding attractive line and kernel the attractive line of the inverse letter. The four image lines are distinct:
    span(1,0), span(0,1), span(1,1), span(1,2).

Choose closed intervals (cones in the real projective line) C_L with these image lines in their interiors, pairwise disjoint, indexed by L∈{A,A⁻¹,B,B⁻¹}. For each L the limit rank-one operator has kernel in the interior of C_{L⁻¹}; hence on unit vectors whose lines lie in the union of all other three cones its norm has a strictly positive minimum, independent of T. Taking the minimum over the four letters gives c>0. Uniform convergence of the normalized matrices on the unit sphere now gives, for all sufficiently large T:
- L sends every C_K with K≠L⁻¹ strictly into the interior of C_L;
- for every vector v with line in C_K, K≠L⁻¹, its norm is expanded by factor at least (c/2)T under L.

Choose M so large (still coprime to D) that E=(c/2)T>4D, in addition to these convergence requirements.

## All-word trace and nonsplit certificate

Let W=L₁...L_m be any nonempty cyclically reduced word. Act right-to-left on C_{L₁}. Cyclic reduction says L_m≠L₁⁻¹, and each consecutive turn is allowed. Thus W maps C_{L₁} strictly into itself and expands every vector with line there by at least E^m. The continuous map of this closed projective interval into its own interior has a fixed point. On a vector spanning that line, W has a real eigenvalue λ with |λ|≥E^m. Since det W=1 the other eigenvalue is λ⁻¹; they are distinct, and their signs agree. Hence
    |tr(W)|=|λ|+|λ|⁻¹ ≥ E^m > 4D^m.

The denominator of tr(W) in lowest terms is at most D^m because W is a product of m matrices with entries in (1/D)Z. Write tr(W)=a/b, a,b relatively prime integers, b>0. Then
    |a|=b |tr(W)| > 4b D^m ≥ 4b².
Consequently
    (|a|−1)² < a²−4b² < a².
Indeed the first inequality is equivalent to 4b²<2|a|−1, which follows from the displayed bound. Thus a²−4b² is not an integer square. It follows that tr(W)²−4=(a²−4b²)/b² is not a rational square, so both eigenvalues of W are irrational.

Every nonempty reduced word is conjugate in the abstract free group to a nonempty cyclically reduced word, and conjugation preserves trace. Thus no nonempty reduced word evaluates to the identity (identity trace 2) or −I, and all its eigenvalues are distinct and irrational. This proves faithfulness, freeness, NIU and the stronger absence of rational-split nonidentity elements. The lower bound on absolute trace also gives a real identity neighborhood meeting F only at I, so F is real discrete.

For sufficiently large T the fixed-line pairs of A and B are disjoint by the same convergence/ping-pong argument. Both elements have infinite order and powers Zariski-dense in their respective algebraic tori. Two distinct maximal tori with disjoint eigenline pairs cannot be contained together in a proper algebraic subgroup of SL₂ (use the proper subgroup classification: finite, line-preserving or a torus normalizer). Hence F is Zariski dense.

Finally tr A=T=M/D, so v_p(tr A)<0 for every p∈S. Thus the p-adic powers of A are unbounded (its characteristic roots have reciprocal unequal p-adic absolute values when the trace is nonintegral). Outside S all entries are integral. This completes the theorem. ∎

## Relevance and limit

The theorem uses a uniform all-word archimedean expansion versus denominator-growth inequality, not finite word avoidance or a rational specialization assumption. It gives NIU groups with no split semisimple element even though an arbitrary prescribed finite set of trace-denominator primes is already activated. In the full Springer setting the needed property is unboundedness at every prime in one perfect representation-rigid group. Taking this construction separately for each finite S does not supply such an ascending group: the free subgroups are not nested, and their real discreteness, finite quotients and compact-dense free representation variety are incompatible with the earlier trace-pinning requirements. Therefore it is a countermodel to weakened denominator-based implications only, not to Springer 19.79.

## Addendum: one countable rational group unbounded at every prime, with no split elements at all

The construction can be made countable, so the finite-support caveat in the preceding theorem can be removed when finite generation is not required. This strengthens the countermodel: Zariski density and all-prime unboundedness in a *single* rational NIU group still do not force any nonidentity rational-split element.

Enumerate the primes p_i, i≥1. Choose countably many pairwise disjoint closed intervals in P¹(R), in pairs C_i⁺,C_i⁻, each with nonempty interior (for example intervals shrinking to one accumulating point). Choose distinct rational lines inside each pair and a matrix P_i∈GL₂(Q) mapping the coordinate axes to those ordered lines. Choose a positive integer C_i clearing all denominators of both P_i and P_i⁻¹, and set D_i=C_i² p_i. Define
    G_i = P_i A(T_i) P_i⁻¹,     T_i=M_i/p_i,
where M_i is a sufficiently large positive integer coprime to p_i, chosen independently for each i. Both G_i and G_i⁻¹ have entries in (1/D_i)Z.

As T_i grows, G_i/T_i and G_i⁻¹/T_i converge to rank-one operators with image in the interior of C_i⁺ and C_i⁻ respectively and kernel in the interior of the opposite interval. On the compact set of unit vector directions outside the interior of that opposite cone, the corresponding limit norm has a strictly positive minimum. Choose M_i so large that:
- G_i maps the complement of int(C_i⁻) strictly into int(C_i⁺), and G_i⁻¹ does the reverse;
- each of these maps expands every vector in its allowed complement by a factor greater than 4D_i.
Uniform convergence guarantees both conditions. Notice that these estimates use the entire complement of one cone, not a minimum over infinitely many other generators, so each choice is valid for the whole countable family.

For any nonempty cyclically reduced word W in finitely many of these letters, every turn is allowed by disjointness of the cones. As in the finite construction, W maps the first-letter interval strictly into its own interior and has a real eigenline there. Its eigenvalue modulus exceeds 4^m∏_{j=1}^m D_{i_j}; its trace denominator b is at most ∏ D_{i_j}; hence |tr W|>4b, so writing tr W=a/b gives |a|>4b². The integer discriminant a²−4b² lies strictly between consecutive squares and is nonsquare. All nonidentity reduced words are thus nonidentity real hyperbolic with irrational eigenvalues. The subgroup G generated by the countable family is free on it, real discrete (a uniform trace gap separates identity), and Zariski dense from the first two generators' disjoint fixed-line pairs. Finally tr(G_i)=M_i/p_i is p_i-nonintegral, proving unboundedness at every finite prime in this one group.

This gives an all-word, all-prime, faithful rational nonsplit NIU group, not merely separate finite examples or finite word tests. It is nevertheless countably free and has many one-dimensional representations and finite quotients. It cannot meet the Springer uniqueness hypotheses. In particular one cannot make this real Schottky construction perfect while retaining its discreteness and freeness. The full perfectness/no-finite-quotient/representation-rigidity condition is indispensable to any positive split-element theorem.
