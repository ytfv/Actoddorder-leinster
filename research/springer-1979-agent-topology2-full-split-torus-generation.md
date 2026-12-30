# Full rational split torus plus an all-nonzero matrix generates SL₂(Q)

**Unconditional algebraic lemma.** Let

    T={D(t)=diag(t,t⁻¹): t∈Q×},
    g=[[a,b],[c,d]]∈SL₂(Q),  abcd≠0.

Then ⟨T,g⟩=SL₂(Q). In particular it contains a nonidentity unipotent. No density or Springer uniqueness assumption is needed. This is a statement for the *full rational torus*, not for an arbitrary infinite subgroup of it.

## Explicit rational triangular word

Put u=ad and v=bc, so u−v=1 and uv≠0. Write

    α(z)=g D(z) g⁻¹ = [[A(z), B(z)],[C(z), E(z)]],

where

    A(z)=u z−v/z,
    B(z)=ab(1/z−z),
    C(z)=cd(z−1/z),
    E(z)=u/z−v z.

Consider the word W=α(s)D(t)α(r). Its lower-left entry vanishes exactly when

    C(s)t A(r)+E(s)t⁻¹ C(r)=0.

For nonzero denominators and s,r≠±1 this is the condition

    t² = −[(u−v s²)(r²−1)]/[(s²−1)(u r²−v)].

We find a nontrivial rational solution by a tangent/secant construction on a quartic. Choose a sufficiently large positive rational integer x and put s=1/x,

    A₀=u x²−v,  B₀=x²−1,  k=A₀/B₀.

The required equation is then

    t² = k(r²−1)/(u r²−v).

Substitute Y=t(u r²−v), giving the quartic

    Y²=Q(r):=k(r²−1)(u r²−v).

It has the rational points (r,Y)=(x,A₀) (the trivial branch t=1) and (1,0). At the first point, provided A₀≠0, the tangent slope is

    Q'(x)/(2A₀) = 2u x + x/(x²−1).

Use the rational parabola P(r)=(r−1)(m r+n), where

    D₀=(x−1)²(x+1),
    m=u−1/D₀,
    n=u+(x²+x−1)/D₀.

Direct substitution verifies P(1)=0, P(x)=A₀, and P'(x)=2u x+x/(x²−1). Thus Q(r)−P(r)² has roots 1 and x (the latter counted at least twice). Its leading coefficient and cubic coefficient are respectively

    ku−m² = [u(x²−1)²−1]/D₀²,
    −2m(n−m).

For sufficiently large x the leading coefficient is nonzero. Vieta gives the fourth root

    r = 2m(n−m)/(ku−m²)−1−2x
      = −1− 2x²/[u(x²−1)²−1].

This is rational. Explicitly n−m=x(x+1)/D₀, and the displayed simplification follows at once from D₀(x+1)=(x²−1)².

Put

    t=P(r)/(u r²−v).

This is rational, and since Q(r)=P(r)² it solves the required equation for W. All degeneracies are avoided by taking x sufficiently large: s tends to zero, r tends to −1, but r≠−1 (the added fraction is nonzero) and hence r≠1,0,±s,±s⁻¹ for large x. The denominator u r²−v tends to u−v=1, A₀ and the leading coefficient are nonzero, and t²=k(r²−1)/(u r²−v) is nonzero. Also A(s),E(s),C(s),A(r),C(r) are nonzero for large x. Thus t∈Q× and W is upper triangular.

It remains to exclude diagonal W. Since B(z)/C(z)=−ab/(cd) is a fixed nonzero constant for z≠±1, if both off-diagonal entries vanished then elimination of t² from the two equations would give

    A(s)E(s) C(r)² = A(r)E(r) C(s)².

Using A(z)E(z)−B(z)C(z)=1, this simplifies to C(r)²=C(s)². Since C(z)=cd(z−z⁻¹), it implies r∈{s,−s,s⁻¹,−s⁻¹}, contrary to the above choice of x. Hence W has nonzero upper-right entry. Its diagonal has determinant one, so multiplying by the inverse diagonal, which belongs to T, gives a nonidentity upper unipotent in ⟨T,g⟩.

