# Uniform bound on finite-kernel truncation extensions, including active primes

This strengthens the earlier coprime central-extension obstruction. It holds with no restriction on the coefficient primes relative to the active set S or the stabilizer prime set Π. It does not establish unipotent existence.

Let A_S=∏_{p∈S} PSL₂(Q_p), S finite nonempty, and suppose H is a hypothetical Springer group, in projective form, with no finite quotients and a dense standard map H→A_S. In the full-commensurator branch H//L=A_S for L=H∩K_S, K_S=∏PSL₂(Z_p).

## The uniform finite-kernel theorem

Suppose E is a second-countable locally compact Hausdorff group fitting in an exact topological sequence

  1 → F → E → A_S → 1

where F is finite and the quotient topology is understood. Suppose H admits a homomorphism into E with dense image, projecting to its specified standard map. Then F is abelian and

  |F| divides M_S = ∏_{p∈S} 2 |μ(Q_p)|,

where μ(Q_p) denotes the finite group of roots of unity of Q_p, of order p−1 for p odd and order 2 for p=2. In fact F is a quotient of the finite product of the kernels of the universal local SL₂-central covers composed with SL₂→PSL₂. Thus no odd prime l dividing |F| can fail to divide p−1 for at least one p∈S. In particular the largest active prime, when odd, can never divide |F|.

Proof. Conjugation E→Aut(F) is continuous since F is a finite topological subgroup and conjugation is jointly continuous. On the dense H image it is trivial by absence of finite quotients. Thus F is central in E.

