# Fixed split conjugacy classes in an actual real-discrete arithmetic slice

Partial conditional arithmetic criterion for the real single-place reduction. It does not prove cusp existence.

Let H <= SL_2(Q) be Zariski dense, with dense projection in SL_2(Q_p) at every finite prime p. Let S be finite, J' subset S, and let C_p <= SL_2(Q_p) be compact open subgroups for p in J'. Put

    Lambda = H ∩ SL_2(Z[1/S]) ∩ (intersection_{p in J'} C_p)
    P = (finite primes outside S) union J'
    R = S \ J'.

At p outside S let C_p=SL_2(Z_p). Thus Lambda consists exactly of h in H with h_p in C_p at all p in P. Assume Lambda is Zariski dense and real-discrete. These are the hypotheses of the real slice in the minimal-discrete-subproduct reduction (with real place removed from J).

## 1. Independent exterior factors

The closure C of H in the restricted product of SL_2(Q_p) over p in P (compact factors C_p) is the full restricted product. This can be proved directly using the actual boundedness of Lambda in these coordinates, and does not require joint density in real and finite places.

Choose a finitely generated Zariski-dense F <= Lambda. Its closure D in this restricted product is compact (it lies in the product of the C_p). Strong approximation for finitely generated Zariski-dense rational subgroups of SL_2 gives a finite bad set B subset P such that the projection of D onto the product over P\B is the full product of SL_2(Z_q) over these good primes. Include all primes in J' in B if their compact groups are nonstandard.

Fix a good q. Choose x in D with q component U(q)=[[1,q],[0,1]] and other good components I. The bad components x_b are in compact groups. Choose a common positive power M such that x_b^M lies in a pro-b congruence subgroup for every b in B; such subgroups are open of finite index in the compact cyclic closures. The powers

    m_n=M * product_{b in B} b^n

send x_b to I in the limit at every bad place. Their q-adic valuations equal v_q(M), so a subsequence converges q-adically to a nonzero m. Therefore x^{m_n} tends in the product of compacts to a one-place nonidentity U(q m) at q. The subgroup C ∩ SL_2(Q_q) supported at q is closed and normalized by the dense q-projection of H, hence normal in SL_2(Q_q). It contains that unipotent, so it is the full one-place factor (rational/local elementary root generation, or simplicity of PSL_2 and perfectness of SL_2).

C therefore also contains the product of compact factors over all good primes, by closure of the finite-support product.

Now fix a bad p in B. Choose an infinite-order f in F; f remains infinite-order in every local field by the rational embedding. Multiplying f in C by the inverse tuple of its good components leaves an element x supported on B. Choose M so that x_p^M is in a sufficiently small torsion-free analytic pro-p neighborhood of I (logarithm injective), and x_b^M is in a pro-b congruence subgroup for other bad b. Use powers M times product_{b in B\{p}} b^n, and pass to a subsequence for which the latter product has a p-adic unit limit u. The limit is trivial at all other bad places, and its p-component is exp(u log(x_p^M)) != I, in the torsion-free neighborhood, thus noncentral. Again the closed one-place subgroup of C is normal in SL_2(Q_p) and is full. This uses the standard fact that a noncentral normal subgroup of SL_2(Q_p) is the entire group, from simplicity of PSL_2(Q_p) and perfectness of SL_2(Q_p).

Hence C contains every individual local factor, and the finite-support product is dense in the restricted product. Claim proved.

## 2. Trace-class finiteness would force scalar-rank control

Suppose Lambda contains a noncentral split semisimple lambda. Rational diagonalization allows its centralizer in SL_2(Q) to be identified with T(Q^*) for T(t)=diag(t,t^-1); use conjugated C_p at the finitely affected places, or equivalently keep T notation for the rationally conjugated torus without changing C_p. Define A={a in Q^*: T(a) in H}. Then C_H(lambda)=T(A).

Suppose that the set of H-conjugates of lambda that belong to Lambda has finitely many Lambda-conjugacy classes. (It suffices to assume finiteness only for the subfamily below.)

For every nonzero rational a supported on P (a product of primes in P with integer exponents), the independent-factor density just proved gives h in H with

    h_p in C_p T(a)   for every p in P.

This is a nonempty open restricted-product coset: T(a) is p-integral a.e., and there are only finitely many exceptional C_p. Since T(a) commutes with lambda, each local conjugate h_p lambda h_p^-1 belongs to C_p. Thus h lambda h^-1 is in Lambda by its actual arithmetic definition, without passing to a power.

Choose representatives h_i lambda h_i^-1 of the finitely many Lambda-conjugacy classes in this subfamily, with h_i obtained for some a_i supported on P. For any a and h as above, there is delta in Lambda such that

    h lambda h^-1 = delta h_i lambda h_i^-1 delta^-1.

Consequently c=h_i^-1 delta^-1 h in C_H(lambda)=T(A), and h=delta h_i c. Taking left C_p cosets yields

    C_p T(a) = C_p T(a_i) T(c_scalar),

where c=T(c_scalar). A compact subgroup cannot contain a split diagonal element with eigenvalue of nonzero p-valuation (its powers are unbounded), so

    v_p(a)=v_p(a_i)+v_p(c_scalar) for every p in P.

The valuation vectors of a range over the entire direct sum Z^P, and finitely many vectors v(a_i) exhaust the cosets of the subgroup v_P(A). Therefore v_P(A) has finite index in Z^P. By prime factorization, this implies Q^*/A is finitely generated: its quotient after factoring the images of the finitely many R-primes and the sign is finite.

In fact under real discreteness its free rank is |R|-1. To see this, the kernel of v_P:Q^*->Z^P is the group of signed R-unit rationals. For any a in A with support R, T(a) is bounded at every p in P; some positive power lies in every C_p. To justify the common power, outside a fixed finite bad set of places the torus eigenbasis is integral, so T(a) is already integral there, and at the finitely many other places its bounded cyclic group meets the open subgroup C_p in finite index. Thus T(a)^m belongs to Lambda. The subgroup C_Lambda(lambda) is a discrete subgroup of the real split diagonal torus, hence its free rank is at most one. Taking powers preserves multiplicative independence, so A intersect ker(v_P) has rank at most one. It has rank at least one because the eigenvalue of lambda belongs to A, is supported on R (lambda bounded at P), and is not +-1. This proves the rank claim by the exact sequence of finitely generated quotient groups (the kernel coming from signed R-units, and the quotient Z^P/v_P(A) finite).

In particular R is nonempty. If |R|=1, Q^*/A is finitely generated of rank zero, hence finite. The finite-index split-torus criterion then forces a nonidentity unipotent in H (and hence rules out the hypothetical NIU Springer image). No claim it lies in Lambda without further argument. More generally for any R, the finite trace-class condition implies the stated explicit rank constraint.

## 3. Why the finite trace-class hypothesis is not automatic

Even a rational real-discrete cusp-free subgroup with noncentral split element can have infinitely many conjugacy classes of that fixed trace.

Choose rational g sending 0 and infinity to distinct points 1 and 2, and a rational prime p. For sufficiently large positive N the elements lambda=T(p^N) and b=g T(p^N) g^-1 have four disjoint real ping-pong intervals. Standard Schottky ping-pong gives a discrete free group F=<lambda,b> with every nonidentity element hyperbolic projectively (no unipotents), contained in SL_2(Z[1/S]) for a fixed finite S. Send lambda to 0 and b to 1 under the homomorphism F->Z and take Lambda_0 as its kernel. Then Lambda_0 is rational, real-discrete, NIU, and normal in F. All b^k lambda b^-k lie in Lambda_0 and have identical trace. They are pairwise Lambda_0-conjugacy-inequivalent: otherwise b^(k-l) lies in Lambda_0 C_F(lambda), whereas C_F(lambda)=<lambda> has trivial image in Z. This contradicts k!=l.

Here F commensurates Lambda_0 but F itself is real-discrete, not a dense Springer image. Therefore this is not a counterexample to the target; it isolates the precise use still needed of dense commensuration and full representation uniqueness.

## 4. Nonsplit variant: no split seed needed in the infinite integral-section branch

Suppose instead lambda is any rational real hyperbolic element of Lambda with nonsplit real quadratic eigenvalue field K. Write T(Q)=C_{SL_2(Q)}(lambda) for the norm-one torus K^1 under the corresponding matrix algebra embedding, and A=T(Q)∩H. At each rational prime p split in K choose one of its two prime ideals in K. The valuation vector nu of a norm-one element is indexed by these split primes; the valuation at the conjugate prime is its negative, and valuations at inert or ramified primes vanish by the norm-one condition.

The image of nu in the full free abelian lattice indexed by the split primes has finite index. Here it is important not to infer finite index merely from a bounded-power property in an infinite-rank lattice: map each anti-invariant divisor to its fractional-ideal class in the finite ideal class group of K. The kernel consists of principal anti-invariant ideals. A generator of such an ideal has rational norm +1 or -1, since its absolute ideal norm is 1. Its norm sign modulo the signs of norms of units is independent of the generator, yielding a further quotient of order at most two, whose kernel consists exactly of ideals with a norm-one generator. This proves the finite-index assertion. Consequently nu_P(T(Q)) has finite index in the free lattice on split primes in P.

Use the exterior-density conclusion of Section 1. For each t in T(Q), choose h in H lying in C_p t at every p in P. The conjugate h lambda h^-1 is again in Lambda. If only finitely many Lambda-conjugacy classes of these conjugates occur, repeat Section 2 with t,t_i,c in the norm-one torus itself. Membership t t_i^-1 c^-1 in C_p implies its torus valuation zero at every split p in P, since a nonzero valuation forces unbounded powers. Thus nu_P(T(Q)) is a finite union of translates of nu_P(A), so nu_P(A) has finite index.

The kernel of nu_P on T(Q) is the norm-one R-unit group. By the valuation description just given and Dirichlet's unit theorem its free rank is

    1 + # {p in R : p splits in K}.

Each element of A in this kernel has a positive power in Lambda: at every p in P it is bounded in the norm-one local torus, at all but finitely many p it is already in C_p because the rational torus embedding has only finitely many bad integral bases, and at remaining p the compact cyclic closure meets C_p in finite index. Thus its intersection with A has rank at most one by discreteness of the real diagonalizable torus C_Lambda(lambda). It has rank at least one from lambda. The quotient T(Q)/A is therefore finitely generated, of free rank exactly the number of split primes of K in R.

In particular, if K has no split primes in R, finite trace-conjugacy class count gives finite index of A in T(Q). The previously established finite-index nonsplit torus theorem then rules out the Springer NIU H under its other hypotheses (all-local density and no finite quotients).

This last nonsplitting condition can actually be arranged in the branch where the standard integral section Gamma=H∩SL_2(Z) is infinite and hence Zariski dense. Intersect Gamma with the compact conditions at J' to obtain a finite-index Zariski-dense Gamma'<=Lambda, and fix a fg Zariski-dense core F0<=Gamma'. At each p in finite R the p-adic closure of F0 is open in SL_2(Z_p): it is infinite compact analytic, has nonzero Lie algebra invariant under the rationally Zariski-dense F0, and simplicity makes the Lie algebra full. The joint compact closure over the finite set R is open, since intersecting with a product of sufficiently small pro-p open subgroups and taking powers separates the distinct primes. In that open product there are arbitrarily small anisotropic semisimple elements. For example, for a nonsquare unit d in Q_p (d=5 at p=2), the matrix

    [[1,p^n],[p^n d,1+p^(2n)d]]

has determinant one and trace discriminant p^(2n)d(4+p^(2n)d), a nonsquare for sufficiently large n since 4+p^(2n)d is a nonzero square. For large n this matrix is in the desired open subgroup. Choose p-adic open neighborhoods of such targets avoiding the finite set of rational torsion traces. Joint openness/density provides lambda in F0 hitting these neighborhoods. If R is empty simply take a hyperbolic element in Gamma', which exists by Zariski density and real discreteness under NIU. In the nonempty case lambda is noncentral infinite-order, so it is real hyperbolic because Lambda is real-discrete and NIU. Integral rational hyperbolics have nonsplit quadratic eigenvalue field, since rational eigenvalues would be integer units ±1. The discriminant condition ensures that K has no split primes in R.

Therefore in the integral-section-infinite branch, there exists an actual lambda in Lambda for which finiteness of its H-to-Lambda trace-conjugacy class splitting would suffice to force U in H, with no split seed or singleton R assumption. Finiteness of the splitting still remains entirely unproved; compare the earlier integral conjugacy-class reduction in Section 5 of springer-1979-nonsplit-torus.md. This formulation uses the full arithmetic slice instead of the integral section, which is potentially a weaker required class-count assertion.

## 5. Exact class quotient and a slow-growth nonsplit criterion

Write T_C={t in T(Q): t_p in C_p for every p in P}; this is a finite-index subgroup of the torus R-unit group, because a rationally embedded torus has good integral coordinates away from finitely many primes, and its compact local torus parts meet the specified C_p in finite index. It contains lambda. The exterior coset construction above gives the exact bijection

    T(Q)/(A T_C) <-> classes of the resulting conjugates h_t lambda h_t^-1 in Lambda,
    with h_t in H ∩ (product C_p) t.

Indeed the class is independent of choice of h_t because two such choices differ on the left by Lambda. Equality of two classes is equivalent to h_t=delta h_s a for delta in Lambda, a in A, which in turn is equivalent to the exterior coset identity C t=C s a; as torus elements commute this is precisely t/s in A T_C. Conversely the latter identity allows h_s a as the representative for t. This extends the integral-section double-coset formula without requiring a full global rational factorization.

If T_C has rank one, A∩T_C has finite index in T_C since it contains the infinite-order lambda. Hence class count at bounded torus height differs from the number of represented cosets of A by at most a fixed multiplicative factor. This gives also a quantitative criterion, as follows.

Let T be an arbitrary nonsplit rational norm-one torus in SL_2, let A=T(Q)∩H, and define c_A(L) to be the number of A cosets represented by rational matrices of logarithmic height <=L (maximum of entry log heights). Then

    c_A(L) = o(L^(1/4))

suffices for a nonidentity unipotent in any Zariski-dense H containing A. Proof uses the nonsplit norm-form construction in springer-1979-nonsplit-torus.md but needs neither a local branch sequence nor finite index.

Choose g∈H not normalizing T, put T_1=T, T_2=gTg^-1, with anisotropic rational binary norm forms q_1,q_2 of disjoint geometric root pairs. Choose one fixed rational w such that the smooth genus-one curve

    C_w: q_i(y)=q_i(w)s_i^2, i=1,2

has an infinite-order rational point Q_w relative to P_w=[w:1:1]. Such w exists by the earlier proof: the involution changing the sign of s_1 has fixed points, so relative to P_w its difference iota(P_w)-P_w corresponds on the fixed geometric curve to c-2P_w; Mazur's uniform rational torsion bound gives only finitely many torsion choices of the projective w. Fix a nontorsion choice.

Take P_w+n Q_w for 1<=n<=N. Exclude the finitely many points at poles of the coordinate maps; both rational norm forms are anisotropic so no nonzero rational y can have s_i=0. Write y in a fixed affine rational chart. The element u_i(n) of T_i(Q) sending w to y/s_i exists uniquely by norm multiplication. Its entries are fixed rational functions of the curve point. Canonical-height quadratic growth and rational-function height bounds give logarithmic heights <= C N^2 for all selected matrix entries (also after fixed conjugation back to T). The number of pairs of cosets modulo A and its conjugate is at most c_A(C' N^2)^2=o(N). As the projection to y has degree four, there are at least three points of one color with distinct projective y.

Use one as base X and the other two as Y_j. Differences a_i(j)=u_i(j)u_i(base)^-1 lie in H and send X projectively to Y_j. Therefore B_j=a_1(j)^-1 a_2(j) fixes X. It is projectively nonidentity: if a_1(j),a_2(j) were projectively equal, their distinct geometric fixed point pairs would force a common projective identity, which could not send X to Y_j!=X. Under NIU B_j has distinct rational eigenlines; the two B_j commute because their commutator is unipotent, so they share a second rational eigenline Z!=X. In geometric fractional-linear coordinates f_i taking the two roots of q_i to 0,infinity, the maps

    M_i(y)=f_i^-1(f_i(y) f_i(Z)/f_i(X))

then agree at both Y_j since a_1(j)(Z)=a_2(j)(Z), and at X where both equal Z. All f_i(X),f_i(Z) are finite nonzero because the norm forms are anisotropic over Q. Agreement at three distinct points implies the two fractional-linear maps coincide. They are nonidentity (X!=Z) with distinct fixed point pairs (the roots of q_i), impossible. This proves the criterion.

If C_w has rank r>1, the same grid of independent points as in the split case improves the threshold to o(L^(r/4)); no uniform r>1 for the specific w-twist family is asserted. In particular the rank-two Mestre theorem for arbitrary quadratic twists of fixed j cannot automatically be invoked for this family of curves with their constrained rational w.

Thus for an actual real Lambda with a rank-one T_C (including the nonsplit lambda selected in Section 4), either the represented fixed trace classes of lambda grow at least c L^(1/4) as torus input height L increases, or H contains a nonidentity unipotent. Quantitative growth bound is strictly weaker than requiring finitely many classes. No upper bound from Springer's uniqueness is known.

## Gap

There is no proof that Lambda contains a split element, that the finite trace-conjugacy condition holds for the actual H, or that its set R has cardinal one. The nonsplit variant avoids the split-element and singleton conditions if Gamma is infinite, but not the trace-class condition. Dense commensuration of infinitely generated real-discrete Fuchsian groups remains the relevant open Greenberg-Shalom setting. The result above translates one possible missing condition to a concrete rational valuation-index criterion rather than asserting the cusp conclusion.
