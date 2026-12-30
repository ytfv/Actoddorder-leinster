# Bounded-degree compact approximation obstructions

These results explain why two natural compact-approximation schemes do not bridge the Springer gap.

## Uniform almost representations of finite reduction groups

Let F be a finite group and f:F→U(d) a map of uniform operator-norm multiplicative defect at most ε:
[
 \sup_{g,h}\|f(gh)-f(g)f(h)\|\le ε.
]
Consider normalized L²(F,C^d), right translations R_g u(x)=u(xg), and the isometry V:C^d→L²(F,C^d), (Vv)(x)=f(x)v. Then
[
 \|R_gV-Vf(g)\|\le ε.
]
With P=VV*, this gives \(\|R_gPR_g^*-P\|\le2ε\). The average
[
 Q=|F|^{-1}\sum_{g\in F}R_gPR_g^*
]
commutes with all R_g, is selfadjoint, and satisfies \(\|Q-P\|\le2ε\). If ε is sufficiently small (e.g. <1/8), its spectral projection P' for eigenvalues >1/2 commutes with all R_g, has rank d (spectral perturbation of the projection P), and \(\|P'-P\|=O(ε)\) with absolute constants, by a resolvent contour separating 0 and 1. The polar isometry W=P'V(V*P'V)^{-1/2} onto im P' satisfies \(\|W-V\|=O(ε)\). Therefore
[
 π(g)=W^*R_gW
]
is an exact d-dimensional unitary representation and \(\sup_g\|π(g)-f(g)\|=O(ε)\). This proves the needed uniform finite-group Ulam stability directly, without a dimension-dependent constant.

For p→∞ and fixed d, SL₂(F_p) has no nontrivial d-dimensional complex representation for all sufficiently large p. One elementary route is Jordan's theorem: a finite subgroup of GL_d(C) has an abelian normal subgroup of index ≤J(d). Since SL₂(F_p) is perfect and PSL₂(F_p) simple nonabelian for p≥5, any nontrivial image has a quotient PSL₂(F_p). Its abelian normal subgroup projects trivially, hence its index is ≥|PSL₂(F_p)|, eventually impossible.

Consequently for a sequence of uniform almost representations f_p:SL₂(F_p)→U(d) with defect tending to zero, f_p tends uniformly to the identity. Rational reductions of any finitely generated Zariski-dense stage of H are onto SL₂(F_p) for almost all p by strong approximation. Thus globally almost multiplicative bounded-degree unitary maps on those full finite quotients cannot detect a fixed core element.

This does not rule out maps defined only on prescribed finite subsets with small local defects. But if those local approximations have a fixed degree and uniform nonzero detection of a fixed element while their domains exhaust H, compactness of U(d)^H already yields an exact forbidden unitary representation of H. The missing result would have to establish the existence of such a local approximation scheme, not merely reduction modulo growing primes.

## Compressing local tempered representations

For a candidate H, density at the real place (or any p-adic place) allows a discrete rank-two Schottky free subgroup F≤H in the local SL₂ group G, by the usual open ping-pong conditions. Let U be any tempered unitary representation of G, i.e. weakly contained in the regular representation λ_G.

Restriction preserves weak containment, and λ_G restricted to a closed discrete F is a multiple of λ_F (measurable fundamental-domain decomposition). Hence U|F≺λ_F. Tensoring by the conjugate representation and Fell absorption give
[
 U|F\otimes\overline{U|F}\prec λ_F\otimes\overline{U|F}\cong λ_F^{(\mathrm{mult})}.
]
Since F is nonamenable, the trivial representation is not weakly contained in λ_F. Thus U|F⊗overline{U|F} has spectral gap against almost-invariant vectors.

Identify this tensor product with Hilbert–Schmidt operators on the representation Hilbert space under conjugation. There cannot exist nonzero finite-rank orthogonal projections P_n such that, for the fixed generators s of F,
[
 \frac{\|U(s)P_nU(s)^*-P_n\|_{HS}}{\|P_n\|_{HS}}\longrightarrow0.
]
Indeed P_n/||P_n||_HS would be almost-invariant unit vectors. This precludes obtaining asymptotically multiplicative bounded-dimensional compact representations by taking almost-invariant finite-dimensional subspaces of these local tempered actions (e.g. ordinary unitary principal-series models). It even precludes normalized Hilbert–Schmidt almost invariance with growing finite ranks.

Non-tempered representations are not covered by this argument. Any bounded-degree local approximation with persistent detection of a fixed element would still contradict Springer by the compactness principle; none has been constructed from the actual rational unipotent-free structure.
