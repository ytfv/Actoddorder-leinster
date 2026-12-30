# Prime-excess determinant comparison for the actual NIU gap

30 December 2026. This is an attempted adaptation of the *method*, not a claim that the Riemann hypothesis proves Springer. See the primary [OpenAI family 384 manuscript](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf), and the [Alpöge–Claude exposition, arXiv:2612.09198](https://arxiv.org/abs/2612.09198). Rubinstein's public [reading guides](https://math.uwaterloo.ca/~mrubinst/openai_erh/) and [Alpöge notes](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) identify the respective proof mechanisms: an off-line zero generates a sign-controlled excess in a weighted prime count; integral tensor norms (respectively local integrality of theta maps and a weighted lattice determinant comparison) then contradict that excess. Multiplicity amplification is crucial because raising a single integer to a power multiplies all errors as well as the dividend.

## Exact scalar criterion

Let H≤SL₂(Q) have no nonidentity unipotents (NIU), and write h=A/d with integer A, minimal common positive denominator d, det A=d². Set Ht(h)=max(d,max |A_ij|). For h≠I the integer

    N(h)=tr A−2d

is nonzero and |N(h)|≤4Ht(h). At a good prime p not dividing d, a trace-2 congruence mod p^e implies p^e|N(h). Therefore

    sum e_p log p ≤ log|N(h)| ≤ log(4Ht(h)).

Sufficient for an actual solution is a single nonidentity h∈H and a modulus M=prod p^e_p supported away from d such that N(h)≡0 mod M but 4Ht(h)<M. Specifying h≡a nontrivial unipotent mod one p excludes h=I. Strong approximation of a fixed Zariski-dense finitely generated subgroup supplies congruence lifts for products of sufficiently many good primes, but no such height bound. An expansion-based logarithmic word diameter provides at best Ht(h)≤M^C, with a generating-set-dependent C and no C<1. The exact missing step is height-vs-modulus, not prime-counting accuracy.

## Pair determinant and an exact finite-field incidence bound

For x=A/d and y=B/e, put

    N(x,y)=tr(adj(A)B)−2de.

Then N(x,y)/(de)=tr(x⁻¹y)−2 and |N(x,y)|≤6Ht(x)Ht(y). If x≠y, NIU implies N(x,y)≠0. For p∤de and tr(x⁻¹y)≡2 mod p, p divides N(x,y). Products of these pair integers yield one explicit analogue of the classical determinant dividend, with vanishing equivalent to finding the desired unipotent.

Let μ be any distribution on SL₂(F_p), and let X,Y be independent with distribution μ. The permutation character C(g) for the action on the p²−1 nonzero vectors satisfies the exact formula

    C(g)=(p−1)1_{tr(g)=2}+p(p−1)1_{g=I}.

Indeed a nontrivial trace-2 element fixes a one-dimensional space, identity fixes all vectors, and otherwise there is no nonzero fixed vector. Moreover E C(X⁻¹Y)≥1 because the permutation representation contains the constants and E C(X⁻¹Y)=||sum μ(g)π(g)||_HS². Thus

    P(tr(X⁻¹Y)=2) ≥ 1/(p−1) − p ||μ||₂².             (1)

This gives a local dividend of order 1/p without supposing that trace values themselves are uniformly distributed.

Now choose a finite symmetric alphabet F⊂H of size k, height bound B and denominators supported in finite S. Let x,y be independent endpoints of L-step uniform random walks in F, projected to a good prime p where F generates SL₂(F_p). Let ρ be an upper bound for the absolute nonconstant spectral norm of the projected Markov operator. Then the standard L² estimate is

    ||μ_L||₂² ≤ 1/(p(p²−1)) + ρ^(2L).

The event x=y in H has probability at most ||μ_L||₂². Removing it in (1) gives

    P(x≠y and tr(x⁻¹y)≡2 mod p)
       ≥ 1/(p−1) − (p+1)(1/(p(p²−1)) + ρ^(2L)).      (2)

For fixed ε>0 and p≤ρ^(-(1−ε)L) the lower bound is (1−o(1))/p as p,L increase. No simultaneous CRT mixing is necessary: one can sum the inequality separately over p, then take expectation of the product-formula inequality. Height submultiplicativity gives Ht(x)≤(2B)^L. NIU implies

    sum_{p≤T, p good} log p · P(x≠y and tr(x⁻¹y)≡2 mod p)
       ≤ E[1_{x≠y} log|N(x,y)|]
       ≤ log 6 + 2L log(2B).                            (3)

By prime number estimates, the lower bound from (2) on the left of (3) at T=ρ^(-(1−ε)L) has leading term (1−ε)L log(1/ρ). A contradiction by this dividend would therefore require

    log(1/ρ)>2 log(2B).

This is an exceptionally strong spectral requirement and cannot follow from ordinary Ramanujan-type expansion for a fixed symmetric generating set. Even the free-tree Ramanujan scale ρ=2sqrt(k−1)/k would give log(1/ρ)≈(1/2)log k. For a fixed NIU H the previously established O_H(B²) individual height count gives at most (1/2)log k≤log B+O_H(1), asymptotically leaving a factor-two mismatch in the coefficient of log B. (This is an obstruction to the stated estimates, not a lower bound on the actual weighted dividend or a theorem ruling out all optimized tensor constructions.)

One can also see the coefficient issue without the NIU height-count constant: the ambient number of rational scalar-cleared 2×2 matrices of height B is polynomial, not enough to gain an arbitrary coefficient by an alphabet with many short letters. Any universal proof would need substantially better arithmetic cancellation or a group-specific way to suppress archimedean cost.

## What would be needed to use the actual RH proof method

The determinant product above has the right nonvanishing mechanism and local trace-2 detector, but no tensor size compression. Simply replacing it by a high power multiplies both sides of (3) identically. At present there is no construction of a single integral tensor from H-points with all the following properties:

* nonzero under NIU, with an exact vanishing implication giving two distinct H elements whose quotient is unipotent;
* local divisibility at enough primes, compatible across changing moduli and a fixed group H;
* archimedean norm compressed enough per unit of multiplicity to beat that prime dividend;
* compatibility with the full Springer representation uniqueness, rather than just density of a freely chosen Schottky subgroup.

The prime excess in family 384 comes from a putative off-critical zero; NIU has not been shown to force such a prime excess, or any replacement surplus. Granting the RH consequences bounds ordinary prime errors, but the main-term mismatch in (3) is linear in L. Neither the improved error nor a formal invocation of arithmetic tensor geometry resolves it. A genuinely new low-height interpolator or compressed determinant using the character-pinning property is required.

This records a concrete target and barrier for the user's requested approach. No unipotent has been constructed.


## Explicit NIU model with real density and arbitrary good congruences

The Dreamer independently supplied the following exact check, which rules out a direct local-to-global inference without the extra Springer hypotheses.

Let A=(1/5)[[3,-4],[4,3]], C=[[1,2],[0,1]], B=CAC⁻¹, F=<A,B>. The four integral matrices 5A,5A⁻¹,5B,5B⁻¹ reduce modulo 5 to nonzero rank-one matrices. Writing projective direction as x/y, their image lines are respectively 2,3,4,0 in F_5. Kernels are the inverse-letter image lines, since adj(5A)=5A⁻¹ (and the same for B) and the determinant is 25. Thus a reduced word has product nonzero modulo 5 after clearing the obvious denominator 5^m. For a cyclically reduced word the wraparound is also noninverse, so trace of the rank-one product is nonzero modulo 5. Every nonempty cyclically reduced word of length m therefore satisfies

    v_5(tr w)=−m.

In particular the group is free on A,B and contains no nonidentity unipotents, since any nontrivial word is conjugate to a nonempty cyclically reduced word. Both A and B are infinite-order elliptics over R (trace 6/5 is not an algebraic integer, impossible for finite order). Their powers are dense in two distinct rotation circles. Those circles generate SL₂(R): their Lie algebras are distinct elliptic directions with nonzero bracket extending the two-dimensional span to sl₂(R). Hence F is real-dense and Zariski-dense.

By strong approximation the reduction of F onto products of SL₂(F_p) for sufficiently large good p is surjective. Every finite-index subgroup of F is real-dense, because a finite-index closed subgroup of connected SL₂(R) is the whole group. Consequently every good congruence coset of F is real-dense. Choose a nonidentity rational unipotent u and prescribe its class modulo each good p in a finite set, then approximate u arbitrarily closely in the real topology by w in that coset. These w have trace near 2 and trace congruent 2 modulo the good primes, yet never trace equal to 2 unless identity. The congruence numerator can be enormous even while the real matrices stay bounded: powers of 5 in the denominator carry the cost. This exact example misses all-place density and full Springer uniqueness; it is **not** a counterexample to Kourovka 19.79. It demonstrates why local and real simultaneous approximation alone cannot replace the required height/compressed-tensor estimate.
