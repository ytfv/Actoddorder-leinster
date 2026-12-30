# Primitive-slope short relations: arithmetic counting and Pell exceptions

This note addresses the fixed-word target in [short alternation](springer-1979-short-alternation.md). It does not prove sublogarithmic coefficient length on integer slopes under the Springer assumptions. It identifies the exceptional arithmetic directions for the more general primitive-vector problem.

## 1. A coordinate-free necessary condition

For a primitive integral vector v=(x,y)^T≠0 put
```
W_v(k)z = z + k det(v,z)v.
```
For v=(1,n)^T this is exactly W_n(k). Let F be a fixed finitely generated NIU subgroup of SL₂(Q), with a finite symmetric alphabet. Let ell_F(v) measure the minimum of the maximum coefficient word length in a relation ∏W_v(k_i)f_i=I, where k_i nonzero integers and f_i∈F\{±I}. Write C_L=max(1, max ||f||op over the length≤L ball).

**Lemma.** If ell_F(v)≤L, then some nonscalar coefficient f of word length≤L satisfies
```
|det(v,fv)| ≤ 6 C_L.
```

Proof. For ||v||²≥2 use the oriented orthonormal basis with first vector v/||v||. There the shear is U(k||v||²), and the lower-left coefficient of f is c_f=det(v,fv)/||v||². Put R=||v||². For an input (u,w) with |w|≤2|u|/R, if |c_f|R>6 C_L, the second coordinate after applying f satisfies
```
|w'| ≥ (|c_f|−2C_L/R)|u| > 4 C_L |u|/R.
```
The first coordinate of f(u,w) has absolute value ≤2C_L|u|. Consequently after applying U(kR),
```
|u'| ≥ R |w'| − 2 C_L |u| > R|w'|/2 ≥ 2C_L |u|.
```
The thin cone is strictly preserved and its first-coordinate norm expands by at least 2. If every coefficient had |c_f|R>6C_L, applying the product to (1,0) would contradict the relation. For ||v||²=1 the claimed necessary bound is automatic.

## 2. Counting all directions with short intervening words

**Proposition.** There is a constant c_F such that for T≥2, L≥1,
```
# {v primitive integral, ||v||≤T : ell_F(v)≤L}
 ≤ exp(c_F L) (1+log T+L).
```

Proof. All word-ball heights are at most B=(2K)^L with K the maximum generator height as in short-alternation, and C_L≤2B. Write f=D⁻¹[[a,b],[c,d]] with least positive D. The lemma implies
```
P_f(x,y)=c x²+(d−a)xy−b y²,  |P_f(x,y)|≤12 B².
```
Since f is nonscalar and NIU, its binary discriminant Δ=(d−a)²+4bc=(a+d)²−4D² is nonzero (trace −2 nonsemisimple also squares to nontrivial unipotent). There are three cases.

* Δ a positive square: P_f is an integer content times two linearly independent primitive integral linear forms by Gauss's lemma. Each pair of nonzero form values has absolute values ≤12B², and determines at most one v. There are O(B⁴) such pairs. Zero values give at most four primitive signed eigenvectors.
* Δ<0: necessarily c≠0. Put X=2cx+(d−a)y, Y=y. Then X²+|Δ|Y²=4cP_f(x,y), whose absolute value is O(B³); the pair (X,Y) is integral and determines v uniquely. There are O(B³) possibilities.
* Δ positive nonsquare: same substitution gives α=X+Y√Δ integral in K'=Q(√Δ), with nonzero integer norm 4cP_f(x,y) of absolute value O(B³). (Here c≠0 and P_f(v)=0 is impossible.) For each nonzero integral ideal (α) of norm≤O(B³), its generators differ by units. The number of ideals of norm n in a quadratic field is at most τ(n), uniformly in the field, by splitting of rational primes. Thus O(B³(1+log B)) ideals suffice. Both real embeddings of α have absolute value ≤C B T, and since the nonzero norm is integral each also has absolute value ≥1/(C B T). Real quadratic units have minimum nonzero logarithmic step at least log((1+√5)/2), uniformly: a nontrivial unit of absolute value>1 has norm ±1 and integral trace, giving this lower bound. Hence each ideal contributes O(1+log(BT)) possible generators in the indicated box, and each generator determines at most one v.

