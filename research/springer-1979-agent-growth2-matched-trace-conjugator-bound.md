# Matched hyperbolic traces do not give short conjugators or fixed commutator witnesses

This note addresses the modular2 exact trace-matching construction. Let λ∈SL₂(Z) be a fixed infinite-order hyperbolic element (possibly in H). Its trace is an integer of absolute value at least 3, and its eigenvalue α of absolute value>1 is a nonsplit quadratic unit. Put T_m=tr λ^m=α^m+α⁻m and U_m=(α^m−α⁻m)/(α−α⁻1)∈Z. Then λ^m=U_m λ−U_(m−1)I.

For v=(1,n)^T and rational f, put w=fv and γ=det(v,w). Consider the short external word
```
X=W_n(k) f W_n(l) f⁻¹ = W_v(k) W_w(l),    k,l∈Z\{0}.
```
Its trace is 2−klγ², and det(v,Xv)=−lγ². Exact trace matching is possible by the congruence choice in modular2's work; the issue here is the resulting rational conjugacy.

## 1. Exact SL₂ rational norm class

For A∈SL₂(Q) define q_A(z)=det(z,Az). For a regular nonsplit rational matrix with eigenfield K, the nonzero represented values of q_A form a coset c_A N_(K/Q)(K×). Indeed identify the rational two-dimensional space with K so A acts by multiplication by its eigenvalue; multiplication by t scales the determinant form by N(t), and acts transitively on nonzero vectors.

Two such matrices A,B with the same trace are GL₂(Q)-conjugate. For a GL₂-conjugator g, q_B(gz)=det(g) q_A(z). Adjusting g on the right by a centralizer element adjusts its determinant by a norm. Thus they are SL₂(Q)-conjugate iff their q-form norm classes agree.

For the displayed X, q_X(v)=−lγ², hence its class is −l. For λ^m it is U_m q_λ(v₀), any rational nonzero v₀. Hence exact SL₂-conjugacy requires
```
−l / (U_m q_λ(v₀)) ∈ N_(K/Q)(K×),   klγ²=2−T_m.
```
The norm constraint is additional to trace matching. Exponent l cannot simply be arbitrary as it must divide the rational trace difference in the indicated integer factorization.

## 2. A quantitative denominator obstruction for ANY conjugator

**Proposition.** Suppose n→∞, f is nonscalar with height n^{o(1)} and NIU (no nonscalar triangular repeated-eigenvalue case), k,l are nonzero integers, and tr X=T_m for some m≥1. If X=g λ^m g⁻¹ with g∈SL₂(Q), then the least positive denominator d(g) satisfies
```
d(g) ≥ n^(1/4−o(1)).
```
In particular there is no integral conjugator for all sufficiently large n, even if X itself is integral and the norm classes match.

Proof. Work in the integral determinant-one basis (v,e₂). The coordinates of f v there are (x,y), where y=γ. Since a shear along w acts by z↦z+l det(w,z)w, we have
```
X'=U(k)[[1−lxy,l x²], [−l y²,1+lxy]].
```
Its bottom-right entry D_X=1+lxy, and tr X=2−kl y².

Writing f=D⁻¹[[a,b],[c,d₀]] in least-denominator coordinates of height B=n^{o(1)}, x=(a+nb)/D, y=(c+n(d₀−a)−n²b)/D. If b≠0, the n²b term dominates and |x/y|=O(1/n), |y|≫n²/B. If b=0 then nonscalar NIU implies d₀−a≠0, and |x/y|≪B/n, |y|≫n/B. Thus in either case |x/y|=O(n^(−1+o(1))) and |y|≥n^(1−o(1)).