This constructs the required exact rational word, rather than a local limiting argument or an assertion about rational points on an arbitrary genus-one curve. The quartic tangent/secant gives the rational parameter explicitly.

## From one unipotent to the whole group

If E(β)=[[1,β],[0,1]] with β≠0 lies in the group, then conjugation by D(t) gives E(t²β). Every rational number u is a difference of rational squares,

    u=((u+1)/2)²−((u−1)/2)².

Using products and inverses of these conjugates (a zero square term means the identity), obtain E(Q) completely. Since c≠0, the element E(−a/c)g sends infinity to zero. Conjugating the upper root group by it gives the full lower root group (or gives a nontrivial lower root element and repeats the square argument). The two root groups generate SL₂(Q) by ordinary Gauss decomposition. This proves the lemma.

## Extension to arbitrary mixing g and exact NIU classification with full T

In fact any subgroup containing T but not contained in its normalizer is the whole SL₂(Q). If g is not all-nonzero and not diagonal/anti-diagonal, then one can obtain a nontrivial triangular element directly or first produce an all-nonzero element.

- If g has exactly one off-diagonal zero and a nonzero other off-diagonal, it is triangular and multiplying by its inverse diagonal gives an immediate root element.
- If g has exactly one diagonal zero (e.g. a=0,d≠0, b,c nonzero), then g D(t) g has entries [[bc/t,bd/t],[cd/t,bc t+d²/t]]. The first three are nonzero, and the fourth is nonzero for all but finitely many rational t. The case d=0 is symmetric.
- Two zero entries in a determinant-one matrix force it to be diagonal or anti-diagonal.

Thus the only proper subgroups of SL₂(Q) containing the *full* diagonal torus are contained in its normalizer (possibly the torus itself). Under NIU, a subgroup containing T therefore cannot have a mixing element. This implication is conditional on all rational torus parameters being present; the Springer hypotheses do not establish that, and this note is not a solution to the central gap.

As a weaker fact, if a group contains any noncentral diagonal element and an upper triangular element with nonzero off-diagonal, their commutator is directly a nontrivial upper unipotent. The new lemma goes further by manufacturing a triangular element from an arbitrary mixing element using full rational torus parameters.


## Explicit simplified torus parameters and infinite-index sparse-omission torus theorem

The preceding tangent construction simplifies further. With x as before, put

    B₀=x²−1, A₀=uB₀+1,
    J₀=uB₀²−1, C₀=uB₀(x²+1)+1.

Then its torus parameters are exactly

    **s=1/x,    r=−(J₀+2x²)/J₀,    t=−2x A₀/C₀.**

Indeed the preceding parabola gives P(r)=−2x A₀ C₀/J₀² and u r²−v=C₀²/J₀² by direct expansion. This removes the implicit evaluation of the tangent parabola.

Let W≤Q× be a multiplicative subgroup. If W contains the absolute values of all three displayed parameters for one sufficiently large rational x (or any x avoiding the finite degeneracies described above), this already gives a nonidentity unipotent in ⟨D(W),g⟩, provided W contains some w with w²≠1. The signs are harmless: replacing a diagonal parameter by its absolute value changes that matrix by at most the central scalar −I, so the whole word remains upper triangular with nonzero upper-right entry. Its diagonal entries need not belong to W: commuting it with D(w) gives a nonidentity upper unipotent directly. Explicitly for a triangular matrix [[a,b],[0,a⁻¹]] with b≠0 the commutator with D(w) is an upper unipotent with parameter proportional to a b(w²−1), nonzero.

**Theorem (infinite-index sparse-prime torus suffices).** Let P be a set of omitted primes all greater than 15, with counting function π_P(X)=o(X^(1/4)). Suppose W contains every positive rational whose prime support is disjoint from P. Then for every rational all-entry-nonzero g∈SL₂(Q), the group ⟨D(W),g⟩ contains a nonidentity unipotent. The theorem permits P infinite, in which case this torus can have infinite index in the full rational split torus. No elliptic-curve rank argument is needed.

