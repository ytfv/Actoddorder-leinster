# Primitive parabolic approximation and local root escape in split chains

This note complements the preceding persistent-Q8 theorem. It does NOT construct rational root enlargements from merely p-adic ones.

## 1. Recent Markoff transitivity: split primitive parabolics at almost all primes

William Y. Chen, *Stable reduction and large Nielsen orbits on generalized Markoff surfaces* (12 October 2026 preprint), Corollary 1.4, https://arxiv.org/html/2610.16407v1, combines his orbit cardinality bound with Kingsbury-Neuschotz's generalized Markoff giant-orbit theorem. It states that for sufficiently large primes p, Out(F2) acts transitively on the trace triples of generating pairs of SL2(F_p) with specified commutator trace tau !=2. This is a recent preprint result, not an assertion of an independently checked proof here.

Let (A,B) be any Zariski-dense rational pair, with Delta=tr[A,B]-2 a nonzero rational square. At almost all primes it is integral, Delta is a square unit, and the reduction generates SL2(F_p) (strong approximation). Put d^2=Delta mod p, d !=0. The pair

    U=[[1,1],[0,1]], V=[[0,-1/d],[d,0]]

generates SL2(F_p): powers of U give every upper elementary unipotent, conjugation by V gives every lower elementary unipotent. Its trace triple is (2,0,d), with commutator trace 2+d^2. By Chen's Corollary 1.4, the reduction of (A,B) is Nielsen-equivalent in trace triple to this pair. Thus some primitive word in the original pair reduces to a noncentral trace-2 unipotent. In particular no obstruction based on *all primitive words having regular semisimple reduction* can work at these primes.

For nonsquare Delta, there is a simpler trace proof of the opposite obstruction at almost all inert primes: x=±2 in a Fricke triple forces (y∓z)^2=Delta. Hence no primitive can have repeated-eigenvalue reduction. The elementary root-integrality lemma in the preceding note therefore keeps every primitive root integral, and the Delta transformation by a square of a Chebyshev U factor keeps Delta a nonsquare unit. Induct through triangular steps. This is an alternative proof of the previously established nonsquare case without normalizing an inversion matrix.

## 2. Elementary p-adic density of primitive traces near a parabolic fiber

**Proposition.** Let p≥5 and let (u,v) in SL2(Z_p)^2 have tr(u)≡2 mod p and Delta=tr[u,v]−2 a unit. Then traces of primitive words in u,v are dense in 2+p Z_p. More precisely for every target t in this coset and every n≥1 there is a primitive word w of a single Nielsen basis congruent to u mod p such that tr(w)≡t mod p^n. The finite-field reduction alone already determines the required nonvanishing condition.

**Proof.** Write x=tr u, y=tr v, z=tr uv. Fricke gives Delta≡(z−y)^2 mod p; put c=z−y mod p, which is nonzero. Since u-bar is unipotent, tr(u^k v) mod p is y+kc. Choose k such that v0=u^k v has regular semisimple reduction, and replace v by v0. The pair (u,v0) is a Nielsen basis. For N=u−I, Cayley-Hamilton gives N^2=(x−2)u in p M2(Z_p). The binomial formula, including N^p in p^2 M2 for p≥5, gives

    u^p ≡ I+p(u−I) mod p².

Now v1=u^p v0 has the same regular semisimple reduction as v0 but

    tr(v1)−tr(v0) ≡ p c mod p².

Let d be the order of their common regular semisimple reduction, so d divides p−1 or p+1. If both v0^d and v1^d were I mod p², their traces would be equal mod p². Indeed over the unramified splitting extension the distinct residue eigenvalues lift uniquely as roots of X^d−1 by Hensel, since p does not divide d. Thus pick v*=v0 or v1 so that w=v*^d=I+pC with C mod p nonzero. The pair (u,v*) is still a Nielsen basis.

Modulo p the matrix C commutes with v* and has trace zero (det w=1). The centralizer algebra of a regular semisimple matrix is quadratic; hence C-bar = a(v*-bar−tr(v*)/2 I) for a !=0 mod p. Consequently tr(u C)≡a c !=0 mod p.

For every j≥0, w^(p^j)≡I+p^(j+1)C mod p^(j+2). Inductively choose the base-p digits of k≥0 so that tr(u w^k) approximates any t≡2 mod p to any prescribed precision: changing the jth digit changes the next trace digit by a nonzero multiple, since w≡I mod p. Each u w^k=u v*^(dk) is a primitive Nielsen word, congruent to u mod p, as required. For a rational starting pair these words are rational. This proves density, not equality with a prescribed rational target.

## 3. Genuine local denominator-breaking roots exist

Under the proposition choose a primitive g with tr(g)≡2+p² mod p³. Since tr(g)^2−4 has valuation exactly 2 and unit part congruent to 4, it is a nonzero square in Q_p. Its eigenvalues lambda,lambda^-1 lie in 1+pZ_p and their difference has valuation 1. Let m=p−1, choose a primitive mth root of unity zeta in Z_p^×, and let mu=zeta lambda^(1/m), where the principal mth root exists by Hensel. Then

    X = mu^-1 I + (mu−mu^-1)/(lambda−lambda^-1) (g−lambda^-1 I)

