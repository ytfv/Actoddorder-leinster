# Quantitative approximation upper bounds and their entropy obstruction

2026-12-30. This note addresses whether the exponential lower bound of c086787 can be contradicted by super-approximation or short words. It proves a genuine matching exponential *order* of upper bound, but no clash of constants.

Assume the finite-adelically-discrete Springer NIU setting: minimal infinite denominator support S; A=H∩SL₂(Z[1/S]); p∈S; A discrete in G_p=SL₂(Q_p); H dense at p; complementary density and index as in 3c7bd91. D_out is denominator outside S. Put K_p=SL₂(Z_p), K_p(n)=ker(K_p→SL₂(Z/p^n Z)).

## 1. Actual exponential upper approximation bound from a fixed finite subgroup

Take r≥1 (r≥2 at p=2), so that K_p(r) is a uniform powerful topologically finitely generated pro-p group. One can use its Frattini quotient (open Frattini subgroup). Choose a finite symmetric set Ω in H∩K_p(r) with images generating that finite quotient, by p-density of H. Then Γ=<Ω> is dense in K_p(r) and Zariski dense in SL₂. This is exactly the finite-generation argument in the proof of Theorem 2 of Salehi Golsefidy, *Super-approximation I: p-adic semisimple case*, https://arxiv.org/abs/1602.00403.

Apply that paper's Theorem 1 to this fixed rational Γ, which is bounded at p and has semisimple Zariski closure SL₂. Thus averaging on K_p(r) has a uniform spectral gap on mean-zero functions. By lazifying the finite generating probability, choose a contraction factor 0<λ<1 in operator norm on the mean-zero functions in every finite quotient K_p(r)/K_p(n).

With counting-normalized ℓ² on this finite quotient of order m_n=p^(3(n−r)), a point probability's distance from uniform contracts at least as λ^l. In particular each point probability after l lazy steps differs from 1/m_n by at most λ^l (use standard counting ℓ², initial difference norm≤1). Once λ^l<1/m_n every point occurs. Hence every local congruence target has a Γ-word representative of length at most

l_n=1+ceil(3(n−r)log(p)/(-log λ)).

Let Q be the finite set of complementary primes appearing in denominators of Ω and D₀=max_{ω∈Ω} D_out(ω). Denominator is submultiplicative, and determinant-one inverses have the same denominator. Therefore every target in K_p(r) admits a congruence-depth-n approximation g∈Γ with

**D_out(g)≤D₀^{l_n}≤C p^{C_Γ n}.**

All its outside-S denominators are supported in Q. In particular, choose any target in K_p(n)\K_p(n+1) and approximate it modulo p^(n+1); this supplies a noncentral g of exact depth n (for large n). This is stronger than qualitative density and does not require full Springer uniqueness.

The constant C_Γ incorporates the chosen rational generators' logarithmic denominator cost and their spectral gap. The theorem gives no uniform bound forcing it below the lower depth exponent of c086787. Taking a new generating set at each n would also change both constants with no justified control.

## 2. Information-theoretic lower bound for this covering problem

For any complementary right coset hA that meets K_p, fix a representative u∈hA∩K_p. Then hA∩K_p=u(A∩K_p) and is of cardinal f=|A∩K_p|<∞. D_out is constant on such a right coset. By the complementary coset formula, for denominator d there are d²∏_{q|d}(1+1/q) possible cosets.

For a fixed nonempty outside-support Q of cardinal j, there are therefore at most

**C_{A,Q} R²(1+log R)^(j−1)**

elements of H∩K_p with D_out≤R supported in Q. Indeed the Euler factor is bounded in fixed Q. In each interval (Re^(−l−1),Re^(−l)] the count of Q-smooth integers d is O_Q((1+log R)^(j−1)): choose exponents of all but one prime, then the last exponent lies in an interval of bounded length. Sum d² over these intervals as a geometric series. For Q empty there are only finitely many elements. If all primes outside S are allowed, the corresponding bound is C_A R³ by the full coset count.

Covering K_p(r)/K_p(n) requires p^(3(n−r)) distinct congruence classes, hence at least this many elements. Thus fixed-support covering radius in D_out must satisfy

**R≥p^((3/2−o(1))n)**

and unrestricted-support covering radius R≥p^((1−o(1))n).

These are lower bounds on the maximum cost over all targets, not on each individual target near identity.

The same exponents give an almost-everywhere obstruction. For a fixed support Q and ε>0, normalized Haar measure in K_p(r) of the union of depth-n congruence classes represented by elements h∈H∩K_p with D_out≤p^((3/2−ε)n) and denominators supported in Q is

O_{A,Q,r}(p^(−2εn)(1+n)^(j−1)).

Indeed intersect each residue class with K_p(r); its probability is either zero or p^(−3(n−r)); multiply by the preceding count. The sum over n converges. Borel–Cantelli proves that Haar-almost every target cannot be approximated infinitely often at these costs. Taking a countable intersection across all finite Q and rational ε gives the statement simultaneously for every fixed finite support. With unrestricted support, exponent 1−ε gives a summable O(p^(−3εn)) bound.

