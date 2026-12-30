# General formal adjoint cohomology inequality from degree-two trace rigidity

30 Dec 2026. **No assumptions of finite presentation, finite generation, a smooth natural representation, or integrability of an arbitrary tangent vector are used.** This gives a stronger sufficient criterion for an exotic actual character than the mixed amalgam inequality 059c3c87. It does NOT prove that the hypothetical H has these cohomological dimensions.

**Theorem.** Let J≤SL₂(Q) be countable and Zariski dense, ρ the natural determinant-one representation, V=sl₂(C) with adjoint action. Suppose that every determinant-one complex representation of J of degree two has trace character either the natural trace or identically 2. (The stated Springer uniqueness of irreducibles in dimensions one and two implies this, since every composition factor is trivial or natural.) If dim H²(J,V)=r<∞ then dim H¹(J,V)≤r. In particular H²=0 and H¹≠0 would produce a genuine nonstandard degree-two character.

## 1. Formal obstruction equations, including infinitely generated J

Assume m>r independent H¹ classes exist; choose normalized cocycles a₁,…,a_m representing them. Use S=C[[x₁,…,x_m]], maximal ideal n=(x₁,…,x_m). The ordinary normalized group cochain spaces C^k(J,V) are just C-vector spaces, allowing arbitrary infinite dimension; choose linear complements
  C¹ = Z¹ ⊕ W,
  C² = B² ⊕ E ⊕ L,       Z² = B² ⊕ E,
where E has dimension r and representatives e₁,…,e_r of H². The differential gives an isomorphism d:W→B², and is injective on L. All formal series below are coefficientwise cochains: equivalently inverse limits of C^k⊗(S/n^N), whose second factor is finite-dimensional, so these chosen linear projections and differential operate without any analytic/convergence claim.

For a normalized sl₂-valued 1-cochain U(g) with coefficients in n, set
  R_U(g)=exp(U(g))ρ(g) ∈ SL₂(S),
  F(U)(g,h)=log(R_U(g)R_U(h)R_U(gh)⁻¹).
The logarithm is defined formally for a matrix congruent to identity and has trace zero (determinant one, char0 formal log-det identity). Its first-order term as a function of U is
  U(g)+Adρ(g)U(h)−U(gh)=dU(g,h),
by multiplication modulo n².

Start at linear order U₁(g)=Σ x_i a_i(g). Construct higher homogeneous corrections in W order by order to ensure the B² projection of F(U) vanishes identically. At degree k≥2, the yet-unknown degree-k term of U enters the degree-k defect only by its linear differential; all nonlinear contributions use already chosen smaller degrees. Apply the inverse d:W→B² with negative sign to cancel the known B² component. This gives a formal U with its prescribed linear cocycle and with F(U) entirely E⊕L-valued coefficientwise. Write its E component Σ e_j f_j(x) for r formal scalar series f_j∈n².

Put I=(f₁,…,f_r) and R=S/I. This complete Noetherian local ring is separated in its maximal-ideal-adic topology. Mod I the group defect F(U) is L-valued coefficientwise, in the inverse limit of L⊗(R/n^N R).