Proof. Write u=m/n in lowest terms with n>0, m≠0,n (since u,v nonzero). The explicit parameters are

    s=1/x,
    r=−[m(x²−1)²+n(2x²−1)]/[m(x²−1)²−n],
    t=−2x[m(x²−1)+n]/[m(x⁴−1)+n].

For integer x, it suffices that every omitted prime avoid the polynomial product

    F(X)= X · [m(X²−1)²+n(2X²−1)]
            · [m(X²−1)²−n]
            · [m(X²−1)+n]
            · [m(X⁴−1)+n].

Its degree is 15, the individual factors have degree at most four, and every factor is nonzero modulo every prime: for the quadratic/quartic factors this follows immediately from gcd(m,n)=1 (if m vanishes modulo a prime then n does not; for the first quartic and prime 2 its surviving constant is also nonzero). Thus for any p∈P there are at most 15 forbidden residues modulo p, fewer than p, so there is an allowed residue.

The counting assumption implies Σ_{p∈P}1/p<∞ by partial summation (for instance π_P(X)=O(X^(1/4))). Choose a finite initial subset P₀ whose omitted tail has reciprocal sum <1/30. By CRT fix one arithmetic progression x≡x₀ mod L=∏_{p∈P₀}p avoiding all forbidden residues at these initial primes.

For 1≤x≤N in this progression, ignore the finitely many actual roots of the polynomial factors (the degeneracies are finite). Any prime dividing a nonzero factor is at most C_u N⁴, since each factor separately has degree at most four. For a tail prime p not dividing L, the number of progression terms ≤N in forbidden residues is at most 15(N/(Lp)+1), by CRT in the progression index. A union bound gives at most

    15 (N/L) Σ_{p∈P∖P₀}1/p + 15 π_P(C_u N⁴)
      < N/(2L) + o(N)

bad terms. The second term is o(N) by the counting assumption. Out of N/L+O(1) progression terms there are therefore arbitrarily large good x avoiding all omitted primes at once.

For such x the three nonzero rational parameters have absolute values supported entirely outside P (the factor 2 is allowed since every omitted prime exceeds 15), so belong to W. For large x the earlier triangular-word proof applies and yields a nontrivial upper unipotent by commuting with a noncentral D(w) in W (e.g. D(2)). QED.

Examples include any infinite sufficiently sparse sequence of omitted primes, such as a sequence growing at least doubly exponentially, after discarding the primes ≤15. More generally any finite initial omissions for which these five factors admit a common nonzero residue can be handled by the same CRT proof, provided the factor 2 issue is addressed separately. The theorem is a genuinely weaker sufficient torus hypothesis than either full rational torus or finite-index torus: W can omit infinitely many independent valuation directions.

## Finite-rank arithmetic criteria and obstruction to this particular parametric family

The displayed formulas give an exact **finite prime-support sufficiency criterion** for each g: it suffices to include in W the absolute values of x,r,t for any one nondegenerate x, hence finitely many explicit rational parameters. This is useful even for a cyclic or finitely generated torus in special matrix configurations, not only for cofinite-prime groups.

Equivalently, for nonzero x,r,t with x²,r²,t²≠1, solving the lower-left equation linearly for u gives

    **u = [(r²−1)−t²(x²−1)] /
        [(x²−1)(r²−1)(t²−1)].**

Whenever x,r,t (up to signs) lie in W, the right side equals the given ad, the relevant diagonal denominators are nonzero, and r∉{±x,±1/x}, the same triangular word and commutator produce an upper unipotent. This is a simple cross-ratio/three-parameter arithmetic criterion. For instance W=⟨2⟩, x=2, r=4, t=2 gives u=(15−4·3)/(3·15·3)=1/45. Taking g=[[1,1],[−44/45,1/45]] of determinant one, the torus generated by D(2) already suffices. So in special cases even rank one can work, while the theorem above provides a uniform sufficient condition for arbitrary g.

There is also an exact obstruction to trying our specific integer-parameter quartic family with an arbitrary finite-prime-supported W. If W is contained in the unit group of Z[1/S₀] for a finite prime set S₀, enlarge S₀ by 2 and the primes in mn. For x,r from the simplified family to both be S₀-units, J₀=m(x²−1)²−n must be an S₀-unit as well: at a prime outside S₀, x is a local unit, J₀ integral, and if its valuation were positive then the numerator J₀+2n x² of r would be a unit, making r nonintegral. Thus

    r+1 = −2n x²/J₀

