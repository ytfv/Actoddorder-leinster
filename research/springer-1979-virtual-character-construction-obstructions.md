# Obstructions to constructing the exotic virtual character

30 Dec 2026. Follow-up to the virtual-character route for Springer 19.79. No existence result or full solution.

Let H≤SL₂(Q) be dense in SL₂(R), and F≤SL₂(Z) be Zariski dense, free, and commensurated by H. Seek a Zariski-dense complex σ:F→SL₂(C) with the virtual character equality (VC) of the quotient-branch note and different squared trace at some element.

## 1. Every exotic character has a Zariski-dense graph of trace pairs

This needs neither commensuration nor (VC). If σ is Zariski dense, then either its projectivization is conjugate to the rational projective inclusion, or the set

    {(tr(x),tr(σ(x))): x∈F}

is Zariski dense in C².

Proof. Let C be the Zariski closure of the diagonal pairs of projective images (x,σ(x)) in PGL₂(C)². Both projections are surjective: algebraic group images are closed, and each projected subgroup is Zariski dense. C⁰ also surjects onto each connected factor, because C/C⁰ is finite. Algebraic Goursat for the simple centerless factors gives either C⁰=PGL₂² or C⁰ the graph of an algebraic automorphism. In the graph case C normalizes that graph, but its normalizer in the product is itself (the target centralizer is trivial), so C is exactly such a graph. Automorphisms of the complex adjoint group of type A₁ are inner; hence σ is projectively conjugate to inclusion.

Otherwise C is the full product. The squared trace function is well-defined and algebraic on PGL₂ (it is tr Ad+1). Since it is nonconstant, the squared trace pairs of the original diagonal subgroup are Zariski dense in C². If some nonzero polynomial P(t,s) vanishes on the trace pairs, multiply P(±t,±s) over all four sign choices. This nonzero polynomial is even separately in t and s, and hence defines a nonzero polynomial of squared traces vanishing on those pairs: impossible. QED.

Thus all polynomial or rational-function reparametrizations of the integral trace t are ruled out, and more generally every algebraic correspondence between original and altered traces is ruled out. A finite-valued character for a Zariski-dense image is also impossible. The proposed exotic function on integral traces would necessarily have a Zariski-dense graph, which is possible for arbitrary functions on countable sets but is a stringent constraint in the trace identity setting. This does not prove that no such nonalgebraic trace function exists.

## 2. No boundary-conjugate Fuchsian virtual-character deformation

Suppose σ is a real representation whose projective boundary action is conjugate to inclusion by *any* circle homeomorphism φ (not necessarily quasisymmetric), and satisfies (VC), exact equality of traces on each finite-index virtual intersection in the quoted note. Then σ is projectively conjugate by a real projective transformation, **without appealing to Springer's uniqueness hypothesis**.

Proof. The nonelementary discrete F has a nonempty limit set Λ on P¹(R). Each finite-index subgroup has the same limit set (a finite coset decomposition and conjugation of loxodromic fixed points, or the standard finite-index limit-set property). Thus every h∈H preserves Λ by commensuration. Since H is dense in PSL₂(R) and Λ is closed, Λ is the full circle. For each h put F_h=F∩h⁻¹Fh, of finite index in F. By (VC) and irreducibility there is a unique projective complex matrix A_h intertwining σ(x) with σ(hxh⁻¹) on F_h, as in the virtual-character note. It maps the real circle to itself: on the dense set of real loxodromic fixed points of σ(F_h) its image lies in the real circle, and a projective transformation mapping three distinct real points to real points is real projective. The boundary homeomorphism φ h φ⁻¹ is another intertwiner. Their quotient centralizes σ(F_h) as a homeomorphism of the circle. It fixes attracting fixed points of all loxodromics individually, since these are characterized by iteration; those points are dense, so the quotient is identity.

It follows that φ h φ⁻¹ is real projective for every h∈H, and orientation preserving. PSL₂(R) is closed in Homeo⁺(P¹(R)) with the uniform topology: a convergent sequence with homeomorphism limit has determined images of a triple of distinct points, which determine its unique projective transformation and converge to a nondegenerate triple. Since H is real dense, φ PSL₂(R) φ⁻¹⊂PSL₂(R). Equality follows from simple transitivity of both groups on oriented triples of points (conjugation by an orientation-reversing φ still preserves this property).

Normalize φ by a real projective transformation so that it fixes ∞,0,1. It now normalizes PSL₂(R) and hence sends each nonidentity translation x↦x+b to another translation: these are precisely the nonidentity Möbius transformations whose only boundary fixed point is ∞. Therefore φ(x+b)=φ(x)+φ(b) for real x,b. Continuity and φ(1)=1 give φ(x)=x. Undoing normalization, φ is real projective, and squared traces of σ equal those of inclusion. QED.

In particular a quasiconformal/Teichmüller deformation of the integral subgroup does not supply an exotic VC character. Infinite-generation genuinely matters: a type-preserving isomorphism between infinite-type first-kind Fuchsian groups need not have a boundary homeomorphism, so this argument does not cover arbitrary embeddings into PSL₂(R), and says nothing about general complex σ. Need an exotic nonalgebraic, non-boundary-conjugate character if this route is to succeed.