We claim it is zero. Otherwise choose its first nonzero homogeneous filtration degree k: all multiplicative defects vanish modulo the k-th maximal-ideal power, and the leading defect in n^kR/n^(k+1)R satisfies the group 2-cocycle equation. Explicitly, writing matrices R_gR_h = D(g,h)R_{gh}, associativity implies
  D(g,h)D(gh,k') = R_g D(h,k') R_g⁻¹ D(g,hk').
At leading degree these products add their logarithms and the conjugation is Adρ(g), since defects start in degree k and R_g≡ρ(g) in degree zero. Hence the leading vector-space-valued cochain lies in Z²⊗(n^kR/n^(k+1)R). But it lies in L⊗that same finite-dimensional coefficient space, whose intersection is zero. Contradiction. Thus R_U is an actual SL₂(R) representation, not merely a formal tangent.

This argument needs no continuity on the abstract group J. Passing to each finite-dimensional coefficient quotient justifies the linear cochain operations and associativity; completeness/separation ensures a nonzero defect would have a first nonzero filtration degree.

## 2. Selected tangent directions are detected by finitely many trace derivatives

For the Zariski-dense natural representation, an adjoint cocycle a gives an infinitesimal deformation with `δM(g)=a(g)ρ(g)`. If every word trace has derivative zero, then a is a coboundary. Here is a direct proof. Choose four word matrices M_i forming a C-basis of M₂(C). Their Gram pairing tr(M_iM_j) is nondegenerate. Its derivatives, and derivatives of every triple trace tr(M_iM_jM_k), vanish by hypothesis. Thus in the deformed basis over dual numbers, all multiplication constants remain equal to their original values, by solving for them with the Gram matrix. The linear map on M₂ sending M_i to its infinitesimal deformation is therefore an infinitesimal algebra automorphism, i.e. its derivative is a derivation. Every derivation of M₂(C) is inner (e.g. differentiate multiplication of matrix units). Derivatives of tr(M(g)M_i) likewise show the same map carries every word matrix M(g) to its infinitesimal deformation, since these trace coordinates determine the matrix in the basis. Hence δM(g)=[X,M(g)], exactly a coboundary. This proof works for arbitrary countably generated J, since each tested word is finite and only a basis and triple products are needed.

It follows that the trace derivative functionals separate H¹ classes. Restricted to the m-dimensional subspace spanned by the chosen classes, finitely many span the full dual, so choose m actual group elements g_i such that their infinitesimal trace derivatives are independent.

Let T_i(x)=tr(R_U(g_i))−tr(ρ(g_i)) in S (before reduction modulo I). Their m linear parts are independent. Hence T_1,…,T_m generate n as an ideal by Nakayama's lemma. After reducing to R their images generate the maximal ideal.

## 3. A genuine complex character, not a nilpotent thickening

By the dimension bound for an ideal generated by at most r elements in the m-dimensional formal power series ring, dim R≥m−r>0. Therefore not all images of T_i can be nilpotent: a finitely generated ideal generated by nilpotent elements is nilpotent, and a local ring with nilpotent maximal ideal has dimension zero. Choose one nonnilpotent T_i and a prime P of R not containing it. R/P is an integral domain carrying the actual determinant-one representation with tr(R_U(g_i))≠tr(ρ(g_i)).

Also choose some fixed g_* whose rational natural trace is different from 2, using Zariski density. The power-series element tr(R_U(g_*))−2 has nonzero constant term and is a unit in the complete local ring R; it remains a nonzero unit modulo P. Thus the representation over the fraction field of R/P has character neither natural nor identically 2.

There are only countably many matrix entries of this representation (J countable), and all natural trace constants are rational. The subfield generated over Q by those entries is a countably generated characteristic-zero field and embeds into C over Q: choose a countable transcendence basis, embed it as algebraically independent complex numbers, then extend over the algebraic extension. The obtained complex representation preserves all matrix identities and the two trace inequalities. It is an actual exotic degree-two character, contradicting the original pin.

This proves h¹≤h² whenever h² finite, without a finite-generation assumption and without equating a first-order deformation with an actual representation. Only when r=0 does the construction integrate every chosen tangent direction without obstruction equations; in general positive Krull dimension of the obstruction quotient supplies the genuine character.

## Significance and limits

The theorem applies directly to the hypothetical full rational H, not merely its finitely generated mixed-product seed or a commensurated slice. A proof that H has finite adjoint H² and larger H¹ would therefore close the representation-theoretic gap entirely, even if the minimal-product lattice question remains unresolved. It subsumes the conditional mixed-slice cohomological inequality in that scope. There is currently no proof that the actual hypothetical NIU H has finite H² or h¹>h²; for standard arithmetic examples rigidity may instead be explained by vanishing H¹ or substantial obstruction cohomology. No unconditional solution to Springer 19.79 follows yet.
