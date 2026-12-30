# Every rational cusp-vector orbit of a fully commensurated NIU core is sparse

30 Dec 2026, round 14. Let G=PSL₂(Q), let L≤G be real-discrete, Zariski-dense, and without nonidentity projective unipotents (NIU), and suppose L is commensurated by all G. Let L̃ denote its inverse image in SL₂(Q).

**Proposition.** For every nonzero rational vector v, the set L̃v is locally finite in R², and
[
\#\{w\in L̃v:\|w\|\le R\}=o(R^2)\qquad(R\to\infty).
]
No finite generation or finite covolume assumption is needed. In particular this applies to the full-rational-commensurator truncation L=H_S by 6e5a264d.

## 1. A discrete infinite-covolume parabolic enlargement

Choose P in SL₂(Q) with first column v, and u the projective class of P E(1) P⁻¹, where E(x) is the upper unitriangular matrix. In B=G//L, the rational root group fixing v is closed discrete: its intersection with the compact open closure of L is trivial, and discreteness of a subgroup in a Hausdorff group implies closedness. Consequently each compact subgroup of B intersects this torsion-free root group trivially. This is true for all rational root groups.

A rational conjugate of diag(2,1/2) conjugates u to u⁴. The scale identity s(u⁴)=s(u)^4 and conjugacy invariance, also applied to u⁻¹, give both scales 1. A compact open subgroup V tidy for u is therefore normalized by u. Set N=G∩V. As in 6e5a264d, N is commensurable with L and NIU. It is real-discrete because it is a finite union of cosets of N∩L. It remains Zariski dense, since finite-index intersection with a Zariski-dense group in a connected algebraic group is Zariski dense.

Let J=⟨N,u⟩. The normalizer of N in PSL₂(R) is discrete: an element normalizing N sufficiently close to the identity must centralize each of two fixed noncommuting elements of N, by discreteness; those two can be chosen with no common projective centralizer, by Zariski density (equivalently choose finitely many whose joint centralizer is trivial). Thus J is discrete. N is normal in J, and J/N is infinite cyclic, since u has no nonzero power in N.

**J has infinite covolume.** Otherwise J would be a lattice in PSL₂(R), with N an infinite normal subgroup of infinite index and dense commensurator (it is commensurated by all rational G). This contradicts Fisher–Mj–van Limbeek, *Commensurators of normal subgroups of lattices*, Theorem 1.3, J. Éc. polytech. Math. 11 (2024), https://doi.org/10.5802/jep.274 . The theorem applies to a single local real simple factor, and irreducibility of the lattice in that single factor is automatic. It requires dense commensurator of N, not of J alone. The theorem would imply N itself is a lattice and hence finite index in J.

The lift J̃ to SL₂(R) is discrete of infinite covolume, contains the literal rational parabolic P E(1) P⁻¹, and J̃v=Ñv because the extra generator fixes v.

## 2. Infinite-covolume group norm balls have subquadratic count

For any discrete infinite-covolume subgroup D≤SL₂(R), denote by B_T the operator-norm ball {g:||g||≤T}. Cartan decomposition gives Haar volume vol(B_T)=O(T²), using diagonal parameter a_t=diag(e^t,e^(-t)) and Haar density proportional to sinh(2t)dt in KAK. Then
[
\#(D\cap B_T)=o(T^2).
]

Here is a direct smoothing proof avoiding any assumptions on geometric finiteness or critical exponent. Take a small symmetric relatively compact open identity neighborhood W of positive Haar measure. Periodize 1_W to the quotient D\SL₂(R), obtaining F(Dx)=Σ_{d∈D}1_W(dx). It is nonnegative, compactly supported and square integrable; the overlap is bounded by the finite cardinality of D∩WW⁻¹. Let c(g)=⟨R(g)F,F⟩ for the right regular representation. Infinite covolume means the constant functions are not in L², and transitivity of right translation means there are no other invariant vectors. The Howe–Moore property of SL₂(R) therefore implies c(g)→0 at infinity (see for example the direct theorem in Ciobotaru, *A unified proof of the Howe–Moore property*, https://doi.org/10.5802/jolt.828).

Unfolding gives c(g)=∫_W Σ_{d∈D}1_W(dxg)dx. Let M bound the operator norms on W and W⁻¹. For every d∈D∩B_T and x∈W, the set of g such that dxg∈W is x⁻¹d⁻¹W, of Haar measure vol(W), contained in B_{M²T}. By nonnegativity,
[
\operatorname{vol}(W)^2\#(D\cap B_T)\le\int_{B_{M^2T}}c(g)\,dg=o(T^2).
]
The last little-o follows by splitting into a fixed compact part and its complement where |c| is arbitrarily small, then using the stated Haar volume upper bound.

## 3. Reduce vector counts to group counts using the parabolic

Conjugate J̃ by P⁻¹ to a discrete subgroup D containing E(1), with infinite covolume. For g=(a b;c d) in D, Shimizu's lemma gives either c=0 or |c|≥1. In this case it also has a short direct proof: if 0<|c|<1, recursively set g_{n+1}=g_n E(1) g_n⁻¹, so c_{n+1}=−c_n², a_{n+1}=1−a_n c_n. The c_n tend rapidly to zero and the a_n are bounded (eventually |c_n|<1/2), hence a_n→1; the formula
[
g_{n+1}=\begin{pmatrix}1-a_nc_n&a_n^2\\-c_n^2&1+a_nc_n\end{pmatrix}
]
shows g_n tends to E(1) with all lower-left entries nonzero, contradicting discreteness. If c=0, g conjugates E(x) to E(a²x); unless |a|=1 the integer powers of conjugation produce nonidentity group elements converging to the identity. Thus ||g e₁||≥1 for all g∈D.

For any w=g e₁ with ||w||≤R, write the second column as z=αw+z_⊥, with z_⊥ perpendicular to w. The determinant condition gives ||z_⊥||=1/||w||≤1. Right multiplication by E(k), k∈Z, leaves w unchanged and adds k w to z. Choose k so |α+k|≤1/2. The resulting representative has norm at most ||w||+||z+k w||≤(3/2)R+1≤(5/2)R for R≥1. Distinct vectors require distinct representatives. Hence
[
\#(D e₁\cap\{\|w\|\le R\})\le\#(D\cap B_{(5/2)R})=o(R²).
]
It follows after conjugation that Ñv=J̃v has this same little-o bound, since P only rescales norm by fixed multiplicative constants.

Finally take left coset representatives l₁,…,l_m for Ñ∩L̃ in L̃. Then L̃v⊂∪ᵢ lᵢÑv. Each fixed lᵢ again changes norm by a multiplicative constant. The finite union gives o(R²) and local finiteness of L̃v. ∎

This strengthens qualitative rational Borel freeness in cbfb1a2f: the orbit of each nonzero rational vector under the discrete truncation is not merely free but has zero asymptotic planar density. It does not yet contradict all-prime complementary density or representation uniqueness: those only prescribe exact congruence residues, not an archimedean bound on their representatives, and the truncation can still have arbitrarily sparse real orbits. A quantitative lower orbit bound of order R² from the original hypotheses would complete this particular branch. No complete Springer proof/disproof is asserted.