The number of coefficient words is exponential in L. These estimates, summed over the ball and using B=exp(O_F(L)), prove the proposition.

For fixed L, this bounds the total primitive directions of height≤T admitting the short relation by O_{F,L}(1+log T). More specifically, apart from finitely many rational-eigenline or elliptic cases, the candidate directions lie in finitely many quadratic Pell-type norm classes modulo centralizer units. For L=o(log T), the bound is T^{o(1)}. It is a necessary condition only, not a density argument yielding any such exceptional direction on the integer-slope section x=1.

## 3. Pell exceptions really occur in a fixed NIU, real-dense rational group

Set
```
f=[[2,1],[1/3,2/3]],  g=[[14,9],[3,2]].
```
Both have determinant one and g commutes with f (indeed g=9f−4I). The trace of f is 8/3, with positive nonsquare discriminant 28/9; g is integral hyperbolic. For every j≥0 put v_j=g^j(1,0)^T. These vectors are primitive integral, their heights grow exponentially, and
```
det(v_j,fv_j)=det((1,0)^T,f(1,0)^T)=1/3.
```
The two shears W_{v_j}(1), f W_{v_j}(1) f⁻¹ have product trace 2−(1/3)²=17/9. They generate a real-dense group (their product is infinite-order real elliptic, and the first shear does not normalize its compact circle), containing a unipotent and unbounded at 3. The Wang-plus-centralizer argument of short-alternation Theorem 2a gives a nonempty alternating relation between their nonzero powers. On expansion, the coefficients are only f and f⁻¹.

There is even a fixed NIU real-dense F containing this f. In the 3-adic tree f has translation length two because v₃(tr f)=−1. Choose two opposed half-trees along its axis from a vertex on the axis, giving domains for f and f⁻¹. The other two branches at that vertex are disjoint from those domains. Choose h with attracting and repelling domains inside the two spare branches and sufficiently strong 3-adic pingpong, and with real trace in (0,1); such rational h exists by weak approximation for SL₂ (elementary matrix parameterization suffices). The generating domains give a free discrete group F=⟨f,h⟩ at 3: nontrivial reduced words move the base vertex into the designated half-trees. Therefore F is NIU, since nontrivial unipotent powers are bounded 3-adically and a discrete subgroup has finite intersection with a compact group. Also h has infinite-order elliptic real image and its circle plus its conjugate by the hyperbolic f generate a dense real group. With alphabet f,h, all the v_j have ell_F(v_j)≤1.

This group is not a Springer counterexample: it is free and 3-adically discrete. The point is instead that arbitrarily high primitive-vector height *does not* force large coefficient length. The Pell exceptional directions are an actual phenomenon.

## 4. Why this does not transfer to integer slopes

A fixed rational Möbius transformation cannot send the limiting real quadratic irrational direction of the Pell sequence to infinity: the pole of a rational Möbius map is rational. The transformation taking v_j to (1,n_j) can be written V(n_j) C g^{-j} where C∈SL₂(Z) sends (1,0)^T to itself (or more generally a chosen primitive seed to that vector). Conjugating f by this transformation cancels g^{-j} because g centralizes f, leaving the varying conjugate V(n_j) C f C⁻¹ V(-n_j). There is no reason for these conjugates to lie in one fixed finitely generated subgroup of H, much less have sublogarithmic word lengths. In the explicit example the coordinates x_j grow, so the sequence itself is never a large integer-slope sequence.

Thus adaptive primitive-slope selection via Pell equations gives short relations in a larger directional family, but cannot establish the user's fixed-F integer-slope target without a fundamentally new membership/transport argument. No unipotent of H is obtained here.