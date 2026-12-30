# Noncyclic root-group criterion for Springer 19.79 (unconditional modulo classical Vaserstein)
30 Dec 2026. This strengthens the existence target without relying on Wang's unreviewed theorem. Work under the existing rational-image and local-density reduction for H≤SL₂(Q).

**Theorem.** If H contains a noncyclic subgroup of any rational unipotent root group, then H=SL₂(Q). Equivalently a proper hypothetical H has every rational unipotent root intersection cyclic (possibly trivial).

Proof. Conjugate rationally in GL₂(Q) and rescale so U(A)⊂H where A≤(Q,+) is noncyclic and contains 1. By Zariski density there is g∈H moving the point ∞. Write c=g_{21}≠0. A further rational upper translation of the coordinate basis fixes U(A) and makes the other fixed point g∞ equal to 0. Thus the conjugated H contains both U(A) and L(−c²A). Choose a positive integer m with m/c² an integer (e.g. numerator of the reduced positive fraction c²). Then both U(mA), L(mA) ⊂ H.

If some prime p occurs to arbitrarily high power in reduced denominators in A, Bezout with 1 gives 1/p^k ∈ A for all k. Consequently U(mR),L(mR) ⊂ H with R=Z[1/p]. By Vaserstein's finite-index elementary subgroup theorem for S-integer rings with infinitely many units, these two ideal root groups generate a finite-index subgroup of SL₂(R). In particular H contains a finite-index subgroup of SL₂(Z).

Otherwise A noncyclic implies infinitely many distinct primes occur in its reduced denominators: a finite set of primes with each depth bounded would make A a subgroup of D^−1 Z and hence cyclic. For every such prime p, Bezout with 1 yields 1/p∈A. Choose distinct primes p,q coprime to m with p≡q mod m², by pigeonhole among infinitely many primes. Put s=p/q, x=m/q and y=(p−q)/m. Then 1+xy=s, and

    x = m/q,   y = m ((p−q)/m²),
    x/s = m/p,   ys = m ((p−q)/m²) p/q

all belong to mA. The elementary exact identity

    U(x)L(y)U(−x/s)L(−ys) = diag(s,s^−1)

therefore gives D(s)∈H. Conjugating U(m) by D(s)^−n yields U(m(q/p)^{2n})∈H. The actual upper root parameter group A_H={t:U(t)∈H} contains 1 and these elements; reduced denominator is p^{2n} since p∤m,q. Bezout gives U(1/p^k) for all k. Conjugating this enlarged root subgroup by the same moving element (fixed opposite line) gives the opposite root group scaled by −c², and hence U(mR),L(mR)⊂H as in the first branch. So the same classical theorem applies.

Finally, if H contains a finite-index subgroup of SL₂(Z), the previously proved adelic density argument applies: H projects densely into every SL₂(Q_l), and the contained integer shears U(m_0 Z),L(m_0 Z) yield compact supported one-place root groups in finite-adelic closure by CRT, normal under dense H projections, hence all local factors. Full adelic density gives finite index in S=SL₂(Q); S has no nontrivial finite quotient, so H=S. Rational conjugation does not affect these hypotheses. QED.

Classical input: Vaserstein, *On the group SL₂ over Dedekind rings of arithmetic type*, https://www.mathnet.ru/links/1b57d72bdd9b12bb09e979a4b4c04c79/sm3234_eng.pdf (theorem on E(I,I) finite index for infinite unit group); see also the precise stated version in https://academic.oup.com/qjmath/article/76/4/1283/8313430. The no-finite-quotient and local density conclusions are those in springer-1979-quotient.md. No use of the Wang preprint.

**Remaining gap:** force one noncyclic rational root intersection from representation uniqueness, or rule out the scenario in which every nontrivial unipotent has only a cyclic root subgroup. This does NOT establish that any single unipotent implies the answer without Wang, and it does not establish that such an element exists.