is also an S₀-unit. The S-unit equation r+(1)=r+1 has only finitely many solutions with both r and r+1 in a fixed finite-rank rational multiplicative subgroup (Evertse–Schlickewei–Schmidt S-unit theorem). Each r determines finitely many x by the nonconstant rational formula. Consequently this particular rational section can give only finitely many S-unit parameter specializations for a fixed finite prime set. This is not a proof that the generated group lacks unipotents; it explains why the arbitrary large-x construction cannot simply be recycled for every finite-rank W.

Even cofinite prime omissions can obstruct this particular section at a small prime: if W consists of 2-adic units and u is 2-adically integral, then x being a 2-adic unit gives x²−1 divisible by 8, hence A₀ and C₀ are units while t=−2xA₀/C₀ has 2-adic valuation one. So no large-x solution of this section can lie entirely in that W. Other words/elliptic sections may still solve the group problem; no contradictory general inference is claimed.

## Fully commensurated finite-index torus variant

For the conditional full-commensurator branch, finite-index torus containment also suffices by this elementary proof without choosing all parameters from the given subgroup. The full-torus result provides a fixed nonidentity root element as a finite word in one mixing g and T. Using that fixed word, conjugation by a variable T and the difference-of-squares identity expresses any upper root parameter by a uniformly bounded number of such letters. A fixed conjugate gives the lower root group, and bounded Gauss decomposition expresses every SL₂(Q) element with a uniform finite number of letters drawn from T and {g,g⁻¹}. If L is commensurated by all SL₂(Q), contains g and a finite-index subgroup of T, then each such letter set lies in a finite union of L-cosets, and bounded products of these sets remain in finitely many L-cosets by commensuration. The bounded generation implies [SL₂(Q):L]<∞, hence L=SL₂(Q) (no proper finite-index subgroup). This is independent of the stronger unconditional finite-index torus results obtained separately by elliptic-curve arguments.

The infinite-index sparse-omission theorem is the genuinely new uniform extension here. It supplies precise sufficient arithmetic conditions on the valuation support of a rational torus subgroup, but the Springer hypotheses do not currently force such support.


## Removing the small omitted-prime restriction under finite-list local density

For a Springer candidate the sparse-omission theorem can include arbitrary omitted small primes, even p=2. Suppose H≤SL₂(Q) has joint density in every finite set of local factors (only the finitely many omitted primes p≤15 are needed here). Suppose its diagonal subgroup contains D(t) for every positive rational t supported outside an omitted-prime set P with π_P(X)=o(X^(1/4)). Then H contains a nonidentity unipotent.

Let P_small={p∈P:p≤15}. At each p in this finite set choose a p-adic unit x_p with x_p²≠1 and

    v_p(x_p²+1)=v_p(2).

For p=2 take x_p=3, so v₂(x_p²−1)=3 and v₂(x_p²+1)=1. For odd p take x_p=1+p, so x_p²+1 is a unit and v_p(x_p²−1)=1. Choose u=ad locally with

    v_p(u) < −2 v_p(x_p²−1),
    v_p(u) < −v_p(x_p²−1)−v_p(x_p²+1).

These are nonempty open conditions on all-entry-nonzero local matrices: use for example [[1,1],[u−1,u]] with u a sufficiently negative p-power. Joint density supplies one rational all-entry-nonzero g∈H satisfying them simultaneously. In fact all entries can be kept nonzero by these local neighborhoods; if P_small is empty choose any all-entry-nonzero g by Zariski density.

For x sufficiently p-adically close to x_p, write B₀=x²−1 as before. The three expressions

    A₀=uB₀+1, J₀=uB₀²−1, C₀=uB₀(x²+1)+1

are dominated in valuation by their u-terms. Therefore v_p(J₀)<0 and J₀+2x² has the same valuation, yielding v_p(r)=0. Also

    v_p(t)=v_p(2)+v_p(x)+v_p(A₀)−v_p(C₀)
           =v_p(2)−v_p(x_p²+1)=0.

