# Exact finite-vector collision criteria and single-prime angular escape

In the remaining cyclic-root branch, normalize a primitive unipotent at infinity to E(1) and set X=±H e₁⊂Q². Because H's stabilizer of this line scales the primitive root only by λ²=1, each rational line meets X in at most the two opposite vectors. The signed set X is H-invariant and closed under all transvections T_v^k(w)=w+k det(v,w)v for v,w∈X and integer k (the sign convention may choose the inverse generator). A scalar collision x,cx in X with c≠±1 disproves cyclicity.

## 1. Three-vector exact collision

Take x,y∈X, d=det(x,y)≠0. For any signed integer q with |q|>1, define the rational combination

z=y+((1/q−1)/d)x.

If z∈X, set w=T_y x=x−d y, which automatically belongs to X. Directly,

det(z,w)=−d/q,
T_z^(−q)(w)=w−q det(z,w)z=w+d z=x/q.

This is the forbidden scalar collision. Thus just one prescribed additional rational vector beyond the pair suffices. For reduced d=A/B with B>1, choose q=B and the condition becomes y+(1−B)/A·x∈X.

A four-vector integer-coordinate version: choose integers s,t with Bs+At=1. If both z=x+B y and w=s x−At y belong to X, then det(z,w)=−d and T_z^(−t)w=x/B. All computations are exact.

Neither of these extra vector-membership conditions follows merely from density; the vectors are specified rational points.

## 2. Pair-only arithmetic criterion

The z in Section 1 already equals T_x^k y if

k=(1/q−1)/d² = B²(1−q)/(q A²)

is an integer. Consequently every reduced determinant A/B (B>1) in a cyclic-root group must satisfy:

**No divisor q>1 of B² is congruent to either +1 or −1 modulo A².**

For residue −1 use the signed negative divisor in the collision formula. A numerator |A|=1 is therefore impossible whenever B>1. A determinant ±1 is sufficient for full H=SL₂(Q) under the Springer hypotheses as well: the two corresponding transvections generate a rational conjugate of SL₂(Z), hence force finite-index integral section and then full H by the established adelic factorization/no-finite-quotient argument.

Let Ω(B) denote the total number of prime factors counted with multiplicity. For |A|≥2, the sequence of the 2Ω(B) labelled prime factors of B² lies in the finite group (Z/A²)×/{±1}; all its prefix products, including the empty prefix, must be distinct, else a nonempty contiguous prime subproduct violates the criterion. Thus

2Ω(B) < φ(A²)/2, or equivalently 4Ω(B)<φ(A²)≤A².

For B=p^n this sharpens to 2n<ord(p in (Z/A²)×/{±1}). In particular a family of determinants of bounded reduced numerators but unbounded denominator Ω forces collision. Full finite adelic density gives determinants of arbitrarily high denominator valuation, but no bound on their reduced numerators.

## 3. General triple mutations

For x,y,z∈X denote a=det(x,y), b=det(y,z), c=det(z,x). Replacing y by T_x^k y changes b to b−kac, leaving a,c fixed. The cyclicity condition requires that if b/(ac) is an integer (with ac≠0), then |a|=|c|: otherwise eliminate b and obtain collinear vectors y',z of unequal scales.

Write a=A/M,b=B/N,c=C/P reduced, with positive denominators, and L=lcm(N,MP). A single mutation produces numerator ±1 whenever

B L/N ≡ ±1 mod (AC L/(MP)),

because the new determinant is then ±1/L. Coprimality of the three numerators does not imply this congruence. Local density may control finitely many old valuation conditions, but the numerator of a newly selected determinant introduces new primes.

The standard operation det(y,T_x y)=d² doubles denominator valuations *and* squares the numerator. The two-step operation det(x,T_y^ℓ T_x^k y)=d(1−kℓd²)=A(B²−kℓ A²)/B³ can keep reduced numerator |A| only if |B²−kℓ A²| divides B³. If this absolute remainder is a proper divisor of B², then B²/remainder is already a forbidden signed residue divisor by Section 2. Thus simple numerator-preserving denominator amplification cannot be assumed. More complicated mutations have not yielded a uniform bounded-numerator sequence.

## 4. Single-prime angular escape criterion

