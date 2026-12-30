# Exterior-coset least-cost escape: arbitrary fixed-group model, finite-stage coverage and conditional rotation upper bound

The central Springer question remains open. This note isolates exactly what exterior density, finite-stage representation pinning and standard quantitative approximation do and do not control.

## 1. Arbitrarily prescribed escape function despite full cofinite density

**Theorem.** Fix a reserved finite prime p and any locally bounded nondecreasing function F:[1,∞)→[1,∞). There exists one countable free NIU rational subgroup M, discrete at p and jointly dense in SL2(R) times the full finite restricted product away from p, with this property: among outside compact-open right cosets of denominator in [D/2,D], the fraction admitting any M representative g with ||g||_p≤F(D) tends to zero as D→∞. This is true for all sufficiently large D, not merely a subsequence. Here ||g||_p is the max of its p-adic entry norms.

Use the previously proved weighted double-shear Schottky construction (growth2 c09e287): enumerate basic opens O_i outside p (including real), and prechoose rational targets h_i∈O_i. Choose disjoint pairs of p-boundary balls and primitive rational directions a_i,b_i positioned so h_i b_i≠a_i projectively. Setting N_a=a det(a,·), the rational generators have form
```
g_i=(I+s_i N_{a_i}) h_i (I+s_i N_{b_i}),   s_i=M_i/p^{n_i}.
```
Here M_i is a fixed integer chosen sufficiently divisible at constrained exterior primes, and n_i arbitrarily large. The shears are integral at every prime other than p, and so are their inverses. Consequently the exterior denominator prime support of g_i is contained in that of h_i (in fact equal), independent of n_i. The construction keeps g_i in O_i and permits independent arbitrarily large positive weights L_i with
```
||g_{i1}^{σ1} ... g_{ir}^{σr}||_p ≥ p^(L_{i1}+...+L_{ir})
```
for every reduced word, by ping-pong applied from a direction outside all designated balls. This gives freeness, p-discreteness and NIU as proved in the earlier source.

Let S_i be the finite union of exterior denominator prime supports of h_1,...,h_i. It can be precomputed before any weights are chosen. Every word in g_1,...,g_i remains integral outside S_i∪{p}. The number of outside right cosets of exact denominator d is d² ∏_{q|d}(1+1/q). For fixed S_i, the number of d≤D supported on S_i is at most ∏_{q∈S_i}(1+log D/log q); multiplying by the bound d² ∏_{q∈S_i}(1+1/q) shows that S_i-supported cosets in [D/2,D] number O_{S_i}(D²(1+log D)^|S_i|). The total shell size is Θ_p(D³), since denominators coprime to p have positive density and the usual squarefree-divisor expansion gives the upper bound. Hence the supported fraction tends to zero.

Choose increasing D_i→∞ so that for every D≥D_i the supported fraction for S_i is ≤2^(-i). Since the S_i are prechosen, the entire sequence can be fixed independently of the Schottky weights. Now choose nondecreasing L_i≥1 sufficiently large that p^{L_{i+1}}>F(D_{i+1}) for every i. For D_i≤D<D_{i+1}, any reduced word with ||g||_p≤F(D) uses only indices at most i, by the all-word weight bound. Such a representative necessarily has outside denominator supported in S_i. Its possible shell cosets therefore constitute a fraction ≤2^(-i), as desired.

Any prescribed escape rate, however fast, can thus be built into a single group while retaining every cofinite open-set approximation. The same group may retain the earlier uniform bounded congruence normal-generation width five from outside density; that statement does not bound the heights of the conjugating factors. This example is NOT a mixed-discrete all-place-dense Springer candidate: it is already discrete at p, free, and has many finite quotients and nonstandard representations. It disproves only an upper-cost inference from cofinite density, NIU, discreteness or congruence normal width alone.

## 2. Strong approximation at fixed stages cannot add exterior denominator primes

