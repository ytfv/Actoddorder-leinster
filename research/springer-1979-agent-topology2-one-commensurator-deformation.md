# Exact infinitesimal criterion for the one-commensurator virtual deformation problem

Continue actual finite-integral-section branch, p∈S, deep congruence-open L=H∩U_p, choose p-hyperbolic a. As proved, H=<L,a>. Let C=L∩a^-1La (finite index) and let V=sl₂(C) with adjoint H action.

## 1. Exact kernel formula

Define
```
D: H¹(L,V) → H¹(C,V),
D[u] = [u|_C] − [ c ↦ Ad(a)^(-1) u(a c a^-1)].
```
Both terms are cocycles for the same C action. Then restriction identifies
```
H¹(H,V) ≅ ker D.
```

Injectivity: if a global cocycle restricts to a coboundary on L, subtract it, so u|_L=0. The identity a c a^-1∈L for c∈C gives
u(a c a^-1)=u(a)−Ad(a c a^-1)u(a)=0.
C is Zariski dense (finite-index in dense L), so its adjoint invariants vanish and hence u(a)=0. Since H=<L,a>, u=0. The same identity before subtracting shows every restricted class is in ker D.

Surjectivity: let u∈Z¹(L,V) satisfy D[u]=0. The dual-number determinant-one representation of L is
```
σ_ε(l)=(I+εu(l)) l,     ε²=0.
```
The vanishing difference of restriction classes is precisely existence of an intertwiner of form a(I+εX) (or equivalently a corrected first-order lift of a) between σ_ε(c) and σ_ε(a c a^-1) on C. This can also be read off the cocycle identity and definition of coboundary. Hence the virtual class of σ_ε is fixed by a. It is fixed by L by its own inner maps, so by H=<L,a>. Apply the virtual-extension proof over the dual numbers: for h∈H the intertwiner reduces to the rational matrix h (projectively), because the reduction is the Zariski-dense standard inclusion and its projective intertwiner is unique. It is unique projectively upstairs too: if two such intertwiners agree mod ε their ratio is I+εY, and commuting with a finite-index ZD core forces Y scalar (zero in sl₂). Common-core refinements prove multiplicativity. This yields a projective H representation over dual numbers; choose SL₂ lifts reducing to the original rational inclusion, and signs in multiplicativity must be + by reduction, giving a genuine determinant-one deformation. Its global cocycle extends u. This proves the kernel formula.

One can equally use a finite-index common subcore instead of all C: restriction on H¹ to a finite-index subgroup is injective in characteristic zero by transfer (restriction has left inverse after dividing by index), so equality of twisted restriction classes there is equivalent to D[u]=0.

## 2. Sufficient formal local deformation condition

The same virtual-extension proof works over C[[t]] for a formal determinant-one deformation of L of the standard inclusion, if its virtual class is a-fixed by a formal projective intertwiner. Uniqueness of projective intertwiners reducing to h follows inductively: a centralizing ratio first nontrivial modulo t^(r+1) would have coefficient in the Lie-algebra centralizer of the ZD reduction, which is zero. Therefore common-core composition yields global projective H homomorphism; lifts reducing to standard rational matrices again satisfy exact multiplicativity by the central sign check.

In particular the following is sufficient for a contradiction:
```
ker D ≠ 0,      H²(H,sl₂(Ad))=0.
```
Indeed a nonzero class gives a global first-order cocycle by §1. Standard recursive formal obstruction theory extends the standard representation to all orders when the obstruction group H² vanishes (for an abstract group and complete t-adic coefficient ring, no finite presentation is required: at each order the defect is a group 2-cocycle, choose a correcting 1-cochain and continue). Each lift can remain determinant-one by working with traceless Lie-algebra corrections.

To see that the resulting actual representation differs in character, a nonzero H¹ class must have some nonzero trace derivative. Suppose all vanish for u. Define d(g)=u(g)g. This satisfies the derivation identity d(g h)=d(g)h+g d(h). If Σ_i c_i g_i=0 as matrices, pairing Σ_i c_i d(g_i) with any h via trace gives
```
Σ_i c_i tr(d(g_i h)) − tr((Σ_i c_i g_i)d(h)) = 0.
```
The span of H is M₂(C) by absolute irreducibility, so the trace pairing is nondegenerate and Σ_i c_i d(g_i)=0. Thus d descends to a derivation of M₂(C), necessarily inner, making u a coboundary, contradiction.

Hence some trace is a nonconstant formal series. The field generated over Q by all matrix entries of this formal representation of the countable H has at most countable transcendence degree, and nonconstant trace is transcendental over the constant algebraic numbers. Embed that generated field in C with this trace transcendental. The resulting representation remains irreducible because a finite matrix-span determinant nonzero mod t remains nonzero in the Laurent-series field and under embedding. Its character differs from the rational standard one, contradicting full Springer. Equivalently, a nontrivial unobstructed a-fixed deformation alone is sufficient without a blanket H² assumption.

## 3. Why large locally-free vertex groups do not force this condition

H is dense in the p-group, acts type-preservingly on its tree with quotient one edge. Write B₀,B₁ for vertex groups and E for the edge group, each commensurable L and Zariski dense. If L is locally virtually free, all these groups have complex cd≤1 by filtered-union homology duality, and V-invariants vanish by density. Bass–Serre Mayer–Vietoris then gives
```
0→H¹(H,V)→H¹(B₀,V)⊕H¹(B₁,V)
 → H¹(E,V)→H²(H,V)→0.
```
The middle map is the restriction-difference. The sufficient criterion above asks that it be noninjective AND surjective. Even if the locally-free cores have enormous character spaces, equality of infinite cardinal dimensions gives neither. In the finite-rank free analogue with both vertex free rank r and edge index p+1, the edge free rank is 1+(p+1)(r−1), so for nontrivial irreducible coefficients with zero invariants the edge H¹ dimension is (p+1)(r−1)dim V, larger than the combined vertex dimension 2(r−1)dim V; the toy model has unavoidable H² instead of unobstructedness. Thus there is no formal Euler-characteristic inference from locally-free groups or abundant representations to a-fixed deformations.

No proof of a nonzero kernel, a formal a-fixed deformation, or obstruction vanishing is obtained in the actual infinitely generated p-open core. This note gives an exact sufficient local condition and identifies the missing linear and higher-order equations.
