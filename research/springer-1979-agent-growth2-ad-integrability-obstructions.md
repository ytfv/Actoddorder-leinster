# Ad deformation integrability: exact equalizer, obstruction classes, finite lift cutoff

Status: new precise obstruction theory and necessary dimension inequality; no actual integrable nontrivial class. H is faithful rational NIU Springer candidate, V=sl₂(Q) with adjoint action, A commensurated Zariski-dense residual virtually free (discrete at an inside tree or integral real residual). Work over Q throughout.

## 1. Exact virtual-trace deformation equalizer

Let R be any local Artinian Q-algebra with residue Q. Suppose σ:A→SL₂(R) is a deformation of the natural inclusion. Then σ extends to H (reducing to natural H) **if and only if**
    tr σ(b) = tr σ(h b h⁻¹)
for every h∈H and b∈A∩h⁻¹Ah.

Necessity clear. For sufficiency choose four b_i in the overlap whose natural matrices span M₂Q. Their σ-images are an R-basis by Gram determinant invertible. The conjugate images σ(hb_i h⁻¹) have identical Gram matrix by virtual trace identities applied to products b_i b_j. Likewise triple products determine identical multiplication constants. Hence the map taking first basis to second is a unital R-algebra automorphism of M₂(R); equality of traces tr(b_i b) for every b in overlap ensures it maps σ(b) to σ(hbh⁻¹). Matrix algebra automorphisms over local Artin R are inner (matrix units, projective rank-one summands free). Choose inducing U_h, scale its rational residue to h, and normalize determinant via unique nilpotent-binomial square root with residue1. Then U_h∈SL₂(R), residue h, unique: two such intertwiners differ by scalar of square1 with residue1.

For g,h choose finite-index subgroup A∩h⁻¹Ah∩(gh)⁻¹A(gh) in A. The matrices U_g U_h and U_gh intertwine on this subgroup and have same residue, determinant1, so equal. For h∈A uniqueness gives U_h=σ(h). This proves extension and uniqueness, also compatible with strict conjugacy of deformations.

Thus the formal trace deformation functor of H is exactly the equalizer of virtual trace identities on A, not merely tangent invariance. When A finitely generated virtually free, its characteristic-zero deformation functor is formally smooth (H²(A,V)=0, irreducible matrix centralizer removed via Gram chart). The actual H trace completion is quotient by ideal of the displayed virtual trace equations. Noetherianity of finite-variable formal A ring implies finitely many of these equations already generate that ideal (each open-system relation has genuine finite words). Therefore a finite subset of h's and overlap words captures all formal constraints in that case. This does not give smoothness of the equalizer: maps of smooth germs can meet with arbitrary nonreduced contact. Actual A can have infinite rank, so the finite-variable statement is conditional.

## 2. Explicit second-order and higher obstruction in cube cohomology

For a cocycle c:H→V, first-order deformation exp(t c(h))h (mod t²) lifts to second order iff some d:H→V satisfies
    d(gh)=d(g)+g d(h)+½[c(g),g c(h)].
This is Baker–Campbell–Hausdorff through order t². Thus δd=−Ω_c with Ω_c(g,h)=½[c(g),g c(h)], a 2-cocycle (cup product followed by equivariant Lie bracket). Its class is unchanged up to the usual equivalence of first-order deformations. No pointwise triviality is implied: if Ω_c identically zero for nonzero c, choose g with c(g)≠0; then every g c(h) lies in the one-dimensional Lie centralizer, but span of all c(h) is invariant and hence full irreducible V, impossible.

Use complementary tree product with fundamental cube (finite support or full finite-support product). Cell stabilizers are commensurable with A, virtually free and ZD; H^q(stabilizer,V)=0 for q≥2 (char0 finite-index transfer) and H^0=0. Equivariant group cohomology spectral sequence has exactly row q=1, so
    H^j(H,V) ≅ H^{j−1}(C^*(cube; σ↦H¹(A_σ,V)))
for j≥1, with product cochains for infinite cube. One can choose actual stabilizers of a representative chamber; faces inherit literal inclusions because vertex types give strict fundamental domain.

For every cube vertex v choose d_v on its stabilizer solving δd_v=−Ω_c there (possible H²=0). On oriented edge e:v→w with stabilizer A_e, difference d_w|A_e−d_v|A_e is an ordinary 1-cocycle, since both solve same equation. Its class is a horizontal 1-cocycle in the displayed row coefficient complex: differences telescope around face squares. The corresponding row cohomology class is [Ω_c], by the standard spectral sequence construction resolving a vertical coboundary and taking horizontal differential (up to harmless sign convention). In particular second-order lift exists iff these edge discrepancy classes are horizontal coboundaries.

This is also constructive: adjust d_v by cocycles to make every edge discrepancy an ordinary coboundary. Its defining vector is unique by H^0(A_e,V)=0. On each square the sum of these vectors is fixed by face stabilizer (differences telescope), hence zero. The ordinary cube is contractible, so choose vertex vectors with these differences and adjust d_v by their coboundaries to obtain exact compatible local solutions; equivalently invoke the row spectral sequence. Higher-order lift obstruction of a fixed partial global deformation uses the same H²(H,V) and same row discrepancy construction (local stabilizers always lift). Thus the arithmetic obstruction sits in incompatibility across commensuration edges, not internal residual group relations.