For a finitely generated rational subgroup B, let S_B be the finite union of denominator prime supports of a finite generating set. Then B⊂SL2(Z[1/S_B]); outside S_B no element can leave the integral local compact open, even if strong approximation gives full reduction images at almost every such prime. Modulo-q expansion controls movement among finite residue classes of the compact open, not the first step into a nonintegral Cartan sphere. Thus any fixed stage can cover only O_B(D²(log D)^|S_B|) of the Θ(D³) exterior shell cosets. A family of increasing fg stages needs quantitatively new denominator support, not only faster reduction algorithms.

## 3. Full finite-stage character pinning forces prime coverage (a lower cost, not an upper one)

Fix a finitely generated Zariski-dense core K_0≤H≤SL2(Q). Let K≥K_0 be a finite stage satisfying the dimension-d pinning assertion: every d-dimensional complex representation of K restricts in character to a sum of characters of standard symmetric powers on K_0.

Choose one fixed noncentral core matrix. Outside a finite set E of primes (its denominators and primes where its reduction is scalar), it reduces noncentrally. If K is integral at any q∉E with q+1≤d, the mod-q homomorphism gives a permutation representation on P¹(F_q), dimension q+1, padded with trivial representations to dimension d. Its restriction to K_0 has finite image and is nontrivial, since the fixed core matrix is noncentral mod q and the kernel of this projective action is the scalar center. This contradicts the pinning assertion: the restricted permutation representation is semisimple by finite image, whereas every symmetric power is irreducible on Zariski-dense K_0, and every positive-degree symmetric power has infinite image there. Equality of characters of semisimple finite-dimensional complex representations implies equivalence, so a nontrivial finite-image restriction cannot equal the asserted sum (all degree-zero would be trivial).

Consequently K must be nonintegral at every good prime q≤d−1. In particular if K is generated by g_1,...,g_r, its denominators obey
```
∏_{q≤d−1, q∉E} q  |  ∏_{j=1}^r den(g_j),
Σ_j log den(g_j) ≥ θ(d−1)−O_E(1),
```
where θ is Chebyshev's prime logarithm sum (asymptotically d by the prime number theorem). This makes explicit one substantial arithmetic demand of character pinning, already for the elementary finite permutation representations. It is only a **necessary** condition. Existence of a finite stage depending on d does not bound its generator heights or give an exterior denominator confined to q. In particular it does not bound the least mixed norm of a representative of even one Cartan-one coset at q.

## 4. Conditional quantitative upper bound for rotating a known exterior Cartan pattern

There is a useful upper bound on the remaining compact-direction cost after a seed is given. Assume A≤H is the residual subgroup integral at all exterior primes (outside a fixed allowed support S), and choose a fixed finitely generated Zariski-dense subgroup B≤A with symmetric generating set Ω. Such a B exists for Zariski-dense rational A: finite subgroups of SL2(Q) have uniformly bounded order, so a largest-dimensional Zariski closure among finitely generated subgroups has positive dimension. Its identity component is unchanged when any element of A is adjoined, by maximality of dimension, and hence normalized by A. Zariski density and simplicity force this identity component to be all of SL2. This avoids the invalid general assertion that arbitrary increasing algebraic-subgroup chains stabilize.

For all sufficiently large good exterior primes, strong approximation for Zariski-dense subgroups of the simply connected SL2 implies the closure of B contains the product of the full SL2(Z_q) at these good primes. In particular its reduction modulo d² is the whole SL2(Z/d²Z) for d squarefree supported on good exterior primes. For reference, Salehi Golsefidy–Varjú, *Expansion in perfect groups*, arXiv:1108.4900, and Salehi Golsefidy, *Super-approximation II: the p-adic case and the case of bounded powers of square-free integers*, JEMS (2019), https://ems.press/journals/jems/articles/16095, give uniform expanders for these moduli d². The latter explicitly treats bounded powers of squarefree integers. Uniform expansion and bounded degree imply graph diameter O_B(log |SL2(Z/d²Z)|)=O_B(log d): a ball grows by a uniform factor until half the group, and two such balls intersect. Thus each residue direction has a representative b∈B of Ω-word length ≤C_B log d.

Let M_J denote a product of local operator norms on a fixed finite mixed support J. These norms are submultiplicative. Put K_B=max_{ω∈Ω} M_J(ω). A word of length C_B log d has M_J(b)≤d^C for a fixed C depending on B,J.

