# Fixed companion h and generic mixed-word determinant factors

Status: a fixed-h refinement of mixed-word interpolation, not actual relator satisfaction or a proof of NIU.

Put A(T)=[[T,-1],[1,0]]; any nonscalar determinant-one matrix over Q with trace t is rationally conjugate to A(t). Let X be a generic SL₂ variable. For any nontrivial word W in the abstract free group F(a,x), write
D_W(T,X,v)=det(v,W(A(T),X)v).

## Generic freeness at each infinite-order specialization

For any algebraically closed characteristic-zero field k and any A∈SL₂(k) of infinite projective order, A and generic X generate a projectively faithful free group F₂ over k(SL₂). One explicit specialization uses the Bruhat–Tits tree of SL₂(k((z))). A fixes the base vertex and acts on the set of outgoing directions P¹(k) as its projective matrix. Choose two distinct directions ξ± outside its fixed points, lying in different infinite A-orbits. Such directions exist over C (which suffices for algebraic specialization over Q); no nonzero A power fixes a nonfixed direction. Choose B∈GL₂(k) mapping coordinate directions onto ξ±, and X=B diag(z,z⁻¹) B⁻¹. Its translation axis passes through the base vertex, with directions ξ±. On the boundary, let D± be the corresponding two cylinders. Every nonzero A power maps D+∪D− disjointly from itself. Every positive X power maps the complement of D− into D+, and every negative power maps complement of D+ into D−. Ping-pong proves ⟨A,X⟩≅⟨A⟩*⟨X⟩ in PGL₂. Thus a nontrivial generic word is not scalar at the specialization A, since it is not scalar at this one X in an extension field.

Consequently for each W, D_W has nonzero polynomial specialization at every complex T=t at which A(t) has infinite projective order, including t=±2. The exceptions have t=ζ+ζ⁻¹ with ζ a root of unity, ζ≠±1, and A(t) finite projective order.

## Parameter-scalar factors

Write D_W as a polynomial in v and the regular coordinates of X, with coefficients in Q[T] (equivalently localize the X-coordinate ring at its top-left entry). If an irreducible f(T) divides D_W, every root t₀ of f has A(t₀) finite projective order, by the preceding generic-freeness result. So f divides some Lucas polynomial U_m(T), where U_1=1,U_2=T,U_{m+1}=TU_m−U_{m−1}. In particular **no new noncyclotomic scalar content** can arise merely from generic mixed words in h and X.

This only describes irreducible scalar factors; a deformation of all U_m(t) is not automatically a deformation of their individual irreducible cyclotomic factors. But the latter are recovered by the divisibility factorization indexed by exact projective order, except that a given projective order can have several rational irreducible factors corresponding to eigenvalue signs. More care is needed for those factors if one wants to deform them separately.

## Factors depending on v at a fixed infinite-order t

Fix t∈Q with A(t) of infinite projective order, and let K=Q(SL₂)=Q(X). For W≠1, D_W(t,X,v) is a nonzero binary quadratic over K. Generic freeness proves:

If D_W and D_Z have a common nonconstant homogeneous factor in K[v₁,v₂], then W,Z commute in the free group. Indeed over an algebraic closure of K their matrices share an eigenline, hence generate a solvable triangular group. This contradicts noncommuting W,Z, because they generate a nonabelian free subgroup and the generic projective representation is injective. Conversely commuting nontrivial W,Z are powers of one primitive root R, and
D_{R^m}=U_m(tr R(A(t),X))D_R
with the natural extension to negative m. Thus their v-dependent quadratic factors coincide.

This decisively isolates the **cross-centralizer horizontal factors**: after removal of content in K, determinant quadratics from distinct free centralizers are coprime. Their irreducible factors over Q[X,v] can be assigned private primes by the smooth-point/CRT method, including after a fixed-t specialization. There is no need to move h for this part.

## Remaining exact issue

The surviving scalar-in-v content factors are regular functions of X: the loci where an actual word becomes scalar, and the Lucas factors U_m(tr R(A(t),X)). Different primitive root words may share components of these loci; the argument above does not control coincidence or splitting at a fixed rational t, nor prove these components vary compatibly as t deforms.

Moreover, for an actual chosen X=g∈H, a relation W(h,g)=1 need not be a generic identity in X. The argument constructs generic freedom and can avoid any finite list of nongeneric relations; it does not preserve the actual trace-pinning relations. Thus no cofinal deformation of fixed h is proved. The specific next positive target is to control multiplicative deformation of the v-independent factors for fixed t using primitive prime reservoirs, and then separately enforce actual mixed relators.
