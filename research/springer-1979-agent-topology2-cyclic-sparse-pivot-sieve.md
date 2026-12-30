# Sparse pivot sieve gives simultaneous actual mixed determinant control

This extends the previous one-weight lemma to any finite list of pairwise different centralizer classes at a **common actual rational base vector**, while preserving the entire cyclic Lucas deformation. It is unconditional given the previously proved availability of suitable spare primes for the fixed determinants (rank-agent fixed-g Chebotarev lemma, or select freely chosen g_i using good-prime density). It does not settle repeated-class or actual H-equivariance/pinning constraints.

## Setup

Fix the actual h with real-hyperbolic rational trace t and Lucas primitive-divisor deformation φ₀(U_m(t))=U_m(τ), τ≠t. Retain all cyclic equations.

Let g₁,…,g_k be fixed nonscalar elements of H in pairwise different torus/centralizer classes, with primitive homogeneous determinant forms d_j(a,b)=D_j det((a,b)ᵀ,g_j(a,b)ᵀ) of integer coefficients (D_j a fixed denominator). In the NIU branch these forms have distinct roots and no common projective root for different classes (shared rational root gives triangular unipotent commutator, shared irrational root forces both roots shared). Select distinct sufficiently large odd-rank spare primes p_i splitting d_i, avoiding all denominators, discriminants, pairwise resultants, and any additional finite prime set. At each rank r_i have another primitive pivot q_{r_i} (BHV applied to the two Lehmer ranks m,2m yields two at every odd m>30). Choose distinct ranks r_i, and thereafter choose a primitive pivot q_m at every m, reserving all p_i as nonpivots. For fixed nonsplit g_i availability of arbitrarily large suitable ranks follows from the splitting Chebotarev argument in the parallel research; for freely chosen g_i one can instead prescribe their reductions at these primes.

Define real ℓ_i on valuation vectors by ℓ_i(p_j)=δ_ij, zero on all other nonpivots, and solve cyclotomic Lucas equations ℓ_i(C_m)=0 recursively using the q_m pivots as before. This maintains all cyclic U_m, without a finite-support or truncation assumption.

## 1. The union of affected pivot supports is very sparse

A good prime of primitive rank s has nonzero valuation in the cyclotomic coordinates C_m only at m=s or m=s q^j, j≥1 (LTE and Möbius inversion). Thus every rank with a nonzero ℓ_i pivot lies among the roots r_i and the descendants of edges
```
m → m q_m^j, j≥1,
```
also including the first edges r_i→r_i p_i^j from its spare. Here q_m≥m−1 (primitive ratio order divides q_m±1). The union may be larger than the actual support, which is harmless. For any α>0 the total child weights at a rank m satisfy
```
Σ_{j≥1} (m q_m^j)^(-α)
 = m^(-α) q_m^(-α)/(1−q_m^(-α))
 ≤ (1/2)m^(-α)
```
once m is sufficiently large; same bound for the initial spare edges when ranks are large. Summing over the rooted trees of paths (overcounting coincident ranks) proves for the set P of all affected pivots
```
Σ_{q∈P} q^(−α) < ∞   for each α>0.
```
All q in P are good large primes by choosing initial ranks larger than all exceptional primes. P excludes the reserved p_i.

## 2. Common basepoint avoiding ALL affected pivots

Prescribe one fixed pair of residues v=(a,b) modulo ∏p_i² with a≡1 at each p_i, b a root of d_i modulo p_i but not its unique lift modulo p_i². By distinct resultants, every such v has the direct valuations
```
v_{p_i}(d_j(v))=δ_ij.
```
We claim infinitely many such integer v have every d_j(v) nonzero and no q∈P dividing any d_j(v).

For a fixed pivot q, each nonzero quadratic excludes at most two projective lines modulo q, including the origin at most 2q residue pairs. Thus avoiding the k forms costs at most 2k/q. For any finite initial pivot list, CRT with the fixed spare residues gives a positive box density δ_N, uniformly bounded below by δ>0, since all q>4k and Σ_{q∈P}1/q converges. Excluding exact zero lines over Q costs only O(T) points of a box [-T,T]².

