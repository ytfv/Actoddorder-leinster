# Uniform unitary detection: finite-image obstruction (30 Dec 2026)

Ollie relayed an independent derivation of the following group-theoretic result at 05:48 GMT. It is valid and delimits the finite-stage compact-representation search. No complete Springer proof claimed.

For any abstract H and h∈H, these are equivalent:

(a) Some fixed d≥2 allows every finitely generated Γ≤H containing h a finite-image unitary rep Γ→U(d) detecting h.
(b) Some finite-index normal K◁H satisfies h∉[K,K].
(c) H has a finite-dimensional unitary rep of virtually abelian image detecting h.

(a)⇒(b): Classical Jordan theorem provides a bound J(d) on the index of an abelian normal subgroup of any finite subgroup of GL_d(C). Its preimage K_Γ has index ≤J(d) in Γ and h∉[K_Γ,K_Γ]. Encode a candidate subgroup K by {0,1}^H. Subgroup and normality conditions, index ≤J(d), and exclusion of each finite commutator product equal to h involving only elements of K, are closed finite-coordinate constraints. Any finite collection is satisfied on a sufficiently large finitely generated Γ by K_Γ, with arbitrary outside coordinates. Compactness gives K.

(b)⇒(c): If h∉K, use the finite quotient regular representation. Otherwise choose a circle character of K_ab detecting nonzero h mod [K,K], possible for arbitrary abelian groups by divisibility/injectivity of S¹. Induce to H, dimension [H:K]; restriction to K is a sum of conjugate characters, so image is virtually abelian and detects h.

(c)⇒(a): Take the normal finite-index preimage K of an abelian finite-index normal subgroup of the virtually abelian image. For each finitely generated Γ, L=Γ∩K is finite index and f.g. If h∉L use finite quotient Γ/L; otherwise choose a finite-image character of L_ab detecting h (f.g. abelian groups residually finite). Its induction has finite image because a finite coset permutation action with values in a finite group of scalar roots of unity has finite monomial image. Both dimensions ≤[H:K], pad with trivial copies.

Consequently for any perfect H with no nontrivial finite quotient, every d and every h≠1 admit a finitely generated Γ containing h such that ALL finite-image d-dimensional unitary reps kill h. This follows without rationality or unipotent assumptions. Thus a strategy providing uniform finite-image compact detection is impossible on the original hypotheses, regardless of congruence versus noncongruence quotients.

## Infinite-image target and trace pinning

The correct sufficient contradiction under the full Springer hypotheses is: for a fixed hyperbolic h, prove a fixed d depending at most on H,h for which every finitely generated Γ containing h has SOME U(d) representation detecting h. It need not have finite image and the detection need not have a uniform distance from identity.

Indeed for t=tr(h)>2 the natural symmetric power traces c_n>n for n≥2 (pair positive reciprocal eigenvalue powers), c_1=1. Every d-dimensional complex representation of H, even nonsemisimple, has trace at h in a finite set T_d of sums of these c_n over partitions of d. Every such trace is ≥d. The polynomial ∏_{a∈T_d}(tr(h)−a) vanishes on all global representations, so adjoining an inverse for this polynomial has no solution. Countable algebraic compactness/Nullstellensatz reduces this to finitely many multiplication equations, thereby producing a f.g. Γ_d containing h on which every d-dimensional complex representation already has trace in T_d. Unitary matrices have real trace ≤d with equality only at I. Thus every U(d) representation of Γ_d kills h, contradicting the requested uniform detection. This is stronger than a compact-limit argument, which would incorrectly assume a uniform nonzero separation from identity.

Finite-stage uniform dimension detection can therefore be proved without quantitative margins, but must use infinite-image representations for stages resistant to finite image in that dimension. Residual finiteness, ordinary strong approximation and compact-local vertex-group congruence quotients cannot by themselves finish.