is determinant one and satisfies X^m=g. The coefficient multiplying (g−lambda^-1 I) has valuation −1 because zeta≠±1 mod p. Since g-bar is noncentral unipotent, g−lambda^-1 I has a unit entry. Thus X is genuinely nonintegral.

This is a local Q_p root (not a rational root). The rational problem requires the eigenvalue of a primitive rational matrix to be a proper power in its global quadratic norm-one torus, and the congruence-density proof does not accomplish this. Equivalently, the rational trace must lie exactly in a Chebyshev image T_m(Q); a dense intersection with a p-adic Chebyshev image says nothing decisive about that global requirement. One may also do the analogous construction using the nonsplit unramified quadratic torus and m=p+1 after choosing the other discriminant squareclass.

## 4. Classification of the previous prime-to-p torus-centralizer obstruction

Recall that a nonabelian p'-subgroup D of SL2(F_p) is persistent under arbitrary primitive roots if every element that can appear in a generating pair has its full ambient centralizer contained in D. (This is a sufficient criterion, not the only imaginable reason for persistence.)

For p≥7 no such nonabelian p'-subgroup exists. By the classical finite subgroup classification (Dickson, equivalently tame finite subgroups of PGL2), its projective image is dihedral, A4, S4, or A5. In each case there is a generating pair with a projective involution whose lift has centralizer of order 4 in D:
* Dihedral: choose a reflection and a rotation. A reflection lift's projective commuting involutions, if any, have lifts anticommuting with it, so its centralizer has order 4.
* A4: choose a double transposition and a 3-cycle generating A4. The centralizer of the involution is V4.
* S4: choose a transposition and a 4-cycle generating S4. The centralizer of the transposition is V4.
* A5: choose (14)(25) and (123), whose product is a 5-cycle; they generate A5. The involution centralizer is V4.

A projective involution lift squares to −I. Distinct commuting projective involutions lift to anticommuting matrices (if they commuted upstairs, they would lie in the same cyclic semisimple torus, which has only one projective involution). These projective generating pairs therefore lift to generating pairs of D, and the order-4 lift has centralizer precisely its own cyclic subgroup. But the ambient torus has order p±1 divisible by 4 and greater than 4. Hence the required centralizer-containment fails.

More strongly, there is a local integral root enlargement strictly increasing the reduced subgroup: take a generator of the full ambient cyclic torus as root of this order-4 matrix, with exponent (p±1)/4 (choosing the appropriate generator/inverse). This exponent is prime to p. The torus is regular and has smooth split or unramified norm-one lift at p, so the residue root lifts to an exact integral Q_p root by Hensel. Iterating, unless p-torsion enters earlier, strictly enlarges the finite p'-subgroup and must terminate in a subgroup containing p-torsion. When Delta is a unit, the reduction stays irreducible; for p≥7 an irreducible subgroup with p-torsion is all SL2(F_p) by Dickson. This construction again proves local, not rational, root escape.

At p=3 the only nonabelian p'-case is Q8, and Delta is a nonsquare unit for a generating pair. At p=5 the nonabelian p'-possibilities are Q8, the binary dihedral group of order 12 (normalizer of nonsplit torus), and the binary tetrahedral group. For the binary dihedral order-12 case a generating pair has commutator a square of a rotation, necessarily of order 3, hence trace −1 and Delta=−3 nonsquare mod 5. For the binary tetrahedral case the projective commutator is a nonidentity element of V4, so its lift has trace 0 and Delta=−2 nonsquare mod 5. Thus a split rational start can meet this criterion only at p=5 with Q8, or at primes where the stated irreducibility/unit hypotheses fail (which are not the criterion's nonabelian p'-instances).

## 5. Actual split NIU starts evading every such p'-centralizer detector

Take A=[[2,1],[3,2]] and B=[[3,2],[4,3]], which lie in SL2(Z) and are inverted by J=diag(1,−1). Their real hyperbolic fixed points ±1/sqrt(3), ±1/sqrt(2) are distinct. Raise both to sufficiently large positive powers congruent to 1 modulo their finite reduction orders at 5. The resulting rational pair is real Schottky, hence free and all-word NIU, by disjoint-neighborhood hyperbolic ping-pong. Its inversion discriminant is a nonzero rational square. Its reduction at 5 still contains tr(A)=−1, so is not Q8. By the preceding classification this start avoids every nonabelian prime-to-p full-torus-centralizer persistence criterion (at all odd primes). This is a counterexample to the universality of that criterion, not an infinite chain or a counterexample to the Springer claim.

## Conclusion

There is no generic Chebotarev route to a good prime with all primitive reductions regular semisimple in the split case: modern generalized Markoff transitivity gives the opposite at almost all primes, and primitive parabolic traces there admit arbitrarily accurate lifts and even nonintegral local roots. There is also no universal prime-to-p torus-centralizer persistence detector, as the explicit split NIU pair demonstrates. A rational infinite chain remains unresolved; arithmetic exactness of primitive rational power values, rather than purely local semisimple or congruence conditions, is the remaining difficulty for this route.
