# Opposite-support commutator power obstruction

This is an effective elementary obstruction to one integral-trace construction, not the desired unipotent existence theorem.

Let H be a rational NIU group (no nonidentity unipotent), and let A,B in H be noncommuting infinite-order matrices. Assume there exist distinct primes p,q such that
    v_p(tr A)<0<=v_p(tr B),    v_q(tr B)<0<=v_q(tr A).
In particular this applies to two infinite-order noncommuting matrices whose nonempty trace-denominator supports are disjoint. Then there are only finitely many nonzero integer pairs (m,n) for which tr([A^m,B^n]) is an integer. More precisely, a finite bound can be computed from the two matrices and two local places using the estimates below.

Proof. Since H is NIU, every infinite-order element is semisimple with distinct eigenvalues: repeated eigenvalue ±1 would yield a nonidentity unipotent on squaring. Define f_m(X)=(lambda^m−lambda^(−m))/(lambda−lambda^(−1)) for an eigenvalue lambda of X. This scalar is independent of the choice of eigenvalue, is rational by Cayley–Hamilton, and X^m=f_m(X)X+scalar*I for all integers m. For nonzero m it is nonzero because lambda is not a root of unity. The matrix difference A^m B^n−B^n A^m is f_m(A)f_n(B)(AB−BA). For X,Y in SL2, det(XY−YX)=2−tr([X,Y]), by factoring out YX and using det(Z−I)=2−tr Z for det Z=1. Therefore exactly

    tr([A^m,B^n])−2 = f_m(A)^2 f_n(B)^2 (tr([A,B])−2).

The last factor c is nonzero: if it vanished, the nonidentity commutator would be unipotent. All the powered commutators are nonidentity as well, by the same formula and nonvanishing f factors.

At a prime where v(tr X)=−k<0, one eigenvalue has valuation −k, the other +k. By ultrametric dominance in numerator and denominator, for every nonzero m, v(f_m(X))=−k(|m|−1). At a prime where v(tr X)>=0, both eigenvalues are units in the finite (at most quadratic) splitting extension of Q_l. Normalize v(l)=1. A unit lambda of infinite order has a computable bound
    v(f_m(X)) <= C_(X,l)+v_l(m).
For details let d be the finite order of lambda² in the residue-field multiplicative group, so d is coprime to l. If d does not divide m, v(lambda^(2m)−1)=0. Otherwise let z=lambda^(2d) and choose j>=0 with v(z^(l^j)−1)>1/(l−1). Such j exists since z is in the principal units and successive lth powers converge to 1 (binomial estimate increases positive valuation until the stated threshold). For v_l(m/d)>=j, the p-adic binomial valuation formula, or logarithm isometry on that deep unit group, gives
    v(lambda^(2m)−1)=v(z^(l^j)−1)+v_l(m)−j.
For v_l(m/d)<j, removal of the prime-to-l exponent does not change v(z^(l^a)−1), for a=v_l(m/d), by the first-order binomial term. Thus a finite constant covers all m; divide by lambda−lambda^(-1), and use that lambda is a unit. Negative exponents have the same valuations.

Put k=−v_p(tr A)>0 and h=−v_q(tr B)>0. If the powered commutator trace is integral, so is its trace minus 2, whence

    k(|m|−1) <= C_(B,p)+v_p(n)+v_p(c)/2,
    h(|n|−1) <= C_(A,q)+v_q(m)+v_q(c)/2.

Enlarge constants to positive reals and bound v_p(n)<=log|n|/log p, and likewise at q. Thus |m|<=a+b log|n|, |n|<=e+f log|m| for explicit positive a,b,e,f. Since log t<=sqrt(t) for t>=1, substitution yields |m|<=a+b sqrt(e)+b sqrt(f)|m|^(1/4). This bounds |m| by max(2(a+b sqrt(e)), (2b sqrt(f))^(4/3)) (or any larger number); the second inequality bounds |n|. The finite list is therefore effectively testable by rational matrix arithmetic.

In the finite-adelically discrete NIU branch, an integral-trace element of infinite order cannot occur: its eigenvalues are units at every finite place, hence its integer powers lie in a finite-adelically compact set (outside finitely many primes the original matrix is integral, at each exceptional prime diagonalize in a finite extension), contradicting discreteness of an infinite cyclic group. The only integral traces of the powered commutators here could consequently be finite-order traces in {−1,0,1} (trace −2 would force central −I or NIU violation, and may also be included as a finite-order possibility if central; trace +2 excluded by c!=0). The finite bound above rules out trying arbitrarily large opposite-support powers to force integral-trace commutators. It supplies neither the independent existence of disjoint support nor a contradiction from the full Springer hypotheses. In contrast with general fixed-syllable S-unit finiteness, this particular bound is elementary and effective from the two local valuations alone.