The lower exponent 3/2 is not specific to H having unique representations; it already follows from discreteness of A and the local coset dimension. In particular, a universal short-net theorem at cost p^(c n), c<3/2 and fixed support, is impossible in the hard branch, quite apart from the stronger near-identity lower bound of c086787.

## 3. Direct short-word pigeonhole, without super-approximation

For comparison one can get exponential upper cost for near-identity elements without expansion. In H∩K_p(r) choose a rank-two free subgroup B; this exists by Zariski density of Γ and the Tits alternative. Let b₁,b₂ generate it and D=max_i D_out(b_i). Its word ball of radius L has 2·3^L−1 elements. Choose L≥(3(n−r)log p+O(1))/log3 so its size exceeds K_p(r)/K_p(n). Two distinct words have the same residue; their ratio is nonidentity in K_p(n), of length≤2L and D_out≤D^(2L). Since n>r≥1 (and n≥2 at p=2), it is noncentral. This yields

D_out≤C exp((6 log D/log3) n log p),

for some element of depth **at least** n, with no guarantee of exact depth. The previous super-approximation result controls exact depth and arbitrary targets.

The simple free-ball lower bound in c086787 has coefficient log3/(8M) in natural logarithms of D_out per n, with M=log_p(max norm of a fixed rank-two B₀≤A), and M≥1. More generally if the local norm-ball count of A has growth exponent δ in p^m, the corresponding depth exponent from its coset-collision argument cannot exceed δ/8≤1/4 in base p; critical convergence implies δ≤2. This does not exclude the much larger upper constants from the two approximation mechanisms. A fortiori it cannot exclude the covering lower exponent 3/2. These are compatible inequalities, not a proof of escape faster than any exponential.

## 4. Simultaneous depths and product formula

Let P be a nonempty subset of S. Do not presume H is jointly dense in the P-product merely from individual density. If the subgroup H∩∏_{p∈P}K_p(r_p) is Zariski dense, choose a fixed rank-two free subgroup inside it. Quotient by congruence depths n_p≥r_p. The product of the finite local orders is ∏p^(3(n_p−r_p)). The same ball-pigeonhole argument yields a noncentral element simultaneously of at least those depths and

log D_out(g) ≤ C_B∑_{p∈P} n_p log p + O_B(1).

This elementary assertion does not require a joint spectral-gap theorem. If the compact intersection is finite, it cannot supply such a sequence. No claim that a single-prime expansion theorem automatically gives uniform joint spectral gap for all mixed prime-power moduli is needed here.

The complementary count lower argument still holds with any one p∈P imposing integrality, and normalized Haar measure of a product residue class is ∏ p^(−3(n_p−r_p)). Accordingly, in any full product covering problem with fixed Q, writing W=∑ n_p log p, the maximum cost must satisfy log R≥(3/2−o(1))W, as W→∞; with unrestricted support the exponent is at least 1. The same lower statement for almost-everywhere targets follows along the countable multi-depth vectors by summability of a polynomial times exp(−cW). The constants r_p and P are fixed; there are only polynomially many integer depth vectors in a given unit range of W. Thus adding simultaneous primes increases the information burden and does not by itself improve the comparison.

For a real-size restriction independent of expansion, the elementary product formula gives a further check. If g−I is not zero, multiply by its positive common denominator d; at least one nonzero integer matrix entry of d(g−I) is divisible by ∏_{p∈P}p^(n_p) because g is integral there (d is prime to all those primes). Hence

d(1+||g||_∞) ≥ ∏_{p∈P}p^(n_p).

In the singleton S case and bounded real norm, d=D_out, so even the product formula already forces D_out≳p^n. Expansion at p controls the word length, not real boundedness; its words can have exponential real norm. When S has other primes, they too can absorb denominator cost. Consequently neither this product formula nor a large simultaneous prime list creates an upper complementary-cost bound below the commensuration lower bound.

## 5. Remaining gap

There is an honest exponential upper approximation rate for each fixed dense rational local generating set, by published super-approximation. There is also an unavoidable entropy lower cost in approximating typical points (and in covering whole congruence quotients). But neither implies that H contains a nonidentity unipotent, and neither supplies unusually cheap approximants to identity, to a unipotent, or to a forbidden trace. Qualitative local density / expansion is compatible with the previously derived complementary escape.

A solution via these estimates would need a *special target* approximation improvement beyond what ordinary covering estimates can do (for example subexponential complementary cost at large identity depth), or a new representation-theoretic restriction increasing the lower escape coefficient past an actual upper coefficient. No such implication has been established.

Primary source: A. Salehi Golsefidy, *Super-approximation I: p-adic semisimple case*, https://arxiv.org/abs/1602.00403, Theorems 1 and 2. The single-prime spectral gap used above applies to fixed rational generators of semisimple Zariski closure compact at that prime. No uniform assertion across changing generator sets is inferred.
