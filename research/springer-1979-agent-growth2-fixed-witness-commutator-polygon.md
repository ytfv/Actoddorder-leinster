# A fixed actual commutator witness with coherent determinant deformation on its polygon

This is a further positive restricted result: the fixed trace witness itself is an actual commutator, and the deformation respects its entire commutator polygon plus all powers. Thus a single perfectness-type relation for the witness can be incorporated. It does not cover arbitrary later nonfree relations of H.

## 1. Choosing the actual commutator with cyclic multiplicative flexibility

Work in actual p-open L with its established cofinite joint density. Choose a good fresh prime q₀ for Schottky pingpong, and distinct good primes q_m≡1 mod 2m for m=2,…,30, all outside the fixed exceptional support for cofinite density and outside p.

At q₀ prescribe two hyperbolic matrices x,y with disjoint Schottky domains and strong contraction. At q_m choose ζ_m∈F_(q_m)^× of order 2m and prescribe
```
tr[x,y] ≡ ζ_m+ζ_m⁻¹ mod q_m.
```
These local congruences are possible explicitly: take x=diag(s,s⁻¹) in the residue field with s²≠1, and y=[[1,1],[u,1+u]]; then
```
tr[x,y]=2−(s−s⁻¹)²u,
```
so any desired residue trace is realized. The matrices lift to local integral determinant-one matrices.

Joint density supplies actual x,y∈L satisfying all the conditions simultaneously (choose each independently in its prescribed finite joint opens). Their subgroup F=⟨x,y⟩ is free of rank two by q₀-Schottky pingpong. The fixed h=[x,y] is nonidentity q₀-hyperbolic, lies in L, and has the selected Lucas-rank congruences. Writing t=tr h=A/D, the Lucas numerators P_m=D^(m−1)U_m(t) have a new divisor q_m at all 2≤m≤30 and a new prime at every m>30 by BHV, exactly as in the [fixed cyclic construction](springer-1979-agent-growth2-infinite-support-cyclic-phi.md).

Therefore choose one odd multiplicative ψ:Q*→C* with
```
ψ(U_m(t))=U_m(τ)  for all m≥1,   ψ(tr h)=τ,
```
where τ>2 is transcendental. The witness is now the fixed actual commutator h, rather than an independently chosen generator. The twist has infinite support by the same Lucas-polynomial independence argument.

## 2. The actual relation polygon and torus labels

Consider the subset E⊂F of vertices
```
E={h^m:m∈Z} ∪ {x,xy,xyx⁻¹}.
```
It contains the full polygon
```
1 → x → xy → xyx⁻¹ → h → 1,
```
whose edge factors give the exact actual relation x y x⁻¹ y⁻¹ h⁻¹=I. The subgroup on x,y is free, but the selected generator h participates in an actual nontrivial relation with them.

Use the fixed transcendental base v=(1,z)^T. Relative elements between two h-powers are powers of h. Every other relative element in E has primitive nonzero abelianization in F(x,y)≅F₂: the three additional prefix vertices have abelianizations (1,0),(1,1),(0,1), while every h-power has zero abelianization. Differences between two distinct listed nonzero vertices are also primitive nonzero vectors. Therefore every such mixed relative element is not a proper power in F.

If two mixed relative elements belong to the same rational torus of H, they commute in the actual free subgroup F, so their primitivity implies they are equal or inverse. None can lie in the h-torus, because a free-group element commuting with h is a power of its primitive root, which has zero abelianization. Consequently mixed torus labels can be assigned independently, with only the automatic equality/inverse identifications. The h-torus powers retain exactly the fixed Lucas constraints.

By NIU distinct rational torus labels have coprime determinant polynomials q_g(z)=det(v,g v), just as in the preceding determinant-web notes.

## 3. Exact target respecting the commutator relation

Choose target x'=diag(s,s⁻¹) with s transcendental over Q(τ), and y'=[[r,1],[u,(1+u)/r]] with
```
u=(2−τ)/(s−s⁻¹)²,
```
and r transcendental over Q(τ,s). Both are determinant one; their commutator h'=[x',y'] has trace exactly τ, hence infinite order. Thus the polygon relation is respected exactly in the target.

All corresponding relative elements for distinct vertices can be made noncentral by these generic choices. A mixed h-power versus prefix could be scalar only if the prefix image equals ±h'^m, forcing its trace to be ±T_m(τ). The three prefix traces are tr x'=s+s⁻¹, tr y'=r+(1+u)/r, and tr(x'y')=s r+s⁻¹(1+u)/r, which avoid those countably many constants by transcendence. Relative differences between distinct prefixes have traces tr x', tr y' or tr(x'⁻¹y')=s⁻¹ r+s(1+u)/r, likewise noncentral. Distinct h-powers are noncentral. Choose a complex base vector v' avoiding the countably many fixed lines of these relative matrices.

For the h-torus choose the value of its determinant polynomial factor so φ(q_h(z))=det(v',h'v'); the Lucas ψ ensures every power matches. For every other torus label choose its factor value to match the corresponding nonzero target determinant, using the primitive equal/inverse consistency above. Since all torus polynomial factors are coprime, unique factorization in Q(z)* gives one odd multiplicative extension φ of ψ satisfying
```
φ(det(gv,kv)) = det(σ(g)v',σ(k)v')   for all g,k∈E,
```
where σ is the free-group representation x→x',y→y'. In particular every Plücker relation among the entire cyclic orbit and the polygon vertices is exact, and the target fixed commutator witness has trace τ≠tr h.

## Scope

This proves compatibility of a fixed nonstandard determinant trace with one genuine actual relation expressing the witness as a commutator. Unlike generic fresh finite configurations, the witness and ψ are fixed on the whole infinite cyclic slice and on this relation polygon. Unlike the tree/grid webs, the witness is not an independent free factor relative to the two additional generators.

The witness was chosen at outset to have this commutator relation and the needed rank congruences. This does **not** prove that an arbitrary pre-fixed h admits compatible changes for every new relation or every finite H subset. Additional repeated torus labels may impose scalar-ratio constraints not supplied by the fixed ψ, and actual nonfree relations of H beyond this free x,y subgroup remain untouched. No global representation, unipotent, or collision is proved.