For finite support stage with one prime q and finitely generated residual, vertex/edge restriction complex gives Euler count. Let d_A=dim H¹(A,V)=−dim(V)χ(A)>0; both vertices have same Euler characteristic since overlap index q+1 on both. Edge has dimension (q+1)d_A. Hence dim H²(stage,V)−dim H¹(stage,V)=(q−1)d_A>0. This is not the dimension inequality that would force integrability; it emphasizes abundance of edge obstructions. Infinite supports and residuals need separate analysis.

For any global class in H², restrictions to all finitely generated/support-exhaustion stages detect nonzero class. Indeed H²(H,V) is Q-dual to H₂(H,V^*) by bar-chain duality for finite-dimensional V, and group homology is direct limit over increasing stages. Thus no phantom nonzero obstruction invisible on every stage. For a fixed partial deformation, if its next-order obstruction vanishes on every stage, it vanishes globally. This does not make incompatible different partial lifts compatible automatically.

## 3. Uniform finite lift cutoff for each nonzero tangent

From the previous exact tangent identification, any nonzero c has some trace coordinate x=τ_h−tr(h) whose derivative on c is nonzero. In the actual universal trace chart T_Q, x is nilpotent by full uniqueness, say x^N=0. A determinant-one deformation of H over Q[t]/t^(N+1) with tangent c would map x to a t+O(t²), a≠0, hence x^N to a^N t^N≠0. Contradiction.

Thus **every nonzero tangent class has a uniform finite obstruction order cutoff**, independent of choices of intervening jets. This is stronger than saying no compatible formal arc: even unrelated lifts cannot exist to arbitrarily high orders for a given nonzero tangent. The nil exponent N may depend on h and not be known effectively; it is finite by exact trace algebra. A finite-stage pinning relation can in principle witness it.

Conversely if H²(H,V)=0, every cocycle lifts inductively to all finite orders, contradicting this cutoff for nonzero c. Thus under the Springer hypothesis, H²=0 would force H¹=0 (no automatic existence of a tangent). Even if the quadratic obstruction vanishes, higher obstructions can occur; model Q[t]/t^N admits all smaller jets while no formal arc, so second-order vanishing alone not enough.

## 4. Necessary finite-dimensional inequality dim H¹ ≤ dim H²

Assume d=dim_Q H¹(H,V)<∞ (e.g. finitely generated commensurated ZD A by prior tangent/restriction result). The m-adic completion of trace chart T is a finite-dimensional local Artin ring even if T was not separated: choose finite nilpotent tangent generators x_i lifting m/m², I=(x_i) nilpotent; m=I+m² implies m^N=m^(N+1)=... for sufficiently large N, so completion truncates and is finite-dimensional. This completion represents determinant-one deformation functor modulo strict conjugacy, by previous split Gram trace construction and uniqueness of intertwiners.

Write its minimal presentation S/J with S=Q[[x_1,...,x_d]], maximal ideal n, J⊂n². By Krull height theorem the minimal number r=dim_Q J/nJ of generators of J is ≥d (quotient Artin). On the small extension
    S/nJ → S/J,   kernel K=J/nJ, nK=0,
the obstruction to lifting universal representation is a class in H²(H,V)⊗K, since residual coefficient action on square-zero K is Ad. Its components are linearly independent: if nonzero λ:K→Q annihilated the obstruction, the pushed-out small extension E_λ would admit a lift of the universal representation. Representing property would give ring section S/J→E_λ preserving residue. Such a section is impossible: each coordinate x_i must go to x_i plus socle scalar, and evaluating any f∈J⊂n² is unchanged by those shifts (n kills kernel). Choose f with λ(f)≠0; its relation value in E_λ remains nonzero, contradiction. Thus r≤dim H²(H,V), and
    dim H¹(H,V) ≤ dim H²(H,V)
necessarily for a finite-dimensional tangent under Springer uniqueness.

A finite-dimensional cohomology computation with strict reverse inequality would therefore contradict uniqueness and produce a nontrivial reduced deformation branch by dimension/obstruction theory, not merely a dual-number cocycle. Current exact cube counts do not provide it; one-prime count goes opposite direction. If tangent infinite or H² infinite the inequality does not give a numerical resolution.

## 5. Full jet closure of any successful nontrivial tangent lift

Suppose c≠0 and a lift to Q[t]/t^(k+1) exists. Its algebraic graph closure in the jet group J_k=SL₂(Q[t]/t^(k+1)) is full. Projection to J_1=SL₂⋉t sl₂ is full by nontrivial Ad class and irreducibility (proper translation radical zero would be Levi/coboundary). Connected closure Lie algebra therefore projects onto full J_1 Lie algebra; its intersection with t sl₂[t] surjects onto degree-one graded piece. Brackets of degree-one terms with each previous graded piece generate all higher pieces, since [sl₂,sl₂]=sl₂. Inductively every graded kernel full, so Lie closure is full and connected algebraic group equals J_k.

This yields large current-group radical of dimension 3k, still compatible with unique simple representations, since all jet-group simples factor through constant SL₂. The next lift is the pullback of universal jet extension 1→Ad→J_(k+1)→J_k→1. Some finite such pullback must be nonsplit by trace nil cutoff for every nonzero tangent. No argument from algebraic graph density forces splitting.

**Missing steps:** exhibit a nonzero actual Ad tangent with all edge obstructions zero, or establish reverse finite-dimensional cohomology inequality, or derive tangent existence and H² vanishing in actual subgroup geometry. NIU and commensurated A provide the exact coefficient complex but no current rank estimate of that type. Thus no inequivalent two-dimensional representation obtained.