For the tail we have the following elementary counting bounds, uniform in good q for each fixed form.

* If d_j is nonsplit over Q, the congruence d_j(v)=0 mod q is a union of at most two rank-one residue line lattices of determinant q (or only the zero residue if inert). Every nonzero vector in such a lattice has nonzero integer d_j(v) divisible by q, and |d_j(v)|≤C_j||v||², so its shortest nonzero vector is ≥c_j√q. The standard lattice point bound in the box is O(T²/q + T/√q + 1). Nonzero values restrict q≤C_j T².
* If d_j splits over Q, clear denominators of its two fixed linear factors. A nonzero value divisible by a good q requires a nonzero linear factor divisible by q, hence q≤C_j T. The count is O(T²/q+T) for the corresponding fixed linear-form congruence; zero lines were excluded.

For the nonsplit case, summing over a tail of P yields
```
O(T² Σ_tail 1/q + T Σ_P 1/√q + # {q∈P:q≤C T²}).
```
The last two terms are O(T) by sparsity at exponent 1/2. For split forms the error is O(T #{q∈P:q≤C T})=O(T^{3/2}) by the same sparsity. Choose a sufficiently long initial pivot list so the tail reciprocal sum times the finitely many fixed constants is <δ/2. This proves by finite CRT box counts that positive proportion (in the prescribed residue class) of large integer v avoid every affected pivot. No bound on the size of v as a function of the spares is required.

Fix one such v. Fixed denominators are away from all spare and affected primes, so
```
ℓ_i(ν(det(v,g_j v)))=δ_ij
```
EXACTLY: the direct spare valuation is the only nonzero contribution from any prime in the support of ℓ_i. This removes the recursive-pivot contamination problem, for arbitrary finite k.

## 3. Exact simultaneous independent weights, all cyclic equations retained

Modify
```
φ(x)=φ₀(x) exp(Σ_i s_i ℓ_i(ν(x))).
```
It is odd multiplicative, preserves all U_m(t) target values of φ₀, and, for the common actual v constructed above, the k complex parameters prescribe arbitrary independent nonzero values of φ(det(v,g_j v)). Indeed the evaluation matrix is the identity; choose complex logarithms of each desired ratio. By taking all initial ranks beyond the prime support of any additional finite list of rational scalar values, all these variations also leave their φ₀ values fixed.

This is stronger than independent one-determinant basepoints and does not need GRH near-maximal order or a growing-height bound on mixed word matrices.

## 4. Genuine finite mixed Plücker connections and limit

For fixed finite slices h^m g_i v, relative differences are g_i⁻¹ h^{n−m}g_j. If the distinct mixed relative elements have distinct centralizer classes except for inverses, and within a class only the powers of conjugates of h occur, this lemma plus the cyclic U_m deformation suffices to realize arbitrary target geometry h'^m z_i with tr h'=τ on every required pair. Within a cyclic class the scalar determinant ratios are U_m(t), already controlled. Apply independent weight prescription once per actual distinct class. All Plücker relations on the finite mixed table then hold because the assigned determinants are those of actual target vectors. For free primitive h and freely independent basis letters g_i, cross words with i≠j and one occurrence of each basis letter have precisely this no-extra-centralizer pattern; for a two-slice table g_i=1,g_j=g with g noncommuting h, the sequence h^k g has pairwise distinct centralizers (commutation of two implies g commutes with a nonzero power of h, hence with h).

For one g-slice with finitely many exponents, this includes the first genuine mixed relation φ(D(h²v,gv))=τ φ(D(hv,gv))−φ(D(v,gv)), with ACTUAL common rational v, all cyclic equations intact, and fixed actual h,g.

What remains unsolved is extension across arbitrary finite H word-index tables used in trace pinning. Additional mixed differences can be commuting powers of other primitive elements, giving fixed scalar multipliers not covered by U_m(t); repeated differences from group multiplication and actual relators can force compatibility more restrictive than independent centralizer weights. The sieve does not change φ₀ on such prescribed scalars. It supplies actual finite mixed connections subject to those explicit compatibility conditions, not a new representation of all H.

No NIU contradiction or short determinant-zero collision proved.
