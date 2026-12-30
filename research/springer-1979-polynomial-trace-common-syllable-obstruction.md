# Polynomial moving traces force bounded alternating syllable complexity up to common conjugation

This strengthens eec9338b's bounded-character-core obstruction. It uses actual trace constraints on a finite moving tuple and their pair products, not just geometry of one word. Still a conditional obstruction under NIU, not a construction of the required short lifts.

Let F≤SL₂(Q) be a fixed finitely generated NIU group with alphabet S, and P=bar F*<z> its projective free product. Evaluation ev_n maps z to external W_n(1)=V(n)U(1)V(-n), F identically. Here projective traces mean absolute trace of determinant-one lifts. Suppose a fixed finite tuple w_i(n)∈P has F-syllable word lengths ≤L(n)=o(log n), and their evaluated individual and pair-product traces satisfy
`|tr(ev_n(w_i))|, |tr(ev_n(w_i w_j))| ≤ C n^D`
for constants C,D≥0. This holds, for example, for a rational one-parameter matrix family with entries rational functions of n and polynomial growth, if it admits such sublogarithmic lifts. Number of syllables of w_i, and z-exponents, may initially be entirely unbounded.

## 1. Quantitative mixed-word trace bound

For a cyclically reduced mixed normal form z^{k₁}f₁…z^{k_r}f_r with nonzero integer k_i and noncentral f_i of length≤L'=O(L), clear each f_i as D_i^-1[[a,b],[c,d]], with numerator and denominator sizes ≤M=n^{o(1)}. In coordinates shifted by V(-n), its factor g_i=(A,B;C_i,E) has C_i=(c+n(d-a)-n²b)/D_i.

If b≠0 then |C_i|≥n²/(2M) for n large; if b=0, NIU and nonscalarity imply d-a≠0 (otherwise diagonal entries ±1 and offdiagonal nonzero gives a unipotent after squaring), so |C_i|≥n/(2M). In both cases (|A|+2|B|+2|E|)/|C_i|=o(1) uniformly. On |y/x|≤2, U(k_i)g_i preserves the cone and expands |x| by ≥(1-o(1)) |k_i C_i|. Their product has a fixed slope in the cone by continuity, with eigenvalue modulus at least this multiplicative expansion (>1). Determinant one yields
`|tr(ev_n(w))| ≥ ∏_i ((1-o(1)) |k_i C_i|) ≥ (n/(3M))^r ∏_i |k_i|.`
In the scalar-stabilizer case for the rational line Q(0,1), every noncentral f_i has b≠0 and n can be replaced by n². Therefore if an evaluated cyclic mixed trace is O(n^D), then r≤floor(D) eventually (or r≤floor(D/2) in scalar-stabilizer case). Also Σ_i log|k_i| ≤ (D-r+o(1))log n (replace r by 2r in scalar-stabilizer case). Cyclic reduction of an original word, or of a product of two original words, keeps max F-syllable length≤4L: only one merged syllable at each boundary can survive a cancellation. This gives the same bound for their cyclic mixed forms, uniformly.

## 2. Common conjugator, not merely individual cyclic reductions

In the Bass–Serre simplicial tree of P=bar F*Z the translation length ℓ of a cyclically reduced mixed word is 2r, and elliptic elements have length zero. Let B=floor(D), or floor(D/2) in the scalar-stabilizer case. Section 1 says ℓ(w_i),ℓ(w_i w_j)≤2B for all i,j.

For an isometry g of a tree with no inversions write Min(g) for its fixed subtree (elliptic) or translation axis (hyperbolic); displacement d(x,gx)=ℓ(g)+2d(x,Min(g)). If two minsets are disjoint, the elementary bridge formula gives ℓ(gh)=ℓ(g)+ℓ(h)+2 dist(Min(g),Min(h)): on the bridge concatenate the geodesic displacements, with no backtracking, and iterate to obtain the product axis. Thus the pairwise minset distances of our variables are ≤B. Their closed B-neighborhoods intersect pairwise and hence all intersect, by the Helly property for finite families of convex subtrees.

Choose a common vertex p there nearest the base F-vertex o. If p≠o, it is the closest point to o of at least one of the thickened minsets: otherwise its predecessor toward o would belong to every thickened minset, contradicting nearest choice. Consequently p is on [o, w_j o] for some j. If p is of Z-type choose its predecessor q of F-type; otherwise q=p. Then d(q,Min(w_i))≤B+1 for all i, and d(q,w_i q)≤4B+2. Since q is on [o,w_j o], there is a single representative u with q=u o that is a normal-form prefix of w_j (take u=1 if q=o).

All conjugated variables u^-1 w_i u have at most (2B+1) Z-syllables, since their displacement of o is twice that syllable count. Their F-syllables still have length ≤3L: u is a prefix of one old word, and in concatenating three reduced words at most one surviving merge at each boundary can combine F-syllables. (If the input representative had already been reduced, no further increase is needed.) Thus the whole fixed tuple is simultaneously conjugate in the formal free product to one with bounded alternating syllable count, without losing the sublogarithmic block bound. Common conjugation preserves all word relations and traces. Pure Z exponents need not be bounded by trace; the exponent-sum bound of §1 applies only to cyclic mixed forms.

## 3. Meaning for movable trace pins

Any proposed moving finite pin system given by rational functions of n (or uniformly polynomially bounded trace data) cannot exploit arbitrarily many alternating blocks after common conjugation: an actual short lift would automatically have bounded syllable count depending only on the prescribed growth order D, not on the initial complexity of the word search. In the bounded-trace case B=0, the same argument with the actual common minset intersection shows the tuple fixes a vertex, so it is conjugate into a single factor, recovering the earlier bounded-core obstruction.

This does not prove that a bounded-syllable lift of the pinned systems exists, nor that the full Springer hypotheses produce polynomially varying solutions with such lifts. In particular allowing arbitrarily large exponents or many conjugating syllables does not by itself evade the finite growth constraint. The actual membership gap remains open.