Since x is a unit, v_p(s)=0 too. So all three final rational parameters are p-units throughout a fixed p-adic residue neighborhood of x_p; the possible factor 2 in the unsimplified numerator is canceled exactly by the denominator at p=2.

Use CRT to impose these finitely many small-prime residue neighborhoods (possibly prime powers), together with the finitely many large-prime allowed residues in the previous sieve. For all other omitted primes (which exceed 15), the same primitive polynomial degree-15 forbidden-residue count and tail estimate apply unchanged in this fixed progression, since those primes are coprime to its modulus. This gives arbitrarily large integer x for which all three final parameters are units at every omitted prime. Taking absolute values puts them in W even if W contains only positive supported rationals; use the noncentral D(w) commutator at the triangular-word step as before (some prime is not omitted because P is sparse). We obtain a nonidentity unipotent in H.

Thus a hypothetical locally jointly dense NIU Springer image cannot contain the full unit group of a rational localization omitting any sufficiently sparse prime set π_P(X)=o(X^(1/4)), **including arbitrary finite small-prime omissions**. This strengthens the infinite-index torus theorem without claiming the fixed arbitrary-g version for those small-prime omissions.

For the finite-rank S-unit limitation above, the primary source for finiteness of the nondegenerate two-variable S-unit equation is Evertse, Schlickewei and Schmidt, *Linear equations in variables which lie in a multiplicative group*, Ann. Math. 155 (2002), 807–836, https://annals.math.princeton.edu/2002/155-3/p04 .


## Finite-index subgroup of a sparse unit torus under torus commensuration

There is a further extension that does not require the three rational parameter values themselves to lie in the target diagonal subgroup.

Let U_P denote the positive rational unit group supported outside P, where P satisfies the sparse-omission theorem (π_P(X)=o(X^(1/4)), all omitted primes >15; or allow small omitted primes under the preceding local tuning hypothesis). Suppose a NIU subgroup L of SL₂(Q) contains an all-entry-nonzero g and a diagonal subgroup D(W) for some finite-index W≤U_P, and additionally **the whole diagonal D(U_P) commensurates L**. Then L cannot exist.

The elementary sieve gives infinitely many large integer x such that the three absolute parameter values |s|,|r|,|t| lie in U_P. Let W_x=α(s)D(t)α(r), replacing signed diagonal parameters by their absolute values if necessary. This changes W_x only by a central scalar. Each W_x is upper triangular with nonzero upper entry. Because D(U_P) is a finite union of left L-cosets (W finite index), all letters from D(U_P) commensurate L, and g∈L, the set of these fixed-length words is contained in a finite union of left L-cosets. This is the elementary double-coset rule: for a commensurating element a, the double coset L a L splits into finitely many left L-cosets. Consequently infinitely many W_x lie in one left L-coset.

For these x,y, W_x W_y⁻¹∈L is upper triangular. Since L contains a noncentral diagonal, NIU forces every upper triangular element of L to be diagonal (commute with this fixed diagonal, or their commutator is a nontrivial unipotent). Thus all W_x in this infinite subsequence would differ only by left diagonal multiplication. Their normalized upper entry W₁₂/W₁₁ would be constant.

But this entry is a nonconstant rational function that grows unboundedly along the large-x family. Indeed put κ=B(z)/C(z)=−ab/(cd), independent of z. For an upper triangular W=α(s)D(t)α(r), direct elimination using the lower-left vanishing and A(z)E(z)−B(z)C(z)=1 gives

    e(x)=W₁₂/W₁₁ = κ·[C(r)²−C(s)²] / [A(r) C(r)].

For example substitute t²=−E(s) C(r)/(C(s)A(r)) into
W₁₂/W₁₁=[A(s)t² B(r)+B(s)E(r)]/[A(s)t² A(r)+B(s) C(r)] and simplify. With s=1/x, r=−1−2x²/[u(x²−1)²−1],

    C(s)∼−cd x,   C(r)∼−4cd/(u x²),   A(r)∼−1,

and hence

    e(x)∼−κ cd u x⁴/4,