Assume full finite adelic density of H (as established in the unipotent branch of the Springer reduction). Fix an **odd prime p** and D=p^n. Let N=N_H(p,n,R) count the distinct right compact cosets h Khat in the finite-adelic denominator ball B_D that admit a representative h∈H with Dh integral and ||he₁||₂≤R in the real Euclidean norm. Here Khat=∏ SL₂(Z_l). There are (p^{2n+1}−1)/(p−1) cosets in B_D, from the Cartan/tree count.

Choose one such representative for each counted coset. Their decorated first-column lines are distinct: if two first columns are collinear, cyclicity gives equality up to sign, so the relative matrix is ±E(t) with 2t∈Z (its square is E(2t), and the trace-two root is E(Z)). Since both representatives have denominators dividing an odd prime power, their relative matrix is integral at 2, so t∈Z. Thus it lies in Khat and their cosets coincide. If −I∈H the half-integral issue is absent even at p=2. For N≥2, order these N real projective directions around the circle of length π. Some neighboring pair has angular separation at most π/N, hence determinant d with

0<|d|≤C/N, C=π R².

Writing d=A'/B' reduced, B' divides p^{2n}; moreover A'≤C p^{2n}/N and B'≥N/C. If N>C, then B'=p^{n'}>1, with n'≥log_p(N/C). The pair criterion forces A'>1 and 4n'<φ(A'²)≤A'², hence

4 log_p(N/C) < (C p^{2n}/N)².

Therefore for all sufficiently large n (depending only on R,p), either N≤p^n or, using log_p(N/C)≥n/2,

N < C p^{2n}/sqrt(2n).

For the displayed large-n bound take n≥max(1,2 max(0,log_p C)) and, if needed, large enough that p^n>C. The cases N=0,1 or N≤p^n are covered by the first alternative without taking logarithms. In particular the fraction of all p-denominator cosets with bounded real first column is O_R(n^{−1/2}). This is stronger than the earlier critical rank-metric counting estimate for a single prime and requires only bounding one column rather than the full matrix. Any fixed positive nonescape proportion along an unbounded sequence n would force a scalar collision (and hence a noncyclic root subgroup).

There is no proof yet that Springer uniqueness or absence of finite quotients provides such a nonescape proportion. Finite-adelic density supplies a representative for every coset, but its real first column may be arbitrarily large. Multiplying on the right by the integral section Γ≔H∩SL₂(Z) allows movement of the column within a specific Γ cusp orbit, not through all primitive vectors of the lattice. Reduction theory for a lattice cannot be applied to this possibly infinite-index subgroup. Accordingly the angular criterion is conditional, not a resolution.


## 5. General denominator refinement

The same angular argument applies to any positive integer D>1, with Ω(D)=K. For odd D, distinct finite-adelic cosets give distinct decorated lines as above. For even D, each decorated line can correspond to at most two finite-adelic cosets: relative cusp matrices are ±E(t), t∈½Z, and this group has two cosets modulo its integral subgroup. Hence choose one representative per line, losing at most a factor two. Uniformly we can use C=2πR² in the following inequalities.

If N>max(1,C), the adjacent chosen pair has nonzero reduced determinant A'/B' with B'|D², B'>1, |A'|≤Y:=CD²/N, and D²/B'≤Y. Consequently

Ω(B') = 2K−Ω(D²/B') ≥ 2K−log₂Y.

The pair criterion implies 4Ω(B')<A'²≤Y² (and |A'|=1 already impossible). If log₂Y≥K, then N≤CD²·2^(−K). Otherwise Ω(B')>K and N<CD²/(2sqrt K). Since 2^(−K)≤1/(2sqrt K) for integers K≥1, in all these cases

N ≤ CD²/(2sqrt(Ω(D))).

Small N is bounded separately by max(1,C). For squarefree D, dividing by #B_D=D² ∏_{p|D}(1+1/p+1/p²) gives a bounded-first-column proportion O_R(1/[sqrt(Ω(D)) ∏_{p|D}(1+1/p+1/p²)]). This combines the multi-prime Euler-product factor of the earlier rank-metric estimate with the new angular/divisor-factor improvement. The bound is unconditional within the cyclic-root branch; ruling out such escape is still conditional and not proved.