For each p let U_p→SL₂(Q_p) be the universal topological central extension. Its kernel is μ(Q_p), by U. Rehmann, *Central extensions of SL₂ over division rings and some applications*, Theorem 6.8 (valid for all ranks ≥2 over nonarchimedean local division algebras, including this commutative field case), [author-hosted primary PDF](https://www.math.uni-bielefeld.de/~rehmann/Publ/central_ext.pdf#page=43). Composing with SL₂→PSL₂ gives a finite-kernel cover with kernel Z_p of order 2|μ(Q_p)|. The universal topology has the usual locally compact central-cover meaning. In particular each U_p is topologically perfect: any continuous homomorphism into a Hausdorff abelian group would, together with the universal map, give a morphism to a product central extension distinct from the trivial-coordinate morphism, contrary to uniqueness of the universal central-extension morphism. It suffices here to use finite abelian targets.

Pull the extension E back along SL₂(Q_p)→A_S supported in factor p. Universality supplies a continuous map f_p:U_p→E projecting to the natural pure-factor map. For p≠r the commutator of any two lifted elements from f_p(U_p),f_r(U_r) lies in F. For a fixed lifted element in one image, commutation defines a continuous homomorphism of the other U_p into F, because F is central. It is trivial by universal topological perfectness. Thus all distinct factor images commute and multiply to a continuous homomorphism

  f:∏_{p∈S} U_p → E

surjecting onto A_S after projection. Its image C is closed: the composite to A_S is a finite-kernel topological covering, hence proper. Explicitly a finite-kernel quotient of a locally compact group is proper, as any compact subset downstairs admits a finite cover by neighborhoods with compact lifts, after multiplying by the compact kernel. For a convergent sequence or net of elements of C, the preimages under f can therefore be confined to a compact set after discarding an initial segment; a cluster point maps to the limit. Thus C is closed. Since its projection is all A_S, E=CF and C is normal with finite quotient E/C. The dense H image has trivial image in E/C, forcing C=E. Therefore each element of F comes from an element of the finite product of the Z_p. The desired divisibility follows.

This rules out every noncentral finite-kernel extension with dense H lift, regardless of active primes; it also rules out arbitrary large finite central kernels by a bound depending only on S.

## Schlichting finite-index refinement consequence

Let N⊲L be any finite-index subgroup (no coprime index assumption). It is commensurated by H; its relative completion E=H//N maps continuously onto H//L=A_S. Assume additionally that the kernel F of this map is finite. (Finite index of N in L alone ensures compact kernel, not necessarily finite; this hypothesis is essential.) Let W=closure_E(N), V'=closure_E(L). The preimage of K_S is V' by density; V' is compact as a finite union of W cosets. The quotient V'/W identifies with L/N, and F⊂V'. By the theorem F is central. F∩W is a closed normal subgroup of E contained in the core-free Schlichting stabilizer W, hence trivial. Thus F embeds centrally in the finite quotient L/N.

Consequently every finite quotient obtained in this finite-kernel fashion has a central subgroup F of order dividing M_S, with quotient a continuous finite quotient of K_S: V'/FW ≅ K_S/image(W), because the image of W is compact open normal in K_S. The nonlocal part has a uniform bound independent of N. For a descending chain N_i⊲L of finite index all having finite kernels, their Schlichting maps are compatible, and the maps on kernels are surjective (surjectivity on relative completions follows from finite-index comparison and compact stabilizers). Their orders are nondecreasing and uniformly bounded, hence eventually constant. Thus refining within the finite-kernel class cannot indefinitely enlarge the invisible finite component.

## Application to exact compatible characters at active primes

Let χ:L→F_l be an actual homomorphism compatible with H-conjugation on every overlap L∩hLh⁻¹, i.e. χ(x)=χ(h⁻¹xh) there. This is **exact compatibility**, not mere equality in a virtual limit at a prime dividing some commensuration index. Put N=ker χ. As in 02843a39, E=H//N→A_S has compact kernel F⊂V', and χ extends continuously to V' with kernel W. Compatibility applied to all conjugates of V' (open intersections, rational density) implies the restriction of χ to F is invariant under rational H. Hence F∩W is a closed normal subgroup of E in its core-free stabilizer, therefore trivial even before knowing F finite. Thus F embeds in F_l and is finite. There are two possibilities:
* F=1: χ extends continuously to K_S (local congruence character).
* F≅F_l: the theorem forces l to divide M_S.

For l>3, the compact group K_S has no nontrivial character to F_l. Indeed for p≥5 the group SL₂(Z_p) is perfect: elementary root groups generate by Gaussian elimination over the local ring, and each root element is a commutator with diag(t,t⁻¹) for a unit t with t²−1 a unit. For p=2,3 reduction and its pro-p kernel ensure any possible prime divisor of a finite quotient belongs to {2,3}. The statements pass to PSL₂. Therefore for l>3 not dividing ∏_{p∈S}|μ(Q_p)| there is no nonzero exact H-compatible character of L. Specifically this excludes an exact compatible F_l-character when l=max S>3, even though that prime is an active prime and may divide commensuration indices and Π.

## Limitation

This strengthens coprime exclusion to a uniform finite central kernel restriction at **all** primes, and excludes exact compatibility at many active primes. But the infinite compact invisible kernels of earlier rounds are not thereby finite, and equality of virtual characters at a bad prime need not imply exact overlap compatibility. No finite quotient or exact compatible character is forced by the original hypotheses. The main unipotent gap remains open.

## Addendum: finite-index refinements necessarily expose infinitely many nonlocal simple types

Still in the full-commensurator branch, the real-discrete truncation L is non-elementary. It has infinite covolume: the parabolic enlargement in d6384be2 shows that a commensurable subgroup N embeds normally with infinite index in a discrete group J, and Fisher–Mj–van Limbeek excludes J being a lattice. If L, hence N, were a lattice, then the containing discrete J would also be a lattice. Thus the quotient orbifold of L is noncompact.

A noncompact orientable hyperbolic 2-orbifold group is a free product of its cyclic cone-point groups and a free group (possibly infinitely many factors/generators), by the standard noncompact surface classification or a compact exhaustion by surfaces with boundary. All rational projective torsion has orders 2 or 3: determinant-one rational torsion traces are among 0,±1,±2. The free-product decomposition gives a map to the finite cyclic group of order 6 injective on each nontrivial cone factor (map free generators to identity). Its kernel L1 is torsion-free, since every finite-order element in a free product is conjugate into a torsion factor. By the Kurosh subgroup theorem L1 is free. Its finite index and non-elementarity of L ensure rank at least 2.

For arbitrarily large rational primes q≥5, L1 surjects onto the finite nonabelian simple group PSL₂(F_q), using two free generators sent to elementary upper/lower unitriangular matrices with parameter 1 (which generate over the prime field). Let N_q be the core in L of the kernel of this surjection; N_q is normal finite index in L. The finite group L/N_q has PSL₂(F_q) as a composition factor because the normal subgroup L1/N_q has this quotient.

Let E_q=H//N_q→A_S have compact kernel F_q, not assumed finite. Let W_q=closure_Eq(N_q) and V_q=closure_Eq(L) as above; W_q is compact open normal in V_q and V_q/W_q=L/N_q. The image of F_q in this finite quotient is normal, and the quotient by that image is a continuous finite quotient of K_S, because V_q/(F_q W_q)=K_S/image(W_q). The compact group K_S has only finitely many nonabelian finite simple composition-factor types: reduction at each active p has pro-p kernel and quotient PSL₂(F_p), which has no further nonabelian simple factors except itself (p≥5). For q outside S and q≥5 the group PSL₂(F_q) differs from all these types (distinct strictly increasing orders). It follows that the finite image of F_q in L/N_q must have PSL₂(F_q) as a composition factor. In particular F_q cannot be finite, since any finite kernel would be central by the theorem. These infinite compact invisible kernels therefore admit finite quotients with arbitrarily large nonlocal simple composition factors, as the finite-index refinement varies.

This supplies concrete mandatory infinite-kernel examples **conditional on the original NIU full-commensurator configuration**, rather than merely noting that finite index might in principle lead to an infinite kernel. It does not show that those separate refinements embed in a single fixed compact kernel with bounded prime content: the completion changes when N_q changes. Thus it is not a finite-prime contradiction, nor a proof of unipotent existence.