whose coefficient is nonzero. The central sign replacement does not change e(x). Its growth contradicts constancy along an infinite large-integer subsequence.

This proves a conditional finite-index extension for infinitely many omitted primes: under torus commensuration (in particular full rational commensuration), even a finite-index subgroup of the co-sparse unit torus is excluded from a Zariski-dense NIU group. The proof only needs bounded-length triangular words and finite left-coset repetition, not bounded elementary generation of the localization ring or a claim that each quartic parameter belongs to W itself. The commensuration assumption is essential to this argument and is not known for an arbitrary subgroup containing W.


## Unconditional finite-index torus in a super-sparse localization (no commensuration)

The preceding finite-index extension used commensuration, but a stronger arithmetic sparsity assumption on omitted primes allows removing that assumption entirely. It also allows all small omitted primes for an arbitrary mixing matrix. The proof uses the elliptic square-ratio family of modular2, with a new choice of finitely many rational sections whose local values at zero are controlled.

**Theorem.** Let P be a set of primes with π_P(X)=X^{o(1)} (meaning O_ε(X^ε) for every ε>0; P may be infinite and may contain 2,3). Let U_P be the group of positive rationals supported outside P, and W≤U_P have finite index. No NIU subgroup M≤SL₂(Q) containing D(W) and an all-entry-nonzero matrix exists. No local density or commensuration assumption is needed. Equivalently any such generated subgroup contains a nonidentity unipotent.

### Many rational sections with prescribed unit values at X=0

Let m(z)=(Az+B)/(Cz+D) be the projective map of the mixing matrix (all coefficients nonzero, AD−BC≠0). Over the rational function field Q(X), consider the smooth genus-one curve

    E_X: v² = m(X u²)/m(X),

with rational points P₀=(1,1), Q₀=(−1,1), and choose P₀ as origin. Smoothness follows because the four roots of AXu²+B and CXu²+D are distinct over the algebraic closure. Over Q(X)(sqrt X,sqrt m(X)) the change U=sqrt X·u, V=sqrt m(X)·v identifies it with the fixed elliptic curve

    E: V²=m(U²).

Choose the constant origin R₀=(0,sqrt m(0)) on E over the constant algebraic closure. The involution (U,V)↦(−U,V) fixes R₀ and is the nontrivial order-two origin-preserving automorphism, hence negation. The image of P₀ is the generic point R=(sqrt X,sqrt m(X)), with origin on the transported group law at R. The image of Q₀ is −R in the constant group law. Consequently the E_X-multiple n Q₀ maps to

    R+n((-R)−R) = [1−2n] R

in the constant law. Its affine coordinates (u_n(X),v_n(X)) are rational functions over Q(X), because nQ₀ is a rational point of the original curve. For the choices below these coordinates are finite and nonzero generically, as the following local expansion at X=0 shows.

Choose one odd allowed prime ℓ∉P (there are infinitely many allowed primes under the counting hypothesis) and take

    k_j=ℓ^j,    n_j=(1−k_j)/2,

for as many positive integers j as desired. Near the chosen constant origin R₀, U is a local parameter, since V(R₀)≠0 and the curve is smooth there. The multiplication-by-k map has formal tangent derivative k at the identity in characteristic zero. Thus

    U([k]R)/U(R) → k,    V([k]R)/V(R) → 1

as R approaches R₀. For the rational functions u_j=u_{n_j}, v_j=v_{n_j} this means they are regular at X=0 and

    **u_j(0)=ℓ^j,    v_j(0)=1.**

Their values at zero are units at EVERY omitted prime, including small ones; and the u_j² are pairwise distinct rational functions because their values at zero differ. This argument also directly shows generic non-torsion of Q₀ (otherwise the infinitely many chosen multiples would repeat), without needing to appeal to Mazur's specialization theorem.

### Simultaneous sparse sieve for finitely many of these sections

Fix a number N of sections, to be specified from [U_P:W]. Express each u_j,v_j as quotients of nonzero integer polynomials, and collect all numerators and denominators. Let D be their total degree and D_max the largest individual degree (increase both to at least one if needed). There are only finitely many primes where some polynomial reduction is identically zero. At every other prime >D, at most D residue classes of X are roots of this finite list.

