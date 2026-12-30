# Varying-characteristic finite reductions: exact fixed-core obstruction

This addresses an attempted construction of the central exotic virtual character by finite representations of the DISCRETE rational core, not by assuming it already factors through the p-adic congruence topology.

Let H≤SL₂(Q) be a hypothetical nontrivial no-finite-quotient Springer group, p-dense, with L=H∩U for compact open U≤SL₂(Q_p), and H=<L,a> for a p-hyperbolic element (the topology note). Let C₀ be a fixed finite-index subgroup of L∩a^-1La.

We prove that ultraproducts of finite-field representations of the **whole abstract L** satisfying exact a-equivariance on C₀ at each coordinate cannot give the required exotic class. The exactness on a fixed core is essential.

## Relative profinite completion

Because L is commensurated and residually finite (indeed residually p), the finite-index subgroups of L form a Hausdorff relative group topology on H (the Belyaev/full relative profinite topology). Conjugates of basis neighborhoods have finite-index overlaps, so this is a genuine group topology. Its two-sided completion H_rel is locally compact with compact open subgroup L_hat equal to the full profinite completion of L. These standard completion facts also follow by completing the compact-open subgroup's uniform structure and translating its cosets.

The natural p-adic inclusion is continuous for this topology and extends to a surjective continuous homomorphism

 π:H_rel→SL₂(Q_p).

Surjectivity follows because L_hat maps onto U by compactness and density, and the image contains the dense H and the open group U. The preimage of U is precisely L_hat: approximate a point in that preimage by a net from H and use openness of U to make the net eventually belong to H∩U=L. Thus K=ker π is compact normal in H_rel. The map is open since its restriction to the compact open L_hat is the quotient onto U. Likewise the closure of L∩a^-1La is L_hat∩a^-1L_hata: this is an open intersection and H is dense there.

For notation, all occurrences of H_rel and L_hat mean these completed groups, not the congruence completion alone.

## The fixed-core ultraproduct theorem

Suppose there are homomorphisms ρ_i:L→PSL₂(F_{q_i}) with residue characteristics tending to infinity along a nonprincipal ultrafilter, together with intertwiners T_i (allowed in the projective group over the algebraic closure) such that

 ρ_i(a c a^-1)=T_i ρ_i(c) T_i^-1

for EVERY c∈C₀ at each ultrafilter-relevant coordinate i. Let σ be their ultraproduct representation over the characteristic-zero algebraically closed ultraproduct of the algebraic closures, or over any embedded field extension of its countable image. Assume σ(L) Zariski dense.

Each finite representation extends continuously to L_hat by the defining property of full profinite completion. Write rho_hat_i and sigma_hat for these extensions and ultraproduct. The displayed exact intertwining holds throughout the closure of C₀ at every relevant coordinate (continuity into the discrete finite target).

Since K normalizes under all of L_hat, the algebraic closure of sigma_hat(K) is normal in the dense projective image of L, hence either trivial or full PSL₂ (centerless algebraically simple). Suppose it is full.

Dickson's finite-subgroup classification implies that for ultrafilter-many i the finite group rho_hat_i(K) contains a nonabelian simple subgroup PSL₂(F_{r_i}) of increasing order, and is either that subgroup or PGL₂(F_{r_i}) up to conjugacy over the algebraic closure. Indeed the other possibilities are solvable groups of uniformly bounded derived length, or exceptional groups of bounded order. Neither can give a Zariski-dense ultraproduct: a uniform solvability word identity passes to the limit, and any bounded-order family has bounded-size ultraproduct. For prime-field targets the large simple group must just be the full PSL₂(F_{q_i}); allowing extensions also allows subfield groups of growing characteristic.

Let N be the normal core in K of K∩closure(C₀), of finite index independent of i, since C₀ has finite index in L. Then rho_hat_i(N) has uniformly bounded index in rho_hat_i(K). For large r_i it contains the indicated simple subgroup, by the elementary coset-action bound: a proper subgroup of index ≤d of a simple group of order greater than d! is impossible. Thus the projective centralizer of rho_hat_i(N) is trivial. (The simple group contains noncommuting root subgroups, or use absolute irreducibility and centerlessness.)

For any k∈K, n∈N, both n and knk^-1 lie in N⊂closure(C₀). Apply the exact extended equivariance to both. It gives two intertwiners on the image of N:

 rho_hat_i(a k a^-1)   and   T_i rho_hat_i(k) T_i^-1.

They conjugate rho_hat_i(a n a^-1) in the same way, so are equal by the trivial centralizer just established. Hence equivariance extends to ALL k∈K for these i. Consequently J_i=ker(rho_hat_i|_K) is invariant under a and under L, thus under H. Conjugation gives a homomorphism from H to the finite automorphism group of K/J_i. Since H has no finite quotients, this action is trivial. In particular rho_hat_i(K) centralizes rho_hat_i(L), which is impossible when the former contains a nontrivial nonabelian simple subgroup (it is itself contained in the latter).

This contradiction proves sigma_hat(K)=1. Therefore sigma_hat factors ABSTRACTLY through L_hat/K=U. The abstract compact-open rigidity theorem of springer-1979-agent-construct3-virtual-trace-completion-rigidity.md (valid over any algebraically closed characteristic-zero field) gives a field embedding of Q_p on a deep congruence subgroup. It fixes the rational entries, so σ is standard on the corresponding finite-index rational core. No exotic virtual class results.

The same argument allows varying C_i of uniformly bounded index in the full overlap, rather than fixed C₀: use their normal cores in K and the uniform factorial bound on their indices. The crucial requirement is exact intertwining on those entire finite-index groups at each coordinate.

## Where approximate finite-reduction constructions could still differ

The theorem does NOT cover finite-stage representations defined only on finitely generated subgroups of L, or representations of all L satisfying the intertwining equation for each fixed element eventually but never on an entire fixed finite-index core at one coordinate. In that latter situation the ultraproduct may satisfy all rational-core equations while exact equality fails on the completed core: continuity at each finite coordinate does not make an infinite conjunction pass through the ultraproduct.

This is a real distinction because L and its finite-index cores are infinitely generated (otherwise H generated by L and one a would be finitely generated rational linear and residually finite, contradicting no finite quotients). A finite list of equations is not automatically exhaustive. The theorem therefore identifies a necessary escape route: genuinely finite-subgroup/approximate equivariance with unbounded transverse complexity, not fixed-core exact finite reductions. It does not provide such an approximate family.

The ordinary natural reductions on finite subsets of H at large good primes cannot help: in their characteristic-zero ultraproduct the rational entries and rational traces are unchanged. Conjugating those finite reductions also cannot change the character. One needs finite-stage solutions with genuinely different traces on a FIXED rational witness; varying witnesses that disappear at any fixed stage do not create an exotic ultraproduct character.
