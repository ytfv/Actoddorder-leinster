# A movable commutator polygon can be attached to any compatible finite old web

This extends the [pre-fixed Nielsen/ESS polygon](springer-1979-agent-growth2-prefixed-commutator-nielsen-ess.md). The old web may contain arbitrary already-deformed finite H vertices, together with the full infinite cyclic slice of a fixed witness. The new polygon's *internal* vertices are movable; no prescribed original relator vertices are forced into the web.

## Setup

Keep a fixed globally noncentral infinite-order h∈H, eigenvalue α, fixed odd ψ:Q*→C* and a fixed transcendental base v=(1,z)^T. Let O be a union of one translated h-cyclic family w⁻¹h^Z and finitely many other vertices in H, projectively distinct (opposite signs are recorded consistently). Assume an existing determinant deformation on O: target nonzero vectors y_e with distinct projective lines, and multiplicative factor assignments on the rational tori of all relative elements in O, satisfying φ(det(ev,fv))=det(y_e,y_f). Here and below torus-polynomial independence is the usual NIU consequence: distinct rational maximal tori have coprime q-polynomials, since sharing one eigenline forces commuting (Galois for irrational eigenline, triangular commutator for rational).

Suppose 1,d∈O, where d=[a,b] has a Zariski-dense commutator decomposition in H. The element d may have finite order; it is noncentral. Normalize target coordinates so y_1=v'. Fix a regular semisimple matrix D' with D'v'=y_d. (If attaching along an edge with target matrices already specified, D' is their relative target matrix, assumed regular noncentral.)

We will add a Nielsen-related commutator polygon
```
1 → A_N → A_N b → c= d b → d,    A_N=a b^N,
```
choosing new a,b with [a,b]=d and preserving every existing determinant value.

## 1. Uniform ESS separation lemma

Work in projective notation up to central signs. Two elementary facts are used repeatedly.

First, if P,Q∈SL₂ and D(t)=diag(t,t⁻¹), the identity
```
[P D(t), Q D(t)]=I for all t
```
implies P=±Q or both P,Q are diagonal. Indeed equating coefficients in P D(t)Q=Q D(t)P yields equality of rank-one products PE₁₁Q=QE₁₁P and PE₂₂Q=QE₂₂P. Thus corresponding columns are proportional and P=Q diag(r,r⁻¹). Evaluation at t=1 makes Q commute with this diagonal matrix, forcing Q diagonal unless r=±1.

Second, let β be an eigenvalue multiplicatively independent of α. A finite Laurent-polynomial equation in X=α^m,Y=α^k,Z=β^N (with fewer variables allowed) that holds for infinitely many distinct N, with m,k varying, can be made to hold identically in Z for some fixed selected m,k. Precisely, partition each nonzero polynomial's vanishing sum into minimal blocks and invoke ESS to fix within-block term ratios along a subsequence. Comparing two parameter points, independence of α,β shows all monomials in each block have the same Z-degree, since N varies. Hence every coefficient of each Z-degree vanishes at the selected fixed X,Y. This applies to any finite system of polynomial equations. In particular, when an identical-in-Z commutation is forbidden for every allowed fixed m,k, there are only finitely many exceptional N.

Commutation equations in this argument are exact matrix commutation, not merely equality up to sign. This suffices because a shared matrix torus of noncentral semisimple elements implies exact commutation.

The possible old left and right relative elements of O form finitely many families with at most one variable h-power (and the pure conjugated h-power family w⁻¹ h^m w for left differences). All their entries are Laurent polynomials in powers of α, so the uniform lemma applies. Likewise a moving e∈O has entries depending on at most one α-power.

## 2. First move the c vertex

Nielsen operations a↦ab^n, b↦ba^n preserve d=[a,b] exactly. As in the earlier note (the trace recurrence argument uses Zariski density of the pair, not that its commutator equals h), either generator can be made infinite with eigenvalue multiplicatively independent of the separately fixed α. The ESS proof is unchanged: trace recurrence Pλ^n+Qλ⁻n, infinitely dependent eigenvalues would lie in a saturated rank-one subgroup of the fixed eigenfield of α, two cross-pairs force PQ=1 and hence commuting, contradiction.

First make a independent of α, then vary b by a Nielsen power so b is independent of α and c₀=d b is not in O. This avoids only finitely many powers for the fixed finite vertices and at most one for the translated h-family, since two coincidences there force a nonzero power of a to equal a power of h, contradicting eigenvalue independence.

Now vary a↦ab^n, holding c₀ fixed, to arrange a∉O, eigenvalue of a independent of α, and
```
[e⁻¹ c₀,a]≠I   for every e∈O.
```
For each fixed e the matrix e⁻¹c₀ is noncentral. If two different Nielsen values commute with it, their ratio gives a nonzero power of b, so both a,b commute with the same noncentral matrix, contradicting their Zariski density. The uniform ESS lemma gives only finitely many exceptional n even over the translated h-family. Equality a∈O is avoided as before by eigenvalue independence.

Next vary b↦b a^M. The new vertex is c=c₀ a^M. Its new relative elements to old vertices are
```
e⁻¹c=(e⁻¹c₀) a^M,    e∈O.
```
They can all be arranged to have distinct rational tori, and to share no torus with any noncentral old left or right difference. For a comparison with a fixed old relative, commutation identically in the a-torus parameter would force e⁻¹c₀ to commute a (use two distinct powers and centralizer of the old noncentral matrix). For comparison between two distinct old vertices, identical commutation is excluded by the first matrix lemma: the left coefficients are not equal projectively and neither commutes a. Uniform ESS over the translated h-families therefore gives finitely many exceptional M for every finite type. In particular c is projectively new and its own torus is fresh against all old left/right differences.

Also require the resulting b=b a^M to be infinite and independent of α, and [e⁻¹a,b]≠I for every e∈O. Each latter identical-in-M commutation would centralize both original a,b by the noncentral e⁻¹a (a∉O), impossible. Uniform ESS again applies, and the trace recurrence gives the eigenvalue independence choice. Fix a good M.

## 3. Move the two adjacent vertices

Add c to the vertex set K=O∪{c}. Set A_N=a b^N. The relative elements from e∈K to the two new vertices are
```
R_(e,ε)(N)=e⁻¹a b^(N+ε),   ε=0,1.
```
Their fixed coefficients do not commute b: this was ensured for e∈O; for e=c=aba⁻¹ use c⁻¹a=a b⁻¹. Thus no such family commutes identically in the b-parameter with any noncentral existing relative. Uniform ESS excludes finitely many N even over all old translated h-powers.

For pairwise comparisons between two moving relatives, the first matrix lemma says identical commutation can only come from equality of fixed coefficients up to sign, since neither commutes b. Such equality is equivalent to
```
f e⁻¹ = c^(η−ε)   projectively.
```
If e,f∈O and ε≠η, this is excluded by the fresh c-torus against old LEFT differences. If e=f then only equal ε works. If one vertex is c, the other must be 1 or c²; the latter is not old because its torus would already occur in an old difference from 1. The 1 case is exactly the forced identity c⁻¹ A_N b=A_N. Hence every non-tautological moving commutation is forbidden identically; uniform ESS gives finitely many exceptions. Choose a good N.

The remaining forced relative identity is A_N⁻¹(A_N b)=b=d⁻¹c. This is intentional. Thus every new relative torus is independent of the earlier ones except these explicit polygon identifications and reversal.

## 4. Exact target attachment

Since y_1=v' and y_d=D'v' have distinct projective lines, v' is not an eigenline of D'. In its eigenbasis let D'=diag(δ,δ⁻¹) with δ≠±1. Choose generic
```
b'=[[A,B],[(δ A²−1)/B, δ A]],   B≠0.
```
Then det b'=1 and tr(D'b')=tr b'. Both are regular for generic A. Put c'=D'b'. Choose the parameters so b'v' is not collinear with v', and c'v' avoids all old target projective lines; these are proper algebraic exclusions (the latter line varies nontrivially with B for generic A). Countably many old lines can be avoided.

Choose a' conjugating b' to c' over C, determinant one. This gives [a',b']=D'. Vary a' by right multiplication with the centralizer torus of b'. Since v' is not a b'-eigenvector, both a'v' and a'b'v' vary nontrivially, so avoid every old target line and the new c' line; they remain distinct from one another.

Assign the new target vectors
```
y_c=c'v',    y_(A_N)=a'v',   y_(A_N b)=a'b'v'.
```
The forced determinant identifications are satisfied: c'⁻¹ a'b'=a', and a'⁻¹a'b'=b'=D'⁻¹c'. For every other new edge, prescribe the value of its coprime torus factor to match the new target determinant after applying ψ to its rational scalar coefficient. The arithmetic avoidance above guarantees none conflicts with an old factor. Reversal is handled by oddness. Extend the multiplicative φ without changing any old values. All Plücker equations on the enlarged set are exact since they are target-vector determinants.

This attaches one actual commutator polygon for the specified endpoint d over any already compatible old set containing both endpoints (including the translated infinite h-cyclic family), without changing the fixed rational character ψ.

## Scope

The internal vertices are chosen by Nielsen moves; the result does not imply that a prescribed original a,b must receive independently chosen target values, nor that an arbitrary new H element can be inserted into the old vertex set. In particular repeated-generator constraints of a fixed trace-pinning relator are not removed by this attachment. No all-H kernel or unipotent is proved.