Handle the finitely many small/content-exception omitted primes, and enough additional initial omitted primes that the remaining reciprocal sum is <1/(2D), by imposing p-adic neighborhoods of X=0 there: every u_j,v_j is regular at zero with p-unit value, hence is a p-unit on some such neighborhood. CRT gives one integer progression of modulus L satisfying all of these finite conditions.

For X≤T in this progression, exclude the finitely many zeros/poles and coincident u_j² values, and singular fibers of the elliptic family. At every remaining omitted prime p, non-unit specialization can occur only if one of the collected polynomials vanishes mod p. Such a prime is at most C T^{D_max}, since its polynomial value is a nonzero integer. By the same CRT union bound as the explicit sieve above, the number of bad progression terms is at most

    D (T/L) Σ_{remaining omitted p}1/p + D π_P(C T^{D_max})
       < T/(2L) + o(T).

Here π_P(X)=X^{o(1)} implies both reciprocal convergence and the needed o(T) for every fixed D_max. Thus arbitrarily large integer X give all the nonzero u_j,v_j supported entirely outside P, with their squared u_j values pairwise distinct. Their signs are immaterial projectively.

### Finite quotient pigeonhole and the NIU partner contradiction

Let d=[U_P:W]. Choose N≥5d² sections above. At a good integer X from the sieve, at least five of the pairs (|u_j|W, |v_j|W) lie in the same coset pair. For any baseline (u₀,v₀) among them put x'=X u₀². The elliptic identity gives, for every other member of the class,

    m(t_i x') = s_i m(x'),
    t_i=(u_i/u₀)²,  s_i=(v_i/v₀)²,

where the positive square-root ratios belong to W. Their t_i are pairwise distinct.

For any baseline there is another member with t_i≠1. The group element m⁻¹D(|v_i/v₀|)⁻¹ m D(|u_i/u₀|) belongs to M and fixes x' projectively. It is noncentral: otherwise the mixing m would carry the unordered pair {0,∞} of a noncentral diagonal to the same pair of another diagonal, impossible when all its entries are nonzero. Under NIU a noncentral rational matrix fixing a rational line is split semisimple with a second distinct rational eigenline (repeated eigenvalue would give a projective unipotent), hence has infinite projective order. Thus x' lies in the canonical rational eigenline pairing domain S_M, and so does m(x').

Recall that in an NIU group all stabilizer members of a rational point commute (their triangular commutator is unipotent); if the stabilizer is noncentral, they share the unique second eigenline. Their paired line defines the equivariant fixed-point-free involution f on S_M. This is exactly the earlier algebraic pairing, with no assumption that S_M is the whole rational projective line.

All candidate baseline x'=X u_j² in the selected class are distinct and finite nonzero, and m(x') is finite nonzero by the elliptic equation and good specialization. At most four are excluded by f(x') or f(m(x')) equaling zero or infinity, since f and m are injective. Choose a remaining baseline. Equivariance under W and m gives for every member of the class

    m(t_i f(x')) = f(m(t_i x'))
                = s_i f(m(x'))
                = [f(m(x'))/m(x')] m(t_i x').

Both sides are rational Möbius functions of t. Their difference after clearing denominators has degree at most two, and equality holds at at least three distinct finite t_i (the identities themselves ensure no uncanceled pole). Therefore it is a rational-function identity. Evaluate at t=0: m(0)=B/D is finite nonzero, so f(m(x'))/m(x')=1. Injectivity of m then yields f(x')=x', contradicting the fixed-point-free pairing.

This proves the theorem, combining the generic elliptic curve pairing method with a sparse-prime sieve and the controlled unit limits of the chosen sections. For index d fixed and a fixed mixing matrix, only finitely many polynomial degrees are used; a weaker quantitative counting condition π_P(X)=o(X^(1/D_max)) with corresponding reciprocal convergence would suffice, but D_max depends on those sections. The super-sparse hypothesis is a clean uniform version. It genuinely extends the unconditional finite-index rational torus theorem to some infinite-index tori and removes all small-prime omissions without local tuning. No assertion that an actual Springer subgroup contains such a W is made.