Since |T_m−2|=|kl|y²≥y², we have m→∞ and |U_m|≫y². Also
```
|D_X−1|/|U_m|= |l y²/U_m| |x/y|
 = |T_m−2|/(|k U_m|) |x/y| ≪_λ n^(−1+o(1)).
```
In the shifted integral basis the Cayley-Hamilton relation λ^m=U_m λ−U_(m−1)I and d(g)·g integral (also d(g)·g⁻¹ integral) imply
```
D_X+U_(m−1) ∈ (U_m/d(g)²) Z.
```
Therefore there is z∈Z such that
```
| z/d(g)² − α⁻¹ | ≤ C n^(−1+o(1)),
```
using U_(m−1)/U_m→α⁻¹ with error O(|α|^(−2m)) and 1/|U_m|=O(n^(−2+o(1))). The nonsquare quadratic irrational α⁻¹ is badly approximable: for a rational z/d² near it, evaluating its integer quadratic minimal polynomial gives distance at least c_λ/d⁴. Comparing proves the bound.

This is independent of archimedean height of the conjugator. If g is required to be a short word in a fixed rational F, its denominator is n^{o(1)}, contradicting the bound. Equivalently the common torus of X cannot contain a short conjugate of λ; otherwise equality to λ^m or λ⁻m follows from equal traces in that torus. This is precisely an arithmetic Pell-transport obstruction, not just the generic interval cone argument.

## 3. Fixed commutator witnesses from matched powers: S-unit finiteness

**Proposition.** Fix two integral hyperbolic matrices with expanding quadratic units α,β (possibly the same eigenfield), a finite denominator support S, and c∈Q with c≠2. There are only finitely many pairs of positive integers m,n such that X,Y∈SL₂(Z[1/S]) can have
```
tr X=α^m+α⁻m,   tr Y=β^n+β⁻n,   tr[X,Y]=c.
```

Proof. Put x=tr X, y=tr Y, z=tr XY. Fricke gives
```
(2z−xy)² − (x²−4)(y²−4) =4(c−2).
```
Let A_m=α^m−α⁻m, B_n=β^n−β⁻n, and define u=(2z−xy)−A_m B_n, v=(2z−xy)+A_m B_n. In the fixed compositum number field K, u,v are nonzero S'-units for a fixed finite S': outside primes above S and the numerator/denominator of 4(c−2), both are integral and their product is a unit. They satisfy
```
uv=4(c−2),   v−u=2(α^mβ^n+α⁻mβ⁻n−α^mβ⁻n−α⁻mβ^n).
```
Apply the Evertse–Schlickewei–Schmidt S-unit theorem to minimal vanishing subsums after bringing all terms to one side. Along an infinite sequence one can choose a fixed partition into minimal vanishing blocks and constant ratios between terms within each block, by normalizing each block by a term and using finiteness of nondegenerate S-unit solutions.

If m,n both unbounded and eigenfields distinct, the four monomial terms have pairwise ratios varying along a subsequence: α,β are multiplicatively independent since Galois flips one while fixing the other. Thus no two can belong to one minimal block, and four terms cannot each be paired with only u,v. If the eigenfields agree, pass to fixed signs and write α,β in powers of one fundamental unit ε (positive absolute value). If their exponent difference am−bn is unbounded then the four monomial ratios again vary. If the difference is bounded, make it fixed and combine the middle two terms into a single fixed nonzero constant; the two extreme monomials vary relative to one another and the constant, need separate u,v partners, and leave the constant alone. Again impossible.

If only n is unbounded, fix positive m. The right side is 2A_m β^n−2A_m β⁻n. The two monomials cannot share a minimal block, so the partition must pair each exactly with one of u,v. The two possible pairings give (u+v)/2=±A_m(β^n+β⁻n), irrational since A_m is nonzero quadratic irrational and the second factor is nonzero rational. But (u+v)/2=2z−xy is rational, contradiction. The same argument treats bounded n, unbounded m. This proves finiteness.

In particular a bounded-height commutator trace along an unbounded matched-power family in a fixed support must, eventually, be 2. In the rational nonsplit case, Fricke reducibility at commutator trace two means the matrices share an eigenline over the algebraic closure; Galois then gives the other eigenline, so they commute (or if eigenfields differ, such sharing is impossible). Thus a genuinely different formal pair with a bounded-height commutator would be useful, but no such short-word pair is constructed here. Fixed nontrivial commutator witnesses c≠2 cannot arise infinitely merely through two matched hyperbolic powers.

No actual subgroup membership, short projective collision, or original unipotent is obtained.