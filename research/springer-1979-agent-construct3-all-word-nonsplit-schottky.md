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