Now give one seed h_d∈H with exterior denominator exactly d, squarefree on good exterior primes. The exterior compact group is transitive by left multiplication on right cosets of that exact Cartan pattern. The stabilizer of h_d K under the left K action contains the principal congruence kernel at depth 2 at each q|d: conjugate by local diag(q,q^-1), whose entries shift valuations by at most two. At q∤d the whole compact factor stabilizes its integral right coset. Therefore every outside right coset of denominator exactly d has a representative b h_d with b taken from B representing a suitable residue in SL2(Z/d²Z), and
```
M_J(b h_d) ≤ d^C M_J(h_d).                         (4)
```
This is an upper cost for compact rotations within an already supplied Cartan pattern; it is uniform in the chosen seed and number of good prime factors of squarefree d. For a prime-power denominator q^k one can use modulus q^(2k) and the prime-power case of the same super-approximation theorem.

Equation (4) leaves the crucial factor M_J(h_d) uncontrolled. Pinning in §3 does not even give a seed with outside denominator exactly d; it merely forces some nonintegral element at each good prime. No rate for choosing the finite stage or those seeds follows from qualitative representation uniqueness. Nor is the exponent C from generic expansion small enough to guarantee the competing O(D^(3/2)) mixed-height threshold established earlier. These facts delimit the quantitative approximation route without claiming a new structural conclusion.

## 5. Isolate good prime steps from a given nonintegral element

There is also a conditional way to remove contaminating exterior denominators. Retain B≤A and good primes from §4. Let h∈H have exterior denominator d=∏_r r^{k_r}. Let Q be any subset of its good prime divisors. We can produce a seed with exterior denominator exactly e=∏_{q∈Q}q (squarefree), from this single h.

At each q∈Q, write h_q=k_1 diag(q^{k_q},q^{-k_q})k_2 with k_i∈SL2(Z_q), and prescribe
```
b_q ≡ k_2^-1 F(q^(2k_q−1)) k_2 mod q^(2k_q), 
F(x)=I+x e_21.
```
At r|d, r∉Q prescribe b_r≡I mod r^(2k_r). Strong approximation outside the allowed support gives a b∈B meeting these conditions: the compact closure contains the product of full K_q at good primes and a fixed open congruence subgroup at exceptional primes, so identity conditions at exceptional primes are simultaneously harmless. All unspecified exterior primes remain integral.

Then s=h b h^-1 has the desired exterior denominator. At an unselected r|d, conjugating b−I by h changes its norm by at most r^(2k_r), so s remains integral. At q∈Q, conjugation by diag(q^{k_q},q^{-k_q}) sends F(q^(2k_q−1)) to F(q^-1), plus an integral additive error from the prescribed congruence; this has exact norm q, and the remaining compact conjugation preserves norm. At all other exterior primes h,b are integral, so s is integral. Thus selection of any squarefree subpattern of good primes from h is exact, despite an arbitrary exterior denominator of h.

The residue prescription lies in the finite image of B modulo d². Even without expansion for this general modulus, a shortest word has length at most its group's cardinality minus one, at most |SL2(Z/d²Z)|≤d^6. Consequently
```
M_J(s) ≤ M_J(h)^2 K_B^(d^6).
```
If d is squarefree supported on good primes, the super-approximation result used in §4 replaces this exponential cost by M_J(h)^2 d^C. The same improvement holds for d with uniformly bounded prime powers on good primes (apply bounded-power super-approximation to the radical raised to the requisite fixed exponent). It also holds for a pure good prime power by prime-power super-approximation. No uniform polynomial cost for arbitrary d is asserted here.

For a finite-stage K that pins dimension d_rep as in §3, adjoining a fixed B as necessary, prime coverage supplies one nonintegral h_q for each good q≤d_rep−1. The procedure above converts each into an exact outside q step, with explicit upper cost in terms of that witness's actual mixed height and actual outside denominator. The still-unbounded quantities are precisely what qualitative pinning fails to estimate; even the polynomial rotation bound in §4 cannot cancel them.
